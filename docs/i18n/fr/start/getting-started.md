# Démarrage

## 1. Prérequis
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `ffmpeg` et `ffprobe` dans votre `PATH`

## 2. Essayez l’exemple fourni (environ 10 secondes)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
Vous obtenez `result.mp4`, la publicité muette sonorisée, et un rapport qualité mesuré.

## 3. Sonorisez votre propre vidéo
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # puis REGARDEZ les images: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # brouillon avec le minutage seul
# modifiez `events.json` selon ce que vous voyez réellement ; voir references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` est ignoré par git.

## 4. Laissez une IA s’en charger
Installez le dossier `resolui/` comme compétence (voir README) et dites par exemple :

> *Ajoute un son doux et haut de gamme à cette vidéo, comme un engrenage neuf et parfait qui tourne.*

L’IA suit ce fichier : entretien → analyse → feuille d’événements → rendu → vérification → livraison.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
