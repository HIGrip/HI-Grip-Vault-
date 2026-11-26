// Tekenen op een palet-canvas: elke pixel is direct een palet-index, er wordt niets achteraf gekwantiseerd.
// Kleuren HÏ Grip (07_Design_Agent/Logo & Kleurenpalet.md, _build/basis.py): basis #0A0A0A, kaart #1A1A1A,
// Volt #CCFF00 als enige accent, wit, Titanium #909194 voor kleine labels.
import { GLYPHS } from "./glyphs.js";

export const KLEUR = {
  bg: [0x0a, 0x0a, 0x0a],
  panel: [0x1a, 0x1a, 0x1a],
  volt: [0xcc, 0xff, 0x00],
  wit: [0xff, 0xff, 0xff],
  muted: [0x90, 0x91, 0x94],
};

// Paren (voorgrond op achtergrond), elk 16 tinten. Index = paar * 16 + tint (0 = achtergrond, 15 = voorgrond).
export const PAAR = { witOpBg: 0, mutedOpBg: 1, voltOpPanel: 2, mutedOpPanel: 3, panelOpBg: 4, witOpPanel: 5 };
const PAREN = [["wit", "bg"], ["muted", "bg"], ["volt", "panel"], ["muted", "panel"], ["panel", "bg"], ["wit", "panel"]];

export const PALET = (() => {
  const p = [];
  for (const [v, a] of PAREN) {
    const fv = KLEUR[v];
    const fa = KLEUR[a];
    for (let t = 0; t < 16; t++) p.push(fa.map((c, i) => Math.round(c + ((fv[i] - c) * t) / 15)));
  }
  while (p.length < 128) p.push([0, 0, 0]);
  return p;
})();

export const IDX_BG = PAAR.witOpBg * 16; // tint 0 = #0A0A0A
export const IDX_PANEL = PAAR.panelOpBg * 16 + 15; // #1A1A1A

export const S = GLYPHS.schaal;

export class Canvas {
  constructor(w, h, vul = IDX_BG) {
    this.w = w;
    this.h = h;
    this.buf = new Uint8Array(w * h).fill(vul);
  }

  vulRect(x, y, w, h, idx) {
    for (let j = Math.max(0, y); j < Math.min(this.h, y + h); j++) this.buf.fill(idx, j * this.w + Math.max(0, x), j * this.w + Math.min(this.w, x + w));
  }

  /** Afgeronde kaart (#1A1A1A op #0A0A0A) met zachte hoeken. */
  kaart(x, y, w, h, r) {
    for (let j = 0; j < h; j++) {
      for (let i = 0; i < w; i++) {
        const cx = i < r ? r - (i + 0.5) : i >= w - r ? i + 0.5 - (w - r) : 0;
        const cy = j < r ? r - (j + 0.5) : j >= h - r ? j + 0.5 - (h - r) : 0;
        let dekking = 1;
        if (cx > 0 && cy > 0) dekking = Math.max(0, Math.min(1, r - Math.hypot(cx, cy) + 0.5));
        const t = Math.round(dekking * 15);
        if (t > 0) this.buf[(y + j) * this.w + (x + i)] = PAAR.panelOpBg * 16 + t;
      }
    }
  }

  /** Tekst met baseline op y. uitlijning: "links" | "midden". spatiering in px (op schaal). */
  tekst(stijl, tekst, x, y, paar, uitlijning = "links", spatiering = 0) {
    const st = GLYPHS.stijlen[stijl];
    const breedte = meet(stijl, tekst, spatiering);
    let pen = uitlijning === "midden" ? x - breedte / 2 : x;
    for (const t of tekst) {
      const g = glyph(stijl, t);
      if (!g) {
        pen += st.tekens[" "] ? st.tekens[" "][0] : 8;
        continue;
      }
      const ox = Math.round(pen) + g.dx;
      const oy = y + g.dy;
      for (let j = 0; j < g.h; j++) {
        const py = oy + j;
        if (py < 0 || py >= this.h) continue;
        for (let i = 0; i < g.w; i++) {
          const a = g.alfa[j * g.w + i];
          if (!a) continue;
          const px = ox + i;
          if (px < 0 || px >= this.w) continue;
          const p = py * this.w + px;
          const huidig = this.buf[p];
          // overlap van twee letters: hoogste tint wint
          if (huidig >> 4 === paar && (huidig & 15) >= a) continue;
          this.buf[p] = paar * 16 + a;
        }
      }
      pen += g.adv + spatiering;
    }
    return breedte;
  }

  /** Uitsnede als losse index-array (voor een deel-frame). */
  uitsnede(x, y, w, h) {
    const uit = new Uint8Array(w * h);
    for (let j = 0; j < h; j++) uit.set(this.buf.subarray((y + j) * this.w + x, (y + j) * this.w + x + w), j * w);
    return uit;
  }
}

const cache = new Map();
function glyph(stijl, t) {
  const sleutel = stijl + t;
  if (cache.has(sleutel)) return cache.get(sleutel);
  const r = GLYPHS.stijlen[stijl].tekens[t];
  let g = null;
  if (r) {
    const [adv, dx, dy, w, h, b64] = r;
    const ruw = b64ToBytes(b64);
    const alfa = new Uint8Array(w * h);
    for (let i = 0; i < w * h; i++) alfa[i] = i % 2 ? ruw[i >> 1] & 15 : ruw[i >> 1] >> 4;
    g = { adv, dx, dy, w, h, alfa };
  }
  cache.set(sleutel, g);
  return g;
}

export function meet(stijl, tekst, spatiering = 0) {
  const st = GLYPHS.stijlen[stijl];
  let b = 0;
  let n = 0;
  for (const t of tekst) {
    b += (st.tekens[t] || st.tekens[" "] || [8])[0];
    n++;
  }
  return b + spatiering * Math.max(0, n - 1);
}

function b64ToBytes(s) {
  const bin = atob(s);
  const u = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i);
  return u;
}
