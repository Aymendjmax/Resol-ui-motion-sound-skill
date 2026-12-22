# はじめに

## 1. 必要なもの
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `PATH` 上の `ffmpeg` と `ffprobe`

## 2. 同梱サンプルを試す（約10秒）
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
音を付けた広告 `result.mp4` と、実測した品質レポートが得られます。

## 3. 自分の動画に音を付ける
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # 次に画像を確認します: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # タイミングのみの下書き
# 実際に見えるものに合わせて `events.json` を編集します。参照： references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` は git の対象外です。

## 4. AI に任せる
`resolui/` フォルダーをスキルとして導入し（README 参照）、たとえばこう頼みます：

> *この動画に、新品の完璧な歯車を回すような柔らかく上質な音を付けて。*

AI は次のファイルに従います：ヒアリング → 解析 → イベント表 → レンダリング → 検証 → 納品。

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
