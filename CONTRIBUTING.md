# Contributing

## Most needed: Hausa review
Open `skills/hausa-brand-video-maker/references/` and check `hooks.md`, `proverbs.md`, `dialect-guide.md` and `product-templates.md`, plus `skills/hausa-voiceover-script/references/numbers.md`. Open an issue (use the "Wrong Hausa" template) or a pull request. Tell us your city.

## Skill format
Each skill is `skills/<name>/SKILL.md` with frontmatter `name` (equal to the folder name, lowercase, hyphens) and `description` (what it does and when to trigger, max 1024 characters). Put long material in `references/`.

## Before you open a pull request
```bash
python3 scripts/validate.py
```
Then run 3 prompts from `tests/test-prompts.md` and check the output.

## Updating (most to least often)
1. Video-model facts in `references/video-prompts.md` and `platform-specs.md`
2. Seasonal content
3. Hooks and examples
4. Dialect notes and product templates
5. Proverbs (only with native confirmation)
6. Claims rules (check NAFDAC and ARCON; keep `last_updated`)

Bump the version in `CHANGELOG.md`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and the SKILL.md you changed.
