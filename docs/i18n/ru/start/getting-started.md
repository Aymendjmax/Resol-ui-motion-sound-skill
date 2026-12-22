# Быстрый старт

## 1. Требования
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `ffmpeg` и `ffprobe` в `PATH`

## 2. Запустите встроенный пример (около 10 секунд)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
Вы получите `result.mp4` — немой ролик со звуковым дизайном — и измеренный отчёт о качестве.

## 3. Озвучьте своё видео
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # затем ПОСМОТРИТЕ на изображения: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # черновик только с таймингом
# отредактируйте `events.json` по тому, что реально видите; см. references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
Папка `work/` исключена из git.

## 4. Поручите это ИИ
Установите папку `resolui/` как навык (см. README) и скажите, например:

> *Добавь к этому видео мягкий премиальный звук, как поворот новой идеальной шестерёнки.*

ИИ следует этому файлу: интервью → анализ → лист событий → рендер → проверка → сдача.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
