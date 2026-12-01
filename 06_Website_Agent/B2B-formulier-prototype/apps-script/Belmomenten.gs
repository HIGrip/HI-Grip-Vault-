/**
 * HÏ Belmomenten voor info@higrip.nl.
 * 1. Web-app (doGet): geeft de vrije halve uren in de agenda van info@ aan het B2B-formulier (sectie zk-ask).
 *    Interne meetings (Monday meeting, B2B meeting en alles wat wekelijks herhaalt) blokkeren niet.
 * 2. Elke 5 minuten (belmomentenInplannen): zet elk ingestuurd belmoment uit de Shopify-formuliermail
 *    als afspraak van 30 minuten in de agenda van info@, met alle gegevens uit de mail.
 * Bron: vault 06_Website_Agent/B2B-formulier-prototype/apps-script/. Vereist de geavanceerde service Calendar API.
 */

const INSTELLINGEN = {
  agenda: 'primary',          // agenda van info@
  dagStart: '09:00',          // eerste belblok
  dagEinde: '17:00',          // laatste blok eindigt hier
  blok: 30,                   // minuten per belmoment
  maxDagen: 10,               // maximaal aantal werkdagen vooruit
  intern: [/monday meeting/i, /b2b meeting/i],  // blokkeren nooit
  zoek: 'from:mailer@shopify.com subject:klantbericht Belmoment newer_than:3d',
};

const TZ = 'Europe/Amsterdam';

// ---------- Web-app: vrije tijden ----------

function doGet(e) {
  const n = Math.min(Math.max(parseInt(e && e.parameter && e.parameter.dagen, 10) || 5, 1), INSTELLINGEN.maxDagen);
  const cache = CacheService.getScriptCache();
  const sleutel = 'vrij-' + n;
  let json = cache.get(sleutel);
  if (!json) {
    json = JSON.stringify({ tz: TZ, blok: INSTELLINGEN.blok, dagen: vrijeTijden_(n) });
    cache.put(sleutel, json, 60);
  }
  return ContentService.createTextOutput(json).setMimeType(ContentService.MimeType.JSON);
}

function vrijeTijden_(n) {
  const dagen = werkdagen_(n);
  const van = blokTijd_(dagen[0], INSTELLINGEN.dagStart);
  const tot = blokTijd_(dagen[dagen.length - 1], INSTELLINGEN.dagEinde);
  const bezet = bezet_(van, tot);
  const nu = Date.now();
  return dagen.map(dag => {
    const tijden = [];
    const eind = blokTijd_(dag, INSTELLINGEN.dagEinde).getTime();
    for (let t = blokTijd_(dag, INSTELLINGEN.dagStart).getTime(); t + INSTELLINGEN.blok * 60000 <= eind; t += INSTELLINGEN.blok * 60000) {
      const tEind = t + INSTELLINGEN.blok * 60000;
      if (t <= nu) continue;
      if (bezet.some(b => b.start < tEind && b.eind > t)) continue;
      tijden.push(Utilities.formatDate(new Date(t), TZ, 'HH:mm'));
    }
    return { datum: Utilities.formatDate(dag, TZ, 'yyyy-MM-dd'), tijden };
  });
}

// Werkdagen vanaf morgen
function werkdagen_(n) {
  const uit = [];
  const d = new Date();
  d.setHours(12, 0, 0, 0);
  while (uit.length < n) {
    d.setDate(d.getDate() + 1);
    if (d.getDay() === 0 || d.getDay() === 6) continue;
    uit.push(new Date(d));
  }
  return uit;
}

function blokTijd_(dag, hhmm) {
  const [h, m] = hhmm.split(':').map(Number);
  const d = new Date(dag);
  d.setHours(h, m, 0, 0);
  return d;
}

// Alle afspraken die een belmoment blokkeren, als [{start, eind, titel}] in ms
function bezet_(van, tot) {
  const uit = [];
  const series = {};
  let pageToken;
  do {
    const res = Calendar.Events.list(INSTELLINGEN.agenda, {
      timeMin: van.toISOString(), timeMax: tot.toISOString(),
      singleEvents: true, maxResults: 250, pageToken,
    });
    (res.items || []).forEach(ev => {
      if (ev.status === 'cancelled' || ev.transparency === 'transparent') return;
      if ((ev.attendees || []).some(a => a.self && a.responseStatus === 'declined')) return;
      if (isIntern_(ev, series)) return;
      uit.push({ start: tijdstip_(ev.start), eind: tijdstip_(ev.end), titel: ev.summary || '' });
    });
    pageToken = res.nextPageToken;
  } while (pageToken);
  return uit;
}

function isIntern_(ev, series) {
  if (INSTELLINGEN.intern.some(r => r.test(ev.summary || ''))) return true;
  if (!ev.recurringEventId) return false;
  if (!(ev.recurringEventId in series)) {
    let wekelijks = false;
    try {
      const hoofd = Calendar.Events.get(INSTELLINGEN.agenda, ev.recurringEventId);
      wekelijks = (hoofd.recurrence || []).some(r => /FREQ=WEEKLY/.test(r));
    } catch (err) { /* serie niet leesbaar: telt als gewone afspraak */ }
    series[ev.recurringEventId] = wekelijks;
  }
  return series[ev.recurringEventId];
}

// Hele dag (date) of tijdstip (dateTime), in ms
function tijdstip_(t) {
  if (t.dateTime) return new Date(t.dateTime).getTime();
  const [y, m, d] = t.date.split('-').map(Number);
  return new Date(y, m - 1, d).getTime();
}

// ---------- Inplannen (elke 5 minuten) ----------

function belmomentenInplannen() {
  const slot = LockService.getScriptLock();
  if (!slot.tryLock(20000)) return;
  try {
    GmailApp.search(INSTELLINGEN.zoek, 0, 50).forEach(thread => {
      thread.getMessages().forEach(m => {
        if (!/mailer@shopify\.com/i.test(m.getFrom())) return;
        try { inplannen_(m, thread); } catch (err) { console.error('Belmoment ' + m.getId() + ': ' + err); }
      });
    });
  } finally {
    slot.releaseLock();
  }
}

function inplannen_(m, thread) {
  const tekst = m.getPlainBody().replace(/\r/g, '');
  const velden = velden_(tekst);
  const waarde = velden['Belmoment'] || '';
  const match = waarde.match(/^(\d{4})-(\d{2})-(\d{2})\s+(\d{2}):(\d{2})(?:\s*·\s*(.*))?$/);
  if (!match) return;
  if (alIngepland_(m.getId())) return;

  const [, y, mo, d, h, mi, rest] = match;
  const start = new Date(+y, +mo - 1, +d, +h, +mi);
  const eind = new Date(start.getTime() + INSTELLINGEN.blok * 60000);
  const botsing = bezet_(start, eind).filter(b => b.start < eind.getTime() && b.eind > start.getTime());
  const wie = (rest || '').split('·').map(s => s.trim()).filter(Boolean).join(' · ') || velden['Name'] || 'onbekend';
  const tel = velden['Telefoon'] || '';

  const regels = Object.keys(velden)
    .filter(k => velden[k] && !['Belmoment', 'Landcode'].includes(k))
    .map(k => k + ': ' + velden[k]);
  if (botsing.length) regels.unshift('LET OP: dit tijdstip botst met ' + botsing.map(b => b.titel || 'een afspraak').join(', ') + '. Bel op een ander moment of mail de klant.', '');
  regels.push('', 'Aanvraag in Gmail: https://mail.google.com/mail/?authuser=info@higrip.nl#all/' + thread.getId());

  Calendar.Events.insert({
    summary: (botsing.length ? 'DUBBEL · ' : '') + 'Belmoment · ' + wie,
    location: tel ? 'Bel ' + tel : '',
    description: regels.join('\n'),
    start: { dateTime: start.toISOString(), timeZone: TZ },
    end: { dateTime: eind.toISOString(), timeZone: TZ },
    reminders: { useDefault: false, overrides: [{ method: 'popup', minutes: 10 }] },
    extendedProperties: { private: { hgBron: m.getId() } },
  }, INSTELLINGEN.agenda);
  CacheService.getScriptCache().removeAll(Array.from({ length: INSTELLINGEN.maxDagen }, (_, i) => 'vrij-' + (i + 1)));
  console.log('Ingepland: ' + wie + ' op ' + waarde.split('·')[0].trim() + (botsing.length ? ' (DUBBEL)' : ''));
}

// Shopify zet elk veld als "Label:" met de waarde op de regels eronder
function velden_(tekst) {
  const uit = {};
  const delen = (tekst + '\n').split(/\n(?=[^\n:]{1,60}:\n)/);
  delen.slice(1).forEach(deel => {
    const i = deel.indexOf(':\n');
    uit[deel.slice(0, i).trim()] = deel.slice(i + 2).trim();
  });
  return uit;
}

// Ook een verwijderde afspraak telt: die komt niet terug
function alIngepland_(id) {
  const res = Calendar.Events.list(INSTELLINGEN.agenda, { privateExtendedProperty: 'hgBron=' + id, showDeleted: true, maxResults: 1 });
  return (res.items || []).length > 0;
}

// ---------- Installatie en controle ----------

function installeren() {
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === 'belmomentenInplannen')
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('belmomentenInplannen').timeBased().everyMinutes(5).create();
  console.log('Trigger staat: belmomentenInplannen elke 5 minuten.');
}

// Droog: toont de vrije tijden en wat er blokkeert, verandert niets
function controleren() {
  const dagen = werkdagen_(5);
  bezet_(blokTijd_(dagen[0], '00:00'), blokTijd_(dagen[4], '23:59')).forEach(b =>
    console.log('Blokkeert: ' + Utilities.formatDate(new Date(b.start), TZ, 'EEE d MMM HH:mm') + ' ' + b.titel));
  vrijeTijden_(5).forEach(d => console.log(d.datum + ': ' + (d.tijden.join(' ') || 'vol')));
}
