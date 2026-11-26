# Rendert V2-mails van fase 2a met de uitgebreide date-filter van fase2a_run.py (%s, %H, %M; nodig voor de
# te-laat-tak van betaling-vereist, die 'now' | date: '%s' vergelijkt met de vervaldatum). render_v2.py zelf blijft ongewijzigd.
# Gebruik: py -3.12 render_v2_fase2a.py betaling-vereist [meer mails] [--geen-shots]
import sys

import fase2a_run  # noqa: F401  (registreert date2 als 'date'-filter op render.env, dezelfde env die render_v2 gebruikt)
import render_v2

if __name__ == "__main__":
    namen = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(max(render_v2.render(n, shots="--geen-shots" not in sys.argv) for n in namen))
