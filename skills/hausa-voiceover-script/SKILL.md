---
name: hausa-voiceover-script
description: "Turn a finished Hausa advert script into clean voiceover text and a Hausa audio file: removes emotion tags, writes prices as spoken words, adds pauses, and prepares the text for ElevenLabs (Eleven v3 or v4), Khaya AI text-to-speech (language code hau), or the seller's own recorded voice. Includes a Hausa pronunciation test routine. Use when the user asks for a Hausa voiceover, Hausa audio, TTS in Hausa, ElevenLabs Hausa, or how to add Hausa voice to an AI video. Triggers: Hausa voiceover, Hausa audio, Hausa text to speech, ElevenLabs Hausa, add Hausa voice to video, murya."
license: MIT
metadata:
  version: "1.3.0"
  last_updated: "2026-12"
---

# Hausa Voiceover Script

AI video models do not speak Hausa reliably. Generate the video silently, then add the voice with this skill.

## Honesty rules

- "Supports Hausa" on a vendor's list does not mean every word will sound right. **Always listen**, and have a Hausa speaker listen before posting.
- Never promise the seller the voice will be perfect. Say what to test and what to fix.
- Do not clone anyone's voice without their clear permission.

## Step 1: Clean the script

1. Delete emotion tags for the director: `[murmushi]`, `[jin dadi]`, `[kira]`, `[dariya]`.
2. Write prices and numbers as spoken words (see `references/numbers.md`): "N500" becomes "naira dari biyar".
3. Keep English loan words (delivery, message, stock) as normal, but test how the voice says them.
4. Use commas, full stops and ellipses (...) for pauses. Do **not** use `<break>` tags: Eleven v3 and v4 do not support them. One idea per sentence.
5. Keep to 60-75 words for a 25-30 second Status.

## Step 2: Choose the voice

| Option | Best for | Notes |
|---|---|---|
| **Seller's own voice** | Trust, local accent | Record a voice note in a quiet room, import into CapCut |
| **ElevenLabs** (Eleven v3 or v4) | Expressive voice, easy web app | Hausa is listed for these models. Read `references/elevenlabs-hausa.md` |
| **Khaya AI** (`hau`) | Built for African languages | Use the `khaya-tts` skill, needs a `KHAYA_API_KEY` |

If unsure, run the **same 5-line test sheet** (in `references/elevenlabs-hausa.md`) through two options and let a Hausa speaker pick.

## Step 3: Generate

### ElevenLabs (web app)
Follow `references/elevenlabs-hausa.md`: pick model **Eleven v4** (or v3), pick a voice, paste the clean text, generate 2-3 takes, listen, fix, download. In v4 there are no Style or Speed sliders and no SSML, so pace is controlled with the text. To use the seller's own voice, make an Instant Voice Clone from a clean Hausa recording (own voice only).

### Khaya (if the khaya-tts skill is installed)

```bash
npx skills add Khaya-AI/khaya-claude-skills
```

Save the text as `voiceover.txt` and run inside the khaya-tts skill folder:

```bash
python scripts/synthesize.py --text-file voiceover.txt --language hau --speaker female --format mp3 -o voiceover.mp3
```

Khaya speakers: `male_low`, `male_high`, `female`.

## Step 4: Fix what sounds wrong

- Respell a mispronounced word phonetically and regenerate only that sentence.
- Split long sentences. Generate short lines, then join the best takes.
- Try the text with and without the hooked letters (ɓ ɗ ƙ ƴ) and keep the version that sounds right.
- With ElevenLabs v4 you can give an exact pronunciation in IPA, but only IPA supplied by a Hausa speaker or linguist. Never invent IPA. See `references/elevenlabs-hausa.md`.
- Generate each important line 2-3 times and keep the best; results vary.
- Ask a Hausa speaker to mark any wrong word, then fix and regenerate.

## Step 5: Put the voice on the video

```bash
ffmpeg -i video.mp4 -i voiceover.mp3 -map 0:v -map 1:a -c:v copy -shortest final.mp4
```

Or use CapCut: add the voice, Hausa text overlays, and low-volume music (voice must stay clear on the price).

## Output format

1. Clean voiceover text, ready to paste
2. Word count and estimated seconds
3. Voice recommendation and the settings to try
4. The 5-line test sheet filled with the seller's real lines
5. Exact commands or steps for the chosen tool
6. A reminder to listen and ask a Hausa speaker to check

## Related skills

```bash
npx skills add asuttech/Hausa-Seller-Toolkit --skill hausa-brand-video-maker
```
