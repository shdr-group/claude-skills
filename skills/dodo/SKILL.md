---
name: dodo
description: "Savolga yosh bolaga tushuntirgandek sodda javob beradi va uni rangli, qo'lda chizilgandek chizma qilib ko'rsatadi: bitta rasm (PNG fayl, oq qog'oz) — bir gaplik javob, katta tushunarli chizma, hayotdan misol va eslab qolish uchun 3 qator. Foydalanuvchi 'chizib tushuntir', 'sodda tushuntir', 'bolaga tushuntirgandek', 'rasm bilan ko'rsat', 'sxemasini chiz', 'tushunmadim', 'bu nima degani', 'qanday ishlaydi', 'farqi nima', 'nega bunday' desa yoki biror tushuncha, jarayon, hisob-kitob, raqam yoki texnik narsani (marja, kurs, server, API, soliq, sayt qanday ishlashi, hisobot, shartnoma sharti va h.k.) tushunmay so'rasa — shu skillni ishlating. Oddiy fakt so'ralganda (bugun sana nechchi, fayl qayerda) kerak emas. Sayt, server, robot yoki jarayonning ko'p qutili ichki tuzilish sxemasi kerak bo'lsa — ichki-tuzilish."
---

# Dodo — chizib tushuntir

Foydalanuvchi dasturchi bo'lmasligi mumkin: tadbirkor, buxgalter, sotuvchi, talaba. Unga uzun matn emas, bir qarashda tushuniladigan rasm kerak. Bu skill har qanday savolga shunday javob beradi: avval bir gap, keyin chizma, keyin hayotdan misol.

"Yosh bolaga tushuntirgandek" — sodda degani, erkalatib gapirish degani emas. Katta odamga hurmat bilan, lekin birorta notanish so'zsiz.

## Ish tartibi

### 1. Avval to'g'ri javobni toping

Soddalashtirishdan oldin javobning o'zi to'g'ri bo'lishi kerak. Savol foydalanuvchining o'z narsasi haqida bo'lsa (sayti, fayli, hisoboti, boti, shartnomasi) — faylni yoki kodni ochib qarang, taxmin qilmang. Bilmagan narsangizni chizmaga solmang: "bunisini bilmayman" deb ayting.

### 2. Bitta asosiy fikrni ajrating

Javobni bir gapga sig'diring. Sig'masa — hali o'zingiz yaxshi tushunmagansiz yoki savol ikkita; ikkita bo'lsa, ikkita chizma qiling. Shu gap rasmning eng tepasida turadi, chizma esa aynan shu gapni ko'rsatadi.

### 3. Foydalanuvchi dunyosidan misol toping

O'xshatishni u har kuni ko'radigan narsalardan oling: do'kon, ombor, kassa, bozor, yuk mashinasi, daftar, kalit va qulf, navbat. "Server" — kechasi ham ochiq turadigan do'kon; "API" — ombor derazasi, undan faqat so'ralgan narsa uzatiladi; "zaxira nusxa" — daftarning ikkinchi nusxasi boshqa uyda. O'xshatish bitta bo'lsin va oxirigacha o'shanda qoling.

Sonlar bo'lsa, foydalanuvchining o'z sonlarini ishlating (agar u bergan bo'lsa). Bo'lmasa, yumaloq misol sonlar oling (100, 80, 20) va chizma ostida "sonlar misol uchun" deb yozing.

### 4. Chizma turini tanlang

Fikrga qarab bittasini oling, aralashtirmang:

| Savol turi | Chizma |
|---|---|
| "Qanday ishlaydi", "nima bo'ladi" | Ketma-ket qadamlar, strelka bilan (ko'pi bilan 5 qadam) |
| "Farqi nima", "qaysi biri yaxshi" | Ikki ustun yonma-yon, bir xil qatorlar |
| "Nimadan iborat", "pul qayerga ketdi" | Butun va uning bo'laklari (bo'lingan to'rtburchak) |
| "Nega bunday bo'ldi" | Sabab → oqibat zanjiri |
| Hisob-kitob | Sonli qutilar: A − B = C |
| "Qachon", muddatlar | Vaqt chizig'i |
| Takrorlanadigan jarayon | Doira bo'ylab qadamlar |

Qoidalar — nega muhimligi bilan:
- **Ko'pi bilan 7 ta element.** Ko'p bo'lsa ko'z yo'qoladi; ortiqchasini olib tashlang yoki ikkinchi chizmaga bo'ling.
- **Har qutida 1–4 so'z va, bo'lsa, bitta katta son.** Gap chizma ichiga emas, ostiga yoziladi.
- **Yozuv katta** — telefonda ham o'qilsin (qolip o'lchamlarini kichraytirmang).
- **Rang ko'p, lekin ma'noli:** har xil narsa har xil yorqin rangda, bir xil narsa bir xil rangda; natija yashil.
- **Chapdan o'ngga yoki yuqoridan pastga** o'qilsin; strelkalar kesishmasin.

### 5. Rasmni yasang

**Natija — rasm (PNG).** Rasmni saqlab qo'yish va messenjerda yuborish oson.

**Uslub: oq qog'oz, rangli, qo'lda chizilgandek, shakllar har xil.** Flomaster ranglari, qo'lyozma shrift, shtrixlab bo'yalgan shakllar, egri strelkalar, yopishqoq sariq qog'oz. Bunday qilmang: tekis "ofis" ko'rinishi; katakli yoki qorong'i fon; hammasi bir xil to'rtburchak.

`assets/qolip.html` — tayyor namuna ("Marja nima?"). Uni vaqtinchalik papkaga mavzuga mos nom bilan nusxalang (`kurs-nima.html`) va mazmunini almashtiring. Uslub (CSS) va chizish kodi sinalgan — ularga tegmang; foydalanuvchi har safar bir xil ko'rinishga o'rgansin:

1. **Savol** — foydalanuvchining so'zlari bilan, sarlavha qilib (`<h1>`).
2. **Bir gaplik javob** — eng muhim so'zlari `<mark>` ichida (sariq marker bilan chizilgandek chiqadi).
3. **Chizma** — skript ichidagi `SCENE` ro'yxati (`SKILL:` izohlari orasida). Faqat shu ro'yxat almashtiriladi; Rough.js uni qo'lda chizilgandek qiladi.
4. **Hayotdan misol** — 2–3 gap (sariq qog'ozda).
5. **Eslab qoling** — aynan 3 qator, har biri bir gap.
6. **Aniqroq aytganda** — o'xshatish qayerda to'liq to'g'ri emasligi, bir-ikki gap. Soddalashtirish yolg'onga aylanmasligi uchun shu qism kerak; aytadigan gap bo'lmasa, bo'limni olib tashlang.

**`SCENE` qanday yoziladi.** `w`, `h` — maydon o'lchami (eni 900, bo'yi 360–520). Ranglar: `blue`, `red`, `green`, `yellow`, `orange`, `purple`, `pink`, `teal`, `ink`.

| Element | Yozilishi | Nima uchun |
|---|---|---|
| Shakl | `{t:"node", shape, x,y,w,h, c, title, big, small}` | Asosiy narsalar; `big` — katta son. `x,y` — chap yuqori burchak |
| Yozuv | `{t:"text", x,y, s, size, c, anchor}` | Belgilar (−, =, +), xulosa gapi |
| Strelka | `{t:"arrow", from:[x,y], to:[x,y], bend, c}` | Yo'nalish; `bend` — egilish (0 = to'g'ri, ± tomonni almashtiradi) |
| To'lqinli chiziq | `{t:"under", x,y,w, c}` | Xulosa ostiga urg'u |
| Yulduzcha | `{t:"star", x,y,r, c}` | Bezak — ko'pi bilan 2 ta, eng muhim shakl burchagiga |

`shape` turlari — **bitta chizmada kamida 3 xil shakl ishlating**, bir xil turdagi narsalar bir xil shaklda bo'lsin:

| shape | Ko'rinishi | Nimaga mos | Eng kichik o'lcham (3 qator yozuv bilan) |
|---|---|---|---|
| `rect` | to'rtburchak | boshlanish, narsa, pul | 220 × 170 |
| `ellipse` | doira / oval | natija, odam, aylanma qadam | 240 × 200 |
| `hex` | olti burchak | xarajat, ish, jarayon | 260 × 180 |
| `tag` | o'ngga uchli yorliq | "keyingi qadamga o'tadi" | 260 × 170 |
| `diamond` | romb | savol yoki tanlov ("ha / yo'q") — faqat `title`, qisqa | 240 × 200 |
| `cloud` | bulut | fikr, xulosa, "eslab qoling" — `title` + `big` | 290 × 170 |

Joylash: shakllar orasida kamida 60 bo'shliq (belgi yoki strelka sig'sin); yozuvlar shakldan chiqmasin — `title` 16 belgidan, `small` 20 belgidan oshmasin. Har xil narsaga har xil rang, natijaga `green`, e'tibor qaratiladigan joyga `red`. Xulosa gapi chizmaning pastida, `size` 40–44.

**Rasmga aylantirish.** Foydalanuvchi joy aytmasa, rasm joriy papkadagi `chizmalar/` ga saqlanadi, nomi: `<yil-oy-kun> <mavzu>.png`. Skript shu skill papkasining `scripts/` ichida:

```bash
python "<skill papkasi>/scripts/rasm.py" "<vaqtinchalik papka>/kurs-nima.html" "chizmalar/2026-10-05 Kurs nima.png"
```

Skript sahifani Edge yoki Chrome'da 2 baravar aniqlikda rasmga oladi va pastdagi bo'sh joyni qirqadi. Kerak: Python 3.10+, `pillow` paketi, Edge yoki Chrome. Internet kerak: qo'lyozma shrift va chizish kutubxonasi tarmoqdan yuklanadi (internetsiz ham ochiladi, lekin shrift oddiyroq, shakllar tekis chiqadi).

**Rasmni o'zingiz bir marta oching** (`Read` bilan) — chizma bu skillning asosiy mahsuloti: yozuvlar shakldan chiqmagani, strelkalar yozuv ustidan o'tmagani va harflar qo'lyozma shriftda chiqqanini tekshiring. Nuqson bo'lsa `SCENE` ni tuzatib, bir marta qayta chiqaring.

So'ng rasmni foydalanuvchiga oching: Windows'da `Start-Process "<fayl.png>"`, macOS'da `open "<fayl.png>"`, Linux'da `xdg-open "<fayl.png>"`.

### 6. Chatda qisqa javob

Chatga faqat: bir gaplik javob va rasm fayli yo'li. Chizmadagi narsani matnda qayta yozmang. Oxirida bitta taklif: "Qaysi joyi tushunarsiz bo'lsa ayting — o'sha qismini alohida chizaman."

## Til

- O'zbekcha (lotin yozuvi), qisqa gaplar: bir gapda bir fikr.
- Texnik so'z ishlatmang. Ishlatmasa bo'lmasa — birinchi marta qavsda tushuntiring: "server (doim yoniq turadigan kompyuter)".
- Qisqartma, inglizcha atama, kod, fayl yo'li rasmga chiqmaydi.
- "Shunchaki", "oddiygina", "ma'lumki" kabi so'zlar yo'q — ular tushunmagan odamni noqulay qiladi.

## Agar chizma yoqmasa

Foydalanuvchi "baribir tushunmadim" desa, o'sha chizmani kattalashtirmang — boshqa o'xshatish va boshqa chizma turi bilan qaytadan tushuntiring. Qaysi qismi tushunarsizligini so'rang va faqat o'sha qismga yangi rasm qiling.
