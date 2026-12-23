
# Craft: memahami klien dan menyempurnakan suara

Baca ini sebelum wawancara dan sekali lagi sebelum penyerahan. Angka dalam tanda kurung siku merujuk ke `sources.md`.
Baris tanpa angka merupakan praktik kerja Resolui sendiri.

## 1. Pahami klien

Brief yang samar bukanlah kebebasan berkreasi [2]. Cari tahu apa yang sebenarnya diinginkan klien sebelum memilih suara.

**Cari tahu (dari videonya terlebih dahulu, lalu tanyakan hanya hal yang belum jelas, maksimal 3 pertanyaan):**
- Esensi: produk ini tentang apa, dalam satu kalimat? [1]
- Emosi: apa yang seharusnya dirasakan penonton? [1]
- Estetika: suara seperti apa yang sesuai dengan tampilannya (kartun, minimalis, teknis)? [1][2]
- Peran suara: apakah suara menjadi elemen utama, atau mendukung musik dan suara? [2]
- Tujuan: di mana video akan diputar, dan melalui speaker apa? [1][3]
- Referensi: jika ada, 2-3 referensi, serta hal yang mereka sukai dari masing-masing [3].

**Saat kata-kata tidak cukup:** buat render 3-4 detik paling penting dalam dua arah yang jelas berbeda, lalu
biarkan klien memilih. Mencoba berbagai gaya dengan visual adalah cara membangun panduan gaya bersama [2].

**Cermati masukan, bukan pilihan katanya.** "Terlalu kekanak-kanakan" berkaitan dengan corak dan kecerahan; "kosong" mungkin berkaitan dengan kedalaman atau kepadatan. Ubah satu hal pada tiap versi dan beri nama.

**Nyatakan kembali brief** dalam satu paragraf singkat sebelum membuat render panjang jika ada hal yang ambigu.

## 2. Kuasai suara dari video tertentu ini

**Temukan momen utama.** Tentukan satu momen yang harus terasa kuat (logo, hasil, aksi utama). Semua suara lainnya
harus berada di bawahnya.

**Keheningan adalah bagian dari desain** [1]. Gunakan suara seperlunya [1]. Gaya visual menentukan seberapa banyak detail yang
dibutuhkan karya tersebut: gambar minimalis yang bersih cocok dengan trek yang sederhana, dan terlalu banyak detail menimbulkan masking [2].
Lewati suara yang toh akan tertutup oleh musik [2].

**Bunyikan gerakan seperti gerakan.** Transisi membutuhkan kesan kedalaman dan gerakan, dengan envelope seperti
sesuatu yang melintas; gerakan maju dan mundur harus dapat dibedakan [1].

**Tahan pengulangan.** Suara yang berulang tidak boleh membuat telinga lelah [1]. Saat mengetik cepat, kecilkan volume setiap tombol
sedikit [1].

**Sinkronisasi.** Penonton lebih cepat menyadari suara yang datang lebih awal daripada yang terlambat: pengujian siaran menunjukkan deteksi pada sekitar 45 ms lebih awal dan 125 ms lebih lambat, serta tingkat penerimaan pada sekitar 90 ms lebih awal dan 185 ms lebih lambat [4]. Itu adalah batas siaran,
bukan sasaran desain. Bidik frame saat suara tiba, jaga offset dalam +/-50 ms, dan jika ragu, lebih baik terlambat satu
frame daripada lebih awal. Pergeseran kecil dapat mengubah kesan suatu interaksi, jadi cobalah [1].

**Speaker kecil.** Speaker ponsel mereproduksi frekuensi rendah dengan buruk, jadi saring frekuensi yang tidak dapat terdengar dan uji
pada perangkat sasaran [1].

**Loudness.** Setelan default (-16.5 LUFS, -1.5 dBTP) mendekati angka untuk konten online berdurasi pendek, yaitu hingga
-16 LUFS dengan -1 dBTP [5]. Spesifikasi platform atau klien selalu diutamakan.

**Premium berarti menahan diri.** Lebih sedikit event dan tail yang terkendali. Reverb yang lebih panjang boleh digunakan pada momen utama hanya
jika tail-nya sudah memudar sebelum event berikutnya tiba.

## 3. Tinjauan mandiri sebelum penyerahan
- Setiap suara menjawab pertanyaan "apa yang terjadi di layar hingga menimbulkan suara ini?"
- Momen utama jelas paling kuat, tanpa terlalu menonjol.
- Membisukan lapisan mana pun akan menghilangkan sesuatu; jika tidak, hapus lapisan tersebut.
- Ekor suara tidak mengaburkan peristiwa berikutnya.
- Tidak ada yang terdengar kasar setelah diputar tiga kali berturut-turut (minta pengguna memeriksa: Anda mengukur, mereka mendengarkan).
- Level dan offset memenuhi `verify.py`.

Minta klien mencoba menggunakan suara UI atau notifikasi yang berulang selama beberapa waktu sebelum menetapkannya [1].
