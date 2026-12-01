/**
 * HÏ Belmomenten voor info@higrip.nl.
 * 1. Web-app (doGet): geeft de vrije halve uren in de agenda van info@ aan het B2B-formulier (sectie zk-ask).
 *    Interne meetings (Monday meeting, B2B meeting en alles wat wekelijks herhaalt) blokkeren niet.
 * 2. Elke 5 minuten (belmomentenInplannen): zet elk ingestuurd belmoment of elke videocall uit de Shopify-formuliermail
 *    als afspraak van 30 minuten in de agenda van info@. Een videocall krijgt een Meet-link en een uitnodiging aan de aanvrager.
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
  const delen = (rest || '').split('·').map(s => s.trim()).filter(Boolean);
  const video = delen[0] === 'Google Meet';
  if (video) delen.shift();
  afspraak_({
    start: new Date(+y, +mo - 1, +d, +h, +mi),
    video,
    wie: delen.join(' · ') || velden['Name'] || 'onbekend',
    velden,
    bron: m.getId(),
    gmail: 'https://mail.google.com/mail/?authuser=info@higrip.nl#all/' + thread.getId(),
  });
}

// Belmoment: alleen in de agenda van info@. Videocall: met Google Meet-link en een uitnodiging aan de aanvrager.
function afspraak_(a) {
  const eind = new Date(a.start.getTime() + INSTELLINGEN.blok * 60000);
  const botsing = bezet_(a.start, eind).filter(b => b.start < eind.getTime() && b.eind > a.start.getTime());
  const mail = (a.velden['E-mail'] || '').trim();
  const uitnodigen = a.video && !botsing.length && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail);

  // Bij een videocall ziet de aanvrager de beschrijving: alleen eigen gegevens, geen interne links
  const verborgen = ['Belmoment', 'Landcode', 'Onderwerp', 'Contact', 'Dag', 'Tijd', 'Bericht'];
  const regels = Object.keys(a.velden)
    .filter(k => a.velden[k] && !verborgen.includes(k))
    .map(k => k + ': ' + a.velden[k]);
  if (a.video) regels.unshift('Videocall met HÏ Grip over je zakelijke aanvraag. Deelnemen kan via de Google Meet-link in deze uitnodiging.', '', 'Jouw aanvraag:');
  if (botsing.length) regels.unshift('LET OP: dit tijdstip botst met ' + botsing.map(b => b.titel || 'een afspraak').join(', ') + '. Er is geen uitnodiging verstuurd. Plan een ander moment en mail de klant.', '');
  if (!uitnodigen) regels.push('', 'Aanvraag in Gmail: ' + a.gmail);

  const tel = a.velden['Telefoon'] || '';
  const event = {
    summary: (botsing.length ? 'DUBBEL · ' : '') + (a.video ? 'Videocall HÏ Grip · ' : 'Belmoment · ') + a.wie,
    location: a.video ? '' : (tel ? 'Bel ' + tel : ''),
    description: regels.join('\n'),
    start: { dateTime: a.start.toISOString(), timeZone: TZ },
    end: { dateTime: eind.toISOString(), timeZone: TZ },
    reminders: { useDefault: false, overrides: [{ method: 'popup', minutes: 10 }] },
    extendedProperties: { private: { hgBron: a.bron } },
  };
  if (a.video) {
    event.conferenceData = { createRequest: { requestId: 'hg-' + a.bron, conferenceSolutionKey: { type: 'hangoutsMeet' } } };
    event.guestsCanInviteOthers = false;
    event.guestsCanModify = false;
  }
  if (uitnodigen) event.attendees = [{ email: mail, displayName: a.velden['Name'] || undefined }];

  const gemaakt = Calendar.Events.insert(event, INSTELLINGEN.agenda, { conferenceDataVersion: 1, sendUpdates: uitnodigen ? 'all' : 'none' });
  CacheService.getScriptCache().removeAll(Array.from({ length: INSTELLINGEN.maxDagen }, (_, i) => 'vrij-' + (i + 1)));
  console.log('Ingepland: ' + event.summary + ' op ' + Utilities.formatDate(a.start, TZ, 'yyyy-MM-dd HH:mm') + (uitnodigen ? ', uitnodiging verstuurd' : '') + (gemaakt.hangoutLink ? ' · ' + gemaakt.hangoutLink : ''));
  return gemaakt;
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

// Maakt morgen 08:00 een test-videocall met info@ zelf als gast (geen mail), toont de Meet-link en verwijdert hem weer
function testVideocall() {
  const morgen = werkdagen_(1)[0];
  const ik = Calendar.Calendars.get(INSTELLINGEN.agenda).id;
  const ev = afspraak_({
    start: blokTijd_(morgen, '08:00'), video: true, wie: 'TEST · niet bellen',
    velden: { 'Name': 'Test', 'E-mail': ik, 'Doelgroep': 'Club' }, bron: 'test-' + Date.now(), gmail: '-',
  });
  console.log('Meet-link: ' + (ev.hangoutLink || 'GEEN'));
  Calendar.Events.remove(INSTELLINGEN.agenda, ev.id, { sendUpdates: 'none' });
  console.log('Testafspraak weer verwijderd.');
}

// Droog: toont de vrije tijden en wat er blokkeert, verandert niets
function controleren() {
  const dagen = werkdagen_(5);
  bezet_(blokTijd_(dagen[0], '00:00'), blokTijd_(dagen[4], '23:59')).forEach(b =>
    console.log('Blokkeert: ' + Utilities.formatDate(new Date(b.start), TZ, 'EEE d MMM HH:mm') + ' ' + b.titel));
  vrijeTijden_(5).forEach(d => console.log(d.datum + ': ' + (d.tijden.join(' ') || 'vol')));
}
