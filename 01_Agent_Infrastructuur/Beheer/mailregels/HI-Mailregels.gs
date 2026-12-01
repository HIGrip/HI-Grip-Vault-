/**
 * HÏ Mailregels voor info@higrip.nl.
 * Gmail-filters doen het werk: ze labelen nieuwe mail meteen en halen Direct weg-mail meteen uit de inbox.
 * Dit script houdt die filters gelijk aan REGELS en ruimt elke 10 minuten als vangnet gelezen mail op
 * die na lezen weg mag. Regels aanpassen: regels.json in de vault, daarna bouw.py.
 * Bron: vault 01_Agent_Infrastructuur/Beheer/mailregels/. Vereist de geavanceerde service Gmail API.
 */

// <regels> Gegenereerd door bouw.py uit regels.json. Niet met de hand bewerken.
const VERSIE = '33 regels · 6f4ac23';
const REGELS = [
  {"naam": "Bonnetjes", "q": "from:(facturen@myparcel.nl OR billing@shopify.com OR invoice@stripe.com OR no-reply@coolblue.nl)", "label": "06 Financiën/Facturen in", "inbox": "Direct weg"},
  {"naam": "Meta-ontvangstbewijs", "q": "from:noreply@business-updates.facebook.com subject:ontvangstbewijs", "label": "06 Financiën/Facturen in", "inbox": "Direct weg"},
  {"naam": "Facturen leveranciers", "q": "from:(deliver.moneybird.com OR administratie@skillsource.nl)", "label": "06 Financiën/Facturen in", "inbox": "Blijft"},
  {"naam": "Strato-facturen", "q": "from:(strato.com OR strato.nl OR strato.de) subject:factuur", "label": "06 Financiën/Facturen in", "inbox": "Blijft"},
  {"naam": "Qeld", "q": "from:qeld.nl", "label": "06 Financiën/Bank & lening", "inbox": "Blijft"},
  {"naam": "Nieuwe webshopbestelling", "q": "from:(store@t.shopifyemail.com OR info@higrip.nl) subject:geplaatst", "label": "02 B2C/Webshop-bestellingen", "inbox": "Blijft"},
  {"naam": "Shopify-bestelmeldingen", "q": "from:store@t.shopifyemail.com -subject:geplaatst -subject:\"is je code\"", "label": "02 B2C/Webshop-bestellingen", "inbox": "Direct weg"},
  {"naam": "Shopify-weekoverzicht", "q": "from:mailer@shopify.com subject:\"bestellingen deze week\"", "label": "02 B2C/Webshop-bestellingen", "inbox": "Direct weg"},
  {"naam": "Bevestigingen Team HÏ Grip", "q": "subject:\"is bevestigd bij Team HÏ Grip\"", "label": "02 B2C/Webshop-bestellingen", "inbox": "Direct weg"},
  {"naam": "Shopify-klantbericht", "q": "from:mailer@shopify.com subject:klantbericht", "label": "02 B2C/Klantenservice & retouren", "inbox": "Blijft"},
  {"naam": "bol: nieuwe bestelling", "q": "from:automail@bol.com", "label": "02 B2C/Marketplace-bestellingen", "inbox": "Blijft"},
  {"naam": "bol: partnermeldingen", "q": "from:noreplypartner@bol.com", "label": "02 B2C/Marketplace-bestellingen", "inbox": "Direct weg"},
  {"naam": "bol: zakelijk", "q": "from:verkoper.bol.com", "label": "02 B2C/Marketplace-bestellingen", "inbox": "Blijft"},
  {"naam": "Track-en-trace MyParcel", "q": "from:(no-reply@myparcel.nl OR info@myparcel.nl)", "label": "04 Logistiek/Verzendingen uit", "inbox": "Direct weg"},
  {"naam": "Track-en-trace PostNL", "q": "from:edm.postnl.nl", "label": "04 Logistiek/Verzendingen uit", "inbox": "Direct weg"},
  {"naam": "DHL eCommerce", "q": "from:noreply@dhlecommerce.nl", "label": "04 Logistiek/Leveringen in", "inbox": "Na lezen weg"},
  {"naam": "DHL contact", "q": "from:@dhl.com", "label": "04 Logistiek/Leveringen in", "inbox": "Blijft"},
  {"naam": "MyParcel-mededelingen", "q": "from:noreply@myparcel.email", "label": "04 Logistiek", "inbox": "Blijft"},
  {"naam": "Meta-advertentiemeldingen", "q": "from:(noreply@business-updates.facebook.com OR advertise-noreply@support.facebook.com) -subject:ontvangstbewijs", "label": "05 Marketing", "inbox": "Direct weg"},
  {"naam": "TikTok post-meldingen", "q": "from:notification@service.tiktok.com", "label": "05 Marketing/Content & social", "inbox": "Direct weg"},
  {"naam": "Eigen nieuwsbrief", "q": "from:info@mail.higrip.nl", "label": "05 Marketing/Nieuwsbrief", "inbox": "Direct weg"},
  {"naam": "Hogeschool Rotterdam", "q": "from:@hr.nl", "label": "07 Organisatie/HBO", "inbox": "Blijft"},
  {"naam": "Systeemmeldingen", "q": "from:(workspace-noreply@google.com OR google-workspace-alerts-noreply@google.com OR register@account.tiktok.com OR team@chatcut.io)", "label": "07 Organisatie/Tools & accounts", "inbox": "Direct weg"},
  {"naam": "Shopify-systeemmeldingen", "q": "from:mailer@shopify.com -subject:klantbericht -subject:\"bestellingen deze week\" -subject:inlogsessie", "label": "07 Organisatie/Tools & accounts", "inbox": "Direct weg"},
  {"naam": "Inlogcodes en beveiliging", "q": "from:(noreply@tm.openai.com OR noreply@github.com OR noreply@notify.cloudflare.com OR noreply@account.tiktok.com OR no-reply@shop.tiktok.com OR notifications@vercel.com OR security@facebookmail.com)", "label": "07 Organisatie/Tools & accounts", "inbox": "Na lezen weg"},
  {"naam": "Shopify-inlogsessie", "q": "from:mailer@shopify.com subject:inlogsessie", "label": "07 Organisatie/Tools & accounts", "inbox": "Na lezen weg"},
  {"naam": "Shopify-inlogcode", "q": "from:store@t.shopifyemail.com subject:\"is je code\"", "label": "07 Organisatie/Tools & accounts", "inbox": "Na lezen weg"},
  {"naam": "OpenAI-promo", "q": "from:noreply@email.openai.com", "label": "07 Organisatie/Tools & accounts", "inbox": "Direct weg"},
  {"naam": "Strato domein en hosting", "q": "from:(strato.com OR strato.nl OR strato.de) -subject:factuur", "label": "07 Organisatie/Tools & accounts", "inbox": "Blijft"},
  {"naam": "Search Console: mijlpalen", "q": "from:sc-noreply@google.com subject:(\"Goed bezig\" OR zoekprestaties)", "label": "07 Organisatie/Tools & accounts", "inbox": "Direct weg"},
  {"naam": "Search Console: problemen", "q": "from:sc-noreply@google.com -subject:\"Goed bezig\" -subject:zoekprestaties", "label": "07 Organisatie/Tools & accounts", "inbox": "Blijft"},
  {"naam": "TikTok Shop sellersupport", "q": "from:sellersupport@shop.tiktok.com", "label": "07 Organisatie/Tools & accounts", "inbox": "Blijft"},
  {"naam": "Supabase", "q": "from:supabase.com", "label": "07 Organisatie/Tools & accounts", "inbox": "Blijft"},
];
// </regels>

const TAB = { overzicht: 'Overzicht', filters: 'Filters', log: 'Log' };
const OUDE_TABS = ['Regels', 'Voorstellen', 'Genegeerd'];
const STATUS_LABELS = ['🔴 1. Actie vereist', '🟡 2. Wachten op antwoord'];
const KOP_FILTERS = ['Status', 'Regel', 'Label', 'Inbox', 'Zoekopdracht'];
const KOP_LOG = ['Tijd', 'Wat', 'Aantal', 'Details'];
const UUR = 3600000;
const WACHTTIJD = { 'Na lezen weg': 0, 'Na 1 dag weg': 24 * UUR, 'Na 7 dagen weg': 7 * 24 * UUR };
const FONT = 'Poppins';
const GRIJS = '#909194';
const ZWART = '#0A0A0A';
const TZ = 'Europe/Amsterdam';

// Filters van de XML-imports van 30-11 (16) en 01-12-2026 (8): [zoekopdracht of afzender, label].
// Wat precies gelijk is aan een regel blijft staan; de rest wordt eenmalig vervangen.
const OUDE_FILTERS = [
  ['from:(noreply@tm.openai.com OR noreply@github.com OR noreply@notify.cloudflare.com OR noreply@account.tiktok.com OR no-reply@shop.tiktok.com)', '07 Organisatie/Tools & accounts'],
  ['noreply@email.openai.com', '07 Organisatie/Tools & accounts'],
  ['from:(strato.com OR strato.nl OR strato.de) subject:factuur', '06 Financiën/Facturen in'],
  ['from:(strato.com OR strato.nl OR strato.de) -subject:factuur', '07 Organisatie/Tools & accounts'],
  ['from:sc-noreply@google.com subject:("Goed bezig" OR zoekprestaties)', '07 Organisatie/Tools & accounts'],
  ['from:sc-noreply@google.com -subject:("Goed bezig" OR zoekprestaties)', '07 Organisatie/Tools & accounts'],
  ['sellersupport@shop.tiktok.com', '07 Organisatie/Tools & accounts'],
  ['notification@service.tiktok.com', '05 Marketing/Content & social'],
  ['from:(facturen@myparcel.nl OR billing@shopify.com OR invoice@stripe.com OR no-reply@coolblue.nl) OR (from:noreply@business-updates.facebook.com subject:ontvangstbewijs)', '06 Financiën/Facturen in'],
  ['from:(deliver.moneybird.com OR administratie@skillsource.nl)', '06 Financiën/Facturen in'],
  ['from:store@t.shopifyemail.com subject:geplaatst', '02 B2C/Webshop-bestellingen'],
  ['(from:store@t.shopifyemail.com -subject:geplaatst) OR (from:mailer@shopify.com subject:"bestellingen deze week") OR subject:"is bevestigd bij Team HÏ Grip"', '02 B2C/Webshop-bestellingen'],
  ['automail@bol.com', '02 B2C/Marketplace-bestellingen'],
  ['noreplypartner@bol.com', '02 B2C/Marketplace-bestellingen'],
  ['from:mailer@shopify.com subject:klantbericht', '02 B2C/Klantenservice & retouren'],
  ['from:(no-reply@myparcel.nl OR info@myparcel.nl)', '04 Logistiek/Verzendingen uit'],
  ['noreply@dhlecommerce.nl', '04 Logistiek/Leveringen in'],
  ['@dhl.com', '04 Logistiek/Leveringen in'],
  ['noreply@myparcel.email', '04 Logistiek'],
  ['@hr.nl', '07 Organisatie/HBO'],
  ['from:(workspace-noreply@google.com OR google-workspace-alerts-noreply@google.com OR register@account.tiktok.com OR team@chatcut.io) OR (from:mailer@shopify.com -subject:klantbericht -subject:"bestellingen deze week" -subject:inlogsessie)', '07 Organisatie/Tools & accounts'],
  ['from:(notifications@vercel.com OR security@facebookmail.com) OR (from:mailer@shopify.com subject:inlogsessie)', '07 Organisatie/Tools & accounts'],
  ['from:(noreply@business-updates.facebook.com OR advertise-noreply@support.facebook.com) -subject:ontvangstbewijs', '05 Marketing'],
  ['info@mail.higrip.nl', '05 Marketing/Nieuwsbrief'],
];

// ---------- Menu ----------

function onOpen() {
  SpreadsheetApp.getUi().createMenu('HÏ Mail')
    .addItem('Filters controleren (verandert niets)', 'filtersControleren')
    .addItem('Filters bijwerken', 'filtersBijwerken')
    .addItem('Vangnet nu uitvoeren', 'vangnet')
    .addSeparator()
    .addItem('Installeren of herstellen', 'installeren')
    .addToUi();
}

// ---------- Installatie ----------

function installeren() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  props_().setProperty('sheetId', ss.getId());

  const oud = oudeTabsOpruimen_();
  blad_(TAB.overzicht);
  blad_(TAB.filters);
  const log = blad_(TAB.log);
  if (log.getRange(1, 2).getValue() !== KOP_LOG[1]) log.clear();
  blad_(TAB.log, KOP_LOG);

  ScriptApp.getProjectTriggers().forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('vangnet').timeBased().everyMinutes(10).create();

  overzichtOpbouwen_();
  opmaken_();
  log_('Installatie', 0, oud);
  const uit = filtersControleren();
  ss.setActiveSheet(ss.getSheetByName(TAB.overzicht));
  return `${oud} ${uit}`;
}

// Weg met de tabs van de sheet-versie, maar alleen als daar niets in staat dat niet in REGELS zit
function oudeTabsOpruimen_() {
  const ss = ss_();
  const regels = ss.getSheetByName('Regels');
  const genegeerd = ss.getSheetByName('Genegeerd');
  const afwijkend = [];

  if (regels && regels.getLastRow() > 1) {
    regels.getRange(2, 1, regels.getLastRow() - 1, 8).getValues().forEach(r => {
      const naam = String(r[1]).trim();
      if (!naam && !String(r[2]).trim()) return;
      const nieuw = REGELS.find(x => x.naam === naam);
      const q = oudeZoekopdracht_(r);
      if (!nieuw) afwijkend.push(`${naam || 'zonder naam'}: niet in REGELS`);
      else if (r[0] !== true) afwijkend.push(`${naam}: stond uit`);
      else if (norm_(q) !== norm_(nieuw.q)) afwijkend.push(`${naam}: zoekopdracht ${q}`);
      else if (String(r[6]).trim() !== nieuw.label) afwijkend.push(`${naam}: label ${r[6]}`);
      else if (String(r[7]).trim() !== nieuw.inbox) afwijkend.push(`${naam}: inbox ${r[7]}`);
    });
  }
  if (genegeerd && genegeerd.getLastRow() > 1) {
    genegeerd.getRange(2, 1, genegeerd.getLastRow() - 1, 1).getValues()
      .map(r => String(r[0]).trim()).filter(Boolean)
      .forEach(a => afwijkend.push(`genegeerd: ${a}`));
  }

  if (afwijkend.length) {
    const tekst = 'Oude tabs bewaard, afwijkingen: ' + afwijkend.join('; ');
    console.log(tekst);
    return tekst;
  }
  OUDE_TABS.forEach(n => { const s = ss.getSheetByName(n); if (s) ss.deleteSheet(s); });
  return 'Oude tabs verwijderd, niets afwijkends.';
}

function oudeZoekopdracht_(r) {
  const lijst = s => String(s || '').split(',').map(x => x.trim()).filter(Boolean);
  const term = v => (/[\s()]/.test(v) ? '"' + v.replace(/"/g, '') + '"' : v);
  const groep = (veld, w) => (w.length === 1 ? `${veld}:${term(w[0])}` : `${veld}:(${w.map(term).join(' OR ')})`);
  const delen = [];
  const van = lijst(r[2]).map(v => v.toLowerCase());
  const bevat = lijst(r[3]);
  if (van.length) delen.push(groep('from', van));
  if (bevat.length) delen.push(groep('subject', bevat));
  lijst(r[4]).forEach(v => delen.push('-subject:' + term(v)));
  if (String(r[5] || '').trim()) delen.push('(' + String(r[5]).trim() + ')');
  return delen.join(' ');
}

// ---------- Filters ----------

// Vergelijkt REGELS met de filters die nu in Gmail staan. Verandert niets.
function plan_() {
  const labels = labelKaart_();
  const live = Gmail.Users.Settings.Filters.list('me').filter || [];
  const beheerd = JSON.parse(props_().getProperty('beheerdeFilters') || '{}');
  const vrij = new Set(live.map(f => f.id));
  const plan = { houden: [], maken: [], weg: [], handmatig: [], labels };

  REGELS.forEach(r => {
    const f = live.find(x => vrij.has(x.id) && klopt_(x, r, labels));
    if (f) {
      vrij.delete(f.id);
      plan.houden.push({ regel: r, filter: f });
    } else {
      plan.maken.push({ regel: r });
    }
  });
  live.filter(f => vrij.has(f.id)).forEach(f => {
    if (beheerd[f.id]) plan.weg.push({ filter: f, reden: 'Gewijzigde of verwijderde regel: ' + beheerd[f.id] });
    else if (isOud_(f, labels)) plan.weg.push({ filter: f, reden: 'Oud filter (XML-import)' });
    else plan.handmatig.push({ filter: f });
  });
  return plan;
}

function klopt_(f, r, labels) {
  const c = f.criteria || {};
  const a = f.action || {};
  const extraCriteria = ['from', 'to', 'subject', 'negatedQuery', 'hasAttachment', 'size', 'excludeChats'].some(k => c[k]);
  const archief = (a.removeLabelIds || []).join(',');
  return !extraCriteria
    && norm_(c.query) === norm_(r.q)
    && (a.addLabelIds || []).join(',') === String(labels.opNaam[r.label] || '?')
    && archief === (r.inbox === 'Direct weg' ? 'INBOX' : '')
    && !a.forward;
}

function isOud_(f, labels) {
  const c = f.criteria || {};
  const sleutel = norm_(c.query || c.from);
  const namen = (f.action && f.action.addLabelIds || []).map(id => labels.opId[id]);
  return OUDE_FILTERS.some(([q, l]) => norm_(q) === sleutel && namen.includes(l));
}

function filtersControleren() {
  const plan = plan_();
  filtersTab_(plan);
  const tekst = `Controle: ${plan.houden.length} filters kloppen, ${plan.maken.length} nieuw te maken, ${plan.weg.length} weg te halen, ${plan.handmatig.length} handmatig (blijven).`;
  console.log(tekst);
  plan.maken.forEach(m => console.log('NIEUW  ' + m.regel.naam + '  ' + m.regel.q));
  plan.weg.forEach(w => console.log('WEG    ' + w.reden + '  ' + beschrijf_(w.filter, plan.labels)));
  plan.handmatig.forEach(h => console.log('HAND   ' + beschrijf_(h.filter, plan.labels)));
  toast_(tekst);
  return tekst;
}

function filtersBijwerken() {
  return metSlot_(() => {
    const plan = plan_();
    const beheerd = {};
    plan.houden.forEach(h => { beheerd[h.filter.id] = h.regel.naam; });

    // Eerst alle nieuwe filters maken, pas daarna oude weghalen: zo is er geen moment zonder filter
    const nieuw = [];
    try {
      plan.maken.forEach(m => {
        const action = { addLabelIds: [labelId_(m.regel.label, plan.labels)] };
        if (m.regel.inbox === 'Direct weg') action.removeLabelIds = ['INBOX'];
        const f = Gmail.Users.Settings.Filters.create({ criteria: { query: m.regel.q }, action }, 'me');
        beheerd[f.id] = m.regel.naam;
        nieuw.push(m.regel);
      });
    } finally {
      props_().setProperty('beheerdeFilters', JSON.stringify(beheerd));
    }
    plan.weg.forEach(w => Gmail.Users.Settings.Filters.remove('me', w.filter.id));

    const bestaand = bestaandeMail_(nieuw);
    const tekst = `Filters bijgewerkt: ${nieuw.length} nieuw, ${plan.weg.length} weg, ${plan.houden.length} ongewijzigd. `
      + `Bestaande mail: ${bestaand.gelabeld} gelabeld, ${bestaand.gearchiveerd} uit de inbox.`;
    log_('Filters bijwerken', nieuw.length + plan.weg.length, tekst + (bestaand.fouten.length ? ' Fouten: ' + bestaand.fouten.join('; ') : ''));
    const na = plan_();
    props_().setProperty('controle', controleTekst_(na));
    filtersTab_(na);
    overzichtBijwerken_();
    console.log(tekst);
    toast_(tekst);
    return tekst;
  });
}

// Een nieuw filter geldt alleen voor nieuwe mail; dit past het eenmalig toe op wat er al ligt
function bestaandeMail_(regels) {
  const uit = { gelabeld: 0, gearchiveerd: 0, fouten: [] };
  let beschermd = null;
  regels.forEach(r => {
    try {
      const label = GmailApp.getUserLabelByName(r.label);
      const alle = zoek_(r.q);
      inPorties_(alle, p => label.addToThreads(p));
      uit.gelabeld += alle.length;
      if (r.inbox !== 'Direct weg') return;
      beschermd = beschermd || beschermdeIds_();
      const weg = zoek_('in:inbox ' + r.q).filter(t => !beschermd.has(t.getId()));
      inPorties_(weg, p => GmailApp.moveThreadsToArchive(p));
      uit.gearchiveerd += weg.length;
    } catch (e) {
      uit.fouten.push(`${r.naam}: ${e.message}`);
    }
  });
  return uit;
}

// ---------- Vangnet (elke 10 minuten) ----------

function vangnet() {
  return metSlot_(() => {
    const nu = Date.now();
    const p = props_();
    const stand = { weg: 0, fouten: [] };
    let beschermd = null;

    REGELS.filter(r => r.inbox in WACHTTIJD).forEach(r => {
      try {
        const grens = nu - WACHTTIJD[r.inbox];
        // Hele gesprek gelezen, of laatste bericht ouder dan de wachttijd
        const klaar = zoek_('in:inbox ' + r.q).filter(t =>
          r.inbox === 'Na lezen weg' ? !t.isUnread() : t.getLastMessageDate().getTime() < grens);
        if (!klaar.length) return;
        beschermd = beschermd || beschermdeIds_();
        const weg = klaar.filter(t => !beschermd.has(t.getId()));
        inPorties_(weg, part => GmailApp.moveThreadsToArchive(part));
        stand.weg += weg.length;
      } catch (e) {
        stand.fouten.push(`${r.naam}: ${e.message}`);
      }
    });

    // Eens per uur nagaan of de filters in Gmail nog kloppen met REGELS
    if (nu - Number(p.getProperty('laatsteControle') || 0) > UUR) {
      try {
        p.setProperty('controle', controleTekst_(plan_()));
      } catch (e) {
        stand.fouten.push('Filtercontrole: ' + e.message);
      }
      p.setProperty('laatsteControle', String(nu));
    }

    const vandaag = Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd');
    if (p.getProperty('dag') !== vandaag) p.setProperties({ dag: vandaag, dagWeg: '0' });
    p.setProperty('dagWeg', String(Number(p.getProperty('dagWeg')) + stand.weg));
    p.setProperty('laatsteRun', String(nu));
    if (stand.fouten.length) {
      p.setProperty('laatsteFout', Utilities.formatDate(new Date(), TZ, 'dd-MM HH:mm') + ' · ' + stand.fouten.join('; ').slice(0, 400));
    }
    if (stand.weg || stand.fouten.length) log_('Vangnet', stand.weg, stand.fouten.join('; '));
    overzichtBijwerken_();
    return `Vangnet: ${stand.weg} uit de inbox${stand.fouten.length ? ', fouten: ' + stand.fouten.join('; ') : ''}.`;
  });
}

// Gesprekken met een statuslabel of ster gaan nooit automatisch uit de inbox
function beschermdeIds_() {
  const ids = new Set();
  STATUS_LABELS.forEach(n => {
    const l = GmailApp.getUserLabelByName(n);
    if (l) l.getThreads(0, 500).forEach(t => ids.add(t.getId()));
  });
  GmailApp.search('is:starred', 0, 500).forEach(t => ids.add(t.getId()));
  return ids;
}

// ---------- Sheet ----------

function filtersTab_(plan) {
  const rij = (status, naam, f) => {
    const a = f.action || {};
    const label = (a.addLabelIds || []).map(id => plan.labels.opId[id] || id).join(', ');
    const inbox = (a.removeLabelIds || []).includes('INBOX') ? 'Direct weg' : 'Blijft';
    const c = f.criteria || {};
    return [status, naam, label, inbox, c.query || (c.from ? 'from:' + c.from : JSON.stringify(c))];
  };
  const rijen = [
    ...plan.houden.map(h => ['Actief', h.regel.naam, h.regel.label, h.regel.inbox, h.regel.q]),
    ...plan.maken.map(m => ['Nog te maken', m.regel.naam, m.regel.label, m.regel.inbox, m.regel.q]),
    ...plan.weg.map(w => rij('Wordt verwijderd', w.reden, w.filter)),
    ...plan.handmatig.map(h => rij('Handmatig', '(zelf in Gmail gemaakt)', h.filter)),
  ].sort((x, y) => (x[0] === y[0] ? (x[2] + x[1]).localeCompare(y[2] + y[1]) : 0));

  const sh = blad_(TAB.filters);
  sh.clearContents();
  sh.getRange(1, 1, 1, KOP_FILTERS.length).setValues([KOP_FILTERS]);
  if (rijen.length) sh.getRange(2, 1, rijen.length, KOP_FILTERS.length).setValues(rijen);
}

function controleTekst_(plan) {
  if (!plan.maken.length && !plan.weg.length) return `In orde · ${plan.houden.length} filters`;
  return `Afwijking: ${plan.maken.length} ontbreken, ${plan.weg.length} over. Kies HÏ Mail > Filters bijwerken.`;
}

function overzichtOpbouwen_() {
  const sh = blad_(TAB.overzicht);
  sh.clear();
  if (sh.getMaxColumns() > 3) sh.deleteColumns(4, sh.getMaxColumns() - 3);
  sh.getRange(1, 1, sh.getMaxRows(), 3).setFontFamily(FONT).setFontSize(10);
  sh.getRange('A1').setValue('HÏ MAILREGELS').setFontSize(22).setFontWeight('bold');
  sh.getRange('A2').setValue('Gmail-filters labelen nieuwe mail meteen. Dit script houdt ze gelijk aan de regels en ruimt elke 10 minuten gelezen mail op die na lezen weg mag.').setFontColor(GRIJS);

  const status = [['Laatste vangnet-ronde'], ['Vangnet uit inbox vandaag'], ['Filters'], ['Laatste fout'], ['Versie regels']];
  sh.getRange(4, 1, status.length, 1).setValues(status).setFontColor(GRIJS);
  sh.getRange(4, 2, status.length, 1).setFontWeight('bold').setFontSize(12).setHorizontalAlignment('left').setWrap(true);
  sh.getRange('B4').setNumberFormat('dd-mm-yyyy hh:mm');
  sh.getRange('B7').setFontSize(10).setFontWeight('normal');

  const uitleg = [
    ['ZO WERKT HET'],
    ['Aanpassen: vraag het Claude, of draai /mailcheck in de vault. De bron is regels.json; de sheet past je niet zelf aan.'],
    ['Tab Filters: alle Gmail-filters zoals ze nu in Gmail staan, ook filters die iemand zelf in Gmail maakte.'],
    ['Inbox: Blijft · Direct weg (filter, meteen) · Na lezen weg (vangnet, binnen 10 min) · Na 1 of 7 dagen weg (vangnet).'],
    ['Mail met 🔴 Actie vereist, 🟡 Wachten op antwoord of een ster gaat nooit automatisch uit de inbox.'],
    ['Menu HÏ Mail: Filters controleren verandert niets. Filters bijwerken zet Gmail gelijk aan de regels.'],
  ];
  sh.getRange(10, 1, uitleg.length, 1).setValues(uitleg);
  sh.getRange('A10').setFontWeight('bold');
  sh.setColumnWidth(1, 200);
  sh.setColumnWidth(2, 460);
  sh.setHiddenGridlines(true);
  overzichtBijwerken_();
}

function overzichtBijwerken_() {
  const p = props_();
  const run = Number(p.getProperty('laatsteRun') || 0);
  const vandaag = Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd');
  blad_(TAB.overzicht).getRange(4, 2, 5, 1).setValues([
    [run ? new Date(run) : 'Nog niet'],
    [p.getProperty('dag') === vandaag ? Number(p.getProperty('dagWeg') || 0) : 0],
    [p.getProperty('controle') || 'Nog niet gecontroleerd'],
    [p.getProperty('laatsteFout') || 'Geen'],
    [VERSIE],
  ]);
}

function opmaken_() {
  const filters = blad_(TAB.filters);
  kop_(filters, KOP_FILTERS, [130, 260, 260, 110, 620]);
  filters.getRange(2, 2, filters.getMaxRows() - 1).setFontWeight('bold');
  filters.getRange(2, 5, filters.getMaxRows() - 1).setFontColor(GRIJS);
  filters.setConditionalFormatRules(['Nog te maken', 'Wordt verwijderd', 'Handmatig'].map(s =>
    SpreadsheetApp.newConditionalFormatRule().whenTextEqualTo(s).setBold(true)
      .setFontColor(s === 'Handmatig' ? GRIJS : '#E10600')
      .setRanges([filters.getRange(2, 1, filters.getMaxRows() - 1)]).build()));

  const log = blad_(TAB.log);
  kop_(log, KOP_LOG, [140, 140, 70, 700]);
  log.getRange(2, 1, log.getMaxRows() - 1).setNumberFormat('dd-mm hh:mm');
}

function kop_(sh, kop, breedtes) {
  if (sh.getMaxColumns() > kop.length) sh.deleteColumns(kop.length + 1, sh.getMaxColumns() - kop.length);
  sh.getBandings().forEach(b => b.remove());
  sh.getRange(1, 1, sh.getMaxRows(), kop.length).setFontFamily(FONT).setFontSize(10).setVerticalAlignment('middle');
  sh.getRange(2, 1, sh.getMaxRows() - 1, kop.length).applyRowBanding(SpreadsheetApp.BandingTheme.LIGHT_GREY, false, false);
  sh.getRange(1, 1, 1, kop.length).setValues([kop]).setBackground(ZWART).setFontColor('#FFFFFF').setFontWeight('bold');
  sh.setFrozenRows(1);
  sh.setRowHeight(1, 34);
  sh.setHiddenGridlines(true);
  breedtes.forEach((b, i) => sh.setColumnWidth(i + 1, b));
}

// ---------- Kleine helpers ----------

function labelKaart_() {
  const opNaam = {};
  const opId = {};
  (Gmail.Users.Labels.list('me').labels || []).forEach(l => { opNaam[l.name] = l.id; opId[l.id] = l.name; });
  return { opNaam, opId };
}

function labelId_(naam, labels) {
  if (!labels.opNaam[naam]) {
    const l = Gmail.Users.Labels.create({ name: naam, labelListVisibility: 'labelShow', messageListVisibility: 'show' }, 'me');
    labels.opNaam[naam] = l.id;
    labels.opId[l.id] = naam;
  }
  return labels.opNaam[naam];
}

function beschrijf_(f, labels) {
  const c = f.criteria || {};
  const a = f.action || {};
  const label = (a.addLabelIds || []).map(id => labels.opId[id] || id).join(', ');
  return `${c.query || 'from:' + c.from} → ${label}${(a.removeLabelIds || []).includes('INBOX') ? ' + archiveren' : ''}`;
}

function norm_(s) {
  return String(s || '').toLowerCase().replace(/\s+/g, ' ').trim();
}

function metSlot_(fn) {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(30000)) {
    console.log('Er draaide al een ronde; overgeslagen.');
    return 'Overgeslagen: er draaide al een ronde.';
  }
  try {
    return fn();
  } finally {
    lock.releaseLock();
  }
}

function log_(wat, aantal, details) {
  const sh = blad_(TAB.log, KOP_LOG);
  sh.insertRowAfter(1);
  sh.getRange(2, 1, 1, KOP_LOG.length).setValues([[new Date(), wat, aantal, String(details || '').slice(0, 2000)]]);
  if (sh.getLastRow() > 501) sh.deleteRows(502, sh.getLastRow() - 501);
}

function toast_(tekst) {
  try {
    ss_().toast(tekst, 'HÏ Mail', 10);
  } catch (e) {
    console.log(tekst);
  }
}

function props_() {
  return PropertiesService.getScriptProperties();
}

function blad_(naam, kop) {
  const ss = ss_();
  let sh = ss.getSheetByName(naam);
  if (!sh) sh = ss.insertSheet(naam, ss.getSheets().length);
  if (kop && sh.getLastRow() === 0) sh.getRange(1, 1, 1, kop.length).setValues([kop]);
  return sh;
}

function ss_() {
  const id = props_().getProperty('sheetId');
  return id ? SpreadsheetApp.openById(id) : SpreadsheetApp.getActiveSpreadsheet();
}

function zoek_(q) {
  const uit = [];
  for (let start = 0; start < 500; start += 100) {
    const deel = GmailApp.search(q, start, 100);
    uit.push(...deel);
    if (deel.length < 100) break;
  }
  return uit;
}

function inPorties_(lijst, fn) {
  for (let i = 0; i < lijst.length; i += 100) fn(lijst.slice(i, i + 100));
}
