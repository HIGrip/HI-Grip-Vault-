# Mechanische controle van HÏ Grip-klantmails. Draai: py -3.12 check.py <bestand.html> [meer bestanden]
# Exitcode 0 = alles OK, 1 = minstens één FOUT. Waarschuwingen (LET OP) blokkeren niet.
# Werkt op bronbestanden (met Liquid) en op gerenderde HTML (zonder Liquid).
import re
import sys
import html
from html.parser import HTMLParser
from pathlib import Path

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
VOLT_RE = re.compile(r"#ccff00\b|#cf0\b|rgb\(\s*204\s*,\s*255\s*,\s*0\s*\)", re.I)
VERBODEN_TEKENS = {"\u2014": "gedachtestreepje —", "\u2013": "gedachtestreepje –", "\u2192": "pijl →", "\u2190": "pijl ←",
                   "\u21d2": "pijl ⇒", "\u279c": "pijl ➜", "\u2794": "pijl ➔", "\u27a1": "pijl ➡"}
VULWOORDEN = ["geweldig", "fantastisch", "super blij", "wauw", "ontzettend", "absoluut", "in de wereld van", "laten we eens"]
TOEGESTANE_DOMEINEN = ["higrip.nl", "www.higrip.nl", "cdn.shopify.com", "fonts.googleapis.com", "www.instagram.com", "instagram.com", "nl.trustpilot.com", "www.w3.org"]
SUBJ_MAX, PRE_MAX = 50, 90
# Representatieve lengte van Liquid-uitvoer bij het tellen van onderwerp en preheader
VOORBEELD = [(re.compile(r"\{\{-?\s*(order_)?name\s*-?\}\}"), "#1042"),
             (re.compile(r"\{\{-?\s*order_number\s*-?\}\}"), "1042"),
             (re.compile(r"\{\{-?\s*[^}]*first_name[^}]*-?\}\}"), "Alexandra"),
             (re.compile(r"\{\{-?\s*voornaam[^}]*-?\}\}"), "Alexandra"),
             (re.compile(r"\{\{-?\s*besteldatum\s*-?\}\}"), "24 november 2026"),
             (re.compile(r"\{\{.*?\}\}", re.S), "XXXXXXXXXX")]


def zonder_liquid(s):
    """Liquid-tags vervangen door spaties (regeleinden blijven), zodat regelnummers kloppen met de bron."""
    leeg = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    s = re.sub(r"\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}", leeg, s, flags=re.S)
    s = re.sub(r"\{%.*?%\}", leeg, s, flags=re.S)
    return s


def tel_tekst(s):
    """Lengte zoals de lezer hem ziet: Liquid-tags weg, uitvoer vervangen door voorbeeldlengte, entiteiten 1 teken."""
    s = re.sub(r"\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}", "", s, flags=re.S)
    # bij if/else telt de LANGSTE tak: neem per {% if %}..{% else %}..{% endif %} de langste
    def langste(m):
        delen = re.split(r"\{%-?\s*(?:else|elsif[^%]*)\s*-?%\}", m.group(2))
        return max(delen, key=lambda d: len(zonder_liquid(d)))
    vorige = None
    while vorige != s:
        vorige = s
        s = re.sub(r"\{%-?\s*(if|unless)[^%]*%\}((?:(?!\{%-?\s*(?:if|unless)\b).)*?)\{%-?\s*end(?:if|unless)\s*-?%\}", langste, s, flags=re.S)
    for rx, v in VOORBEELD:
        s = rx.sub(v, s)
    s = zonder_liquid(s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return len(re.sub(r"\s+", " ", s).strip()), re.sub(r"\s+", " ", s).strip()


class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.fouten, self.imgs, self.tekst, self.volt_ctas, self.attr_tekst = [], [], [], [], [], []
        self.in_style = 0
        self.pre_diepte = None
        self.pre_tekst = []
        self.volt_bg = []  # stapel booleans: element heeft Volt-achtergrond

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        stijl = (a.get("style") or "")
        heeft_volt = bool(VOLT_RE.search(a.get("bgcolor") or "")) or bool(re.search(r"background(-color)?\s*:\s*(#ccff00|#cf0)\b", stijl, re.I))
        if tag == "img":
            self.imgs.append(a)
        if tag == "a" and (heeft_volt or any(self.volt_bg)):
            self.volt_ctas.append(self.getpos()[0])
        for k in ("alt", "title"):
            if a.get(k):
                self.attr_tekst.append(a[k])
        if tag in ("style", "script"):
            self.in_style += 1
        if tag in VOID:
            return
        if tag == "div" and "preheader" in (a.get("class") or "").split() and self.pre_diepte is None:
            self.pre_diepte = len(self.stack)
        self.stack.append((tag, self.getpos()[0]))
        self.volt_bg.append(heeft_volt)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
            self.volt_bg.pop()

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if tag in ("style", "script"):
            self.in_style -= 1
        if not self.stack:
            self.fouten.append(f"regel {self.getpos()[0]}: </{tag}> zonder openingstag")
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
            self.volt_bg.pop()
        else:
            namen = [t for t, _ in self.stack]
            if tag in namen:
                while self.stack and self.stack[-1][0] != tag:
                    t, r = self.stack.pop()
                    self.volt_bg.pop()
                    self.fouten.append(f"<{t}> van regel {r} niet gesloten vóór </{tag}> op regel {self.getpos()[0]}")
                self.stack.pop()
                self.volt_bg.pop()
            else:
                self.fouten.append(f"regel {self.getpos()[0]}: </{tag}> zonder openingstag")
        if self.pre_diepte is not None and len(self.stack) == self.pre_diepte:
            self.pre_diepte = -1

    def handle_data(self, data):
        if self.in_style:
            return
        self.tekst.append(data)
        if self.pre_diepte is not None and self.pre_diepte >= 0:
            self.pre_tekst.append(data)


MAILMAP = Path(__file__).resolve().parents[1]          # emails/
_TEKSTEN = None


def beeldteksten():
    """Tekst in beeld per bestandsnaam uit alle manifesten: emails/*/assets/_teksten.json (beelden_v2.py) en de gedeelde
    orderbevestigingsbeelden (basis_v2.GEDEELD)."""
    global _TEKSTEN
    if _TEKSTEN is None:
        import json
        _TEKSTEN = {}
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            import basis_v2
            _TEKSTEN.update(basis_v2.GEDEELD)
        except Exception as e:  # noqa: BLE001
            print("   LET OP basis_v2.GEDEELD niet geladen:", e)
        for m in MAILMAP.glob("*/assets/_teksten.json"):
            _TEKSTEN.update(json.loads(m.read_text(encoding="utf-8")))
    return _TEKSTEN


def _woorden(t):
    """Woorden voor de alt-vergelijking: kleine letters, zonder leestekens; €35 en 35 tellen als hetzelfde."""
    t = html.unescape(t).lower().replace("€", " ")
    return {w.strip(".") for w in re.split(r"[^\wïë@.]+", t) if w.strip(".")}


def controleer(pad):
    bron = Path(pad).read_text(encoding="utf-8")
    fout, let_op, info = [], [], []

    # 1. kapotte attributen: na het weghalen van gequote waarden mag er geen '+' of 'attr= ' overblijven in een tag
    schoon = zonder_liquid(bron)
    for m in re.finditer(r"<([a-zA-Z][\w:-]*)(\s[^<>]*?)?/?>", schoon):
        binnen = m.group(2) or ""
        kaal = re.sub(r"\"[^\"]*\"|'[^']*'", "Q", binnen)  # elke gequote waarde wordt Q
        # elk '=' moet direct gevolgd worden door een gequote waarde (Q) of een simpele waarde (600, 100%, #fff)
        if "+" in kaal or re.search(r"=(?!Q|[\w%#.:-])", kaal):
            regel = schoon[:m.start()].count("\n") + 1
            fout.append(f"kapot attribuut in <{m.group(1)}> (regel {regel}): {kaal.strip()[:90]}")

    # 2. tags gesloten (HTML-parser, Liquid-tags eruit; Liquid-uitvoer blijft als tekst staan)
    p = Parser()
    p.feed(schoon)
    p.close()
    fout += p.fouten
    for t, r in p.stack:
        fout.append(f"<{t}> van regel {r} nooit gesloten")
    # VML in Outlook-commentaar apart tellen
    for vml in ("v:roundrect", "v:rect", "v:textbox", "center"):
        o = len(re.findall(r"<" + vml + r"[\s>]", bron, re.I))
        c = len(re.findall(r"</" + vml + r">", bron, re.I))
        if o != c:
            fout.append(f"<{vml}> open {o}x, dicht {c}x")
    # Liquid-blokken in balans
    for blok in ("if", "unless", "for", "capture", "comment", "case"):
        o = len(re.findall(r"\{%-?\s*" + blok + r"\b", bron))
        c = len(re.findall(r"\{%-?\s*end" + blok + r"\b", bron))
        if o != c:
            fout.append(f"Liquid {{% {blok} %}} open {o}x, end{blok} {c}x")

    # 3. zichtbare tekst
    zichtbaar = html.unescape(" ".join(p.tekst + p.attr_tekst))
    zichtbaar = re.sub(r"\{\{.*?\}\}", " ", zichtbaar, flags=re.S)
    onderwerp = re.search(r"<!--\s*ONDERWERP:\s*(.*?)\s*-->", bron)
    alles_tekst = zichtbaar + " " + (onderwerp.group(1) if onderwerp else "")
    for teken, naam in VERBODEN_TEKENS.items():
        n = alles_tekst.count(teken)
        if n:
            fout.append(f"{naam} {n}x in zichtbare tekst")
    vorm = re.findall(r"(?<![\w'])(u|uw|U|Uw|UW)(?![\w'])", alles_tekst)
    if vorm:
        fout.append(f"u-vorm gevonden: {sorted(set(vorm))}")
    if re.search(r"\bH[Ii] Grip\b", alles_tekst):
        fout.append("merknaam zonder trema (HI Grip / Hi Grip)")
    for w in VULWOORDEN:
        if w in alles_tekst.lower():
            let_op.append(f"vulwoord '{w}'")

    # 4. onderwerp en preheader
    if not onderwerp:
        fout.append("geen <!-- ONDERWERP: ... --> bovenin")
    else:
        n, t = tel_tekst(onderwerp.group(1))
        info.append(f"onderwerp {n} tekens (voorbeeld: {t})")
        if n > SUBJ_MAX:
            fout.append(f"onderwerp {n} > {SUBJ_MAX} tekens")
    pre = re.search(r'<div class="preheader"[^>]*>(.*?)</div>', bron, re.S)
    if not pre:
        # referentie en oude mails: eerste verborgen div
        pre = re.search(r'<div[^>]*display:\s*none[^>]*>(.*?)</div>', bron, re.S)
        if pre:
            let_op.append("preheader zonder class=\"preheader\" (eerste verborgen div geteld)")
    if not pre:
        fout.append("geen preheader")
    else:
        n, t = tel_tekst(pre.group(1).replace("&#847;", "").replace("&zwnj;", "").replace("&nbsp;", " ").replace("\u034f", "").replace("\u200c", ""))
        info.append(f"preheader {n} tekens (langste tak, voorbeeld: {t})")
        if n > PRE_MAX:
            fout.append(f"preheader {n} > {PRE_MAX} tekens")

    # 5. alt op elke img, en (V2) de alt dekt de tekst in beeld volgens de manifesten (_teksten.json)
    teksten = beeldteksten()
    for a in p.imgs:
        src = a.get("src") or ""
        if "alt" not in a:
            fout.append(f"img zonder alt: {src[:70]}")
            continue
        alt = html.unescape(a.get("alt") or "")
        bestand = re.split(r"[/\\]", src.split("?")[0])[-1]
        if not re.fullmatch(r"higrip-[\w-]+\.jpg", bestand):
            if not alt.strip() and "{{" not in src:
                let_op.append(f"lege alt: {src[:70]}")
            continue
        info_b = teksten.get(bestand)
        if info_b is None:
            fout.append(f"{bestand}: tekst in beeld onbekend (geen regel in een _teksten.json, maak het beeld met beelden_v2.py)")
            continue
        if info_b["soort"] == "foto":
            if len(alt.strip()) < 20:
                fout.append(f"{bestand}: foto-alt te kort, beschrijf wat er te zien is")
            continue
        mist = sorted(_woorden(info_b["tekst"]) - _woorden(alt))
        if mist:
            fout.append(f"{bestand}: alt mist tekst uit het beeld: {' '.join(mist)} (alt: '{alt[:60]}')")

    # 6. geen Volt-gevulde CTA (HTML-link op Volt-vlak, of VML-knop met Volt-vulling)
    for r in p.volt_ctas:
        fout.append(f"Volt-gevulde CTA/link (regel ~{r})")
    for m in re.finditer(r"<v:roundrect[^>]*>", bron, re.I):
        vul = re.search(r'fillcolor="([^"]*)"', m.group(0))
        if vul and VOLT_RE.search(vul.group(1)):
            fout.append("VML-knop met Volt-vulling")

    # 7. externe URL's: alleen bekende domeinen
    for u in sorted(set(re.findall(r"https?://([^/\"'\s?#{}]+)", bron))):
        if u not in TOEGESTANE_DOMEINEN:
            let_op.append(f"extern domein niet op de lijst: {u}")
    # 8. ruwe Python-resten
    if re.search(r"\"\s*\+\s*[A-Z_]{3,}\s*\+\s*\"", bron):
        fout.append("Python-concatenatie in HTML (\" + NAAM + \")")

    # 9. V4 (briefing _BRIEFING-V4.md): mal orderbevestiging. Bij elke mail gemeten (INFO); FOUT alleen bij een V4-bestand.
    v4_fout, v4_info = v4_meting(pad, bron, p)
    info += v4_info
    if is_v4(bron):
        fout += v4_fout
    elif v4_fout:
        info.append("V4-eisen nog niet gehaald: " + "; ".join(v4_fout))
    return fout, let_op, info


V4_MAX_WOORDEN = 60   # briefing V4: ~60 live woorden; meer alleen met een reden in rapport.md ('V4-woorden: <reden>')
_ORDERBEV_ASSETS = MAILMAP.parent / "orderbevestiging" / "assets"


def is_v4(bron):
    r = re.search(r"<!--\s*VERSIE:(.*?)-->", bron)
    return bool(r and "(V4)" in r.group(1))


def live_tekst(bron):
    """Zichtbare live tekst buiten {{ }} en {% %}: body zonder preheader/verborgen divs, commentaar, Liquid en tags.
    Alle Liquid-takken tellen mee (slechtste geval)."""
    body = bron.split("<body", 1)[-1]
    body = re.sub(r"<!--.*?-->", " ", body, flags=re.S)
    body = re.sub(r"\{%-?\s*comment\s*-?%\}.*?\{%-?\s*endcomment\s*-?%\}", " ", body, flags=re.S)
    body = re.sub(r"<div[^>]*display:\s*none[^>]*>.*?</div>", " ", body, flags=re.S)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
    body = re.sub(r"\{\{.*?\}\}|\{%.*?%\}", " ", body, flags=re.S)
    body = re.sub(r"<[^>]+>", " ", body.split(">", 1)[-1])
    t = re.sub(r"\s+", " ", html.unescape(body)).strip()
    return [w for w in t.split(" ") if re.search(r"[A-Za-zÀ-ÿ]", w)]


def _beeldmaat(bestand):
    """(w, h) uit een manifest; voor de geüploade orderbevestigingsbeelden gemeten uit het bronbestand (2x)."""
    r = beeldteksten().get(bestand)
    if r and "w" in r:
        return r["w"], r["h"]
    bron = _ORDERBEV_ASSETS / bestand
    if bron.exists():
        try:
            from PIL import Image
            with Image.open(bron) as im:
                return im.size[0] // 2, im.size[1] // 2
        except Exception:  # noqa: BLE001
            return None
    return None


def v4_meting(pad, bron, p):
    fout, info = [], []
    if 'name="color-scheme" content="light"' not in bron:
        fout.append('V4: <meta name="color-scheme" content="light"> ontbreekt')
    buiten = re.search(r'<table[^>]*background="[^"]*higrip-orderbev-achtergrond\.jpg"[^>]*>', bron)
    if not buiten:
        fout.append("V4: buitentabel zonder background=higrip-orderbev-achtergrond.jpg")
    elif "bg-ink" not in buiten.group(0) or 'bgcolor="#0A0A0A"' not in buiten.group(0):
        fout.append("V4: buitentabel mist class bg-ink of bgcolor #0A0A0A")
    if not re.search(r"<body[^>]*background-image:url\([^)]*higrip-orderbev-achtergrond\.jpg\)", bron):
        fout.append("V4: body zonder background-image achtergrond")
    woorden = live_tekst(bron)
    vast = sorted({re.split(r"[/\\]", (a.get("src") or "").split("?")[0])[-1] for a in p.imgs if "{{" not in (a.get("src") or "")})
    info.append(f"V4 live woorden {len(woorden)} (max {V4_MAX_WOORDEN}), vaste beelden {len(vast)} uniek / {sum(1 for a in p.imgs if '{{' not in (a.get('src') or ''))} img-tags")
    if len(woorden) > V4_MAX_WOORDEN and "{{" not in bron:
        info.append("V4: gerenderde uitvoer (met echte gegevens); de woordtelling geldt voor de Liquid-bron")
    elif len(woorden) > V4_MAX_WOORDEN:
        rap = Path(pad).resolve().parent / "rapport.md"
        if not rap.exists():
            rap = MAILMAP / Path(pad).resolve().parent.name / "rapport.md"
        reden = rap.exists() and re.search(r"V4-woorden:\s*\S", rap.read_text(encoding="utf-8"))
        (info if reden else fout).append(f"V4: {len(woorden)} live woorden > {V4_MAX_WOORDEN}" + (" (reden in rapport.md)" if reden else " zonder 'V4-woorden:'-reden in rapport.md"))
    for a in p.imgs:
        src = a.get("src") or ""
        if "{{" in src:
            continue
        bestand = re.split(r"[/\\]", src.split("?")[0])[-1]
        if not a.get("width") or not a.get("height"):
            fout.append(f"V4: {bestand} zonder width/height")
            continue
        if bestand.startswith("higrip-"):
            m = _beeldmaat(bestand)
            if m is None:
                fout.append(f"V4: {bestand} niet in een manifest")
            elif (int(a["width"]), int(a["height"])) != tuple(m):
                fout.append(f"V4: {bestand} {a['width']}x{a['height']} in HTML, manifest {m[0]}x{m[1]}")
    return fout, info


def main(paden):
    totaal_fout = 0
    for pad in paden:
        fout, let_op, info = controleer(pad)
        totaal_fout += len(fout)
        print(f"== {pad}")
        print("   " + ("OK" if not fout else f"FOUT ({len(fout)})"))
        for f in fout:
            print("   FOUT   " + f)
        for w in let_op:
            print("   LET OP " + w)
        for i in info:
            print("   INFO   " + i)
    return 1 if totaal_fout else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
