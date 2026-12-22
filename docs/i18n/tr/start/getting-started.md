# Başlarken

## 1. Gereksinimler
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `PATH` içinde `ffmpeg` ve `ffprobe`

## 2. Hazır örneği deneyin (yaklaşık 10 saniye)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
Ses tasarımı eklenmiş `result.mp4` ve ölçülmüş bir kalite raporu alırsınız.

## 3. Kendi videonuzu seslendirin
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # ardından görsellere BAKIN: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # yalnızca zamanlama taslağı
# `events.json` dosyasını gördüklerinize göre düzenleyin; bkz. references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` git tarafından yok sayılır.

## 4. İşi yapay zekaya bırakın
`resolui/` klasörünü beceri olarak kurun (README’ye bakın) ve örneğin şöyle deyin:

> *Bu videoya yeni, kusursuz bir dişliyi çevirir gibi yumuşak ve kaliteli bir ses ekle.*

Yapay zeka şu dosyayı izler: görüşme → analiz → olay listesi → render → doğrulama → teslim.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
