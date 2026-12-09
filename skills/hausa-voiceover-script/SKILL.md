---
name: hausa-voiceover-script
description: "Turn a finished Hausa advert script into clean voiceover text and a Hausa audio file: removes emotion tags, writes prices as spoken words, adds pauses, and pairs with the Khaya AI text-to-speech skill (language code hau) or guides the seller to record their own voice. Use when the user asks for a Hausa voiceover, Hausa audio, TTS in Hausa, or how to add Hausa voice to an AI video. Triggers: Hausa voiceover, Hausa audio, Hausa text to speech, add Hausa voice to video, murya."
license: MIT
metadata:
  version: "1.0.0"
---

# Hausa Voiceover Script

AI video models do not speak Hausa reliably. Generate the video silently, then add the voice with this skill.

## Step 1: Clean the script

1. Delete emotion tags: `[murmushi]`, `[jin dadi]`, `[kira]`, `[dariya]`.
2. Write prices and numbers as spoken words (see `references/numbers.md`).
3. Spell out symbols: "N500" becomes "naira dari biyar".
4. Keep English loan words (delivery, message, stock) as normal. Test how TTS says them.
5. Use commas and full stops for pauses. One idea per sentence.
6. Keep to 60-75 words for a 25-30 second Status.

## Step 2: Choose the voice

| Option | Best for | How |
|---|---|---|
| **Seller's own voice** | Trust, local feel | Record a voice note on the phone in a quiet room, then import into CapCut |
| **Khaya AI TTS** (`hau`) | No voice available, consistent output | Use the `khaya-tts` skill, needs a `KHAYA_API_KEY` |

Voices available through Khaya: `male_low`, `male_high`, `female`. Match the customer and the product.

## Step 3: Generate with Khaya (if the khaya-tts skill is installed)

Install it once:

```bash
npx skills add Khaya-AI/khaya-claude-skills
```

Then save the voiceover text to `voiceover.txt` and run (inside the khaya-tts skill folder):

```bash
python scripts/synthesize.py --text-file voiceover.txt --language hau --speaker female --format mp3 -o voiceover.mp3
```

Always **listen** to the result. If a word sounds wrong, respell it phonetically and regenerate. Say honestly to the user that TTS can mispronounce.

## Step 4: Put voice on video

```bash
ffmpeg -i video.mp4 -i voiceover.mp3 -map 0:v -map 1:a -c:v copy -shortest final.mp4
```

Or drag both into CapCut, add Hausa text overlays and low-volume music.

## Output format

1. Clean voiceover text (ready to paste into TTS)
2. Word count and estimated seconds
3. Voice recommendation
4. The exact commands above, filled in
5. A reminder to listen and ask a Hausa speaker to check

## Related skills

```bash
npx skills add asuttech/hausa-seller-Toolkit --skill hausa-brand-video-maker
```
