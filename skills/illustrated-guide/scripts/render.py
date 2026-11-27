"""Turns an HTML page into a PNG image on a white background.

Usage:  python render.py <page.html> <result.png> [--max-height 3000]

Starts the Edge or Chrome (Chromium) browser installed on the computer without a window,
takes a screenshot of the page at 2x resolution, then crops the empty white space at the
bottom (the page height is not known in advance).

If no browser is found, pass its path in the BROWSER_PATH environment variable:
  BROWSER_PATH="/path/to/chrome" python render.py ...

Requires: Python 3.10+, Pillow (pip install pillow), Edge or Chrome/Chromium.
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

BROWSERS = [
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
# Linux and names on PATH
NAMES = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge", "chrome"]


def find_browser() -> str | None:
    env = os.environ.get("BROWSER_PATH")
    if env and pathlib.Path(env).exists():
        return env
    for p in BROWSERS:
        if pathlib.Path(p).exists():
            return p
    for n in NAMES:
        p = shutil.which(n)
        if p:
            return p
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description="Turns an HTML page into a PNG image")
    ap.add_argument("page")
    ap.add_argument("result")
    ap.add_argument("--max-height", type=int, default=3000,
                    help="largest page height, px (default 3000)")
    a = ap.parse_args()

    src = pathlib.Path(a.page).resolve()
    out = pathlib.Path(a.result).resolve()
    if not src.exists():
        print(f"File not found: {src}")
        return 1
    browser = find_browser()
    if not browser:
        print("Edge or Chrome not found. Pass its path in the BROWSER_PATH environment variable.")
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
                f"--window-size={WIDTH},{a.max_height}",
                f"--user-data-dir={os.path.join(prof, 'p')}",
                f"--screenshot={raw}",
                src.as_uri(),
            ],
            check=False,
            capture_output=True,
            timeout=120,
        )
        if not raw.exists():
            print("No image taken: the browser did not create the file")
            return 1
        img = Image.open(raw).convert("RGB")
    # Crop the empty white space at the bottom (the width does not change)
    box = ImageChops.difference(img, Image.new("RGB", img.size, (255, 255, 255))).getbbox()
    if box:
        bottom = min(img.height, box[3] + MARGIN * SCALE)
        if box[3] >= img.height - 2:
            print(f"WARNING: the page is longer than {a.max_height}px, its bottom may be cut off")
        img = img.crop((0, 0, img.width, bottom))
    # If the old image is open in a viewer it cannot be overwritten, so save under a new name
    orig = out
    for n in range(1, 20):
        try:
            img.save(out, optimize=True)
            break
        except OSError:
            out = orig.with_name(f"{orig.stem} ({n + 1}){orig.suffix}")
    else:
        print("Could not save the image")
        return 1
    print(f"{out}  ({img.width}x{img.height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
