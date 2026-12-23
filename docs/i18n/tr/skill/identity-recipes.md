
# Kimlik tarifleri — markadan sese

Bunu videoyu *izledikten* sonra kullanın. En yakın satırı seçin, paletini başlangıç noktası olarak alın, ardından kullanıcının verdiği ayrıntılara (metafor, yoğunluk, derinlik) göre uyarlayın.
Her satır bir başlangıç noktasıdır, kural değil.

## Hızlı matris
| Kimlik (gördüğünüz / ne olduğu) | Palet | Ton (D’den transpoze) | Yoğunluk | Pad akorları | İmza anı |
|---|---|---|---|---|---|
| Dost canlısı AI/SaaS, krem/mavi, yuvarlak yazı tipi (Clyro referansı) | `soft_gear` | D (0) | akıcı | Dadd9 → Bm7 → Gadd9 → Dadd9 | yazılan kelimeler yükselir; logo = mandallı kilit |
| Fintech / bankacılık / güven | `glass_minimal` | F (+3) | sakin | Fadd9 → Dm7 | işlem başarılı = yükselen iki çan sesi |
| Üretkenlik / notlar / takvim | `glass_minimal` | E (+2) | sakin-akıcı | Eadd9 → C#m7 | onay kutusu = tek, yumuşak kademe sesi+ışıltı |
| Sağlık / zindelik / meditasyon | `glass_minimal` + `master.lp 11000` | C (−2) | sakin | Cadd9 → Am7 | uzun pad’ler, neredeyse hiç tık sesi yok |
| Tüketici uygulaması / sosyal / çocuklar | `playful_pop` | G (+5) | zengin | Gadd9 → Em7 | yukarı doğru kayışla patlamalar, şıngırtılı diziler |
| Oyunlar / yaratıcı araçlar / müzik uygulamaları | `playful_pop` + `wood 1.0` | A (+7) | zengin | Aadd9 → F#m7 | ortaya çıkışta etki halesi |
| E-ticaret / pazaryeri | `soft_gear` (+2 şıngırtı) | D / E | akıcı | Dadd9 | "sepete ekle" = kademe sesi+akor; ürünler = şıngırtılı diziler |
| Geliştirici araçları / CLI / API / altyapı | `mechanical_tech` | D (0) | akıcı, hassas | Dsus2 | yazma = text_burst, dağıtım = ilerleme mandalı |
| AI ajanı / otomasyon / fütüristik | `mechanical_tech` + gliss yükselişleri | D (0) | akıcı | Dadd9 | her ortaya çıkış öncesinde `gliss` ışıltılı yükseliş |
| Lüks / otomotiv / sinematik SaaS | `premium_dark` | A (−5) | sakin | Am(add9) → Fmaj7 | sahne başına tek, devasa ve yavaş bir yükseliş |
| Gayrimenkul / seyahat / yaşam tarzı | `glass_minimal` | F (+3) | sakin | Fmaj7 | her sahne değişiminde vınlama + yumuşak akor |
| Etkinlik / konferans ekranı | herhangi, `lufs −18` | markaya göre | sakin | markaya göre | <90 Hz gümbürtüsünden kaçının; oda yankısı sesi ikiye katlayabilir |
| Haber / editoryal / veri görselleştirme | `mechanical_tech` (kuru) | D | sakin | yok veya çok düşük seviyeli pad | sayaçlar = `progress`, grafikler = çubuk başına şıngırtı |

## 2. Kimlik nasıl okunur ve parametrelere dönüştürülür
| Görsel kanıt | Anlamı | Parametre |
|---|---|---|
| Yuvarlatılmış geometrik yazı tipi, pastel / krem arka planlar | samimi, yumuşak | `bright 0.9–1.0`, `wood 0.5–0.7`, biraz uzun kuyruk |
| Doygun elektrik mavisi / mor | modern, enerjik | pentatonik majörü koru, parıltılara izin ver |
| Siyah/altın, serif, yavaş geçişler | lüks | −3…−6 transpoze et, `bright 0.5–0.7`, `long_rt 3`, daha az olay |
| Tek aralıklı yazı tipi, terminal kullanıcı arayüzü | geliştirici | yazma için `mechanical_tech`, `text_burst` |
| Yaylanan aşırı hareket, çıkartmalar, emojiler | oyuncu | `playful_pop`, plink dizileri, daha kısa kuyruk |
| Yoğun bulanıklık / alan derinliği | ferah | daha fazla `whoosh` (yumuşak), yankıyı artır |
| Keskin kesmeler / glitch | vurucu | güm+detent, `long_wet` ↓, az miktarda ters ses |
| Maskot / karakter | kişilik | ona bir *ses* ver: her göründüğünde yinelenen, benzersiz 2 notalı bir motif (pat + 5 ses yukarıda çan) |
| Uzun sayaçlar / gösterge panelleri | veri | `progress`; KPI başına bir ses |

## 3. Özel bir palet oluşturma
`palettes/soft_gear.json`'i kopyalayın ve değiştirin:
| Alan | Etki | Aralık / öneri |
|---|---|---|
| `transpose` | yarım ton, tüm tonal dünyayı kaydırır | −7…+7 (referans anahtar D'dir) |
| `main_gain_db` / `depth_gain_db` | üst ve alt katman arasındaki denge | −6…+3 |
| `depth_enabled` | alt katmanı devre dışı bırakır | false = yalnızca havadar ses |
| `reverb.long_rt` / `long_wet` | kuyruk uzunluğu ve miktarı | rt 0.6–3.2 s, wet 0.5–1.2 (≥1.3 bulanıklaşır) |
| `reverb.short_rt` / `short_wet` | tiklerin çevresindeki oda | 0.15–0.35 / 0.5–0.9 |
| `pad_db`, `pad_lowpass` | taban ses düzeyi / koyuluk | −30…−20, 900–2200 Hz |
| `voice.wood` | kademelerdeki tıkırtı | 0.2 (cam) … 1.0 (dokunsal) |
| `voice.bright` | çanların/tiklerin yüksek frekans içeriği | 0.6 (koyu) … 1.4 (parlak) |
| `voice.bell_detune` | çanların stereo genişliği | 0.0015…0.004 |
| `master.hp / lp` | filtreleme | hp 50–60, lp 9.5–16 kHz |
| `master.lufs` | hedef ses yüksekliği | −18 (sinema) … −14 (sosyal) |

`--palette path/to/my.json` ile iletin. Atladığınız alanlar `soft_gear` varsayılan değerine döner.

## 4. Diziler (notaların adlarını tabloda düzenleyerek perde havuzunu değiştirin veya yalnızca `transpose` kullanın)
| Duygu durumu | Dizi (tonikten başlayarak) | Pad akorları |
|---|---|---|
| sıcak, samimi, iyimser (varsayılan) | D E F
## A B (majör pentatonik) | Dadd9, Gadd9, Bm7 |
| havadar, düşsel | D E F
## G
| sakin, biraz hüzünlü | D E F A (minör pentatoniğe yakın) → B minör pentatonik B D E F
| gergin, şık (sinematik) | A C D E G (minör pentatonik) | Am(add9), Fmaj7 |
Tek bir videoda iki tonu asla karıştırmayın. Zıt bölümler ("eski yöntem") tonu değil, *pad akorunu ve ses aralığını* değiştirir.

**A. "Fintech uygulama demosu, güvenilir, sakin, Apple benzeri."** Palet `glass_minimal` (F). Olaylar: bakiye gösterildiğinde yumuşak akor,
her onayda tek detent+ışıltı, "ödeme başarılı" ifadesinde yükselen 2 zil, tık yok, `depth_gain_db −4`. ~-16.5 LUFS.

**B. "Oyun başlatıcısı fragman kolajı, eğlenceli, enerjik, Instagram için."** `playful_pop` (+5), `master.lufs −14`, her kart çevrildiğinde
plink dizileri, başlık kilidine doğru ratchet_decel, `main_gain_db +1`, 9:16 → 0.3 s'de kanca vuruşu.

**C. "Lüks EV yapılandırıcısı, derin ve sinematik."** `premium_dark`, toplam 6–8 olay, her renk değişiminde 3 s'lik açılma,
`depth_gain_db +2`, `long_rt 3.0`, A5'in üzerinde ışıltı yok.

**D. "Geliştirici CLI lansmanı, hassas, yoğun yazım."** `mechanical_tech`, her komut satırı için `text_burst`, kurulumlar
için `progress`, logoda tek bir son kilit+akor, neredeyse hiç yankı yok.

Her harekette bildirim tarzı ding sesleri · 3+ farklı tonalite · kuru sesten daha yüksek reverb · 4 kHz üzerindeki tizlerin −18 dB'den daha yüksek olması
· 80 Hz altındaki her şey · farklı eylemler için aynı sample/tını · bulanıklığın her karesinde bir vuruş · sesi *hareket* yerine *metnin anlamına* göre eşleştirmek · ölçüm yapmadan teslim etmek.
