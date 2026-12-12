---
name: nigerian-ad-claims-checker
description: "Check an advert script, caption or video plan for risky claims under Nigerian advertising rules (NAFDAC and ARCON) before it is posted, and rewrite it safely. Flags medical or cure claims, 'no side effects', fixed result times, superlatives, fake discounts, fake scarcity and unproven testimonials, then lists what the seller must have (NAFDAC number, disclaimers). Use when a seller is advertising skincare, cosmetics, herbal products, supplements, food or drinks with health claims, or asks if an advert is allowed. Triggers: NAFDAC, ARCON, is this advert allowed, claims check, skincare advert."
license: MIT
metadata:
  version: "1.0.0"
  last_updated: "2026-12"
---

# Nigerian Ad Claims Checker

Helps small sellers avoid claims that can get an advert removed or get the seller in trouble. **This is a checklist, not legal advice.** Rules change: tell the user to confirm with NAFDAC and ARCON, especially before paid ads.

Read `references/rules-summary.md` for the rules this skill is based on.

## Workflow

1. Identify the product type: medicine / herbal / cosmetic / skincare / supplement / food or drink / non-regulated (clothes, phone accessories).
2. Read the full text the user supplied (Hausa, English or mixed). If Hausa, use the English meaning if given. If you cannot be sure what a Hausa line means, ask.
3. Scan for the flags in `references/risky-phrases.md`.
4. Output a table: **Line | Problem | Safer rewrite**.
5. List **What you must have before posting** (NAFDAC registration number, approval, disclaimers, proof for claims).
6. Give a clean, safe version of the whole script.
7. End with: "Check current NAFDAC and ARCON rules before paid ads. This is not legal advice."

## Principles

- Describe **feel, smell, taste, look**. Do not describe **what it does to the body**.
- Every claim must be provable if asked.
- Prices, discounts, scarcity and testimonials must be real.
- When unsure, remove the claim. A softer advert is better than a removed one.

## Related skills

```bash
npx skills add asuttech/hausa-seller-Toolkit --skill hausa-brand-video-maker
```
