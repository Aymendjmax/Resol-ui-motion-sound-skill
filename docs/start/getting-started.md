# Getting started

## 1. Requirements
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `ffmpeg` and `ffprobe` on your `PATH`

Either use the scripts straight out of the folder (`python resolui/scripts/render.py ...`), or install the
package: `pip install .` puts the same five tools on your `PATH` as `resolui-analyze`, `resolui-draft`,
`resolui-render`, `resolui-master` and `resolui-verify`.

## 2. Try the bundled example (≈ 10 seconds)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 --palette soft_gear \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
You get `result.mp4` — the silent ad with the Resolui sound design — plus a measured QA report.

## 3. Score your own video
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # then LOOK at ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # timing-only draft
# edit ../work/events.json to match what you actually see (see references/event-catalog.md)
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --palette glass_minimal --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` is git-ignored.

## 4. Let an AI do it
Install the `resolui/` folder as a skill (see the README) and say, for example:
*"Add soft, premium sound to this video — like turning a new, perfect gear."* The AI follows
[`resolui/SKILL.md`](../../resolui/SKILL.md): interview → analyze → event sheet → render → verify → deliver.
