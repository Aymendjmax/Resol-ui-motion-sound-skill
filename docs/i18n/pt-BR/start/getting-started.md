# Primeiros passos

## 1. Requisitos
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `ffmpeg` e `ffprobe` no seu `PATH`

## 2. Teste o exemplo incluído (cerca de 10 segundos)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
Você recebe `result.mp4`, o anúncio mudo com o design de som, e um relatório de qualidade medido.

## 3. Sonorize seu próprio vídeo
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # depois OLHE as imagens: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # rascunho apenas com os tempos
# edite `events.json` de acordo com o que você vê; consulte references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` é ignorado pelo git.

## 4. Deixe uma IA fazer
Instale a pasta `resolui/` como skill (veja o README) e diga, por exemplo:

> *Adicione um som suave e premium a este vídeo, como girar uma engrenagem nova e perfeita.*

A IA segue este arquivo: entrevista → análise → folha de eventos → renderização → verificação → entrega.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
