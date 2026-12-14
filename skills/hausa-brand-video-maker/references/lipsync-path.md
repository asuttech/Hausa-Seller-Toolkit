# Talking presenter with Hausa audio (lipsync path)

> Model names and inputs below come from a public inference.sh "ai-video-generation" skill page, as of Dec 2026. Models and prices change often. Check the current list before relying on this (`belt app list --category video` if you use that CLI).

## The idea

Do not ask a video model to *speak* Hausa. It cannot do that reliably. Instead:

1. Make the **Hausa audio first** (the seller's own voice, ElevenLabs or Khaya; see `hausa-voiceover-script`).
2. Give that audio to a **lipsync / avatar model** that takes audio as an input, so the mouth follows your audio.
3. Use that talking clip only where a face helps (hook and call to action). Cover the rest with silent B-roll while the same Hausa voice keeps playing.

## Models listed for this job

| Type | Model | Input | Note |
|---|---|---|---|
| Avatar | OmniHuman 1.5 | image + audio | multi-character |
| Avatar | OmniHuman 1.0 | image + audio | single character |
| Avatar | Fabric 1.0 | image + audio | a still image "talks" |
| Lipsync | PixVerse Lipsync | video + audio | works on an existing video. It can also use built-in text-to-speech, but **do not use built-in TTS for Hausa** unless you have checked it supports Hausa |
| Video with audio | Seedance 2.5, Veo 3.1 Fast, others | prompt (+ image) | generate **their own** audio. For Hausa, turn audio generation off |

## Steps

1. Write the script and the voiceover text (normal package, Steps 4-5 in `SKILL.md`).
2. Generate the Hausa audio and check it with a Hausa speaker. Do not lipsync bad audio.
3. Choose the face:
   - the **seller's or a staff member's own photo, with their clear consent**, or
   - an AI-generated character that is clearly not a real person.
4. Make short talking clips: **one clip per audio segment** (hook, call to action). Keep each clip within the model's limit; check it.
5. Run the lipsync model with the portrait (or video) and the audio file.
6. Watch it twice: mouth sync, face matches the real seller, no strange teeth or hands, audio clear.
7. Edit in CapCut: talking clip for the hook and CTA, silent product B-roll in the middle, Hausa captions, price overlay, low music.

## Test first

Lipsync models are mostly tested on a few big languages. Hausa sounds (ɓ, ɗ, ƙ, ts) may sync less well. Before promising a seller anything, run **one 8-second test** with the same audio on two models and compare.

## Rules

- Only use a face you have the right to use. Never make a real person (a celebrity, a politician, a customer, a neighbour) appear to say anything without their written permission.
- Never fake a testimonial or a "customer review" with a lipsync avatar. That breaks advertising honesty rules (see `nigerian-ad-claims-checker`).
- If the video looks like a real person, follow the platform's rules for labelling AI-generated content.
- Prefer the seller's real face and voice when they are willing. It builds more trust than an avatar.

## Running models from the command line (optional)

The inference.sh `belt` CLI runs many of these models. Inputs are shown as web URLs, so local files may need uploading first; check the CLI docs. Example shape (from the source page):

```bash
belt app run falai/fabric-1-0 --input '{"image": "https://face.jpg", "audio": "https://audio.mp3"}'
```

Before you install any CLI, read its install script and source. Do not run a script from the internet that you have not looked at. Paid models charge per run; check pricing and set a budget.

Companion skills (optional, from inference.sh): `npx skills add inference-sh/skills@ai-avatar-video` and `npx skills add inference-sh/skills@ai-video-generation`. Link to them; do not copy their text into this repo.
