// Lokale test zonder Cloudflare-account: roept de echte Worker-handler (src/index.js) aan met een Request,
// precies zoals Cloudflare dat doet, en schrijft de voorbeeldbeelden naar voorbeelden/.
// Gebruik: node test/lokaal.mjs        (Node 18 of nieuwer)
import { writeFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import worker from "../src/index.js";
import { leesTot, maakTimer, datumTekst } from "../src/timer.js";
import { meet, S } from "../src/teken.js";

const HIER = dirname(fileURLToPath(import.meta.url));
const UIT = join(HIER, "..", "voorbeelden");
mkdirSync(UIT, { recursive: true });

let fouten = 0;
const eis = (ok, tekst) => {
  console.log(`${ok ? "OK  " : "FOUT"} ${tekst}`);
  if (!ok) fouten++;
};

// ISO-tekst in Amsterdamse tijd voor een moment (zoals het verzendsysteem hem zou invullen, zonder tijdzone)
function amsIso(ms) {
  const d = new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Amsterdam", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date(ms));
  return d.replace(" ", "T");
}

// 1. tijdzone en invoer
const winter = leesTot("2026-12-31T23:59");
eis(winter && new Date(winter.utc).toISOString() === "2026-12-31T22:59:00.000Z", "winter: 31-12 23:59 Amsterdam = 22:59 UTC");
const zomer = leesTot("2026-07-01T12:00");
eis(zomer && new Date(zomer.utc).toISOString() === "2026-07-01T10:00:00.000Z", "zomer: 01-07 12:00 Amsterdam = 10:00 UTC");
eis(leesTot("2026-12-31")?.tekst === "31 december 2026, 23:59", "alleen datum = geldig tot 23:59");
eis(leesTot("2026-12-31T23:59:00+01:00")?.utc === winter.utc, "met tijdzone +01:00");
eis(leesTot("2026-12-31T23:59:00 01:00")?.utc === winter.utc, "'+' die in de URL een spatie werd");
eis(leesTot("2026-12-31T22:59Z")?.utc === winter.utc, "UTC met Z");
for (const fout of ["", "morgen", "2026-02-30T10:00", "2026-13-01", "2026-12-31T24:00", "jan@voorbeeld.nl", "2026-12-31T23:59&code=X"]) {
  eis(leesTot(fout) === null, `ongeldig geweigerd: '${fout}'`);
}

// 1b. de kop past voor elke maand op het beeld (langste datum, beide teksten)
for (const mnd of ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"]) {
  for (const voor of ["Je code is nog geldig tot", "Je code was geldig tot"]) {
    const b = meet("kop", `${voor} 30 ${mnd} 2026, 23:59`);
    if (b > 520 * S - 8 * S) eis(false, `kop te breed (${Math.round(b / S)} px) voor ${mnd}`);
  }
}
eis(true, `kop past voor alle maanden (langste: ${Math.round(meet("kop", "Je code is nog geldig tot 30 september 2026, 23:59") / S)} van 520 px)`);

// 2. de echte handler, drie momenten
const nu = Date.now();
const gevallen = [
  ["3-dagen-voor", amsIso(nu + 3 * 86400e3 + 5 * 60e3), "aftellen"],
  ["2-uur-voor", amsIso(nu + 2 * 3600e3 + 5 * 60e3), "aftellen"],
  ["na-einddatum", amsIso(nu - 3600e3), "verlopen"],
  ["ongeldige-invoer", "geen-datum", "ongeldig"],
];
for (const [naam, tot, verwacht] of gevallen) {
  const t0 = performance.now();
  const res = await worker.fetch(new Request(`https://timer.voorbeeld.test/?tot=${encodeURIComponent(tot)}&extra=genegeerd`));
  const ms = performance.now() - t0;
  const buf = new Uint8Array(await res.arrayBuffer());
  writeFileSync(join(UIT, `timer--${naam}.gif`), buf);
  const kb = (buf.length / 1024).toFixed(1);
  eis(res.status === 200, `${naam}: status 200`);
  eis(res.headers.get("Content-Type") === "image/gif", `${naam}: image/gif`);
  eis(/no-cache/.test(res.headers.get("Cache-Control")) && /no-store/.test(res.headers.get("Cache-Control")), `${naam}: Cache-Control ${res.headers.get("Cache-Control")}`);
  eis(res.headers.get("X-Timer-Status") === verwacht, `${naam}: status ${res.headers.get("X-Timer-Status")} (verwacht ${verwacht})`);
  eis(String.fromCharCode(...buf.slice(0, 6)) === "GIF89a" && buf[buf.length - 1] === 0x3b, `${naam}: geldige GIF-kop en -einde`);
  eis(buf.length < 150 * 1024, `${naam}: ${kb} KB (< 150 KB), ${ms.toFixed(1)} ms (koud)`);
  console.log(`     tot=${tot}  ${leesTot(tot) ? datumTekst(leesTot(tot).utc) : "-"}`);
}

// 3. snelheid warm (zoals na de eerste aanroep in een Cloudflare-isolate)
const tot = amsIso(nu + 3 * 86400e3);
const tijden = [];
for (let i = 0; i < 20; i++) {
  const t0 = performance.now();
  maakTimer(tot, nu + i * 1000);
  tijden.push(performance.now() - t0);
}
tijden.sort((a, b) => a - b);
console.log(`INFO warm: mediaan ${tijden[10].toFixed(1)} ms, max ${tijden[19].toFixed(1)} ms per beeld (lokale CPU, niet die van Cloudflare)`);

// 4. andere paden en methodes
eis((await worker.fetch(new Request("https://timer.voorbeeld.test/iets"))).status === 404, "ander pad: 404");
eis((await worker.fetch(new Request("https://timer.voorbeeld.test/?tot=2026-12-31", { method: "POST" }))).status === 405, "POST: 405");

console.log(fouten ? `TOTAAL: ${fouten} FOUT` : "TOTAAL: OK");
process.exit(fouten ? 1 : 0);
