---
name: sotuv-hisoboti-uz
description: "Davr bo'yicha sotuv hisoboti tayyorlash — kunlik/haftalik/oylik. Jami summa, top mahsulotlar, o'sish foizi, DOCX/Sheets formatida. Foydalanuvchi 'sotuv hisoboti', 'oylik hisobot' so'rasa ishlat."
metadata:
  version: 1.0.0
  author: sirliboyev
  qanot:
    tags: [uzbekistan, sales, hisobot, report, business]
---

# Sotuv hisoboti tayyorlash

Tadbirkor uchun davr bo'yicha sotuv hisoboti. Ma'lumot manbasi:
CRM (amoCRM/Bitrix24), Google Sheets, yoki ibox.io — qaysi biri
ulangan bo'lsa o'shandan ol. Manba aniq bo'lmasa foydalanuvchidan so'ra.

## Qachon ishlatiladi

- "Oylik sotuv hisobotini chiqar"
- "Shu hafta qancha sotdik?"
- "Sentyabr hisoboti tayyorla"
- "Top 5 mahsulotni ko'rsat"

## Hisobot tarkibi (har doim shu tartibda)

1. **Davr** — aniq sana oralig'i (masalan: 1-may – 31-may, 2026)
2. **Jami sotuv** — summa (so'm) + tranzaksiyalar soni
3. **O'sish** — oldingi davr bilan solishtir (foiz + so'mda farq)
4. **Top mahsulotlar** — eng ko'p sotilgan 5 ta (nomi, soni, summa)
5. **Top mijozlar** — eng katta 3 mijoz (agar CRM ulangan bo'lsa)
6. **Xulosa** — 1-2 jumla: trend, e'tibor qaratish kerak bo'lgan nuqta

## Format

- Foydalanuvchi "DOCX" / "fayl" desa → `docx_create` bilan hujjat
- "Jadval" / "Sheets" desa → `sheets_append` bilan jadvalga
- Aks holda → Telegram'da matn (jadval ko'rinishida)

## Sana formati

Hisobot sarlavhasi va sanalar foydalanuvchining xotirada saqlangan
format qoidasiga bo'ysunadi (memos system surface qiladi). Agar
qoida yo'q bo'lsa: `D-month, YYYY` (masalan "31-may, 2026").

## Eslatma

- Ma'lumot yetishmasa — taxmin qilma, "manba ulanmagan" deb ayt
- 0 sotuv → "shu davrda sotuv yo'q" deb aniq ko'rsat
- Pul har doim so'mda, minglik ajratgich bilan (1,250,000)
