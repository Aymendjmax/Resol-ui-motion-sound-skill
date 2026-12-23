<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="300">
</picture>

# Bagaimana contoh tersebut dibuat

**Dari panduan teori 63 KB dan iklan 17 detik tanpa suara hingga skill AI yang dapat digunakan kembali — ringkasan sesi kerja nyata.**

[← Kembali ke README](../README.md) · [العربية](../../ar/guides/how-we-built-it.md)
</div>

---

## Hasil dalam angka

| | |
|---|---|
| Sumber | 17.48 s · 1276×718 · iklan produk 30 fps, tanpa audio yang berguna ([`source_silent.mp4`](../../../../examples/clyro/source_silent.mp4)) |
| Hasil | [`result_v2_with_sound.mp4`](../../../../examples/clyro/result_v2_with_sound.mp4) — stream video disalin tanpa perubahan, audio baru |
| Peristiwa | 110 peristiwa suara (≈ 75 lapisan utama + 35 lapisan kedalaman), satu nada kunci, satu lapisan pad |
| Kenyaringan | −16.5 LUFS terintegrasi · LRA ≈ 6 LU · true-peak −1.7 dBFS |
| Sinkronisasi | transien audio jatuh dalam rentang ±50 ms dari puncak gerakan yang diukur (penguncian setelah mengetik sengaja dibuat lebih lambat) |
| Waktu render | ≈ 3 detik pada CPU laptop |

## Perjalanan dalam tujuh langkah

### 1 · Mulai dari teori, bukan preset
Sesi dimulai dengan panduan desain suara yang panjang ([`sound-design-guide-ar.md`](sound-design-guide-ar.md))
dan satu instruksi: *pahami idenya, lalu teliti lebih lanjut hal-hal yang dibahas panduan ini.* Riset tambahan menghasilkan
tiga hal yang membentuk semua hal selanjutnya: prinsip **"rancang suara berdasarkan gerakan"** dari ceramah *Designing Sound*
Apple (jarang, lembut, terkait dengan interaksi), **pengaturan waktu audio berbasis frame** seperti yang dilakukan Remotion, dan **praktik tingkat kenyaringan** untuk
video pendek (−14…−16 LUFS, true-peak ≤ −1 dBFS; sebuah konvensi, bukan aturan).

### 2 · Pahami metaforanya, bukan spesifikasinya
Pengguna tidak menjelaskan frekuensi. Intinya, mereka mengatakan: *pahami dulu mereknya, lalu buat suara bergaya 2026 yang sangat lembut dan nyaman — halus, saling bertumpang tindih, "seolah-olah Anda sedang memutar roda gigi baru yang sempurna secara mekanis, dengan suara ringan dan lembut."*
Kalimat tunggal itu menjadi arahan desain dan asal mula **langkah wawancara** dalam skill: orang mendeskripsikan suara melalui *benda dan perasaan*, jadi AI harus menanyakan bendanya.

### 3 · Baca video seperti membaca partitur
Tanpa mendengar apa pun, AI menyusun "skor" visual:
1. lembar kontak setiap 0.5 s untuk memahami ceritanya (toko yang membangun dirinya sendiri → "hire a developer" → "seven apps" → prompt → transfer → logo);
2. **energi gerak per bingkai** untuk menemukan momen yang tepat (potongan keras ~100, elemen yang mendarat ~10, pergantian teks ~3);
3. montase zoom (10 bingkai di sekitar satu detik) untuk memastikan momen yang ambigu — misalnya pil biru yang *membesar hingga memenuhi* layar, bukan potongan.

Identitas yang terbaca dari bingkai: krem + biru elektrik, jenis huruf grotesk membulat, maskot awan yang ramah, kartu UI berkaca → *ramah, modern, tenang*.

### 4 · Merancang bahasa suara sederhana
Satu kunci (pentatonik D mayor), sehingga setiap tumpang tindih terdengar konsonan, dan satu tata bahasa:

| Gambar | Suara |
|---|---|
| elemen muncul | letupan lembut + detent kayu + kilau kaca mungil |
| kata diketik | bunyi ketukan tombol yang pelan → klik "terkunci" yang meninggi (satu langkah tangga nada lebih tinggi untuk setiap kata) |
| transisi layar penuh | desiran udara yang meninggi → akor terbalik yang *berakhir* tepat saat potongan terjadi → bunyi gedebuk bantal |
| pemuat 0→100 % | bunyi ratchet yang semakin cepat persis seperti penghitung persentase |
| logo | bunyi ratchet yang melambat → **terkunci** pada bingkai saat logo muncul → akor Dadd9 yang hangat |
| "cara lama" (faktur) | lebih rendah, lebih kering, gemerisik kertas — kontras membuat solusi terasa lebih cerah |
| perekat | lapisan pad yang berganti akor di setiap bagian dan mengembang saat transisi terjadi |

### 5 · Render → ukur → perbaiki
Semuanya disintesis dengan NumPy/SciPy (tanpa sampel, tanpa lisensi). Render pertama terdengar bagus di atas kertas, tetapi gagal
dalam pengukuran — itulah sebabnya verifikasi menjadi bagian dari keterampilan:

| Temuan | Perbaikan |
|---|---|
| reverb *lebih keras daripada suara kering* (−20 vs −33 dB RMS) → keruh | wet diskalakan ke ≈ −8 dB |
| momen "tujuh aplikasi" dengan 7 plink melonjak +9 dB | setiap plink −3 dB, akor −2 dB |
| pad pada −47 dBFS tidak terdengar | dinaikkan ke −23 dB di bawah event |
| limiter bekerja > 2 dB | event paling keras diturunkan alih-alih mengandalkan limiter |

Master akhir: gain ke −16.5 LUFS, limiter pada −1.5 dBFS, WAV 24-bit/48 kHz, AAC 256k yang dimux dengan stream video tanpa perubahan.

![Spektrogram campuran akhir dengan puncak gerakan](../../../../assets/media/qa-spectrogram.png)

### 6 · Satu kalimat umpan balik menghasilkan v2
Reaksi pengguna terhadap v1 adalah *"excellent"* ditambah permintaan spesifik: *tambahkan suara lembut kecil, berbeda dari nada yang sedikit tinggi,
yang mengubah kedalaman.* → **lapisan kedalaman** (`tock` rendah yang hangat, `bloom` dan denyut ≥ 90 Hz) di bawah momen-momen penting:
munculnya pil, penguncian setiap kata yang diketik, maskot yang naik, hentakan Shopify, detak loader, penguncian logo.
Keseimbangan pita berubah dari −6.3 → −4.4 dB pada pita 80–300 Hz, dengan frekuensi tinggi sedikit lebih rendah — lebih hangat, bukan lebih keras.

### 7 · Jadikan ini sebuah produk
Skrip sekali jalan berkembang menjadi **mesin lembar peristiwa**: `events.json` (apa yang terjadi kapan) + **palet** (seperti apa suara mereknya) → render. Kemudian panduan, pertanyaan wawancara, resep identitas, dan manual operasional ditulis agar AI lain dapat mengulangi proses ini pada *video sunyi* apa pun. Akhirnya proyek ini mendapatkan identitasnya: **Resolui** — dua nada kosong
(*Re*, *Sol*) yang menunggu dan satu nada penuh (*Do*) yang telah menetap, perasaan yang diciptakan keterampilan ini untuk sebuah video.

## Apa yang perlu disalin dari sesi ini

1. **Minta metafora**, bukan parameter.
2. **Lihat dahulu**: puncak gerakan + bingkai sebelum suara apa pun.
3. **Satu kunci, satu tata bahasa**, jumlah suara sedikit, serangan lembut.
4. **Ukur semuanya** (LUFS, spektrum, offset onset) — jangan pernah menyerahkan audio yang belum diukur.
5. **Lakukan iterasi dengan satu kalimat konkret** ("lebih dalam", "nada tinggi lebih lembut") dan simpan versinya.

### Templat prompt yang mereproduksi alur kerja ini
> *Berikut video tanpa suara dan panduan desain suara kami. Pertama, pahami identitas merek dari bingkainya. Lalu rancang suara yang lembut, nyaman, kekinian — halus dan saling bertumpang tindih — seperti **[your metaphor]**. Sinkronkan dengan gerakannya, lakukan mastering hingga −16.5 LUFS, lalu berikan video dengan suara beserta WAV-nya.*
