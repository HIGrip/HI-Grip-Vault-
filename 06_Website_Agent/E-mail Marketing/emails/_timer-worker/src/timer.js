// De timer zelf: einddatum lezen (Europe/Amsterdam), beeld opbouwen, frames maken.
// Eén renderfunctie voor de Worker én de lokale test (test/lokaal.mjs), zodat de test precies dit bestand gebruikt.
import { Canvas, PAAR, PALET, IDX_PANEL, S } from "./teken.js";
import { frameBytes, gifBestand, minCodeVoor } from "./gif.js";

const MAANDEN = ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"];
const MIN_CODE = minCodeVoor(PALET);
const FRAMES = 60; // 60 seconden aftellen, daarna blijft het laatste frame staan

// ---------- einddatum ----------

const AMS = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Europe/Amsterdam", year: "numeric", month: "2-digit", day: "2-digit",
  hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
});

function amsDelen(ms) {
  const d = {};
  for (const p of AMS.formatToParts(new Date(ms))) if (p.type !== "literal") d[p.type] = Number(p.value);
  return d;
}

function amsOffset(ms) {
  const d = amsDelen(ms);
  return Date.UTC(d.year, d.month - 1, d.day, d.hour, d.minute, d.second) - Math.floor(ms / 1000) * 1000;
}

function amsNaarUtc(j, m, d, u, mi, s) {
  const gok = Date.UTC(j, m - 1, d, u, mi, s);
  const o1 = amsOffset(gok);
  let utc = gok - o1;
  const o2 = amsOffset(utc);
  if (o2 !== o1) utc = gok - o2;
  return utc;
}

const RE = /^(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2}):(\d{2})(?::(\d{2}))?)?(Z|[+-]\d{2}:?\d{2})?$/;

/**
 * Leest ?tot=. Toegestaan: 2026-12-31 (geldig tot 23:59), 2026-12-31T23:59, 2026-12-31T23:59:00, met of zonder
 * tijdzone (Z, +01:00). Zonder tijdzone = Europe/Amsterdam. Een '+' die in een URL een spatie werd, wordt hersteld.
 * Geeft { utc, tekst } of null.
 */
export function leesTot(ruw) {
  if (typeof ruw !== "string") return null;
  let t = ruw.trim();
  if (t.length > 32) return null;
  t = t.replace(/(T\d{2}:\d{2}(?::\d{2})?) (\d{2}:?\d{2})$/, "$1+$2");
  const m = RE.exec(t);
  if (!m) return null;
  const [j, mnd, dag] = [Number(m[1]), Number(m[2]), Number(m[3])];
  const heeftTijd = m[4] !== undefined;
  const [u, mi, s] = heeftTijd ? [Number(m[4]), Number(m[5]), Number(m[6] || 0)] : [23, 59, 0];
  if (j < 2024 || j > 2100 || mnd < 1 || mnd > 12 || u > 23 || mi > 59 || s > 59) return null;
  const controle = new Date(Date.UTC(j, mnd - 1, dag));
  if (controle.getUTCMonth() !== mnd - 1 || controle.getUTCDate() !== dag) return null;
  let utc;
  if (m[7]) {
    const off = m[7] === "Z" ? 0 : (m[7][0] === "-" ? -1 : 1) * (Number(m[7].slice(1, 3)) * 60 + Number(m[7].slice(-2)));
    utc = Date.UTC(j, mnd - 1, dag, u, mi, s) - off * 60000;
  } else {
    utc = amsNaarUtc(j, mnd, dag, u, mi, s);
  }
  return { utc, tekst: datumTekst(utc) };
}

/** "31 december 2026, 23:59" in Amsterdamse tijd. */
export function datumTekst(utc) {
  const d = amsDelen(utc);
  return `${d.day} ${MAANDEN[d.month - 1]} ${d.year}, ${String(d.hour).padStart(2, "0")}:${String(d.minute).padStart(2, "0")}`;
}

// ---------- opmaak (in px op 1x; alles maal S) ----------

const W = 520 * S;
const H = 156 * S;
const KOP_Y = 24 * S;
const VAK_Y = 44 * S;
const VAK_H = 112 * S;
const GAT = 12 * S;
const VAK_W = Math.floor((W - 3 * GAT) / 4);
const VAK_X = [0, 1, 2, 3].map((i) => i * (VAK_W + GAT));
const CIJFER_Y = VAK_Y + 62 * S;
const LABEL_Y = VAK_Y + 90 * S;
const LABELS = ["DAGEN", "UREN", "MIN", "SEC"];
// gebied waarin het getal staat (binnen de kaart, ruim van de afgeronde hoeken)
const GETAL_Y = VAK_Y + 14 * S;
const GETAL_H = 54 * S;

function delen(sec) {
  return [Math.min(999, Math.floor(sec / 86400)), Math.floor(sec / 3600) % 24, Math.floor(sec / 60) % 60, sec % 60];
}

function getal(c, vak, waarde) {
  c.vulRect(VAK_X[vak] + 6 * S, GETAL_Y, VAK_W - 12 * S, GETAL_H, IDX_PANEL);
  c.tekst("cijfer", String(waarde).padStart(2, "0"), VAK_X[vak] + VAK_W / 2, CIJFER_Y, PAAR.voltOpPanel, "midden");
}

function basis(kop, kopPaar = PAAR.witOpBg) {
  const c = new Canvas(W, H);
  c.tekst("kop", kop, W / 2, KOP_Y, kopPaar, "midden");
  return c;
}

/** Losse afbeelding met één frame: verlopen of ongeldige invoer. */
function stilBeeld(kop, hoofd) {
  const c = basis(kop, PAAR.mutedOpBg);
  c.kaart(0, VAK_Y, W, VAK_H, 16 * S);
  c.tekst("groot", hoofd, W / 2, VAK_Y + 62 * S, PAAR.witOpPanel, "midden");
  return gifBestand(W, H, PALET, [frameBytes(c.buf, 0, 0, W, H, 0, MIN_CODE)]);
}

// Deel-frames hangen alleen af van welke vakken veranderen en hun nieuwe waarden, niet van de einddatum:
// één keer maken, daarna hergebruiken zolang de Worker-isolate leeft. Ook de lege kaarten met labels worden hergebruikt.
const deelCache = new Map();
let sjabloon = null;

function aftelBeeld(eind, rest) {
  if (!sjabloon) {
    sjabloon = new Canvas(W, H);
    for (let v = 0; v < 4; v++) {
      sjabloon.kaart(VAK_X[v], VAK_Y, VAK_W, VAK_H, 14 * S);
      sjabloon.tekst("label", LABELS[v], VAK_X[v] + VAK_W / 2, LABEL_Y, PAAR.mutedOpPanel, "midden", 1.3 * S);
    }
  }
  const c = new Canvas(W, H);
  c.buf.set(sjabloon.buf);
  c.tekst("kop", `Je code is nog geldig tot ${eind.tekst}`, W / 2, KOP_Y, PAAR.witOpBg, "midden");
  let w = delen(rest);
  for (let v = 0; v < 4; v++) getal(c, v, w[v]);
  const frames = [frameBytes(c.buf, 0, 0, W, H, 100, MIN_CODE)];
  const n = Math.min(FRAMES, rest + 1);
  for (let k = 1; k < n; k++) {
    const nieuw = delen(rest - k);
    const anders = [0, 1, 2, 3].filter((v) => nieuw[v] !== w[v]);
    const van = anders[0];
    const sleutel = `${van}:${nieuw.slice(van).join(",")}`; // alle vakken vanaf het eerste dat verandert
    let f = deelCache.get(sleutel);
    for (let v = van; v < 4; v++) if (nieuw[v] !== w[v]) getal(c, v, nieuw[v]);
    if (!f) {
      const x0 = VAK_X[van];
      const x1 = VAK_X[3] + VAK_W;
      f = frameBytes(c.uitsnede(x0, GETAL_Y, x1 - x0, GETAL_H), x0, GETAL_Y, x1 - x0, GETAL_H, 100, MIN_CODE);
      if (deelCache.size < 5000) deelCache.set(sleutel, f);
    }
    frames.push(f);
    w = nieuw;
  }
  return gifBestand(W, H, PALET, frames);
}

/**
 * Hoofdfunctie. tot = waarde van ?tot=, nu = tijdstip in ms (Date.now() in de Worker).
 * Geeft { status: "aftellen" | "verlopen" | "ongeldig", gif: Uint8Array, breedte, hoogte }.
 */
export function maakTimer(tot, nu) {
  const eind = leesTot(tot);
  let status;
  let gif;
  if (!eind) {
    status = "ongeldig";
    gif = stilBeeld("HÏ Grip", "Bekijk de einddatum in deze mail");
  } else {
    const rest = Math.floor((eind.utc - nu) / 1000);
    if (rest <= 0) {
      status = "verlopen";
      gif = stilBeeld(`Je code was geldig tot ${eind.tekst}`, "Deze code is verlopen");
    } else {
      status = "aftellen";
      gif = aftelBeeld(eind, rest);
    }
  }
  return { status, gif, breedte: W, hoogte: H };
}
