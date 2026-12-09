---
name: hausa-whatsapp-status-writer
description: "Write short Hausa text adverts, WhatsApp Status text, product captions and Instagram or TikTok captions for small sellers in Northern Nigeria. Gives 3 short variants with price, location and a call to action, plus an English meaning. Use when the seller wants a caption, status text, broadcast message or short post in Hausa and not a full video. Triggers: Hausa caption, WhatsApp status text, Hausa post, product post in Hausa, broadcast message Hausa."
license: MIT
metadata:
  version: "1.0.0"
---

# Hausa WhatsApp Status Writer

Short, scannable, honest. A customer reads this in 3 seconds.

## Intake (max 3 questions, skip what is given)

1. Product and price
2. City
3. Customer (women, men, students, everybody)

## Rules

- Follow `hausa-brand-video-maker/references/dialect-guide.md` if that skill is installed; otherwise use plain market Hausa, Katsina default.
- 20-40 words per variant. One hook line, one product line, price + place, one call to action.
- 0-3 emojis. No wall of hashtags (WhatsApp does not need any; TikTok 3-5).
- No health or result claims for skincare, herbal or cosmetics. If the product is regulated, add a note: "Include your NAFDAC number" and suggest `nigerian-ad-claims-checker`.
- Only mention delivery, discounts, "limited stock" or "original" if the seller said it is true.
- Do not invent proverbs.

## Output

Give **3 variants**: (A) friendly, (B) urgent/offer, (C) very short. For each: Hausa text, then English meaning. End with: "Ask a Hausa-speaking friend to read it before you post."

## Example shape

**A (friendly)**
Sannu! [hook]. [product line]. [PRICE], [CITY]. Turo message yanzu.
*Meaning:* ...

## Related skills

```bash
npx skills add asuttech/hausa-seller-Toolkit --skill hausa-brand-video-maker
npx skills add asuttech/hausa-seller-Toolkit --skill nigerian-ad-claims-checker
```
