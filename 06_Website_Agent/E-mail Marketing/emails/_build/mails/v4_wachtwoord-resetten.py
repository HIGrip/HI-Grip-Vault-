# V4 wachtwoord-resetten (26-11-2026, fase 2b). Teksten = FINAL-v3 (V2 + footer V3 + onderwerp Lars). Bouw = mal orderbevestiging.
# Zoals V3: geen promo, geen productlinks, één knop. Daarom geen notitie, geen USP-strip en geen statusbalk
# (testdata NOOIT: retour, verzend, gratis, shop). De aanhef staat vóór de knop omdat hij 'kies hieronder' zegt.
# Variabelen uit de prelude van FINAL-v3: voornaam (customer.first_name), customer.reset_password_url.
# [CHECK] hoe lang de link geldig is staat niet in de bronnen en wordt niet genoemd.
import basis_v4 as v4
import account_v2_extra as x
import v4_accountuitnodiging as au

MAIL = "wachtwoord-resetten"
E = lambda n: v4.eigen(MAIL, n)  # noqa: E731
URL = "{{ customer.reset_password_url }}"


def BEELDEN(g):
    g.titel_auto("Nieuw wachtwoord")
    g.knop("Kies een nieuw wachtwoord", naam="knop")
    x.kader(g, "Was jij dit niet?", ["Geen zorgen. Zonder klik op de knop", "verandert er niets. Je huidige", "wachtwoord blijft werken."])


def rijen():
    titel = '<tr><td align="center" class="px" style="padding:40px 48px 0;"><div style="padding-top:12px;">' + v4.img(E("titel")) + '</div></td></tr>'
    aanhef = v4.aanhef("kies hieronder een nieuw wachtwoord voor je account op higrip.nl.",
                       "Kies hieronder een nieuw wachtwoord voor je account op higrip.nl.")
    return [
        v4.logo(),
        titel,
        v4.kaart(aanhef, pad_boven="30px"),
        v4.knop(v4.img(E("knop"), URL)),
        v4.blok(E("kader"), pad="0 48px 0"),
        v4.kaart(au.fallback(URL, lijn=False), pad_boven="24px", binnen="16px 28px 20px"),
        v4.footer(),
    ]
