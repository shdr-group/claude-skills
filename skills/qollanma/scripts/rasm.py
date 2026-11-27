"""HTML sahifani oq fonli PNG rasmga aylantiradi.

Ishlatish:  python rasm.py <sahifa.html> <natija.png> [--max-balandlik 3000]

Kompyuterdagi Edge yoki Chrome (Chromium) brauzerini oynasiz ishga tushirib sahifani
2 baravar aniqlikda rasmga oladi, so'ng pastdagi bo'sh oq joyni qirqib tashlaydi
(sahifa balandligi oldindan ma'lum emas).

Brauzer topilmasa, uning yo'lini BRAUZER muhit o'zgaruvchisida bering:
  BRAUZER="/path/to/chrome" python rasm.py ...

Kerak: Python 3.10+, Pillow (pip install pillow), Edge yoki Chrome/Chromium.
"""
import argparse
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops

WIDTH, SCALE, MARGIN = 1000, 2, 40

BRAUZERLAR = [
    # Windows
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    # macOS
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]
# Linux va PATH dagi nomlar
NOMLAR = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"]


def brauzer_top() -> str | None:
    env = os.environ.get("BRAUZER")
    if env and pathlib.Path(env).exists():
        return env
    for p in BRAUZERLAR:
        if pathlib.Path(p).exists():
            return p
    for n in NOMLAR:
        p = shutil.which(n)
        if p:
            return p
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description="HTML sahifani PNG rasmga aylantiradi")
    ap.add_argument("sahifa")
    ap.add_argument("natija")
    ap.add_argument("--max-balandlik", type=int, default=3000,
                    help="eng katta sahifa balandligi, px (odatiy 3000)")
    a = ap.parse_args()

    src = pathlib.Path(a.sahifa).resolve()
    out = pathlib.Path(a.natija).resolve()
    if not src.exists():
        print(f"Fayl topilmadi: {src}")
        return 1
    browser = brauzer_top()
    if not browser:
        print("Edge yoki Chrome topilmadi. Yo'lini BRAUZER muhit o'zgaruvchisida bering.")
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as prof:
        raw = pathlib.Path(prof) / "raw.png"
        subprocess.run(
            [
                browser,
                "--headless",
                "--disable-gpu",
                "--hide-scrollbars",
                "--no-first-run",
                f"--force-device-scale-factor={SCALE}",
                "--virtual-time-budget=15000",
                f"--window-size={WIDTH},{a.max_balandlik}",
                f"--user-data-dir={os.path.join(prof, 'p')}",
                f"--screenshot={raw}",
                src.as_uri(),
            ],
            check=False,
            capture_output=True,
            timeout=120,
        )
        if not raw.exists():
            print("Rasm olinmadi: brauzer faylni yaratmadi")
            return 1
        img = Image.open(raw).convert("RGB")
    # Pastdagi bo'sh oq joyni qirqish (eni o'zgarmaydi)
    box = ImageChops.difference(img, Image.new("RGB", img.size, (255, 255, 255))).getbbox()
    if box:
        bottom = min(img.height, box[3] + MARGIN * SCALE)
        if box[3] >= img.height - 2:
            print(f"OGOHLANTIRISH: sahifa {a.max_balandlik}px dan uzun, pasti kesilgan bo'lishi mumkin")
        img = img.crop((0, 0, img.width, bottom))
    # Eski rasm ko'rish dasturida ochiq bo'lsa, ustiga yozib bo'lmaydi — yangi nom bilan saqlanadi
    asl = out
    for n in range(1, 20):
        try:
            img.save(out, optimize=True)
            break
        except OSError:
            out = asl.with_name(f"{asl.stem} ({n + 1}){asl.suffix}")
    else:
        print("Rasmni saqlab bo'lmadi")
        return 1
    print(f"{out}  ({img.width}x{img.height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
