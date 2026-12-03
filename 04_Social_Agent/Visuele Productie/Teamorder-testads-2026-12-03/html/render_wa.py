"""Rendert ad3_whatsapp.html naar ../png/teamorder_ad3_whatsapp_{4x5,9x16}.png met headless Chrome."""
import pathlib, subprocess, tempfile
C = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
h = pathlib.Path(__file__).resolve().parent / "ad3_whatsapp.html"
for tag, q, w, hh in [("4x5", "", 1080, 1350), ("9x16", "?f=916", 1080, 1920)]:
    out = (h.parent.parent / "png" / f"teamorder_ad3_whatsapp_{tag}.png").resolve()
    subprocess.run([C, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--virtual-time-budget=5000", "--allow-file-access-from-files", f"--user-data-dir={tempfile.mkdtemp()}",
                    f"--window-size={w},{hh}", f"--screenshot={out}", h.as_uri() + q], capture_output=True, timeout=60)
    print(out.name)
