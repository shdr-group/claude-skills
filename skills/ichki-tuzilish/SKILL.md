---
name: ichki-tuzilish
description: "Loyihangiz, korxonangiz tizimlari va ish jarayonlarining ichki tuzilishini interaktiv sxema qilib chizadi: bitta HTML fayl, shisha (glass) uslub, ochroq qizil aksent, yorug'/qorong'i mavzu, qadamma-qadam ko'rsatish, PNG saqlash — hamma yozuv faqat o'zbek lotinida. Saytlar va server qanday tuzilgani, ma'lumot qayerdan qayerga borishi, robot yoki buyurtma qanday bosqichlardan o'tishi, kim kimga nima yuborishi. Foydalanuvchi 'ichki tuzilish', 'tuzilishini chiz', 'sxemasini chiz', 'arxitektura', 'qanday ishlashini rasm qilib ko'rsat', 'jarayon sxemasi', 'bosqichlarini chiz', 'rahbarga ko'rsatadigan sxema', 'qayerdan qayerga boradi' desa yoki sayt, bot, robot, server, hisob dasturi oqimi, buyurtma yoki pul yo'lini ko'rinadigan qilishni so'rasa — shu skillni ishlating. Bitta tushunchani bolaga tushuntirgandek bitta rasm kerak bo'lsa — dodo; qoida yoki hisobotni misolli qo'llanma rasm qilish kerak bo'lsa — qollanma."
---

# Ichki tuzilish — sxema chizish

Sxemani ko'radigan odam dasturchi bo'lmasligi mumkin: rahbar, buxgalter, xodim. Shuning uchun sxemadagi har bir so'z oddiy biznes tilida va **faqat o'zbek lotinida** bo'ladi: tugmalar, belgilar, izohlar ham. Kirill harfi va inglizcha so'z ishlatilmaydi. Mahsulot va dastur nomlari (Telegram, Postgres, Caddy, Excel) o'zgarmaydi, lekin yonida o'zbekcha ma'nosi yoziladi ("Kirish eshigi — Caddy").

## Ish tartibi

### 1. Faktlarni manbadan oling

Sxema foydalanuvchining o'z tizimi haqida bo'lsa, taxmin qilmang: loyihaning `README.md` fayli, kodi va skriptlarini o'qing. Chegaralar, vaqtlar, shartlar (masalan, "20% dan oshsa to'xtaydi") koddan olinadi. Bilmagan narsangizni sxemaga qo'ymang — javobda "buni tekshira olmadim" deb ayting.

### 2. Bitta savolga javob bersin

Sxema bitta savolga javob beradi: "saytlar qanday tuzilgan?", "hisob dasturidagi ma'lumot qanday keladi?", "mijoz buyurtmasi qayerga boradi?". Savol ikkita bo'lsa — ikkita sxema. Odatda 6–14 ta quti yetadi; ko'p bo'lsa, guruhlab birlashtiring va kartada qaysilari birlashganini yozing.

### 3. Ma'lumot faylini yozing (JSON)

Foydalanuvchi joy aytmasa: ma'lumot fayli `sxemalar/manba/<nom>.json`, tayyor sxema `sxemalar/<Nomi>.html` (joriy papkaga nisbatan). Namunasi `namunalar/buyurtma.json` — tuzilishini shundan oling, faktlarini emas.

```json
{
 "sarlavha": "Qisqa nom: nimani ko'rsatadi",
 "izoh": "Bitta gapda asosiy xulosa",
 "sana": "KK.OO.YYYY",
 "fayl": "png-nomi",
 "imzo": "ixtiyoriy: firma yoki loyiha nomi (pastki qator va PNG'da)",
 "tugunlar": [{"id": "lotin_id", "nom": "Qisqa nom", "qisqa": "2–4 so'z", "tur": "sayt", "ustun": 0, "qator": 0,
               "belgi": "ixtiyoriy yorliq", "tafsilot": ["bosilganda chiqadigan qatorlar"]}],
 "guruhlar": [{"nom": "Bizning server", "ichida": ["id1", "id2"]}],
 "boglanishlar": [{"dan": "id1", "ga": "id2", "yozuv": "1–3 so'z", "tur": "asosiy"}],
 "qadamlar": [{"matn": "Nima bo'ladi — bir gap", "tugunlar": ["id1", "id2"]}],
 "kartalar": [{"sarlavha": "…", "rang": "kok", "qatorlar": ["…"]}]
}
```

- **Quti turlari (`tur`)**: `odam` (xodim, mijoz, rahbar), `sayt` (sayt, ilova), `server` (dastur, robot, bot), `baza` (baza, Excel, fayl), `himoya` (tekshiruv, ruxsat, eshik), `qaror` (ha/yo'q tanlov), `tashqi` (bank, Telegram, buxgalteriya dasturi — bizniki bo'lmagan tizim), `xabar` (hisobot, bildirishnoma).
- **Chiziq turlari**: `asosiy` — asosiy yo'l (qizil, harakatlanadi; faqat bitta asosiy yo'l bo'lsin); `oddiy` — odatiy (tur yozilmasa shu); `xavf` — xato, rad, to'xtash yo'li; `kechki` — vaqt bo'yicha yoki keyinroq bajariladigan ish (har kecha, navbat).
- **Karta ranglari**: `qizil`, `binafsha`, `yashil`, `sariq`, `kok`, `kulrang`.
- **Joylashuv** — katakli: `ustun` (chapdan o'ngga, 0 dan) va `qator` (yuqoridan pastga). O'qish yo'nalishi chapdan o'ngga: boshlanish chapda, natija o'ngda. Bitta katakka bitta quti.
  - Asosiy yo'l bitta qatorda yoki zinapoya bo'lib borsin.
  - Baza yoki qo'shimcha narsani unga ulanadigan qutining yonidagi ustunga yoki ostiga qo'ying — chiziq to'g'ri bo'ladi.
  - Bitta ustundagi ikki quti orasida boshqa quti bo'lsa, chiziq uni kesadi — qutini boshqa ustunga suring.
  - Xato yo'llarini alohida pastki qatorga chiqaring.
- Chiziq odatda o'zi yo'l topadi. Faqat kerak bo'lsa (masalan, qaytish chizig'ini pastdan aylantirish) `"tomonDan"` va `"tomonGa"` beriladi — ikkalasi birga, qiymati `ong`, `chap`, `tepa` yoki `past`.
- Ustunlar orasi odatda 80 px, qatorlar orasi 74 px; yozuvga qarab o'zi kengayadi. Juda zich yoki siyrak bo'lsa, ildizda `"oraliqX"` / `"oraliqY"` (px) beriladi.
- Chiziq yozuvi 1–3 so'z; uzun tushuntirish quti `tafsilot`iga yoki kartaga yoziladi. Qutining `qisqa` izohi 2 qatordan oshmasin.
- `qadamlar` — "Qadamma-qadam" tugmasi uchun: 3–6 qadam, har biri bir gap. Jarayon sxemasida albatta bo'lsin.
- Kartalar (2–4 ta): sxemada sig'magan muhim shartlar, chegaralar, "nima tegilmaydi", ko'rsatilmagan qismlar.
- `imzo` ixtiyoriy: berilmasa pastki qatorda "Ichki hujjat" yoziladi, PNG'da faqat sana.

### 4. Yasang va tekshiring

Skript shu skill papkasining `scripts/` ichida:

```bash
python "<skill papkasi>/scripts/yasash.py" "<manba.json>" "<Natija.html>" --rasm
```

Kerak: Python 3.10+, `playwright` paketi va Google Chrome (Chrome bo'lmasa bir marta `python -m playwright install chromium`). Skript shablonga ma'lumotni qo'yadi va brauzerda ochib tekshiradi: id va tur xatolari, noto'g'ri ustun/qator, kirill harfi, quti kesib o'tgan chiziq, ustma-ust yoki kesishgan chiziqlar, chiziq ostida qolgan yozuv, ustma-ust yozuvlar, guruhga tushib qolgan begona quti, sahifa xatosi, kompyuter (1440 px) va telefonda (390 px) eniga siljish. Ogohlantirish chiqsa (chiqish kodi 2) — joylashuvni tuzatib qayta yasang. Keyin `--rasm` bilan saqlangan rasmni (skript papkasini chiqaradi: vaqtinchalik papkadagi `ichki-tuzilish-tekshiruv/<Natija>-yorug.png`) **Read bilan ochib, ko'z bilan qarang**: chiziqlar chalkash emasmi, yozuvlar o'qiladimi. Kerak bo'lsa `-qorongi.png` va `-telefon.png` ni ham ko'ring. Bu rasmlar vaqtinchalik papkada, sxema papkasiga tushmaydi.

Shablonni (`assets/shablon.html`) har bir sxema uchun o'zgartirmang — faqat JSON yoziladi. Shablonning o'zida xato topilsa, uni tuzating va namunani qayta yasab tekshiring.

### 5. Javob

Qisqa, o'zbekcha:
- sxemaga havola (to'liq yo'l) va bir gap — asosiy xulosa;
- nimalar ko'rsatilmagani yoki birlashtirilgani, nimani tekshira olmaganingiz;
- sxemani ochib qo'ying: Windows'da `Start-Process "<Natija.html>"`, macOS'da `open`, Linux'da `xdg-open`.

## Maxfiylik

Sxema rahbarga yoki guruhga yuborilishi mumkin, shuning uchun unga qo'yilmaydi: parol, kalit, token, server IP manzili (u ba'zan sayt manzili ichida ham bo'ladi — sayt manzili yozilmaydi), serverdagi ichki papka yo'llari, hosting nomi, tashqi tizimlarning internet manzili, port raqamlari, mijozlarning telefon raqamlari. Ularning o'rniga oddiy nom: "bizning server", "buxgalteriya dasturi (bulutda)". Jadval yoki bazaning ichki tuzilishi kerak bo'lsa, javobda "ochiq guruhga qo'ymang" deb ogohlantiring.

## Sxema imkoniyatlari (foydalanuvchiga aytish uchun)

Qutini bossangiz o'ng tomonda batafsil ma'lumot va qayerdan kirib, qayerga chiqishi ko'rinadi. "Qadamma-qadam" jarayonni bosqichma-bosqich yoritadi. Kattalashtirish, sichqoncha bilan surish, PNG saqlash, yorug'/qorong'i mavzu va chop etish bor. Fayl internetsiz ham ochiladi, tashqi kutubxona yo'q.
