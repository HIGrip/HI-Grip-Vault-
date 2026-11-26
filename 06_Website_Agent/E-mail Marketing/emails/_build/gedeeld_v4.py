# Gedeelde V4-beelden voor ALLE klantmails, één keer gemaakt (briefing V4: "gedeelde onderdelen maak je één keer").
# Schrijft ../_gedeeld/assets/higrip-mail-*.jpg en ../_gedeeld/assets/_teksten.json (tekst in beeld + maten; check.py leest dit).
# De al geüploade higrip-orderbev-*-beelden (logo, achtergrond, knop-bestelling, usp-verzending/-retour/-vragen) worden
# hergebruikt en NOOIT opnieuw gemaakt of overschreven. Teksten: Feiten & Actuele Staat (30 dagen retour, 1 werkdag,
# gratis verzending vanaf €35) en de footer van Lars (footer_v3.py, 25-11-2026).
# Gebruik: py -3.12 gedeeld_v4.py
import json
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
import basis_v4 as v4  # noqa: E402
import footer_v3 as f3  # noqa: E402
from beelden_v4 import Generator4  # noqa: E402


def maak():
    g = Generator4("mail", out=v4.GEDEELD_V4, prefix="higrip-mail-")
    # knop (zelfde pill als higrip-orderbev-knop-bestelling, 280x52)
    g.knop("Volg je pakket", naam="knop-volg-pakket")
    # USP-vakken die de orderbevestiging niet heeft (110x84, zelfde opmaak als usp-verzending)
    g.usp("Status", "Mijn bestelling", naam="status")
    g.usp("Gratis", "vanaf €35", naam="gratis")
    # notitie van Lars die in meerdere mails gelijk is (tekst uit FINAL-v3 van bezorgd en verzendupdate)
    g.notitie_auto("Vragen? Mail naar info@higrip.nl of antwoord op deze mail.", naam="notitie-vragen")
    # footer V3 (referentie Lars), elke regel een beeld van 335x29
    g.footerregel("Contact | info@higrip.nl", "footer-contact")
    g.footerregel("IJsseldijk Noord 48 Ouderkerk aan den IJssel 2935 BH  NL", "footer-adres")
    g.footerregel("Wil je deze e-mails niet langer ontvangen? Afmelden", "footer-afmelden", onderstreep="Afmelden")
    g.footerregel("© 2026 HÏ Grip", "footer-copyright", volt="Ï")
    g.bewaar_manifest()
    # footer-iconen: V3-PNG (transparant, 4x) op #0A0A0A als JPG, want Gmail kan een filter over PNG leggen
    # (orderbevestiging/README.md, 'Donkere modus'). Zelfde 14x14 weergave, bron _build/footer_v3_assets.
    from PIL import Image
    p = v4.GEDEELD_V4 / "_teksten.json"
    m = json.loads(p.read_text(encoding="utf-8"))
    for naam, alt, _ in f3.ICONEN:
        bron = v4.FOOTER_ICONEN / ("higrip-footer-" + naam + ".png")
        bestand = "higrip-mail-icoon-" + naam + ".jpg"
        with Image.open(bron) as ic:
            ic = ic.convert("RGBA")
            vlak = Image.new("RGBA", ic.size, (10, 10, 10, 255))
            vlak.alpha_composite(ic)
            vlak.convert("RGB").save(v4.GEDEELD_V4 / bestand, quality=92, subsampling=0, optimize=True)
        m[bestand] = {"soort": "icoon", "tekst": alt, "w": f3.ICOON, "h": f3.ICOON, "bron": "_build/footer_v3_assets/" + bron.name}
        print(f"   {bestand}  {f3.ICOON}x{f3.ICOON}  {(v4.GEDEELD_V4 / bestand).stat().st_size} B  {alt}")
    p.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    maak()
