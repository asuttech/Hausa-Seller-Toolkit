# Changelog

## 1.4.0 - 2026-12
- New `references/lipsync-path.md`: talking-presenter path. Make Hausa audio first, then use a lipsync/avatar model that takes audio (OmniHuman, Fabric, PixVerse Lipsync), instead of asking a video model to speak Hausa. Includes a test-first rule and consent and labelling rules.
- `hausa-brand-video-maker` points to it, and says to turn off built-in audio generation for Hausa videos.
- 4 new test prompts.

## 1.3.0 - 2026-12
- `hausa-voiceover-script`: ElevenLabs section rewritten from the official Eleven v4 and Best practices docs.
  - Corrected: Eleven v4 has no Style or Speed slider and no SSML, so `<break>` tags are not used.
  - Added: Stability and Similarity guidance, audio-tag rules, pronunciation fixes (respelling, hooked letters, IPA from a native speaker), voice cloning tips, accent behaviour, Enhance-button warning, language code `ha`, and a re-test reminder because v4 keeps changing.
- 4 new test prompts.

## 1.2.0 - 2026-12
- `hausa-voiceover-script`: ElevenLabs (Eleven v3 and v4) added as a voice option, with web-app steps, a 5-line Hausa test sheet, tag handling, voice-cloning and commercial-use cautions, an optional API snippet, and a troubleshooting list. Compared with Khaya and the seller's own voice.
- 4 new test prompts.

## 1.1.0 - 2026-12
- New `references/viral-craft.md`: first-3-seconds rules, one voice thread, pictures that prove, Hausa caption rules, sound, pacing, trust, formats for sellers, review checklist, post-and-learn log.
- New `references/reference-adaptation.md`: how to rebuild the structure of a video the seller likes without copying it.
- `hausa-brand-video-maker` now has a reference-video step, a self-review step, and rules against promising views and fake customers.
- 5 new test prompts.

## 1.0.0 - 2026-12
- First release: hausa-brand-video-maker, hausa-voiceover-script, hausa-whatsapp-status-writer, nigerian-ad-claims-checker, sallah-ramadan-campaign.
- Fixed from the original draft: 4-question limit, price placeholders, risky skincare claims removed, proverbs set to "unverified", video prompts completed (Veo, Sora, Kling), Hausa voiceover routed through separate TTS/recording.
