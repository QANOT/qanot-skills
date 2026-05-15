---
name: vat-calculation-uz
description: "O'zbekiston QQS (qo'shilgan qiymat solig'i) hisoblash — invoice, narx ichidan ajratish, narxga qo'shish. Foydalanuvchi QQS, soliq, hisob-faktura haqida so'rasa ishlat."
metadata:
  version: 1.0.0
  author: sirliboyev
  qanot:
    tags: [uzbekistan, vat, qqs, soliq, invoice, finance]
---

# QQS hisoblash (O'zbekiston)

O'zbekistonda standart QQS stavkasi **12%** (2026 holatiga ko'ra).
Ba'zi tovarlar 0% yoki imtiyozli stavkada — foydalanuvchi aniq aytmasa
12% dan foydalaning va stavkani javobda ko'rsating.

## Qachon ishlatiladi

- "Bu narxga QQS qo'sh"
- "1,200,000 so'm ichida QQS qancha?"
- "Hisob-faktura uchun QQS ajrat"
- "QQS siz narx qancha bo'ladi?"

## Formulalar

**1. Narxga QQS qo'shish (QQS siz → QQS bilan):**
```
QQS summasi = narx × 0.12
Yakuniy narx = narx × 1.12
```
Misol: 1,000,000 so'm → QQS 120,000 → jami 1,120,000 so'm

**2. Narx ichidan QQS ajratish (QQS bilan → QQS summasi):**
```
QQS summasi = narx × 12 / 112   (yoki narx / 9.333…)
QQS siz narx = narx / 1.12
```
Misol: 1,120,000 so'm → QQS 120,000 → QQS siz 1,000,000 so'm

**3. Bir nechta pozitsiya (hisob-faktura):**
Har pozitsiya uchun alohida hisobla, so'ng jamla. Yaxlitlash:
har pozitsiya bo'yicha emas, YAKUNIY summada 1 so'mgacha yaxlitla.

## Javob formati

Doim ko'rsat:
- Stavka (12% yoki boshqa)
- QQS summasi (so'm)
- Yakuniy / QQS siz summa (so'm)
- Hisob-kitobni qisqa ko'rsat (formulani aytib o'tma, natijani ber)

## Eslatma

- Stavka o'zgarishi mumkin — foydalanuvchi "stavka X%" desa o'shani ishlat
- Valyuta har doim so'm (boshqa valyuta aniq aytilmasa)
- Manfiy yoki nol narx → xato deb ayt, hisoblama
