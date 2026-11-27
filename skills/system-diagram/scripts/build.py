"""Builds a ready HTML diagram from the diagram data (JSON) and checks it in a browser.

Usage:  python build.py <data.json> <result.html> [--images]
  --images  — saves light, dark and phone screenshots (PNG) to a temporary folder
              (%TEMP%/system-diagram-check) for checking by eye; overwritten each time
Exit code: 0 — no warnings; 2 — there are warnings (they are listed); 1 — error.

Requires: Python 3.10+, playwright (pip install playwright). The browser used is the
installed Google Chrome; without it, Playwright's own Chromium
(once: python -m playwright install chromium).
"""
import json
import pathlib
import re
import sys
import tempfile

IMAGE_DIR = pathlib.Path(tempfile.gettempdir()) / "system-diagram-check"
TEMPLATE = pathlib.Path(__file__).resolve().parent.parent / "assets" / "template.html"


def build(data_path: pathlib.Path, result: pathlib.Path) -> None:
    data = json.loads(data_path.read_text(encoding="utf-8"))
    text = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    template = TEMPLATE.read_text(encoding="utf-8")
    new, n = re.subn(r"const DIAGRAM = .*?;\n/\* DATA-END \*/",
                     lambda _: "const DIAGRAM = " + text + ";\n/* DATA-END */", template, flags=re.S)
    if n != 1:
        raise SystemExit("DIAGRAM block not found in the template")
    result.parent.mkdir(parents=True, exist_ok=True)
    result.write_text(new, encoding="utf-8")


def check(result: pathlib.Path, images: bool) -> list[str]:
    from playwright.sync_api import sync_playwright

    warnings: list[str] = []
    IMAGE_DIR.mkdir(exist_ok=True)

    def shot(pg, name):
        # Do not limit the diagram window's height, so the image shows the whole diagram
        pg.add_style_tag(content="#viewport{max-height:none!important;overflow:visible!important}")
        pg.screenshot(path=str(IMAGE_DIR / f"{result.stem}-{name}.png"), full_page=True)
    with sync_playwright() as p:
        try:
            br = p.chromium.launch(channel="chrome")
        except Exception:
            br = p.chromium.launch()  # no Chrome: use Playwright's Chromium
        for theme in ("light", "dark"):
            pg = br.new_page(viewport={"width": 1440, "height": 900})
            pg.on("pageerror", lambda e: warnings.append(f"Page error: {e}"))
            pg.add_init_script(f"try{{localStorage.setItem('system-diagram-theme','{theme}')}}catch(e){{}}")
            pg.goto(result.resolve().as_uri())
            pg.wait_for_function("window.__ready === true", timeout=10000)
            if theme == "light":
                warnings += pg.evaluate("window.__check")
                if pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1"):
                    warnings.append("The page scrolls sideways (1440 px)")
            if images:
                shot(pg, theme)
            pg.close()
        # Phone width
        pg = br.new_page(viewport={"width": 390, "height": 844})
        pg.goto(result.resolve().as_uri())
        pg.wait_for_function("window.__ready === true", timeout=10000)
        if pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1"):
            warnings.append("On a phone (390 px) the page scrolls sideways")
        if images:
            shot(pg, "phone")
        br.close()
    return warnings


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        raise SystemExit(__doc__)
    data, result = pathlib.Path(args[0]), pathlib.Path(args[1])
    build(data, result)
    warnings = check(result, "--images" in sys.argv)
    print("Ready:", result.resolve())
    if "--images" in sys.argv:
        print("Check images:", IMAGE_DIR)
    if warnings:
        print("Warnings:")
        for w in warnings:
            print(" -", w)
        sys.exit(2)
    print("No warnings")


if __name__ == "__main__":
    main()
