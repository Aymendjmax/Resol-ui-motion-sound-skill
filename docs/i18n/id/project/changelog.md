
# Catatan Perubahan
Semua perubahan penting pada proyek ini didokumentasikan di sini. Format: [Keep a Changelog](https://keepachangelog.com/), versi mengikuti [SemVer](https://semver.org/).
## Belum dirilis
- Skill: baru `references/craft.md` (pemahaman klien, penyelesaian) dan `references/sources.md`; panduan teori bahasa Arab dipindahkan ke `docs/guides/`.
- Dokumen dikelompokkan berdasarkan jenis (`start/`, `guides/`, `project/`), dengan satu folder per bahasa di bawah `docs/i18n/`; panduan memulai diterjemahkan ke semua bahasa.
- Situs web dibangun ulang sebagai halaman statis prarender: tampilan awal lebih cepat, latar belakang adaptif terhadap guliran tanpa filter buram, pemutar sebelum/sesudah yang mulus, sidebar dokumen yang dikelompokkan, kode yang disorot.
- `analyze_video.py`: tahap pemrosesan gerakan mengalirkan frame dari `ffmpeg` alih-alih menyangga klip, sehingga penggunaan memori puncak
  tetap konstan (~220 MB) berapa pun durasinya: klip berdurasi 2 menit sebelumnya dihentikan karena kehabisan memori. Video yang tidak dapat dibaca oleh `ffprobe` kini
  dihentikan dengan pesan yang jelas, bukan `KeyError`.
## [1.0.0] — 2026-12-21
### Ditambahkan
- Brand **Resolui**: logo (terang/gelap, SVG + PNG, teks berkerangka), simbol, ikon aplikasi, pratinjau sosial, lembar merek.
- Repositori disusun ulang agar berpusat pada folder skill yang dapat diinstal `resolui/` (`SKILL.md`, `references/`, `palettes/`, `scripts/`).
- README multibahasa (13 bahasa) dihasilkan dari satu templat (`tools/build_readmes.py`).
- Contoh: video sumber tanpa suara + hasil dengan suara + peta suara + lembar peristiwa + skrip asli.
- Tulisan "Cara contoh ini dibuat" (Inggris, Arab), panduan memulai, arsitektur, panduan merek.
- Uji asap dan CI GitHub Actions; templat issue/PR; dokumen kontribusi, keamanan, dan perilaku.
### Mesin (dari prototipe pra-rilis)
- Renderer lembar event dengan 5 palet identitas, lapisan kedalaman, alas pad, generator (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`).
- Alat: `analyze_video`, `draft_events`, `render`, `master_mux` (LUFS + limiter + mux), `verify` (spektrum, offset sinkronisasi, flag).