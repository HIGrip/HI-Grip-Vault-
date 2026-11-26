// Kleine GIF89a-encoder (LZW) zonder afhankelijkheden, voor Cloudflare Workers en Node.
// Een frame is een rechthoek met palet-indexen; volgende frames tekenen alleen wat verandert (disposal 1 = laten staan).
// Geen NETSCAPE-lusblok: de animatie speelt één keer en blijft op het laatste frame staan.

const MAX_KEY = 1 << 20; // (prefix 12 bit << 8) | index 8 bit
const gen = new Int32Array(MAX_KEY);
const tabel = new Int16Array(MAX_KEY);
let generatie = 0;

// herbruikbare uitvoerbuffer (groeit als dat nodig is)
let uitBuf = new Uint8Array(1 << 18);

function lzw(idx, minCode) {
  const clear = 1 << minCode;
  const eoi = clear + 1;
  let codeSize = minCode + 1;
  let next = eoi + 1;
  // ruim genoeg: hooguit 12 bits per pixel plus clear-codes
  const nodig = Math.ceil((idx.length * 12) / 8) + 64;
  if (uitBuf.length < nodig) uitBuf = new Uint8Array(nodig);
  const bytes = uitBuf;
  let nb = 0;
  let acc = 0;
  let nbits = 0;
  const emit = (c) => {
    acc |= c << nbits;
    nbits += codeSize;
    while (nbits >= 8) {
      bytes[nb++] = acc & 0xff;
      acc >>>= 8;
      nbits -= 8;
    }
  };
  const reset = () => {
    generatie++;
    next = eoi + 1;
    codeSize = minCode + 1;
  };
  reset();
  emit(clear);
  let prefix = idx[0];
  for (let i = 1; i < idx.length; i++) {
    const k = idx[i];
    const key = (prefix << 8) | k;
    if (gen[key] === generatie) {
      prefix = tabel[key];
      continue;
    }
    emit(prefix);
    if (next === 4096) {
      emit(clear);
      reset();
    } else {
      if (next >= 1 << codeSize) codeSize++;
      gen[key] = generatie;
      tabel[key] = next++;
    }
    prefix = k;
  }
  emit(prefix);
  emit(eoi);
  if (nbits > 0) bytes[nb++] = acc & 0xff;
  // in sub-blokken van max. 255 bytes
  const uit = new Uint8Array(1 + nb + Math.ceil(nb / 255) + 1);
  let p = 0;
  uit[p++] = minCode;
  for (let i = 0; i < nb; i += 255) {
    const n = Math.min(255, nb - i);
    uit[p++] = n;
    uit.set(bytes.subarray(i, i + n), p);
    p += n;
  }
  uit[p++] = 0;
  return uit.subarray(0, p);
}

const le16 = (v) => [v & 0xff, (v >> 8) & 0xff];

/** Eén frame (Graphic Control Extension + Image Descriptor + LZW-data). */
export function frameBytes(idx, x, y, w, h, vertragingCs, minCode) {
  const kop = new Uint8Array([
    0x21, 0xf9, 0x04, 0x04, ...le16(vertragingCs), 0x00, 0x00, // GCE: disposal 1, geen transparantie
    0x2c, ...le16(x), ...le16(y), ...le16(w), ...le16(h), 0x00, // image descriptor, geen lokaal palet
  ]);
  const data = lzw(idx, minCode);
  const uit = new Uint8Array(kop.length + data.length);
  uit.set(kop, 0);
  uit.set(data, kop.length);
  return uit;
}

/** Bouwt het hele bestand. palet: [[r,g,b], ...], lengte een macht van 2 (4..256). */
export function gifBestand(w, h, palet, frames) {
  const bits = Math.max(2, Math.round(Math.log2(palet.length)));
  const kop = [0x47, 0x49, 0x46, 0x38, 0x39, 0x61, ...le16(w), ...le16(h), 0x80 | ((bits - 1) << 4) | (bits - 1), 0, 0];
  for (const [r, g, b] of palet) kop.push(r, g, b);
  let lengte = kop.length + 1;
  for (const f of frames) lengte += f.length;
  const uit = new Uint8Array(lengte);
  uit.set(kop, 0);
  let p = kop.length;
  for (const f of frames) {
    uit.set(f, p);
    p += f.length;
  }
  uit[p] = 0x3b;
  return uit;
}

export function minCodeVoor(palet) {
  return Math.max(2, Math.round(Math.log2(palet.length)));
}
