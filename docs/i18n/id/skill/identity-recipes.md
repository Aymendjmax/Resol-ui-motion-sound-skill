
# Formula identitas — dari merek hingga suara

Gunakan ini setelah Anda *melihat* videonya. Pilih baris yang paling sesuai, mulai dari paletnya, lalu sesuaikan dengan detail
yang diberikan pengguna (metafora, kepadatan, kedalaman). Setiap baris adalah titik awal, bukan aturan.

## 1. Matriks cepat
| Identitas (yang Anda lihat / siapa mereka) | Palet | Nada dasar (transpose dari D) | Kepadatan | Akor pad | Momen khas |
|---|---|---|---|---|---|
| AI/SaaS yang ramah, krem/biru, tipografi membulat (referensi Clyro) | `soft_gear` | D (0) | mengalir | Dadd9 → Bm7 → Gadd9 → Dadd9 | kata-kata yang diketik menanjak; logo = kunci ratchet |
| Fintech / perbankan / kepercayaan | `glass_minimal` | F (+3) | tenang | Fadd9 → Dm7 | transaksi berhasil = dua bunyi lonceng menaik |
| Produktivitas / catatan / kalender | `glass_minimal` | E (+2) | tenang-mengalir | Eadd9 → C#m7 | kotak centang = detent lembut tunggal+gemerlap |
| Kesehatan / kebugaran / meditasi | `glass_minimal` + `master.lp 11000` | C (−2) | tenang | pad panjang, hampir tanpa detak | — |
| Aplikasi konsumen / sosial / anak-anak | `playful_pop` | G (+5) | kaya | Gadd9 → Em7 | bunyi pop dengan luncuran naik, rangkaian plink |
| Gim / alat kreatif / aplikasi musik | `playful_pop` + `wood 1.0` | A (+7) | kaya | Aadd9 → F#m7 | semburat dampak saat ditampilkan |
| E-commerce / marketplace | `soft_gear` (+2 plink) | D / E | mengalir | Dadd9 | "tambahkan ke keranjang" = detent+akor; item = rangkaian plink |
| Alat pengembang / CLI / API / infrastruktur | `mechanical_tech` | D (0) | mengalir, presisi | Dsus2 | mengetik = text_burst, deploy = ratchet progres |
| Agen AI / otomatisasi / futuristik | `mechanical_tech` + gliss risers | D (0) | mengalir | Dadd9 | `gliss` riser berkilau sebelum setiap penampilan |
| SaaS mewah / otomotif / sinematik | `premium_dark` | A (−5) | tenang | Am(add9) → Fmaj7 | satu semburat besar dan lambat per adegan |
| Real estat / perjalanan / gaya hidup | `glass_minimal` | F (+3) | tenang | Fmaj7 | whoosh + akor lembut tiap pergantian adegan |
| Layar acara / konferensi | apa pun, `lufs −18` | sesuai merek | tenang | sesuai merek | hindari dentuman <90 Hz; gema ruangan dapat menggandakannya |
| Berita / editorial / visualisasi data | `mechanical_tech` (kering) | D | tenang | tanpa pad atau pad sangat pelan | penghitung = `progress`, grafik = plink per batang |

## 2. Cara membaca identitas dan mengubahnya menjadi parameter
| Bukti visual | Makna | Parameter |
|---|---|---|
| Font geometris membulat, latar pastel / krem | ramah, lembut | `bright 0.9–1.0`, `wood 0.5–0.7`, ekor agak panjang |
| Biru elektrik / ungu pekat | modern, energik | pertahankan mayor pentatonik, kilauan diperbolehkan |
| Hitam/emas, serif, pudar perlahan | mewah | transpose −3…−6, `bright 0.5–0.7`, `long_rt 3`, lebih sedikit event |
| Monospace, UI terminal | developer | `mechanical_tech`, `text_burst` untuk mengetik |
| Efek memantul yang berlebihan, stiker, emoji | ceria | `playful_pop`, rangkaian plink, ekor lebih pendek |
| Blur berat / depth-of-field | ringan | lebih banyak `whoosh` (lembut), reverb ditingkatkan |
| Potongan keras / glitch | menghentak | thump+detent, `long_wet` ↓, sedikit reverse |
| Maskot / karakter | kepribadian | beri *suara*: motif unik 2 nada (pop + bell 5 nada lebih tinggi) yang digunakan kembali setiap kali karakter itu muncul |
| Penghitung panjang / dasbor | data | `progress`; satu bunyi untuk setiap KPI yang muncul |

## 3. Membuat palet khusus
Salin `palettes/soft_gear.json` lalu ubah:
| Kolom | Efek | Rentang / saran |
|---|---|---|
| `transpose` | semiton, menggeser seluruh dunia tonal | −7…+7 (D adalah nada dasar acuan) |
| `main_gain_db` / `depth_gain_db` | keseimbangan lapisan atas dan bawah | −6…+3 |
| `depth_enabled` | hilangkan lapisan bawah | false = hanya lapang |
| `reverb.long_rt` / `long_wet` | panjang & kadar ekor suara | rt 0.6–3.2 s, wet 0.5–1.2 (≥1.3 menjadi keruh) |
| `reverb.short_rt` / `short_wet` | ruang di sekitar bunyi detak | 0.15–0.35 / 0.5–0.9 |
| `pad_db`, `pad_lowpass` | kenyaringan / kegelapan lapisan dasar | −30…−20, 900–2200 Hz |
| `voice.wood` | bunyi ketukan pada detent | 0.2 (kaca) … 1.0 (taktil) |
| `voice.bright` | konten frekuensi tinggi pada lonceng/detak | 0.6 (gelap) … 1.4 (berkilau) |
| `voice.bell_detune` | lebar stereo lonceng | 0.0015…0.004 |
| `master.hp / lp` | penyaringan | hp 50–60, lp 9.5–16 kHz |
| `master.lufs` | kenyaringan target | −18 (bioskop) … −14 (media sosial) |

Teruskan dengan `--palette path/to/my.json`. Kolom yang tidak Anda sertakan akan menggunakan nilai cadangan `soft_gear`.

## 4. Tangga Nada (ganti kumpulan nada dengan mengedit nama not di lembar, atau cukup gunakan `transpose`)
| Suasana | Tangga nada (dimulai dari nada dasar) | Akor pad |
|---|---|---|
| hangat, bersahabat, optimistis (default) | D E F
## A B (pentatonik mayor) | Dadd9, Gadd9, Bm7 |
| lapang, penuh mimpi | D E F
## G
| tenang, agak muram | D E F A (pentatonik bernuansa minor) → pentatonik B minor B D E F
| tegang, berkelas (sinematik) | A C D E G (pentatonik minor) | Am(add9), Fmaj7 |
Jangan pernah mencampur dua kunci dalam satu video. Bagian-bagian yang kontras ("cara lama") mengubah *akor pad dan register*, bukan kuncinya.

**A. "Demo aplikasi fintech, tepercaya, tenang, mirip Apple."** Palet `glass_minimal` (F). Peristiwa: akor lembut saat saldo ditampilkan,
satu detent+kilau pada setiap konfirmasi, 2 lonceng yang meninggi pada "pembayaran berhasil", tanpa bunyi tik, `depth_gain_db −4`. ~-16.5 LUFS.

**B. "Reel trailer peluncur game, seru, energik, untuk Instagram."** `playful_pop` (+5), `master.lufs −14`, rangkaian bunyi plink pada
setiap pembalikan kartu, ratchet_decel menuju penguncian judul, `main_gain_db +1`, 9:16 → hentakan pemikat pada 0.3 s.

**C. "Konfigurator EV mewah, dalam dan sinematik."** `premium_dark`, total 6–8 peristiwa, mekarnya nada selama 3 s pada setiap perubahan warna,
`depth_gain_db +2`, `long_rt 3.0`, tanpa kilau di atas A5.

**D. "Peluncuran CLI pengembang, presisi, dominan bunyi ketikan."** `mechanical_tech`, `text_burst` untuk setiap baris perintah, `progress`
untuk instalasi, satu penguncian+akor terakhir pada logo, hampir tanpa gema.

bunyi ding bergaya notifikasi pada setiap gerakan · 3+ tombol berbeda · reverb lebih keras daripada suara kering · frekuensi tinggi di atas 4 kHz lebih keras
daripada porsi −18 dB · apa pun di bawah 80 Hz · sampel/timbre yang sama untuk tindakan berbeda · bunyi pukulan pada setiap bingkai blur ·
mencocokkan suara dengan *makna teks* alih-alih *gerakan* · menyerahkan tanpa mengukur.
