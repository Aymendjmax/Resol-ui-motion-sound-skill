# Primeros pasos

## 1. Requisitos
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `ffmpeg` y `ffprobe` en tu `PATH`

## 2. Prueba el ejemplo incluido (unos 10 segundos)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
Obtienes `result.mp4`, el anuncio mudo con el diseño sonoro, y un informe de calidad medido.

## 3. Pon sonido a tu propio video
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # luego MIRA las imágenes: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # borrador solo con tiempos
# edita `events.json` según lo que realmente ves; consulta references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` está excluido de git.

## 4. Deja que lo haga una IA
Instala la carpeta `resolui/` como skill (ver README) y di, por ejemplo:

> *Añade un sonido suave y premium a este video, como girar un engranaje nuevo y perfecto.*

La IA sigue este archivo: entrevista → análisis → hoja de eventos → render → verificación → entrega.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
