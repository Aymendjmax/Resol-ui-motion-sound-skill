
# Berkontribusi pada Resolui
Terima kasih telah membantu membuat suara video sebagus tampilannya. Kontribusi awal yang baik:

| Kontribusi | Lokasi |
|---|---|
| **Palet identitas** baru (mis. `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + satu baris di `resolui/references/identity-recipes.md` |
| **Suara** baru (sumber suara) | `resolui/scripts/soundkit/voices.py` + dispatch di `render.py` + entri di `event-catalog.md` |
| **Contoh lengkap** (video hening lainnya → peristiwa → hasil) | `examples/<name>/` (sumber, hasil, `events.json`, `sound_map.md`) — hanya media milik Anda atau yang boleh Anda bagikan |
| **Terjemahan** | tambahkan blok di `tools/readme_strings.py`, jalankan `python tools/build_readmes.py` |
| Pertanyaan wawancara / metafora | `resolui/references/interview-question-bank.md` |
| Laporan bug, masalah timing/tingkat kekerasan suara | buka issue menggunakan templat |
## Penyiapan
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# Aturan Dasar
1. **Semuanya tetap prosedural** — tanpa sampel, tanpa audio pihak ketiga. Pastikan repositori bebas masalah lisensi.
2. **Lembut secara default.** Suara baru harus memiliki attack ≥ 1 ms, dilewatkan melalui low-pass (< ~9 kHz), dan tetap pelan pada rentang 4–12 kHz.
3. **Ukur.** Jalankan `verify.py` pada setiap contoh yang Anda ubah; tempelkan informasi loudness / flags di PR.
4. **Dokumentasi mengikuti kode.** Perbarui `SKILL.md` / `event-catalog.md` saat Anda menambahkan jenis event atau field.
5. **Jangan pernah commit rahasia** (token, kunci). Jangan pernah menyertakan media privat.
6. Jaga agar PR tetap terfokus; jelaskan *apa yang dilakukan video* dan *apa yang dilakukan suara* untuk recipe baru.

Dengan berkontribusi, Anda menyetujui bahwa karya Anda dirilis di bawah lisensi MIT.