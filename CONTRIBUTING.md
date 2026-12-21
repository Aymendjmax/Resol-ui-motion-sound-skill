# Contributing to Resolui

Thanks for helping video sound as good as it looks. Good first contributions:

| Contribution | Where |
|---|---|
| New **identity palette** (e.g. `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + a row in `resolui/references/identity-recipes.md` |
| New **voice** (sound source) | `resolui/scripts/soundkit/voices.py` + dispatch in `render.py` + entry in `event-catalog.md` |
| A **worked example** (another silent video → events → result) | `examples/<name>/` (source, result, `events.json`, `sound_map.md`) — only media you own or may share |
| **Translation** | add a block in `tools/readme_strings.py`, run `python tools/build_readmes.py` |
| Interview questions / metaphors | `resolui/references/interview-question-bank.md` |
| Bug reports, timing/loudness issues | open an issue with the template |

## Setup
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

## Ground rules
1. **Everything stays procedural** — no samples, no third-party audio. Keep the repo license-clean.
2. **Soft by default.** New voices must have a ≥ 1 ms attack, be low-passed (< ~9 kHz) and stay quiet in the 4–12 kHz band.
3. **Measure.** Run `verify.py` on any example you change; paste the loudness / flags in the PR.
4. **Docs follow code.** Update `SKILL.md` / `event-catalog.md` when you add event types or fields.
5. **Never commit secrets** (tokens, keys). Never include private media.
6. Keep PRs focused; describe *what the video does* and *what the sound does* for new recipes.

By contributing you agree your work is released under the MIT license.
