# ElevenLabs for Hausa voiceovers

> Source: ElevenLabs documentation pages "Eleven v4" and "Best practices", as of Dec 2026. ElevenLabs says v4 "is under active, continuous development" and its behaviour may shift, so **re-test every few months** and update this file.

## Which model

- Use **Eleven v4** (`eleven_v4`). ElevenLabs recommends it over Eleven v3 for almost every case. Hausa is in its supported-language list (`ha`, 90+ languages).
- **Eleven v4 Turbo** (`eleven_v4_turbo`) is built for real-time agents. Not needed for adverts.
- **Eleven v3** also lists Hausa. Try it if a v4 voice sounds wrong for your text.
- **Multilingual v2** has its own, shorter language list. Do not use it for Hausa.

Web app: https://elevenlabs.io/app/speech-synthesis/text-to-speech

## Settings in v4

- v4 has two voice settings: **Stability** and **Similarity**.
  - Stability: lower = more varied and expressive; higher = steadier and more repeatable.
  - Similarity: higher = closer to the reference voice, but can sound less natural.
- **There is no Style slider, no Speed slider, and no SSML in v4.** Do not use `<break>` tags.
- For adverts, start with **stability on the steadier side**, so prices and names come out the same every take. Lower it if the voice sounds flat.
- Control pace with the text: short sentences, commas, full stops, ellipses (...).

## Steps in the web app

1. Open Text to Speech, choose **Eleven v4**.
2. Choose a voice. Compare **3 voices** on the same test sheet (below). Prefer a voice whose natural accent suits Katsina or Kano.
3. Paste the clean voiceover text.
4. Generate **2-3 takes**, because results vary. Pick the best.
5. Fix bad sentences by regenerating only those lines.
6. Download the MP3 and join it to the video.

## Pauses, emphasis, tags (v4)

| Want | Do this | Do not |
|---|---|---|
| A pause | A full stop, comma, or ellipsis `...`; dashes for short pauses | `<break time="1s" />` (not supported in v4 or v3) |
| Emphasis | CAPITALS on one key word, used rarely | Capitals on whole sentences |
| Warm advert voice | One audio tag at the start, e.g. `[warm, friendly voice]` | A long list of tags |
| Laugh or whisper | `[laughs]`, `[whispers]` | Hausa director tags like `[murmushi]` |

Audio-tag rules from ElevenLabs:
- Tags are English words in square brackets. They are not Hausa.
- Tags that describe the **voice quality** work better than ones that could sound like a sound effect.
- Tags work best when the voice already does that delivery. Match the tag to the voice's character.
- Tags are not perfect. **The voice may speak a tag out loud.** Listen for this and remove the tag if so.
- The web app has an **Enhance** button that adds tags with an AI. For Hausa adverts, avoid it, or check the result line by line, because it can add tags you did not want.
- Never leave `[murmushi]`, `[jin dadi]`, `[kira]` in the text.

## Numbers and prices

Numbers, currency and symbols can be mispronounced (ElevenLabs lists this as a known problem). Write them as spoken Hausa words: "naira dari biyar", never "N500". See `numbers.md`.

## Fixing a wrongly pronounced word

Try in this order, one at a time:

1. **Respell it** the way it sounds. ElevenLabs suggests tricks like capital letters, dashes or apostrophes.
2. **Hooked letters:** try the word with and without ɓ ɗ ƙ ƴ.
3. **IPA (v4 only):** v4 understands IPA written between forward slashes inside double quotes, for example `"/…/"` placed in the text where the word goes. The IPA must come from a **Hausa speaker or linguist**. Do not guess it, and do not let an AI invent it. Results vary by voice, so test and keep the best take.
4. **Regenerate** the line 2-3 times and pick the best.
5. **Change the voice** or try Eleven v3.

## Your own voice (voice cloning)

- **Instant Voice Clone:** upload a short clean sample, about 1-2 minutes, of the seller speaking **Hausa**. v4 copies timbre, accent, loudness and delivery closely.
- Recording quality matters more in v4: quiet room, no echo, no music, one steady speaking style, no clipping. Background noise and flaws get copied too.
- **Same language keeps the accent.** A Katsina Hausa speaker's clone speaking Hausa should keep that accent.
- **Different language does not.** In v4, a voice from another language generating Hausa aims for fluent natural Hausa rather than carrying over its original accent. ElevenLabs says this is still being tuned, so test it.
- Clone **only your own voice**, or a voice you have clear written permission for. Never clone a celebrity, a politician or a neighbour without consent.
- **Voice Design** voices work with v4 but ElevenLabs says they may sound less good than on earlier models.
- Cloning may need a paid plan. Check pricing.

## Skits and two voices

For a skit format, v4 handles multi-voice dialogue (`Speaker 1:` / `Speaker 2:` lines, one voice each). Test this with Hausa before promising it to a seller.

## 5-line test sheet (run before the full script)

Replace the brackets with the seller's real lines.

1. A greeting line: `Sannu, ya kike?`
2. A price line: `[product], naira dari biyar kacal.`
3. A loan-word line: `Muna da delivery. Turo message yanzu.`
4. The hardest sentence in the script
5. The call to action

Check: Does it sound Hausa or foreign? Are the numbers right? Natural stress and tones? Accent suits Katsina or Kano? Any word dropped, changed, or a tag spoken aloud?

A Hausa speaker must listen to all 5 before you generate the full script.

## Commercial use and cost

- An advert is commercial use. **Check ElevenLabs' terms for your plan.** Do not assume a free account is allowed for paid adverts.
- In the web app, 1 character costs 1 credit (before multipliers). Keep scripts short, and regenerate single lines instead of the whole script.

## Optional: API

Only if you build a tool. Check ElevenLabs' current API docs for exact parameters. The language code for Hausa is `ha`.

```python
import os, requests

VOICE_ID = "YOUR_VOICE_ID"
url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"
headers = {"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": "application/json"}
body = {
    "text": open("voiceover.txt", encoding="utf-8").read(),
    "model_id": "eleven_v4",
    "language_code": "ha",
}
r = requests.post(url, headers=headers, json=body)
r.raise_for_status()
open("voiceover.mp3", "wb").write(r.content)
```

Never put the API key in the repo or in a script you share.

## If Hausa still sounds wrong

1. Try Eleven v3 instead of v4.
2. Try a different voice, ideally one with an African accent, or the seller's own cloned voice.
3. Shorten sentences and respell the problem words.
4. Compare with Khaya (`hau`) using the same test sheet.
5. Record the seller's real voice. A real voice beats an imperfect AI voice for trust.
