"""Sxema ma'lumotidan (JSON) tayyor HTML yasaydi va brauzerda tekshiradi.

Ishlatish:  python yasash.py <malumot.json> <natija.html> [--rasm]
  --rasm  — yorug', qorong'i va telefon ko'rinishi rasmlarini (PNG) vaqtinchalik papkaga saqlaydi
            (%TEMP%/ichki-tuzilish-tekshiruv) — ko'z bilan tekshirish uchun; har safar ustiga yoziladi
Chiqish kodi: 0 — ogohlantirish yo'q; 2 — ogohlantirish bor (ro'yxati chiqadi); 1 — xato.

Kerak: Python 3.10+, playwright (pip install playwright). Brauzer sifatida kompyuterdagi
Google Chrome ishlatiladi; u bo'lmasa Playwright'ning o'z Chromium'i
(bir marta: python -m playwright install chromium).
"""
import json
import pathlib
import re
import sys
import tempfile

RASM_PAPKA = pathlib.Path(tempfile.gettempdir()) / "ichki-tuzilish-tekshiruv"
SHABLON = pathlib.Path(__file__).resolve().parent.parent / "assets" / "shablon.html"


def yasa(malumot_yol: pathlib.Path, natija: pathlib.Path) -> None:
    data = json.loads(malumot_yol.read_text(encoding="utf-8"))
    matn = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    shablon = SHABLON.read_text(encoding="utf-8")
    yangi, n = re.subn(r"const SXEMA = .*?;\n/\* MA'LUMOT-OXIRI \*/",
                       lambda _: "const SXEMA = " + matn + ";\n/* MA'LUMOT-OXIRI */", shablon, flags=re.S)
    if n != 1:
        raise SystemExit("Shablonda SXEMA bloki topilmadi")
    natija.parent.mkdir(parents=True, exist_ok=True)
    natija.write_text(yangi, encoding="utf-8")


def tekshir(natija: pathlib.Path, rasm: bool) -> list[str]:
    from playwright.sync_api import sync_playwright

    ogoh: list[str] = []
    RASM_PAPKA.mkdir(exist_ok=True)

    def surat(pg, nom):
        # Sxema oynasi balandlikda cheklanmasin — rasmda butun sxema ko'rinsin
        pg.add_style_tag(content="#oyna{max-height:none!important;overflow:visible!important}")
        pg.screenshot(path=str(RASM_PAPKA / f"{natija.stem}-{nom}.png"), full_page=True)
    with sync_playwright() as p:
        try:
            br = p.chromium.launch(channel="chrome")
        except Exception:
            br = p.chromium.launch()  # Chrome yo'q bo'lsa — Playwright Chromium'i
        for mavzu in ("yorug", "qorongi"):
            pg = br.new_page(viewport={"width": 1440, "height": 900})
            pg.on("pageerror", lambda e: ogoh.append(f"Sahifa xatosi: {e}"))
            pg.add_init_script(f"try{{localStorage.setItem('ichki-tuzilish-mavzu','{mavzu}')}}catch(e){{}}")
            pg.goto(natija.resolve().as_uri())
            pg.wait_for_function("window.__tayyor === true", timeout=10000)
            if mavzu == "yorug":
                ogoh += pg.evaluate("window.__tekshiruv")
                tor = pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
                if tor:
                    ogoh.append("Sahifa gorizontal siljiydi (1440 px)")
            if rasm:
                surat(pg, mavzu)
            pg.close()
        # Telefon eni
        pg = br.new_page(viewport={"width": 390, "height": 844})
        pg.goto(natija.resolve().as_uri())
        pg.wait_for_function("window.__tayyor === true", timeout=10000)
        if pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1"):
            ogoh.append("Telefonda (390 px) sahifa gorizontal siljiydi")
        if rasm:
            surat(pg, "telefon")
        br.close()
    return ogoh


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        raise SystemExit(__doc__)
    malumot, natija = pathlib.Path(args[0]), pathlib.Path(args[1])
    yasa(malumot, natija)
    ogoh = tekshir(natija, "--rasm" in sys.argv)
    print("Tayyor:", natija.resolve())
    if "--rasm" in sys.argv:
        print("Tekshiruv rasmlari:", RASM_PAPKA)
    if ogoh:
        print("Ogohlantirishlar:")
        for o in ogoh:
            print(" -", o)
        sys.exit(2)
    print("Ogohlantirish yo'q")


if __name__ == "__main__":
    main()
