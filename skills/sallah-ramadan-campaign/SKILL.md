---
name: sallah-ramadan-campaign
description: "Plan a seasonal selling campaign for small sellers in Northern Nigeria around Ramadan, Sallah (Eid), Maulud, Harmattan, wedding season and back-to-school: a day-by-day posting plan with video, status and caption ideas, product suggestions, and honest offer wording. Never hardcodes dates; finds the current dates first. Use when a seller wants a Sallah sale plan, Ramadan promotion, or seasonal content calendar. Triggers: Sallah sale, Ramadan promo, Eid campaign, Harmattan products, seasonal content plan, Sallah content calendar."
license: MIT
metadata:
  version: "1.0.0"
---

# Sallah / Ramadan / Seasonal Campaign

## Step 1: Get the real dates

Ramadan and the Sallah days move about 11 days earlier each year. **Never use remembered dates.** Ask the seller for the date, or search the web for the current year's expected dates (note they depend on moon sighting). Work backwards from that date.

## Step 2: Intake (max 4 questions)

1. Product(s) and typical price
2. City
3. Days or weeks left before the date
4. Can you offer a real discount or delivery?

## Step 3: Seasonal fit

| Season | Product ideas |
|---|---|
| Ramadan | zobo, kunun aya, dabino, snacks for iftar, home items, modest wear |
| Sallah (Eid) | abaya, atamfa, kayan lefe, turare, shoes, bags, hair, food |
| Harmattan | lotion, lip balm, body oil (no medical claims) |
| Maulud | clothes, food, gifts |
| Wedding season | kayan lefe, turare, gift sets |
| Back to school | bags, uniforms, stationery, phone accessories |

## Step 4: Campaign phases

| Phase | When | Content |
|---|---|---|
| Teaser | 2-3 weeks before | "Sallah ta kusa" style hook, show product |
| Offer | 1-2 weeks before | Real offer with real prices, video ad |
| Countdown | last 3-5 days | Daily short status, "order before [date]" with a delivery cut-off |
| Last call | last 24 h | Short urgent status, only if stock is truly low |
| Thank you | after | Thank customers, show happy orders (with permission), ask for referrals |

## Step 5: Output

A table of posts: **Day | Format (status / TikTok / photo) | Hook idea | Goal**. Take hooks from `hausa-brand-video-maker/references/hooks.md` (seasonal section) if installed, and make individual scripts with `hausa-brand-video-maker`.

## Rules

- Use price placeholders such as [FARASHIN-BAYA] and [SABON-FARASHI]. The seller fills real numbers.
- No fake old prices, no fake scarcity, no fake giveaways.
- Set a delivery cut-off honestly. Late Sallah deliveries cost trust.
- Run claims through `nigerian-ad-claims-checker` for skincare or herbal items.

## Related skills

```bash
npx skills add YOURNAME/hausa-seller-Toolkit --skill hausa-brand-video-maker
npx skills add YOURNAME/hausa-seller-Toolkit --skill hausa-whatsapp-status-writer
```
