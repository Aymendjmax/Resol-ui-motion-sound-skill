# 快速开始

## 1. 环境要求
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `PATH` 中需有 `ffmpeg` 和 `ffprobe`

## 2. 试运行自带示例（约 10 秒）
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
你会得到 `result.mp4`（加上音效设计的无声广告）以及一份实测质检报告。

## 3. 为你自己的视频配音
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # 然后查看图片: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # 仅含时间点的草稿
# 按实际画面修改 `events.json`，参见 references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` 已被 git 忽略。

## 4. 交给 AI 完成
将 `resolui/` 文件夹安装为技能（见 README），然后例如这样说：

> *给这个视频加上柔和、高级的声音，像转动一个崭新完美的齿轮。*

AI 遵循此文件：访谈 → 分析 → 事件表 → 渲染 → 验证 → 交付。

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
