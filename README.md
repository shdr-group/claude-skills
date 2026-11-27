# Claude skill'lari — o'zbek tilida

[Claude Code](https://claude.com/claude-code) uchun uchta tayyor skill. Ular murakkab narsani **rasm qilib tushuntiradi**: hamma yozuv o'zbek lotinida, dasturchi bo'lmagan odam uchun.

| Skill | Nima qiladi | Natija |
|---|---|---|
| **dodo** | Savolga bolaga tushuntirgandek sodda javob beradi: bir gap, qo'lda chizilgandek rangli chizma, hayotdan misol, eslab qolish uchun 3 qator | PNG rasm |
| **qollanma** | Qoida, hisobot, dastur oynasi yoki ish tartibini xodimlarga tarqatsa bo'ladigan rasmli qo'llanma qiladi: bo'limlar, sanali misol, «Ya'ni:» izohi, xulosa | PNG rasm |
| **ichki-tuzilish** | Tizim yoki jarayonning interaktiv sxemasini chizadi: qutilar, chiziqlar, qadamma-qadam ko'rsatish, yorug'/qorong'i mavzu, PNG saqlash | Bitta HTML fayl |

## Namunalar

### dodo — «Valyuta kursi nima?»

<img src="docs/dodo-namuna.png" width="600" alt="dodo namunasi: valyuta kursi qo'lda chizilgandek tushuntirilgan">

### qollanma — «Tovarni qaytarish»

<img src="docs/qollanma-namuna.png" width="600" alt="qollanma namunasi: tovarni qaytarish qoidasi">

### ichki-tuzilish — «Do'kondan buyurtma yo'li»

<img src="docs/ichki-tuzilish-namuna.png" width="800" alt="ichki-tuzilish namunasi: buyurtma yo'li sxemasi">

Namunalardagi hamma ism, sana va summa to'qima. Ularning manbasi: `skills/dodo/namunalar/`, `skills/qollanma/namunalar/`, `skills/ichki-tuzilish/namunalar/`.

## O'rnatish

Claude Code skill'larni `~/.claude/skills/` papkasidan o'qiydi (faqat bitta loyiha uchun bo'lsa — loyihadagi `.claude/skills/`). Omborni yuklab olib, `skills/` ichidagi papkalarni o'sha joyga nusxalang.

**Windows (PowerShell):**

```powershell
git clone https://github.com/shdr-group/claude-skilllar.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse claude-skilllar\skills\* "$HOME\.claude\skills\"
```

**macOS / Linux:**

```bash
git clone https://github.com/shdr-group/claude-skilllar.git
mkdir -p ~/.claude/skills
cp -r claude-skilllar/skills/* ~/.claude/skills/
```

Faqat bittasi kerak bo'lsa, o'sha papkani nusxalang (masalan, `skills/dodo`). Claude Code'ni qayta ishga tushiring — skill'lar ro'yxatda chiqadi.

## Talablar

| | dodo | qollanma | ichki-tuzilish |
|---|---|---|---|
| Python 3.10+ | kerak | kerak | kerak |
| Python paketi | `pillow` | `pillow` | `playwright` |
| Brauzer | Edge yoki Chrome/Chromium | Edge yoki Chrome/Chromium | Chrome yoki Playwright Chromium |
| Internet | kerak (shrift va chizish kutubxonasi) | kerak emas | kerak emas |

```bash
pip install pillow playwright
# Kompyuterda Google Chrome bo'lmasa (faqat ichki-tuzilish uchun):
python -m playwright install chromium
```

Brauzer standart joyda bo'lmasa, `dodo` va `qollanma` uchun yo'lini `BRAUZER` muhit o'zgaruvchisida bering:

```bash
BRAUZER="/usr/bin/chromium" python skills/dodo/scripts/rasm.py sahifa.html natija.png
```

## Qanday chaqiriladi

Claude Code'da oddiy gap bilan so'rang — skill o'zi ishga tushadi. Misollar:

- **dodo:** «Marja nima, chizib tushuntir», «API degani nima? bolaga tushuntirgandek», «Kredit bilan lizingning farqi nima — rasm bilan ko'rsat».
- **qollanma:** «Tovarni qaytarish qoidasini xodimlarga qo'llanma qilib ber», «Bu hisobot qanday o'qiladi — misol bilan tushuntir», «Shartnoma shartlarini rasm qilib ber».
- **ichki-tuzilish:** «Saytimiz qanday tuzilganini sxema qilib chiz», «Buyurtma qayerdan qayerga borishini ko'rsat», «Rahbarga ko'rsatadigan jarayon sxemasi kerak».

Skill nomi bilan ham chaqirish mumkin: `/dodo`, `/qollanma`, `/ichki-tuzilish`.

Rasmlar odatda joriy papkadagi `chizmalar/`, sxemalar `sxemalar/` ga saqlanadi; boshqa joy kerak bo'lsa, so'rovda ayting.

## O'zingizga moslash

- **Rang.** `qollanma` qizil aksentli: `skills/qollanma/assets/qolip.html` dagi qizil kodlarni (`#dc2a44`, `#ee4a5d`, `#c8102e`, `#fdeaed`) o'z brend rangingizga almashtiring. `ichki-tuzilish` uchun `skills/ichki-tuzilish/assets/shablon.html` dagi `--aksent` va `aksent` qiymatlari. `dodo` ranglari `:root` ichida (`--blue`, `--red` …).
- **Logotip va firma nomi.** `qollanma` qolipida logotip bloki izohga olingan — kerak bo'lsa izohdan chiqarib `BREND` o'rniga nomingizni yozing. `ichki-tuzilish` sxemasida JSON'ga `"imzo": "Firma nomi"` qo'shsangiz, pastki qatorda va saqlangan PNG'da chiqadi.
- **Til.** Yo'riqnomalar (`SKILL.md`) va qoliplardagi matn o'zbekcha. Boshqa tilga o'tkazish uchun `SKILL.md` dagi «Til» bo'limini va qoliplardagi tugma, sarlavha matnlarini almashtiring. `ichki-tuzilish` kirill harfini xato deb hisoblaydi — kirill kerak bo'lsa, shablondagi «Kirill harfi bor» tekshiruvini olib tashlang.
- **Uslub.** Qoliplar ataylab bir xil ko'rinishda saqlanadi (har safar o'quvchi bir xil tartibni ko'rsin). O'zgartirsangiz — bir marta, qolipning o'zida.

## Uchinchi tomon narsalari

Omborga hech qanday begona shrift, kutubxona yoki rasm qo'yilmagan. `dodo` qolipi ochilganda internetdan yuklaydi:

- [Rough.js](https://github.com/rough-stuff/rough) 4.6.6 — MIT litsenziyasi (jsDelivr CDN orqali);
- [Caveat](https://fonts.google.com/specimen/Caveat) va [Patrick Hand](https://fonts.google.com/specimen/Patrick+Hand) shriftlari — SIL Open Font License 1.1 (Google Fonts orqali).

Internet bo'lmasa sahifa baribir ochiladi: shakllar tekis chiziladi, shrift tizimdagi qo'lyozmaga o'xshash shriftga almashadi. `qollanma` va `ichki-tuzilish` faqat tizim shriftlarini ishlatadi. Python paketlari (`pillow` — HPND, `playwright` — Apache 2.0) alohida o'rnatiladi.

## Hissa qo'shish

Xato topsangiz yoki yaxshilash taklifingiz bo'lsa — Issue oching yoki Pull Request yuboring. Iltimos:

- matnlar toza o'zbek lotinida bo'lsin (kirill aralashmasin);
- qolip o'zgarsa, namunani qayta yasab, `docs/` dagi rasmni yangilang;
- `ichki-tuzilish` o'zgarsa, `python skills/ichki-tuzilish/scripts/yasash.py skills/ichki-tuzilish/namunalar/buyurtma.json natija.html` ogohlantirishsiz o'tsin;
- haqiqiy odam ismi, telefon, manzil yoki korxona ma'lumoti qo'shmang.

## Litsenziya

[MIT](LICENSE) — bepul ishlatish, o'zgartirish va tarqatish mumkin.

---

## English

Three [Claude Code](https://claude.com/claude-code) skills that explain things **as pictures**, written in Uzbek (Latin script) for non-programmers:

- **dodo** — answers a question "like you would to a child": one sentence, a colourful hand-drawn diagram (Rough.js), a real-life example and three takeaways. Output: PNG.
- **qollanma** — turns a rule, report, app screen or procedure into a one-page illustrated guide with numbered sections, a dated worked example, "two cases" cards and a summary. Output: PNG.
- **ichki-tuzilish** — draws an interactive architecture / process diagram from a small JSON file: glass style, light/dark theme, step-by-step mode, PNG export, and an automatic layout check (overlapping lines, crossed boxes, Cyrillic text, mobile overflow). Output: a single self-contained HTML file.

**Install:** copy the folders from `skills/` into `~/.claude/skills/` (or a project's `.claude/skills/`) and restart Claude Code.

**Requirements:** Python 3.10+, `pip install pillow playwright`, Edge or Chrome/Chromium (or `python -m playwright install chromium`). `dodo` needs internet for its font and Rough.js; set `BRAUZER=/path/to/chrome` if the browser is not found.

**License:** MIT. No third-party fonts or libraries are bundled; `dodo` loads Rough.js (MIT) and Google Fonts Caveat / Patrick Hand (OFL 1.1) from CDNs at view time.
