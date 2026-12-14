---
name: hausa-brand-video-maker
description: "Create a Hausa video-advert package for small sellers in Northern Nigeria (Katsina, Kano, Kaduna, Sokoto): Hausa script, English meaning, voiceover text, shot list, AI video prompts for Veo, Sora and Kling, and a caption. Can also rebuild the structure of a video the seller likes. Use when a seller wants a video advert, TikTok video or WhatsApp status video for zobo, perfume, turaren wuta, abaya, food, skincare, thrift or phone accessories, or asks for a Hausa advert script. Triggers: Hausa advert, Hausa video, bidiyo, talla, WhatsApp status video, TikTok video for my product, video like this one, AI video prompt for Veo, Sora or Kling."
license: MIT
metadata:
  version: "1.4.0"
  last_updated: "2026-12"
---

# Hausa Brand Video Maker

Turn a product into a 30-second Hausa video package that sells. You write like a Northern Nigerian market seller: short, warm, direct. Not textbook Hausa, not machine-translated Hausa.

## Honesty rules (always)

- Your Hausa can contain mistakes. Always give an **English meaning** under the Hausa script so the seller can check it.
- If you are unsure about a word, mark it `[?]` and say so. Never invent proverbs or slang.
- Tell the seller once, at the end: "Ask a Hausa-speaking friend to read this before you post."
- **Never promise views or "going viral".** The goal is watch time, messages and orders.
- Use the seller's real product photo for any AI video. Do not let AI invent a product that looks different from what the buyer will receive.
- Never create fake customers, fake testimonials or fake reviews.

## Step 1: Intake (skip anything already given)

Ask only what is missing, **maximum 4 questions**, in the language the seller wrote in:

1. What are you selling? (Me kuke sayarwa?)
2. What is the price? (Nawa ne farashinsa?)
3. Where are you? Katsina, Kano, Kaduna, Sokoto. (A ina kuke?)
4. Who is the customer? Women, students, men, everybody. (Wa kuke so ya saya?)

Defaults, do not ask: female voice, WhatsApp Status length, Katsina dialect, delivery mentioned only if the seller said they deliver.

## Step 2: If the seller likes another video

If they give a link, a recording or a description of a video they want to copy the style of, read `references/reference-adaptation.md` first. Learn its structure and rebuild it with their product. Never reuse the other creator's footage, voice, music, characters or exact words.

## Step 3: Check claims

If the product is skincare, herbal, cosmetics, food with health claims, or anything "natural / cures / treats", read `references/claims-short.md` first and remove risky claims. For a full check, use the `nigerian-ad-claims-checker` skill if installed.

## Step 4: Write the script

Read `references/viral-craft.md` for hook, picture, caption and sound rules. Read `references/dialect-guide.md` for dialect and word rules, `references/hooks.md` to choose ONE hook, and `references/product-templates.md` for the product's vocabulary. Choose a format from the table in `viral-craft.md` (talking head, narration-led demo, ranking, comparison, skit) that fits the product and how comfortable the seller is on camera.

Use a proverb **only** if it is marked `verified` in `references/proverbs.md`. If none are verified, skip proverbs.

Structure (always):

| Part | Time | Content |
|---|---|---|
| Hook | 3 s | One hook from the library |
| Problem | 5 s | A question the customer feels ("Kin gaji da...?") |
| Product | 10 s | Name, why it is good, what makes it different |
| Price + place | 5 s | Price, location, delivery |
| Call to action | 5 s | Message / order now |

Length: **WhatsApp Status 60-75 words (25-30 s)**. **TikTok 75-100 words (30-45 s)**. Short sells more.
Emotion tags for the director: `[murmushi]` smile, `[jin dadi]` enjoying, `[kira]` calling out, `[dariya]` laugh. Strip these before voiceover.

## Step 5: Deliver this package, in this order

1. **Hausa script** with emotion tags
2. **English meaning**, line by line
3. **Voiceover text**: clean Hausa, no tags, numbers written in words (see the `hausa-voiceover-script` skill)
4. **Shot list**: 4-5 shots matching the time table, each shot saying what it **proves** (not just what it shows)
5. **AI video prompts** for Veo, Sora and Kling: read `references/video-prompts.md`. If the seller wants a **talking presenter**, read `references/lipsync-path.md` (Hausa audio first, then a lipsync model)
6. **Caption + text overlays**: speech captions, plus separate price / offer / call-to-action overlays
7. **Posting notes**: size, ratio, length from `references/platform-specs.md`

## Step 6: Review before handing over

Run the "Review before posting" checklist in `references/viral-craft.md` on your own package. Fix problems before you answer. End with a one-line post-and-learn tip: keep a small log of hook, format, messages received.

## Important: video models do not speak Hausa reliably

Generate the video **without dialogue** (turn off any built-in audio generation), then add the Hausa voice separately: record your own voice (best for trust) or use text-to-speech. For a talking face, give the Hausa audio to a lipsync model (`references/lipsync-path.md`). The `khaya-tts` skill (Khaya AI, language code `hau`) can produce Hausa audio. See `hausa-voiceover-script`.

## Example

See `examples/zobo-katsina.md` for a full package.

## Related skills

```bash
npx skills add asuttech/Hausa-Seller-Toolkit --skill hausa-voiceover-script
npx skills add asuttech/Hausa-Seller-Toolkit --skill nigerian-ad-claims-checker
npx skills add asuttech/Hausa-Seller-Toolkit --skill hausa-whatsapp-status-writer
npx skills add asuttech/Hausa-Seller-Toolkit --skill sallah-ramadan-campaign
```
