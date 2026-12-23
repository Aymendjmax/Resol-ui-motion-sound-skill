
# Bank pertanyaan wawancara (tanyakan hanya yang belum tersedia — maks. 3 pertanyaan, satu pesan)

Prinsip: pengguna menggambarkan **suara sebagai benda fisik atau perasaan**, bukan dengan istilah audio. Arahan terbaik dari
proyek referensi adalah satu kalimat: *"seperti sedang memutar roda gigi baru yang sempurna dan direkayasa — ringan, lembut, mulus."*
Tugas Anda adalah memancing kalimat itu (atau kalimat serupa) dalam ≤ 1 kali tanya-jawab.

Format: gunakan alat pilihan yang bisa diketuk milik host jika tersedia, jika tidak, gunakan daftar bernomor. Selalu tambahkan "atau gambarkan dengan caramu sendiri".
Ajukan pertanyaan dalam bahasa pengguna (contoh di bawah bersifat dwibahasa). Jangan tanyakan hal-hal yang terlihat di video.

## Q1 — Objek (perasaan)  *(hampir selalu tanyakan ini kecuali metafora telah diberikan)*
EN: "Jika suara ini adalah benda fisik, benda apa yang paling mirip?"  
AR: "لو كان الصوت شيئاً ملموساً، أيّهم الأقرب؟"
1. Perangkat baru yang sempurna / klik kayu dan logam, lembut — **ترس جديد ناعم** → `soft_gear`
2. Kaca / tetesan air / berkesan lapang — **زجاج وماء وهواء** → `glass_minimal`
3. Permen / gelembung / memantul — **فقاعات ومرح** → `playful_pop`
4. Beludru / sinematik / mewah — **مخمل وسينمائي وفخم** → `premium_dark`
5. (teks bebas) mis. "kertas", "keyboard", "piano", "kain", "sihir"

## Q2 — Energi & densitas
"Seberapa ramai seharusnya?"  AR: "كم تريد الصوت مزدحماً؟"
1. Tenang — hanya momen penting → kepadatan ×0.5 (lewati detak, pertahankan transisi & logo)
2. Halus & mengalir — suara lembut untuk setiap gerakan (default) → seperti pada referensi
3. Kaya & hidup — berlapis, setiap detail memiliki suara → tambahkan detak pada setiap kemunculan, bunyi plink pada setiap item, dan gemerlap

## Q3 — Kedalaman / badan
EN: "Ringan dan lapang, atau dengan kedalaman rendah yang hangat?"  AR: "خفيف وهوائي، أم مع دفء وعمق سفلي؟"
1. Hanya ringan & lapang → `depth_enabled:false`
2. Sedikit kehangatan di bagian bawah (default) → peristiwa kedalaman pada hit penting, `depth_gain_db 0`
3. Dalam & sinematik → banyak peristiwa kedalaman, `depth_gain_db +2`, bloom di bawah transisi

## Opsional (tanyakan hanya jika jawabannya mengubah keputusan)
- Di mana audio ini akan diputar? (ponsel / reel media sosial / hero situs web / layar besar) → target loudness (-14 untuk media sosial, -16.5 default, -18 bioskop)
- Apakah ada voice-over atau musik? → ducking, sisakan ruang kosong pada 1–4 kHz, minta stem-nya
- Referensi yang Anda sukai? (suara produk, aplikasi, film) → minta mereka menyebutkannya; petakan ke palet + sesuaikan
- Kata sifat merek (3 kata) → gunakan sebagai daftar periksa saat menentukan metafora
- Haruskah kesannya *baru*, *tepercaya*, *menyenangkan*, *mewah*? → menyenangkan: transpose +3..+5; tepercaya: tangga nada mayor, tanpa kilau disonan; mewah: lebih rendah, tail lebih panjang

## Kamus metafora (kata pengguna → desain)
| Kata-kata (EN / AR) | Makna dalam suara | Palet / penyesuaian |
|---|---|---|
| gear, mechanism, engineered / ترس، ميكانيكي مثالي | klik berindeks, ratchet yang mengunci | `soft_gear` (default) |
| soft, silky, smooth / ناعم، حريري، سلس | serangan lambat, frekuensi tinggi dipotong, ekor yang saling bertumpang tindih | `master.lp` 12–14 kHz, ekor gema panjang |
| glass, crystal / زجاج، كريستال | lonceng dengan parsial inharmonik, frekuensi tinggi yang lapang | `glass_minimal` |
| water, drops / ماء، قطرات | bunyi letupan dengan luncuran ke atas, desir cair | `glass_minimal` + lebih banyak `pop` |
| paper, fabric / ورق، قماش | ledakan `paper`, ekor kering dan pendek | khusus: wood↑ reverb↓ |
| keyboard, typing / كيبورد | `keytick`/`text_burst`, pelan | apa saja |
| magic, sparkle / سحر، لمعان | kilauan (lonceng tinggi, akor terbalik), pad yang mengembang | `glass_minimal` + akor `reverse` |
| premium, expensive / فخم | tidak berlebihan, register rendah, ekor panjang, ruang | `premium_dark` |
| playful, kids / مرح، أطفال | register tinggi, bunyi letupan, ekor pendek | `playful_pop` |
| tech, AI, futuristic / تقني، ذكاء اصطناعي | ketukan rapat, riser glissando, ruang kering | `mechanical_tech` |
| deep, warm, cozy / عميق، دافئ | lapisan kedalaman, mekar, pad rendah | kedalaman +2 |
| comfortable, relaxing / مريح | sedikit bunyi, pad panjang, tidak ada yang di atas -26 dB pada frekuensi tinggi | kepadatan tenang |

## Setelah pengiriman — ajukan SATU pertanyaan lanjutan yang terarah
Jangan pernah bertanya "bagaimana menurut Anda?". Tawarkan langkah selanjutnya yang konkret: *"ingin transisi yang lebih mendalam, atau nada tinggi yang lebih lembut?"*
v2 proyek referensi (”lapisan kedalaman”) berasal dari satu kalimat pengguna seperti ini:
"tambahkan suara lembut kecil, berbeda dari nada yang sedikit tinggi, yang sangat mengubah kedalamannya."
