"""Rendert de ad-HTML's naar ../png/<naam>.png (1080x1350) met headless Chrome. Gebruik: python render.py ad2_brief [ad1_bord]"""
import pathlib, subprocess, sys, tempfile
from PIL import Image
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
HERE = pathlib.Path(__file__).resolve().parent
PNG = HERE.parent / "png"; PNG.mkdir(exist_ok=True)
for name in sys.argv[1:]:
    out = PNG / f"teamorder_{name}_4x5.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                    "--force-device-scale-factor=1", "--virtual-time-budget=5000", "--allow-file-access-from-files",
                    f"--user-data-dir={tempfile.mkdtemp(prefix='adrender-')}",
                    "--window-size=1080,1350", f"--screenshot={out}", (HERE / f"{name}.html").as_uri()],
                   capture_output=True, timeout=60)
    print(out.name, Image.open(out).size)
