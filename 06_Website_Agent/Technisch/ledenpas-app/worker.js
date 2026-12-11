/**
 * HÏ Grip ledenpas: inschrijving achter de ledenpas-popup.
 *
 * Draait als Cloudflare Worker achter een Shopify app proxy (/apps/ledenpas).
 * Per inschrijving:
 *   1. controleert of het verzoek echt via Shopify komt (handtekening van de app proxy);
 *   2. zoekt of maakt de klant en zet de marketingtoestemming op ingeschreven;
 *   3. maakt één persoonlijke kortingscode, eenmalig te gebruiken;
 *   4. bewaart de code in een klant-metafield en geeft hem terug aan de popup.
 *
 * Een klant die al een code heeft, krijgt dezelfde code terug. Er is geen eigen database.
 * AVG: er worden geen mailadressen of andere persoonsgegevens gelogd.
 *
 * Geheimen (Cloudflare, type Secret): SHOPIFY_CLIENT_ID, SHOPIFY_CLIENT_SECRET
 * Instellingen (Cloudflare, type Text): zie wrangler.toml
 */

const API_VERSIE = '2026-10';
const ALFABET = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'; // zonder 0, O, 1, I en L: niet te verwarren bij overtypen
const METAFIELD = { namespace: 'higrip', key: 'ledenpas_code' };

let tokenCache = { token: '', verlooptOp: 0 };
const teller = new Map(); // eenvoudige rem per isolate; de RATE_LIMIT-binding is de echte rem

export default {
  async fetch(request, env) {
    if (request.method !== 'POST') return antwoord(405, { melding: 'Alleen POST.' });

    const url = new URL(request.url);
    if (!(await handtekeningKlopt(url, (env.SHOPIFY_CLIENT_SECRET || '').trim()))) return antwoord(401, { melding: 'Niet toegestaan.' });
    if (url.searchParams.get('shop') !== env.SHOP) return antwoord(401, { melding: 'Niet toegestaan.' });

    const ip = (request.headers.get('X-Forwarded-For') || '').split(',')[0].trim() || 'onbekend';
    if (await teVaak(ip, env)) return antwoord(429, { melding: 'Even rustig aan. Probeer het over een minuut opnieuw.' });

    let email = '';
    let taal = /^https:\/\/[^/]+\/en(?:[/?#]|$)/.test(request.headers.get('Referer') || '') ? 'en' : 'nl';
    try {
      const body = await request.json();
      email = String(body.email || '').trim().toLowerCase();
      if (body.taal === 'en' || body.taal === 'nl') taal = body.taal;
    } catch (e) {
      return antwoord(400, { melding: 'Vul je mailadres in.' });
    }
    if (email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
      return antwoord(400, { melding: 'Dit mailadres klopt nog niet. Check de spelling.' });
    }

    try {
      const code = await schrijfIn(email, env, taal);
      return antwoord(200, { code });
    } catch (e) {
      if (e instanceof Geweigerd) return antwoord(409, { melding: e.message });
      console.error('ledenpas: inschrijving mislukt:', e && e.stap ? e.stap : 'onbekend'); // bewust zonder mailadres
      return antwoord(502, { melding: 'Het lukt nu even niet. Probeer het zo nog een keer.' });
    }
  },
};

class Geweigerd extends Error {}

function fout(stap) {
  const e = new Error(stap);
  e.stap = stap;
  return e;
}

function antwoord(status, data) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' },
  });
}

/* ---------- inschrijven ---------- */

async function schrijfIn(email, env, taal) {
  const gevonden = await gql(
    env,
    `query ($email: String!, $ns: String!, $key: String!) {
      customerByIdentifier(identifier: { emailAddress: $email }) {
        id
        numberOfOrders
        defaultEmailAddress { marketingState }
        metafield(namespace: $ns, key: $key) { value }
      }
    }`,
    { email, ns: METAFIELD.namespace, key: METAFIELD.key },
    'klant zoeken'
  );
  let klant = gevonden.customerByIdentifier;

  if (klant && klant.metafield && klant.metafield.value) return klant.metafield.value;

  if (klant && env.ALLEEN_NIEUWE_KLANTEN === 'true' && Number(klant.numberOfOrders) > 0) {
    throw new Geweigerd('Deze pas is voor nieuwe leden. Jij bestelde al eerder bij ons.');
  }

  const toestemming = {
    marketingState: 'SUBSCRIBED',
    marketingOptInLevel: 'SINGLE_OPT_IN',
    consentUpdatedAt: new Date().toISOString(),
  };

  if (!klant) {
    const gemaakt = await gql(
      env,
      `mutation ($input: CustomerInput!) {
        customerCreate(input: $input) { customer { id } userErrors { message } }
      }`,
      { input: { email, emailMarketingConsent: toestemming, tags: ['ledenpas'] } },
      'klant aanmaken'
    );
    if (gemaakt.customerCreate.userErrors.length) throw fout('klant aanmaken (afgewezen)');
    klant = { id: gemaakt.customerCreate.customer.id };
  } else if (!klant.defaultEmailAddress || klant.defaultEmailAddress.marketingState !== 'SUBSCRIBED') {
    const bijgewerkt = await gql(
      env,
      `mutation ($input: CustomerEmailMarketingConsentUpdateInput!) {
        customerEmailMarketingConsentUpdate(input: $input) { userErrors { message } }
      }`,
      { input: { customerId: klant.id, emailMarketingConsent: toestemming } },
      'toestemming bijwerken'
    );
    if (bijgewerkt.customerEmailMarketingConsentUpdate.userErrors.length) throw fout('toestemming bijwerken (afgewezen)');
  }

  const code = await maakKorting(klant.id, env);

  const bewaard = await gql(
    env,
    `mutation ($metafields: [MetafieldsSetInput!]!) {
      metafieldsSet(metafields: $metafields) { userErrors { message } }
    }`,
    {
      metafields: [
        { ownerId: klant.id, namespace: METAFIELD.namespace, key: METAFIELD.key, type: 'single_line_text_field', value: code },
      ],
    },
    'code bewaren'
  );
  if (bewaard.metafieldsSet.userErrors.length) throw fout('code bewaren (afgewezen)');

  // De welkomstmail leest de code uit deze tag: klanttags mogen in Shopify-mails, metafields niet.
  // Engels heeft een eigen tag, zodat de Engelse workflow reageert en de Nederlandse niet.
  // Mislukt dit, dan krijgt de bezoeker zijn code toch in de popup.
  try {
    const getagd = await gql(
      env,
      `mutation ($id: ID!, $tags: [String!]!) {
        tagsAdd(id: $id, tags: $tags) { userErrors { message } }
      }`,
      { id: klant.id, tags: ['ledenpas', `ledenpas-code${taal === 'en' ? '-en' : ''}:${code}`] },
      'code als tag'
    );
    if (getagd.tagsAdd.userErrors.length) throw fout('code als tag (afgewezen)');
  } catch (e) {
    console.error('ledenpas: tag voor de mail mislukt:', e && e.stap ? e.stap : 'onbekend');
  }

  return code;
}

async function maakKorting(klantId, env) {
  const percentage = Number(env.PERCENTAGE || '15') / 100;
  const lengte = Number(env.CODE_LENGTE || '4');
  const prefix = env.CODE_PREFIX || 'HIGRIP-';

  for (let poging = 0; poging < 4; poging++) {
    const code = prefix + willekeurig(lengte);
    const data = await gql(
      env,
      `mutation ($korting: DiscountCodeBasicInput!) {
        discountCodeBasicCreate(basicCodeDiscount: $korting) {
          codeDiscountNode { id }
          userErrors { field code message }
        }
      }`,
      {
        korting: {
          title: `Ledenpas ${code}`,
          code,
          startsAt: new Date().toISOString(),
          usageLimit: 1,
          appliesOncePerCustomer: true,
          customerGets: { value: { percentage }, items: { all: true } },
          // op naam: anders zijn codes van meerdere mailadressen in één bestelling te stapelen
          context: { customers: { add: [klantId] } },
          combinesWith: {
            // alle drie nodig: de bundelkorting van Section Store telt als product-, bestel- én verzendkorting
            orderDiscounts: true,
            productDiscounts: true,
            shippingDiscounts: true,
          },
        },
      },
      'korting aanmaken'
    );
    const res = data.discountCodeBasicCreate;
    if (res.codeDiscountNode) return code;
    const bestaatAl = res.userErrors.some((u) => u.code === 'TAKEN' || u.code === 'DUPLICATE' || /taken|unique|uniek/i.test(u.message || ''));
    if (!bestaatAl) throw fout('korting aanmaken (afgewezen)');
  }
  throw fout('korting aanmaken (geen vrije code)');
}

function willekeurig(lengte) {
  // waarden boven het grootste veelvoud van het alfabet vallen af, zodat elk teken even vaak voorkomt
  const grens = 256 - (256 % ALFABET.length);
  let uit = '';
  while (uit.length < lengte) {
    const bytes = crypto.getRandomValues(new Uint8Array(lengte * 2));
    for (const b of bytes) {
      if (b < grens && uit.length < lengte) uit += ALFABET[b % ALFABET.length];
    }
  }
  return uit;
}

/* ---------- Shopify ---------- */

async function gql(env, query, variables, stap) {
  const token = await haalToken(env);
  const r = await fetch(`https://${env.SHOP}/admin/api/${API_VERSIE}/graphql.json`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-Shopify-Access-Token': token },
    body: JSON.stringify({ query, variables }),
  });
  if (r.status === 401) tokenCache = { token: '', verlooptOp: 0 };
  if (!r.ok) throw fout(`${stap} (http ${r.status})`);
  const json = await r.json();
  if (json.errors && json.errors.length) throw fout(`${stap} (graphql)`);
  return json.data;
}

// App uit het Dev Dashboard voor de eigen winkel: token via client credentials, 24 uur geldig.
async function haalToken(env) {
  if (tokenCache.token && Date.now() < tokenCache.verlooptOp) return tokenCache.token;
  const r = await fetch(`https://${env.SHOP}/admin/oauth/access_token`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      grant_type: 'client_credentials',
      // trim: een geplakte sleutel heeft makkelijk een spatie of regeleinde te veel
      client_id: (env.SHOPIFY_CLIENT_ID || '').trim(),
      client_secret: (env.SHOPIFY_CLIENT_SECRET || '').trim(),
    }),
  });
  if (!r.ok) throw fout(`token (http ${r.status})`);
  const json = await r.json();
  if (!json.access_token) throw fout('token (leeg)');
  const geldig = Number(json.expires_in || 3600);
  tokenCache = { token: json.access_token, verlooptOp: Date.now() + (geldig - 300) * 1000 };
  return tokenCache.token;
}

/* ---------- beveiliging ---------- */

// Shopify tekent elk app-proxyverzoek: alle parameters behalve signature, gesorteerd, als k=v aan elkaar, HMAC-SHA256 met het client secret.
async function handtekeningKlopt(url, secret) {
  const gekregen = url.searchParams.get('signature') || '';
  if (!secret || !/^[0-9a-f]{64}$/.test(gekregen)) return false;

  const tijd = Number(url.searchParams.get('timestamp') || '0');
  if (!tijd || Math.abs(Date.now() / 1000 - tijd) > 300) return false;

  const groepen = {};
  for (const [k, v] of url.searchParams) {
    if (k === 'signature') continue;
    (groepen[k] = groepen[k] || []).push(v);
  }
  const tekst = Object.keys(groepen)
    .sort()
    .map((k) => `${k}=${groepen[k].join(',')}`)
    .join('');

  const enc = new TextEncoder();
  const sleutel = await crypto.subtle.importKey('raw', enc.encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['verify']);
  const bytes = new Uint8Array(gekregen.match(/.{2}/g).map((h) => parseInt(h, 16)));
  return crypto.subtle.verify('HMAC', sleutel, bytes, enc.encode(tekst)); // vergelijkt in constante tijd
}

async function teVaak(ip, env) {
  if (env.RATE_LIMIT && env.RATE_LIMIT.limit) {
    const { success } = await env.RATE_LIMIT.limit({ key: ip });
    return !success;
  }
  // terugval zonder binding: 5 per minuut per adres, alleen binnen deze isolate
  const nu = Date.now();
  const rij = (teller.get(ip) || []).filter((t) => nu - t < 60000);
  rij.push(nu);
  teller.set(ip, rij);
  if (teller.size > 5000) teller.clear();
  return rij.length > 5;
}
