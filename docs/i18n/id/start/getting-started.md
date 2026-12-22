# Memulai

## 1. Kebutuhan
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `ffmpeg` dan `ffprobe` di `PATH` Anda

## 2. Coba contoh bawaan (sekitar 10 detik)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
Anda mendapat `result.mp4`, iklan bisu dengan desain suara, beserta laporan kualitas terukur.

## 3. Beri suara pada video Anda
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # lalu LIHAT gambarnya: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # draf berisi waktu saja
# sunting `events.json` sesuai yang benar-benar Anda lihat; lihat references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` diabaikan oleh git.

## 4. Serahkan pada AI
Pasang folder `resolui/` sebagai skill (lihat README) lalu katakan, misalnya:

> *Tambahkan suara lembut dan premium pada video ini, seperti memutar roda gigi baru yang sempurna.*

AI mengikuti berkas ini: wawancara → analisis → lembar peristiwa → render → verifikasi → serahkan.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
