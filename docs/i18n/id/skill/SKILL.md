---
name: resolui-motion-sound
description: Turn ANY silent (or badly-scored) UI / product / motion-graphics video into a soft, premium, perfectly-synced sound design - procedurally synthesized (no samples, no licensing). Use when the user has a video and wants sound effects / SFX / sound design / "make it feel soft, smooth, premium" / "add sounds to my ad / promo / UI animation / app demo / reel", in any language (Arabic triggers - "صوتيات", "مؤثرات صوتية", "ساوند ديزاين", "اعمل صوت للفيديو"). Includes an interview protocol to discover the sound the user imagines, a motion analyzer, an event-sheet renderer with 5 identity palettes, mastering and QA tools. Do NOT use for music composition, voice-over/TTS, or restoring noisy speech.
---

# Resolui · motion-sound — manual pengoperasian AI

Anda adalah desainer suara, bukan pemilih sampel. Semuanya disintesis oleh `scripts/soundkit`, dipandu oleh
**lembar peristiwa** (`events.json`): daftar baris "pada detik T, putar suara X pada level Y" yang Anda tulis setelah
*melihat videonya*. Hasil referensi ada di https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4 (input: https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4)
(iklan produk berdurasi 17 s; peta suara di `examples/clyro/sound_map.md`, lembar lengkap di `examples/clyro/events.json`).

> Kualitas bukan berasal dari synthesizer. Kualitas berasal dari (1) memahami merek dan metafora yang
> dibayangkan pengguna, (2) ketepatan waktu hingga tingkat frame, (3) pengendalian diri: serangan lembut, level rendah, satu nada tonal, ekor suara yang saling tumpang tindih.

Baca `references/craft.md` sebelum wawancara dan sekali lagi sebelum penyerahan (memahami klien, menyelesaikan suara).
Referensi lebih mendalam: `references/sources.md`, `references/interview-question-bank.md`, `references/identity-recipes.md`, `references/event-catalog.md`.

---------------------------------------------------------------------------------------------------

## 0. Penyiapan (sekali per lingkungan)

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
Bekerjalah di folder sementara (`work/`), jangan pernah di dalam `scripts/`. Hasil akhir harus disimpan di folder keluaran pengguna.

# 1. Gambaran sekilas tentang pipeline

| 
|---|------|------|--------|
| 0 | Wawancara (hanya hal yang belum diketahui) | tanyakan kepada pengguna | ringkas |
| 1 | Periksa video | `scripts/analyze_video.py` | analysis.json + contact sheets |
| 2 | LIHAT setiap lembar, lalu perbesar | lihat gambar, `--at t1,t2,...` | daftar adegan dengan waktu yang tepat |
| 3 | Tentukan identitas + metafora + palet | `palettes/*.json` | pilihan |
| 4 | Tulis peta suara (tabel) | Anda | tabel linimasa |
| 5 | Tulis `events.json` | Anda (opsional `draft_events.py`) | lembar peristiwa |
| 6 | Render | `scripts/render.py` | raw.wav |
| 7 | QA + perbaiki | `scripts/verify.py` | penanda, spektrogram |
| 8 | Master + mux | `scripts/master_mux.py` | final.wav + video.mp4 |
| 9 | Iterasi (kedalaman, lebih lembut, lebih cerah...) | edit lembar / palet | v2, v3 |

Jangan pernah melewatkan langkah 2 dan 7. Jangan pernah menyerahkan hasil render yang belum Anda ukur.

---------------------------------------------------------------------------------------------------

## 2. Langkah 0 — Wawancarai pengguna (langkah "seperti apa rasanya?")

Orang tidak dapat mendeskripsikan suara dengan kosakata audio; mereka mendeskripsikannya dengan **metafora** ("seperti memutar roda gigi baru yang sempurna, lembut dan ringan"). Satu kalimat itu sudah cukup untuk mendefinisikan keseluruhan karakter suara Clyro. Tugas Anda adalah mendapatkan kalimat itu jika pengguna belum memberikannya.

**Aturan**
1. Jika pengguna sudah memberikan metafora / kata sifat / referensi → JANGAN mewawancarai. Nyatakan kembali dalam satu baris, lalu lanjutkan.
2. Jika tidak, ajukan **maksimal 3 pertanyaan, dalam satu pesan**, dengan 2–4 opsi yang bisa diketuk untuk masing-masing pertanyaan (gunakan alat pilihan ganda dari host jika tersedia — misalnya `ask_user_input_v0` — jika tidak, gunakan daftar bernomor singkat). Tanyakan dalam bahasa pengguna.
3. Selalu sertakan opsi jawaban bebas ("atau deskripsikan dengan kata-kata Anda sendiri / suara yang Anda sukai").
4. Jangan pernah mengajukan pertanyaan teknis (LUFS, Hz, nada dasar). Anda yang memutuskan hal-hal itu.
5. Jangan pernah menanyakan hal yang bisa Anda lihat di video (warna, UI, tempo). Lihat dulu.

Sebelum bertanya, cari tahu apa saja yang tercantum di bagian 1 `references/craft.md` (esensi, emosi, estetika, peran, tujuan).

**3 pertanyaan inti** (bank lengkap + rumusan bahasa Arab: `references/interview-question-bank.md`)
1. *Perasaan* — "Jika suara itu adalah benda fisik, benda apakah itu?" → kaca / roda gigi kayu / air / kertas / logam-teknologi / permen-pop.
2. *Energi & kepadatan* — tenang & jarang / halus & mengalir / hidup & kaya.
3. *Kedalaman* — hanya ringan & lapang / tambahkan kehangatan & kekuatan frekuensi rendah / dalam & sinematik.

Opsi ke-4 (hanya jika relevan): platform & tempat suara diputar (speaker ponsel, reels, hero situs web, layar acara) dan
apakah ada sulih suara/musik yang harus berdampingan.

**Terjemahkan jawaban** dengan tabel ini, lalu tulis brief dalam satu paragraf kepada pengguna
("Deten roda gigi kayu yang lembut, lonceng kaca, D mayor, lapisan rendah yang hangat, ~-16.5 LUFS — lanjut?") hanya jika pilihannya ambigu.

| Jawaban | Palet | Penyesuaian |
|--------|---------|--------|
| roda gigi lembut / kayu / mekanis-namun-lembut | `soft_gear` | bawaan |
| kaca / air / lapang / mirip Apple | `glass_minimal` | lebih banyak lonceng, gema panjang |
| permen / memantul / menyenangkan / anak-anak | `playful_pop` | naikkan nada, gema pendek |
| mewah / sinematik / serius / gelap | `premium_dark` | rendah, gema panjang, kedalaman kuat |
| presisi / perangkat keras / alat pengembang / digital | `mechanical_tech` | ketukan taktil, ruang kering |
| "lebih lembut" | `main_gain_db -3`, `master.lp` ↓ | lebih sedikit kejadian |
| "lebih dalam / lebih hangat" | `depth_gain_db +2`, tambahkan kejadian kedalaman | jangan pernah di bawah ~90 Hz |
| "lebih premium" | lebih sedikit kejadian, gema lebih panjang, naikkan nada -2..-5 | |

---------------------------------------------------------------------------------------------------

## 3. Langkah 1–2 — Periksa dan pahami video

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
Output: durasi, fps, ukuran, apakah file memiliki audio (audio akan **diganti** — nyatakan demikian), daftar **puncak gerakan**
(`{t, energy}`; akurat per frame, grid 30 fps) dan lembar kontak `sheet_N.png` (masing-masing 12 frame, diberi cap waktu, default 2 fps).

**Anda harus melihat setiap lembar** dan mencatat, secara berurutan: apa yang muncul, bergerak, berubah, menghilang — dan *kapan*.
Lalu perbesar bagian yang memerlukan ketepatan waktu (mengetik, klik, potongan) dengan 10 frame di sekitar momen tersebut:

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```

**Membaca energi gerak** (nilai dari iklan Clyro, 1276×718):
- `> 25` potongan tegas / transisi layar penuh (mis. 37, 106) → whoosh *ke dalamnya* + impact lembut saat tiba.
- `5–25` sebuah elemen mendarat / status UI berubah (klik, snap, objek adegan muncul) → pop/detent + chord.
- `1.5–5` penyesuaian kecil, pergantian teks, slide → tick ringan atau tanpa suara.
- `~1–4` berkelanjutan selama beberapa saat → mengetik, penghitung, atau menggulir → tick / ratchet (lihat tata bahasa di bawah).
Puncak menandai *puncak gerakan*; bunyi hit biasanya terdengar saat **tiba**, yaitu pada puncak atau 1–3 frame setelahnya.
Cross-dissolve yang buram menyamarkan waktu sebenarnya — verifikasi dengan montage pembesaran.

**Ekstraksi identitas (catat ini sebelum memilih suara):**
- Merek: nama, produk, janji (baca teks di layar), maskot/karakter logo.
- Palet: warna dominan (krem + biru elektrik → bersih/ramah/modern), kontras, gradien.
- Tipografi: geometris membulat = lembut; rapat/tajam = teknologi/editorial; serif = mewah/editorial.
- Bahasa gerak: easing (ease halus → whoosh lembut), bounce/overshoot (→ pop/plink), blur (→ ringan), potongan tegas (→ impact).
- Tempo: jumlah potongan per detik → kepadatan peristiwa. Cepat = lebih sedikit lapisan per peristiwa; lambat = biarkan ekor suara berkembang.
- Audiens & kanal: SaaS B2B, konsumen, anak-anak, mewah, alat developer; speaker ponsel vs. bioskop.

# 4. Langkah 3–4 — Tata bahasa desain suara (gambar → suara)

Pilih SATU kunci nada untuk setiap video (bawaan: pentatonik D mayor: D E F
Transposisi dilakukan melalui palet (`transpose` dalam semiton).

| Yang terjadi pada gambar | Suara | Catatan |
|----------------------|-------|-------|
| Video dimulai, teks memudar masuk | embusan lembut `whoosh` + satu `bell` rendah (tonik) | -34 / -23 dB |
| Sebuah kata/pil/elemen muncul | `pop` + `detent` (nada yang sama), kilau `bell` kecil bernada tinggi | nada menaiki tangga nada sepanjang video |
| Maskot / ikon logo muncul | `pop` + `bell` + kilau dengan nada 4/5 lebih tinggi | |
| Perbesaran menembus / sapuan layar penuh | `whoosh` (menanjak, puncak ≈ 80 %) berakhir tepat pada potongan, akor `reverse:true` *berakhir* tepat pada potongan, `thump` + `detent` TEPAT pada potongan, mekarnya `chord` segera sesudahnya | transisi 3 bagian |
| Mengetik | `typed` (kata) atau `text_burst` (kalimat): ketukan tombol lembut + detent "pengunci" yang menanjak dan lonceng pada huruf terakhir | naik satu langkah nada per kata → "pengindeksan roda gigi ke atas" |
| Guliran daftar/kata | `whoosh` singkat (≈0.3 d, 1.5→3.5 kHz) 100 ms sebelum pergantian | -35 dB |
| Banyak item kecil bermunculan (ikon, ubin) | rangkaian `plink` yang menaiki tangga nada, disebar ke kiri/kanan sesuai posisi di layar | N item = N bunyi plink ("tujuh aplikasi" → 7) |
| Kursor bergerak | `whoosh`/`gliss` pelan yang diarahkan mengikuti jalur; `detent` saat mengeklik; `detent` lebih rendah saat meraih; `detent`+`chord` saat melepas | |
| Progres / penghitung 0→100 % | `progress` (ratchet yang makin cepat mengikuti kurva persentase sebenarnya), diakhiri 2 lonceng menanjak | gunakan titik `[t, pct]` yang sebenarnya |
| Logo terungkap | `ratchet_decel` (klik yang melambat) → detent `LOCK` tepat saat logo terungkap + `chord` hangat (add9) + kilau | senggakan merek |
| Cara lama / negatif / "sebelum" | register lebih rendah, lebih kering, `paper`, `tock` sebagai pengganti lonceng | kontras membuat solusi terasa lebih cerah |
| Kartu penutup / kredit | satu `pop` + `bell` kecil, tanpa suara lain | |

**Aturan kepadatan:** 1 peristiwa utama untuk setiap perubahan yang *bermakna*, bukan untuk setiap piksel. Jika dua hal terjadi dalam 80 ms, berikan suara pada yang lebih keras dan jadikan yang lain bunyi ketukan pelan. Keheningan adalah elemen desain — sisakan 0.3–0.8 s hanya dengan ekor suara setelah bunyi keras.

**Lapisan kedalaman** (`"layer":"depth"`): `tock`/`bloom`/`pulses` rendah yang hangat (≥ 90 Hz) di bawah bunyi-bunyi penting. Lapisan inilah
yang membuat suara yang sama terasa "dalam", bukan "seperti mainan". Tambahkan pada v2 atau kapan pun pengguna meminta kedalaman/isi.

## 5. Langkah 5 — Menulis `events.json`

Skeleton: `{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`.
Salin `examples/clyro/events.json` dan edit — ini menampilkan setiap jenis event yang digunakan. Draf minimal berdasarkan puncak gerakan:
`python scripts/draft_events.py work/analysis/analysis.json --out work/events.json` (hanya pengaturan waktu; **Anda** kemudian harus
menulis ulang setiap event agar sesuai dengan yang Anda lihat — draf tidak dapat mengetahui perbedaan klik dan potongan).

Kolom umum: `t` (detik), `fx`, `db`, `pan` (-1..1 atau sapuan `[from,to]`), `rv`/`rs` (send reverb panjang/pendek 0..1),
`layer` (`main`/`depth`), `reverse` (lalu `t` = waktu AKHIR), `skip`, `_c` (komentar).
Daftar lengkap dengan parameter dan rentang level → `references/event-catalog.md`.

**Peta level (db sebelum mastering; kemudian dinaikkan ke LUFS target):**
gemerlap -36..-30 · ketukan kunci -29..-24 · detent -29..-18 · letupan -27..-19 · lonceng -34..-22 · akor -29..-22 ·
desiran -36..-17 (transisi besar -18) · dentuman -25..-17 · tock kedalaman -37..-25 · lapisan pad `pad_db` -23.
Momen terbesar (transisi, awan tertelan, logo terkunci) sekitar **6–10 dB lebih keras daripada** ketukan, bukan 20.

**Lapisan pad** (`pad.chords` + `pad.level`): 3–4 nada berkelanjutan yang berubah warna di setiap bagian (mis. Dadd9 → Bm7 untuk
"cara lama" → Gadd9 → kembali ke Dadd9 untuk logo). Titik `gate` melakukan crossfade akor; `level` mengembang mengikuti cerita
(puncaknya pada transisi dan logo, rendah selama jeda). Inilah perekat yang membuat semuanya terasa "bertumpuk".

## 6. Langkah 6–8 — Render, QA, master

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav --palette soft_gear   # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` mengukur LUFS terintegrasi, menerapkan gain ke `master.lufs` pada palet (teruskan `--palette <name>`;
tanpanya targetnya **-16.5 LUFS**), limiter yang aman terhadap true peak pada `master.limit` di palet (-1.5 dBFS), menulis WAV 24-bit/48 kHz, dan memultipleks AAC 256k sambil **menyalin aliran video**. `--lufs` mengganti target.
Gunakan `--lufs -14` hanya jika pengguna ingin suaranya lebih keras untuk platform sosial (konvensi, bukan aturan).

**Daftar periksa QA (verify.py mencetak tanda; juga LIHAT `qa.png`):**
- loudness dalam rentang ±1 LU dari target; true-peak ≤ -1.5 dBFS; LRA ≤ ~8 LU.
- keseimbangan pita: 80–300 Hz sekitar -5 dB, 300–1k -4, 1–4k -7, 4–12k ≤ -18 (lembut!). Jika 4–12k > -12, suaranya akan terasa tajam.
- hampir tidak ada apa pun di bawah 80 Hz (ponsel tidak dapat memutarnya; itu hanya menghabiskan headroom).
- hentakan keras ≤ ~10 dB di atas level tick rata-rata (tidak ada satu momen pun yang "menonjol").
- offset audio-vs-gerakan sebagian besar dalam rentang ±50 ms. Pengecualian yang disengaja: bunyi "lock" yang ditempatkan setelah mengetik.
- 0.9 s terakhir memudar hingga hening dengan mulus (dilakukan secara otomatis).
Lalu jalankan tinjauan mandiri di bagian 3 `references/craft.md`.

Perbaiki dengan mengedit lembar (level, timing) atau palet, render ulang, verifikasi ulang. Render penuh memerlukan ~3 s, jadi lakukan iterasi sesuka hati.

**Pelajaran yang dipetik (jangan ulangi kesalahan ini):**
1. Reverb dapat diam-diam menjadi lebih keras daripada suara kering (render Clyro pertama: wet −20 dB RMS vs dry −33 dB → keruh, keras).
   Pertahankan `long_wet ≈ 1.0`, `short_wet ≈ 0.75` dan periksa spektrogram; ekornya seharusnya terasa, bukan terdengar seperti guyuran suara.
2. Tumpukan 7 bunyi plink bernada tinggi + akor + reverb menghasilkan satu lonjakan keras (+9 dB). Saat banyak peristiwa berkelompok, turunkan masing-masing sebesar 3 dB.
3. Pad terlalu pelan = tidak berguna (−47 dBFS); pada `pad_db -23`, pad menyatukan suara tanpa terdengar sebagai musik.
4. Limiter adalah jaring pengaman: jika `verify` menunjukkan limiter bekerja > 2 dB, turunkan peristiwa yang paling keras.
5. Bunyi plink pada register tinggi terasa lebih keras daripada hasil pengukurannya — pertahankan ≤ -26 dB.

# 7. Langkah 9 — Kosakata iterasi (apa yang dikatakan pengguna → apa yang Anda ubah)

| Pengguna mengatakan | Lakukan |
|-----------|----|
| "lebih lembut / lebih tenang" | `main_gain_db -2..-3`, hapus 20 % bunyi tik, `master.lp` 12–13 kHz |
| "kurangi nada tinggi / kurangi kilau / kurangi kesan kekanak-kanakan" | transposisi −2..−5, `bright` 0.7, hapus bunyi gemerlap |
| "lebih dalam / lebih berisi / lebih hangat" | tambahkan peristiwa lapisan kedalaman (lihat Clyro `layer:"depth"`), `depth_gain_db +2` |
| "lebih premium / sinematik" | `long_rt` lebih panjang, lebih sedikit peristiwa, bloom lebih besar pada momen penting, `premium_dark` |
| "lebih detail / lebih kaya" | tambahkan bunyi tik utama pada setiap kemunculan teks, bunyi plink pada setiap item, lapisan bunyi gemerlap kedua |
| "lebih mekanis / taktil" | `mechanical_tech`, `wood` ↑ |
| "terlalu keras / terlalu pelan" | `--lufs`; jangan pernah memperbaikinya dengan menaikkan volume masing-masing peristiwa melebihi aturan QA |
| "momen ini terasa tidak pas" | perbesar montase pada waktu tersebut, pindahkan peristiwa itu, render ulang |
Simpan setiap versi sebagai `vN` (simpan file lama) dan beri tahu pengguna dengan tepat apa yang berubah serta tingkat kekerasan suara yang diukur.

## 8. Kasus tepi

- **Video sudah memiliki audio:** ganti audio tersebut (langkah mux melakukannya), beri tahu pengguna. Jika video berisi **sulih suara**, minta trek VO yang bersih; campurkan VO di atasnya dan turunkan SFX −4 dB, sebisa mungkin hindari SFX di rentang 1–4 kHz (atau lakukan ducking). Jika ada musik yang ingin dipertahankan, minta stem-nya; jangan menebak.
- **Video panjang (> 60 s):** analisis dengan `--sheet-fps` yang lebih rendah (0.5–1), kerjakan bagian demi bagian, pertahankan SATU kunci, variasikan pad untuk setiap bagian, dan gunakan kembali suara yang sama untuk aksi berulang yang sama (setiap klik harus terdengar seperti klik). Durasi tidak memakan memori (proses gerakan mengalirkan frame, hanya beberapa puluh MB berapa pun durasinya); `--sheet-fps` yang menentukan berapa banyak contact sheet yang harus Anda lihat.
- **Vertikal / media sosial (9:16):** potongan lebih rapat → lebih sedikit lapisan per kejadian; target -14..-16 LUFS; pastikan 0.5 s pertama penuh kejadian (hook).
- **Tanpa UI, cuplikan sinematik/produk:** gunakan `whoosh`+`thump`+`chord` dan `premium_dark`; hindari key-tick.
- **Potongan sangat cepat (> 3/s):** hanya potongan terkuat yang mendapat suara transisi; sisanya mendapat bunyi klik pelan atau hening.
- **Video berulang:** atur `"end_fade": false` di `meta` (tanpa fade-out), akhiri pad pada akor yang sama dengan awalnya, dan pastikan 0.3 s terakhir bebas dari hit.
- **Pengguna menginginkan kunci/suasana hati yang berbeda:** ubah `transpose` di palet, jangan mengedit setiap not secara manual.
- **Palet kustom:** salin file di `palettes/`, ubah bidang-bidangnya (dijelaskan di `references/identity-recipes.md`), teruskan jalurnya ke `--palette`.

## 9. Apa yang harus disampaikan kepada pengguna di akhir (singkat saja, dalam bahasa mereka)
1. Identitas yang Anda pahami (1 baris) dan metafora suara yang Anda bangun (1 baris).
2. 3–5 momen utama dan seperti apa bunyinya.
3. Fakta yang diukur: kelantangan, puncak, hal yang sengaja Anda hindari (<90 Hz).
4. File yang diserahkan (video dengan suara + WAV) dan tawaran untuk melakukan satu penyesuaian spesifik berikutnya.
Jangan mengklaim bahwa Anda "mendengarkan". Anda memverifikasi melalui pengukuran dan analisis timing — katakan demikian jika ditanya.

## 10. Keselamatan & lisensi
Semua suara dihasilkan dari matematika (tanpa sampel) — tidak ada lisensi pihak ketiga yang perlu dilacak. Jangan sematkan klaim merek pengguna
dalam nama suara. Jangan pernah menulis token/kredensial ke dalam event, palet, atau dokumen.
