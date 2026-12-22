# Erste Schritte

## 1. Voraussetzungen
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `ffmpeg` und `ffprobe` im `PATH`

## 2. Das mitgelieferte Beispiel testen (ca. 10 Sekunden)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
Du erhältst `result.mp4`, die stumme Werbung mit Sounddesign, plus einen gemessenen QA-Bericht.

## 3. Eigenes Video vertonen
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # dann die Bilder ANSEHEN: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # Entwurf nur mit Timing
# passe `events.json` an das an, was du wirklich siehst; siehe references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` wird von git ignoriert.

## 4. Eine KI erledigen lassen
Installiere den Ordner `resolui/` als Skill (siehe README) und sage zum Beispiel:

> *Gib diesem Video einen weichen, hochwertigen Klang, wie beim Drehen eines neuen, perfekten Zahnrads.*

Die KI folgt dieser Datei: Interview → Analyse → Ereignisliste → Rendern → Prüfen → Liefern.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
