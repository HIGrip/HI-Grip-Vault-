// Eén timerbeeld lokaal maken, met dezelfde renderfunctie als de Worker.
// Gebruik: node tools/maak_beeld.mjs "2026-12-31T23:59" uit.gif [nu-in-ISO]
import { writeFileSync } from "node:fs";
import { maakTimer } from "../src/timer.js";

const [tot, uit, nu] = process.argv.slice(2);
if (!tot || !uit) {
  console.error('Gebruik: node tools/maak_beeld.mjs "2026-12-31T23:59" uit.gif [nu-in-ISO]');
  process.exit(2);
}
const r = maakTimer(tot, nu ? Date.parse(nu) : Date.now());
writeFileSync(uit, r.gif);
console.log(`${r.status} ${r.breedte}x${r.hoogte} ${r.gif.length} bytes, opgeslagen als ${uit}`);
