# Hausa Seller Skills

Agent skills that help small sellers in Northern Nigeria (Katsina, Kano, Kaduna, Sokoto) make **Hausa video adverts, captions, voiceovers and seasonal campaigns**, and avoid risky advert claims. Works with Claude, Claude Code and any agent that reads `SKILL.md` skills.

| Skill | What it does |
|---|---|
| `hausa-brand-video-maker` | Hausa script, English meaning, voiceover text, shot list, Veo / Sora / Kling prompts, caption |
| `hausa-voiceover-script` | Clean voiceover text, prices in words, Hausa audio via Khaya TTS (`hau`) or your own voice |
| `hausa-whatsapp-status-writer` | 3 short Hausa captions or status texts |
| `sallah-ramadan-campaign` | Day-by-day seasonal posting plan (never hardcodes dates) |
| `nigerian-ad-claims-checker` | Flags risky NAFDAC / ARCON claims and rewrites safely |

## Install

Replace `asuttech` with the GitHub account that hosts this repo.

**Any agent (skills CLI):**
```bash
npx skills add asuttech/hausa-seller-Toolkit
# one skill only:
npx skills add asuttech/hausa-seller-Toolkit --skill hausa-brand-video-maker

npx skills add asuttech/Hausa-Seller-Toolkit@hausa-brand-video-maker

npx skills add https://github.com/asuttech/Hausa-Seller-Toolkit --skill hausa-brand-video-maker
```

**Claude Code plugin:**
```
/plugin marketplace add asuttech/hausa-seller-Toolkit
/plugin install hausa-seller-toolkit@hausa-seller-toolkit
```

**claude.ai upload:** run `./build_skill_packages.sh`, then upload each file from `dist/` under Customize > Skills. (Menu names change; check Claude's help centre.)

**Manual:** copy a folder from `skills/` into `~/.claude/skills/`.

## Example

> "I sell zobo in Katsina, N500, I deliver. Make a WhatsApp status video."

You get: Hausa script, English meaning, voiceover text, shot list, AI video prompts, caption. See [`examples/zobo-katsina.md`](skills/hausa-brand-video-maker/examples/zobo-katsina.md).

## How the Hausa voice works

Video models (Veo, Sora, Kling) do not officially support Hausa speech. These skills generate the video **silently**, then add Hausa audio from your own voice or from [Khaya AI](https://khaya.ai) text-to-speech (`npx skills add Khaya-AI/khaya-claude-skills`, needs a Khaya API key).

## Honest limits

- **The Hausa is a draft until native speakers review it.** Hooks and dialect notes are marked DRAFT; proverbs are all `unverified` and are off by default. Please help: see [CONTRIBUTING.md](CONTRIBUTING.md).
- AI Hausa can be wrong. Every output includes an English meaning, and users are told to have a Hausa speaker check before posting.
- The claims checker is a checklist, not legal advice. Confirm with NAFDAC and ARCON.
- Video-model facts are as of Dec 2026 and change often.

## Develop

```bash
python3 scripts/validate.py        # check names, JSON, references
./build_skill_packages.sh          # build dist/*.skill
npx skills add . --list            # check the skills CLI sees every skill
```

## License

MIT, see [LICENSE](LICENSE). Reviewers are credited in [REVIEWERS.md](REVIEWERS.md).
