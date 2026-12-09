# AI video prompts (Veo, Sora, Kling)

> Models and limits change every few months. Facts below are as of Dec 2026. Re-check before updating the skill.

## The big decision

None of Veo 3.1, Sora 2 or Kling officially supports Hausa speech. So:
1. Generate the video **with no spoken dialogue** (ambient sound only).
2. Add the Hausa voiceover separately: record a human voice, or use TTS (Khaya `hau`).
3. Add Hausa text overlays in CapCut, not in the AI model.

Prompts are written in **English** (Veo prompts are officially English-only).

## Clip lengths

| Model | Clip length | How to cover 30 s |
|---|---|---|
| Veo 3.1 / Flow | 4, 6 or 8 s | 4 clips, e.g. 8 + 8 + 6 + 8 |
| Sora 2 | 4, 8, 12, 16 or 20 s | 2 clips, e.g. 16 + 12 |
| Kling | 3 to 30 s | 1 clip of 30 s, or 3 x 10 s |

## Best practice

- Use **image-to-video** with the seller's real product photo, so the product looks like the real one.
- Reuse one **character block** and one **setting block** in every clip so the person and place stay consistent.
- One camera move per shot. Vertical 9:16.
- Say "no text, no logos, no subtitles in the video".
- Respectful, modest clothing for women; no religious symbols used as props.

## Reusable blocks (edit the brackets)

**Character block:** `A friendly Hausa woman in her late 20s wearing a modest colourful hijab and abaya, warm natural smile, natural skin tones`

**Setting block:** `[a bright home kitchen in Katsina / a busy colourful market stall in Kano / a tidy shop front in Kaduna], warm daylight, authentic Northern Nigerian everyday life`

**Style block:** `vertical 9:16, handheld smartphone look, shallow depth of field, warm natural colours, realistic, no text, no logos, no subtitles, no speech, soft ambient market sound`

## Prompt template (all three models)

```
[Character block] [action with the product, e.g. pours cold red zobo into a glass and smiles at the camera].
Setting: [Setting block].
Camera: [one move: slow push-in / handheld close-up / slow pan].
Product: [exact product look: tall glass bottle of deep red zobo with ice, matches the reference photo].
Style: [Style block].
Duration: [model-specific].
```

## Shot list for a 30 s ad (map to the script)

| Shot | Time | Shows | Script part |
|---|---|---|---|
| 1 | 0-3 s | Close-up of the product with a striking detail (ice, steam, fabric movement) | Hook |
| 2 | 3-8 s | Person looks tired / thirsty / unsure (the "problem") | Problem |
| 3 | 8-18 s | Product hero shots, person enjoying it | Product |
| 4 | 18-23 s | Shop / stall / delivery rider; place visible | Price + place |
| 5 | 23-30 s | Person smiles to camera, product in hand | Call to action |

## Veo 3.1 / Flow
Send each shot (or two merged shots) as its own clip, 8 s max. Add "no dialogue, ambient sound only". Start from the product photo as the first frame.

## Sora 2
Describe the 30 s as two 12-16 s sequences ("Shot A... then cut to Shot B..."). Add "no spoken dialogue".

## Kling
One continuous 30 s prompt with the shot list in order, or three 10 s clips. Kling accepts non-English prompts but English is safer. Keep dialogue off; do not rely on its lip-sync for Hausa.

## After generating
1. Assemble in CapCut or similar: clips, then voiceover, then Hausa text overlays, then music (low volume).
2. Merge voiceover with ffmpeg if needed:
   `ffmpeg -i video.mp4 -i voiceover.mp3 -map 0:v -map 1:a -c:v copy -shortest final.mp4`
