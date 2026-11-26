// Cloudflare Worker: aftellende timer voor de mail "kortingscode-verloopt" van HÏ Grip.
// GET /?tot=2026-12-31T23:59  geeft een GIF (520x156 getoond, 2x scherp) die vanaf het moment van openen 60 seconden aftelt
// in vakken DAGEN, UREN, MIN, SEC. Na de einddatum: "Deze code is verlopen". Geen SVG (Gmail toont dat niet).
// Privacy: alleen ?tot wordt gelezen. Andere parameters worden genegeerd, er wordt niets gelogd of opgeslagen.
import { maakTimer } from "./timer.js";

const GEEN_CACHE = {
  "Cache-Control": "no-cache, no-store, must-revalidate, max-age=0",
  Pragma: "no-cache",
  Expires: "0",
};

export default {
  async fetch(request) {
    const url = new URL(request.url);
    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response("Alleen GET", { status: 405, headers: { Allow: "GET, HEAD" } });
    }
    if (url.pathname !== "/") {
      return new Response("Niet gevonden", { status: 404, headers: GEEN_CACHE });
    }
    const { status, gif } = maakTimer(url.searchParams.get("tot") || "", Date.now());
    return new Response(request.method === "HEAD" ? null : gif, {
      status: 200, // ook bij ongeldige invoer een beeld, zodat een mailclient geen kapot icoon toont
      headers: {
        ...GEEN_CACHE,
        "Content-Type": "image/gif",
        "Content-Length": String(gif.length),
        "X-Timer-Status": status,
        "X-Content-Type-Options": "nosniff",
      },
    });
  },
};
