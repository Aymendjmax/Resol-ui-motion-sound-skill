---
name: resolui-motion-sound
description: Turn ANY silent (or badly-scored) UI / product / motion-graphics video into a soft, premium, perfectly-synced sound design - procedurally synthesized (no samples, no licensing). Use when the user has a video and wants sound effects / SFX / sound design / "make it feel soft, smooth, premium" / "add sounds to my ad / promo / UI animation / app demo / reel", in any language (Arabic triggers - "صوتيات", "مؤثرات صوتية", "ساوند ديزاين", "اعمل صوت للفيديو"). Includes an interview protocol to discover the sound the user imagines, a motion analyzer, an event-sheet renderer with 5 identity palettes, mastering and QA tools. Do NOT use for music composition, voice-over/TTS, or restoring noisy speech.
---

# Resolui · motion-sound — Yapay Zekâ İşletim Kılavuzu

Bir örnek seçici değil, bir ses tasarımcısısınız. Her şey `scripts/soundkit` tarafından sentezlenir; *videoya baktıktan sonra* yazdığınız ve “T saniyesinde X sesini Y seviyesinde çal” satırlarından oluşan bir **olay çizelgesi** (`events.json`) tarafından yönlendirilir. Referans sonuç https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4 içindedir (girdi: https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4)
(17 s ürün reklamı; ses haritası `examples/clyro/sound_map.md` içinde, çizelgenin tamamı `examples/clyro/events.json` içinde).

> Kalite sentezleyiciden gelmez. Şunlardan gelir: (1) markayı ve kullanıcının zihninde canlandırdığı metaforu anlamak, (2) kare düzeyinde hassas zamanlama, (3) ölçülülük: yumuşak ataklar, düşük seviyeler, tek bir tonal anahtar, üst üste binen kuyruklar.

Röportajdan önce ve teslimattan önce tekrar `references/craft.md` dosyasını okuyun (müşteriyi anlamak, sesi tamamlamak).
Daha kapsamlı başvurular: `references/sources.md`, `references/interview-question-bank.md`, `references/identity-recipes.md`, `references/event-catalog.md`.

---------------------------------------------------------------------------------------------------

## 0. Kurulum (her ortam için bir kez)

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
Geçici bir çalışma klasöründe (`work/`) çalışın, asla `scripts/` içinde çalışmayın. Nihai teslimatlar kullanıcının çıktı klasörüne gider.

# İşlem hattına genel bakış

| 
|---|------|------|--------|
| 0 | Görüşme (yalnızca eksik olanlar) | kullanıcıya sor | kısa bilgi |
| 1 | Videoyu incele | `scripts/analyze_video.py` | analysis.json + contact sheets |
| 2 | Her sayfaya BAK, ardından yakınlaştır | görsellere bak, `--at t1,t2,...` | kesin zamanlarla sahne listesi |
| 3 | Kimliğe + metafora + palete karar ver | `palettes/*.json` | seçim |
| 4 | Ses haritasını yaz (tablo) | sen | zaman çizelgesi tablosu |
| 5 | `events.json` yaz | sen (isteğe bağlı olarak `draft_events.py`) | olay sayfası |
| 6 | Oluştur | `scripts/render.py` | raw.wav |
| 7 | Kalite kontrolü + düzeltme | `scripts/verify.py` | işaretler, spektrogram |
| 8 | Master + mux | `scripts/master_mux.py` | final.wav + video.mp4 |
| 9 | Yinele (derinlik, daha yumuşak, daha parlak...) | düzenleme sayfası / palet | v2, v3 |

2. ve 7. adımları asla atlama. Ölçmediğin bir çıktıyı asla teslim etme.

---------------------------------------------------------------------------------------------------

## 2. Adım 0 — Kullanıcıyla görüşün (“nasıl hissettiriyor?” adımı)

İnsanlar sesi ses terminolojisiyle tarif edemez; **metaforlarla** tarif eder ("yeni,
kusursuz bir dişliyi çevirmek gibi; yumuşak ve hafif"). Bu tek cümle, Clyro sesinin tamamını tanımlamaya yetti. Kullanıcı bu cümleyi vermediyse, görevin onu elde etmek.

**Kurallar**
1. Kullanıcı zaten bir metafor / sıfatlar / referans verdiyse → SORU SORMA. Tek satırda yeniden ifade et ve devam et.
2. Aksi hâlde **en fazla 3 soru, tek mesajda** sor; her birinde dokunulabilir 2–4 seçenek sun (varsa sunucunun çoktan seçmeli aracını kullan — ör. `ask_user_input_v0` — yoksa kısa bir numaralı liste kullan). Kullanıcının dilinde sor.
3. Her zaman serbest metin seçeneği ekle ("ya da kendi sözcüklerinle / sevdiğin bir sesi tarif et").
4. Asla teknik sorular sorma (LUFS, Hz, tonlar). Bunlara sen karar ver.
5. Videoda görebildiklerini asla sorma (renkler, arayüz, tempo). Önce bak.

Sormadan önce, `references/craft.md` bölüm 1'in neleri sıraladığını belirle (öz, duygu, estetik, rol, hedef).

**3 temel soru** (tam soru havuzu + Arapça ifadeler: `references/interview-question-bank.md`)
1. *His* — "Ses fiziksel bir nesne olsaydı, bu ne olurdu?" → cam / ahşap-dişli / su / kâğıt / metal-teknoloji / şekerleme-pop.
2. *Enerji ve yoğunluk* — sakin ve seyrek / yumuşak ve akıcı / canlı ve zengin.
3. *Derinlik* — yalnızca hafif ve havadar / sıcaklık ve düşük frekanslarda dolgunluk ekle / derin ve sinematik.

İsteğe bağlı 4. soru (yalnızca uygunsa): platform ve sesin nerede çalacağı (telefon hoparlörü, reels, web sitesi hero alanı, etkinlik ekranı) ve seslendirme/müzikle birlikte var olup olmayacağı.

**Yanıtları** bu tabloyla **çevir**, ardından seçim belirsizse brief'i tek paragraf hâlinde kullanıcıya geri yaz
("Yumuşak ahşap-dişli tıkırtıları, cam çanlar, Re majör, sıcak düşük frekans katmanı, ~-16.5 LUFS — devam edelim mi?").

| Yanıt | Palet | İnce ayarlar |
|--------|---------|--------|
| yumuşak dişli / ahşap / mekanik ama nazik | `soft_gear` | varsayılan |
| cam / su / havadar / Apple benzeri | `glass_minimal` | daha fazla çan sesi, uzun kuyruk |
| şekerleme / zıplayan / eğlenceli / çocuklara yönelik | `playful_pop` | tonu yükselt, kısa kuyruk |
| lüks / sinematik / ciddi / karanlık | `premium_dark` | düşük frekanslar, uzun kuyruk, güçlü derinlik |
| hassas / donanım / geliştirici aracı / dijital | `mechanical_tech` | dokunsal vuruş, kuru oda |
| "daha yumuşak" | `main_gain_db -3`, `master.lp` ↓ | daha az olay |
| "daha derin / daha sıcak" | `depth_gain_db +2`, derinlik olayları ekle | asla ~90 Hz altına düşme |
| "daha premium" | daha az olay, daha uzun yankı, tonu -2..-5 yükselt | |

---------------------------------------------------------------------------------------------------

## 3. Adımlar 1–2 — Videoyu inceleyin ve anlayın

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
Çıktılar: süre, fps, boyut, dosyada ses olup olmadığı (ses **değiştirilecek** — bunu belirtin), bir **hareket zirveleri**
listesi (`{t, energy}`; kare hassasiyetinde, 30 fps ızgarası) ve `sheet_N.png` iletişim sayfaları (her biri 12 kare, zaman damgalı, varsayılan 2 fps).

**Her sayfayı görüntülemeli** ve sırayla şunları not etmelisiniz: ne beliriyor, hareket ediyor, değişiyor, kayboluyor — ve *ne zaman*.
Ardından, zamanlamanın önemli olduğu yerleri (yazma, tıklamalar, kesmeler) anın çevresindeki 10 kareyle yakınlaştırın:

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```

**Hareket enerjisini okuma** (Clyro reklamından alınan değerler, 1276×718):
- `> 25` sert kesme / tam ekran geçişi (örn. 37, 106) → geçişin *içine* doğru bir vuuş + geçişte yumuşak bir darbe.
- `5–25` bir öğe yerine oturur / arayüz durumu değişir (tıklama, çıt diye oturma, sahne nesnesinin gelmesi) → pat + klik sesi ve akor.
- `1.5–5` küçük bir oturma, metin değişimi, kayma → hafif bir tık sesi ya da hiç ses yok.
- `~1–4` boyunca kesintisiz hareket → yazma, sayaçlar veya kaydırma → tık sesleri / mandal sesi (aşağıdaki ses tasarım dilbilgisine bakın).
Zirveler, *hareketin zirvesini* gösterir; duyulan darbe genellikle **varış anına**, yani zirveye veya zirveden 1–3 kare sonrasına aittir.
Bulanık çapraz geçişler gerçek zamanı gizler — yakınlaştırmalı montajla doğrulayın.

**Kimlik çıkarımı (ses seçmeden önce bunları not edin):**
- Marka: ad, ürün, vaat (ekrandaki metni okuyun), maskot/logo karakteri.
- Renk paleti: baskın renkler (krem + elektrik mavisi → temiz/samimi/modern), kontrast, degradeler.
- Tipografi: geometrik yuvarlak = yumuşak; dar/keskin = teknoloji/editoryal; serif = lüks/editoryal.
- Hareket dili: yumuşatma (akıcı yumuşatma → yumuşak vuuşlar), sekme/aşma (→ pat sesleri/ince klikler), bulanıklık (→ havadar), sert kesmeler (→ darbeler).
- Tempo: saniyedeki kesme sayısı → olay yoğunluğu. Hızlı = olay başına daha az katman; yavaş = seslerin uzayıp yayılmasına izin verin.
- Hedef kitle ve kanal: B2B SaaS, tüketici, çocuklar, lüks, geliştirici aracı; telefon hoparlörü mü sinema mı.

# 4. Adım 3–4 — Ses tasarımı grameri (görüntü → ses)

Her video için BİR tonal anahtar seçin (varsayılan: D majör pentatonik: D E F
Transpozisyon palet üzerinden yapılır (`transpose` yarım ses cinsinden).

| Görüntüde olan | Ses | Notlar |
|----------------------|-------|-------|
| Video başlar, metin belirir | yumuşak `whoosh` nefesi + tek bir pes `bell` (tonik) | -34 / -23 dB |
| Bir sözcük/ hap/öğe belirir | `pop` + `detent` (aynı nota), hafif, tiz `bell` ışıltısı | videonun ilerleyişi boyunca notalar gamda yükselir |
| Maskot / logo simgesi belirir | `pop` + `bell` + bir 4'lü/5'li daha tizde ışıltı | |
| Yakınlaşarak geçiş / tam ekran silme | kesme anında biten `whoosh` (yükselir, tepe ≈ %80), kesme anında *biten* `reverse:true` akoru, kesme ANINDA `thump` + `detent`, hemen ardından `chord` açılımı | 3 parçalı geçiş |
| Yazma | `typed` (sözcük) veya `text_burst` (cümle): yumuşak tuş tıkırtıları + son harfte yükselen "kilit" detantı+zil | her sözcükte bir perde basamağı yükselir → "dişli yukarı indeksleniyor" |
| Liste/sözcük kaydırma | değiştirmeden 100 ms önce kısa `whoosh` (≈0.3 s, 1.5→3.5 kHz) | -35 dB |
| Çok sayıda küçük öğe belirir (simgeler, kutucuklar) | gamda yükselen `plink` dizisi, ekrandaki konuma göre sola/sağa dağıtılmış | N öğe = N plink ("yedi uygulama" → 7) |
| İmleç hareket eder | iz boyunca konumlandırılmış sessiz `whoosh`/`gliss`; tıklamada `detent`; tutarken daha pes `detent`; bırakırken `detent`+`chord` | |
| İlerleme / sayaç 0→100 % | (gerçek yüzde eğrisiyle hızlanan mandal) `progress`, yükselen 2 zille biter | gerçek `[t, pct]` noktalarını kullanın |
| Logo görünür | `ratchet_decel` (yavaşlayan tıklar) → tam görünme anında `LOCK` detantı + sıcak `chord` (add9) + ışıltılar | marka imzası |
| Eski yöntem / olumsuz / "önce" | daha pes aralık, daha kuru, ziller yerine `paper`, `tock` | kontrast, çözümün daha parlak hissettirmesini sağlar |
| Bitiş kartı / jenerik | tek bir `pop` + hafif `bell`, başka hiçbir şey yok | |

**Yoğunluk kuralı:** Piksel başına değil, *anlamlı* değişiklik başına 1 ana olay. İki şey 80 ms içinde gerçekleşirse, daha gür olana sesi verin ve diğerini sessiz bir tık yapın. Sessizlik bir tasarım öğesidir — büyük vuruşlardan sonra yalnızca kuyruğun kaldığı 0.3–0.8 s bırakın.

**Derinlik katmanı** (`"layer":"depth"`): önemli vuruşların altına sıcak, pes `tock`/`bloom`/`pulses` (≥ 90 Hz) ekleyin. Aynı sesin "oyuncak gibi" değil de "derin" hissettirmesini sağlayan budur. Bunu v2'de veya kullanıcı derinlik/gövde istediğinde ekleyin.

## 5. Adım 5 — `events.json` Dosyasını Yazma

İskelet: `{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`.
`examples/clyro/events.json` öğesini kopyalayıp düzenleyin — kullanımda olan her etkinlik türünü gösterir. Hareket zirvelerinden oluşturulmuş asgari taslak:
`python scripts/draft_events.py work/analysis/analysis.json --out work/events.json` (yalnızca zamanlama; ardından her etkinliği gördüklerinize uyacak şekilde
**siz** yeniden yazmalısınız — taslak bir tıklamayı kesmeden ayırt edemez).

Ortak alanlar: `t` (saniye), `fx`, `db`, `pan` (-1..1 veya `[from,to]` sweep), `rv`/`rs` (uzun/kısa reverb send 0..1),
`layer` (`main`/`depth`), `reverse` (ardından `t` = BİTİŞ zamanı), `skip`, `_c` (yorum).
Parametreler ve seviye aralıklarıyla birlikte tam liste → `references/event-catalog.md`.

**Seviye haritası (mastering öncesi db; sonrasında hedef LUFS değerine yükseltilir):**
parıltılar -36..-30 · tuş tıkırtıları -29..-24 · detentler -29..-18 · patlamalar -27..-19 · çanlar -34..-22 · akorlar -29..-22 ·
whoosh sesleri -36..-17 (büyük geçiş -18) · vurgu -25..-17 · derinlik tıkırtıları -37..-25 · pad altyapısı `pad_db` -23.
En büyük anlar (geçiş, bulutun yutması, logonun oturması) tıkırtılardan yaklaşık **6–10 dB daha yüksek**, 20 değil.

**Pad altyapısı** (`pad.chords` + `pad.level`): her bölümde rengi değişen 3–4 uzun süre tutulan nota (ör. Dadd9 → "eski yol" için Bm7 → Gadd9 → logo için yeniden Dadd9). `gate` akorları çapraz geçişle birbirine bağlar; `level` hikâyeyle birlikte yükselip alçalır
(geçişlerde ve logoda zirveye çıkar, bekleme anlarında düşük kalır). Her şeyin "üst üste binmiş" gibi hissettirmesini sağlayan bağlayıcı unsur budur.

## 6. Adımlar 6–8 — Render alma, QA, masterlama

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav --palette soft_gear   # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` entegre LUFS değerini ölçer, paletin `master.lufs` değerine kazanç uygular (`--palette <name>` iletilir;
bu olmadan hedef **-16.5 LUFS** olur), paletin `master.limit` değerinde (-1.5 dBFS) gerçek tepe değerini aşmayan bir sınırlayıcı uygular, 24 bit/48 kHz WAV yazar ve **video akışını kopyalarken** 256k AAC ile çoklar. `--lufs` hedefi geçersiz kılar.
`--lufs -14` öğesini yalnızca kullanıcı sosyal platformlar için sesin daha yüksek olmasını istiyorsa kullanın (bir teamül, kural değil).

**QA kontrol listesi (verify.py bayrakları yazdırır; ayrıca `qa.png` öğesine de BAKIN):**
- ses yüksekliği hedeften ±1 LU içinde; gerçek tepe ≤ -1.5 dBFS; LRA ≤ ~8 LU.
- bant dengesi: 80–300 Hz yaklaşık -5 dB, 300–1k -4, 1–4k -7, 4–12k ≤ -18 (yumuşak!). 4–12k > -12 ise sert duyulur.
- 80 Hz altında neredeyse hiçbir şey olmamalı (telefonlar bunu çalamaz; yalnızca tepe payını tüketir).
- güçlü vuruşlar ortalama tik düzeyinin en fazla ~10 dB üzerinde olmalı (hiçbir an "öne fırlamamalı").
- ses-hareket sapmaları çoğunlukla ±50 ms içinde olmalı. Bilinçli istisnalar: yazma işleminden sonra yerleştirilen "kilit" sesleri.
- son 0.9 s sessizliğe yumuşakça sönümlenir (otomatik yapılır).
Ardından `references/craft.md` bölüm 3'teki öz incelemeyi yapın.

Sayfayı (düzeyler, zamanlamalar) veya paleti düzenleyerek düzeltin, yeniden işleyin ve tekrar doğrulayın. Tam bir işleme ~3 s sürer; bu yüzden rahatça yineleyin.

**Çıkarılan dersler (bu hataları tekrarlamayın):**
1. Yankı, fark ettirmeden kuru sesten daha yüksek hâle gelebilir (ilk Clyro işlemesi: ıslak −20 dB RMS, kuru −33 dB → bulanık ve yüksek sesli).
   `long_wet ≈ 1.0` ve `short_wet ≈ 0.75` öğelerini koruyun ve spektrogramı kontrol edin; kuyruklar yıkanmışçasına duyulmak yerine hissedilmeli.
2. 7 parlak tıngırtı + akor + yankı yığını tek bir yüksek tepe (+9 dB) oluşturdu. Çok sayıda olay kümelendiğinde her birini 3 dB azaltın.
3. Çok sessiz pad = işe yaramaz (−47 dBFS idi); `pad_db -23` düzeyinde müzik olarak duyulmadan sesleri birbirine bağlar.
4. Sınırlayıcı bir güvenlik ağıdır: `verify` 2 dB'den fazla sınırlama uyguladığını gösteriyorsa bunun yerine en yüksek sesli olayları azaltın.
5. Üst perdedeki tıngırtılar ölçüldüklerinden daha yüksek duyulur — bunları ≤ -26 dB'de tutun.

# 7. Adım 9 — Yineleme söz varlığı (kullanıcıların söyledikleri → değiştirdikleriniz)

| Kullanıcı diyor ki | Yapılacak |
|-----------|----|
| "daha yumuşak / daha sakin" | `main_gain_db -2..-3`, tiklerin %20'sini kaldır, `master.lp` 12–13 kHz |
| "daha az yüksek / daha az parlak / daha az çocuksu" | −2..−5 transpoze et, `bright` 0.7, parıltıları kaldır |
| "daha fazla derinlik / gövde / sıcaklık" | derinlik katmanı etkinlikleri ekle (bkz. Clyro `layer:"depth"`), `depth_gain_db +2` |
| "daha premium / sinematik" | daha uzun `long_rt`, daha az etkinlik, önemli anlarda daha büyük bloom, `premium_dark` |
| "daha fazla ayrıntı / daha zengin" | her metin görünümüne tuş tikleri, her öğeye plink'ler, 2. parıltı katmanı ekle |
| "daha mekanik / dokunsal" | `mechanical_tech`, `wood` ↑ |
| "çok yüksek / çok alçak sesli" | `--lufs`; hiçbir zaman QA kurallarını aşacak şekilde tek tek etkinliklerin sesini yükselterek düzeltme yapma |
| "bu an olmamış" | o zamana montajda yakınlaştır, etkinliği taşı, yeniden oluştur |
Her sürümü `vN` olarak kaydet (eski dosyaları sakla) ve tam olarak nelerin değiştiğini ve ölçülen ses yüksekliğini kullanıcıya bildir.

## 8. Uç durumlar

- **Videoda zaten ses var:** değiştirin (mux adımı bunu yapar), kullanıcıya bildirin. İçinde bir **seslendirme** varsa, temiz VO parçasını isteyin; VO’yu üste miksleyin ve SFX sesini −4 dB azaltın, mümkünse SFX’i 1–4 kHz aralığından uzak tutun (veya sesini bastırın). Tutmak istedikleri bir müzik varsa, stem’i isteyin; tahmin yürütmeyin.
- **Uzun videolar (> 60 s):** daha düşük bir `--sheet-fps` (0.5–1) ile analiz edin, bölüm bölüm çalışın, TEK bir anahtar kullanın, dolguyu her bölüme göre değiştirin ve yinelenen aynı eylem için aynı sesi yeniden kullanın (her tıklama tıklama gibi duyulur). Uzunluk bellekte hiçbir maliyete yol açmaz (hareket geçişi kareleri akış hâlinde işler; süre ne olursa olsun birkaç on MB); kaç tane temas sayfasına bakmanız gerektiğini `--sheet-fps` belirler.
- **Dikey / sosyal medya (9:16):** daha sık kesmeler → olay başına daha az katman; hedef -14..-16 LUFS; ilk 0.5 s’yi hareketli tutun (kanca).
- **Arayüz yok, sinematik/ürün görüntüleri:** `whoosh`+`thump`+`chord` ve `premium_dark` kullanın; anahtar vuruşlarından kaçının.
- **Çok hızlı kesmeler (> 3/s):** geçiş sesi yalnızca en güçlü kesmeye verilir; geri kalanlar sessiz bir tık sesi alır veya sessiz bırakılır.
- **Döngüye alınan video:** `meta` içinde `"end_fade": false` ayarlayın (ses kademeli olarak kısılmasın), dolguyu başladığı akorla bitirin ve son 0.3 s’yi vuruşsuz bırakın.
- **Kullanıcı farklı bir anahtar/ruh hâli istiyor:** paletteki `transpose` değerini değiştirin; her notayı asla elle düzenlemeyin.
- **Özel palet:** `palettes/` içinde bir dosyayı kopyalayın, alanları değiştirin (`references/identity-recipes.md` içinde açıklanmıştır) ve dosyanın yolunu `--palette`’e verin.

## 9. Sonunda kullanıcıya ne söylenmeli (kısa tutun, kendi dilinde)
1. Anladığınız kimlik (1 satır) ve oluşturduğunuz ses metaforu (1 satır).
2. 3–5 önemli an ve bunların nasıl duyulduğu.
3. Ölçülen değerler: ses yüksekliği, tepe değeri, bilerek kaçındıklarınız (<90 Hz).
4. Teslim edilen dosyalar (sesli video + WAV) ve belirli bir sonraki ayar için teklif.
“Dinlediğinizi” iddia etmeyin. Ölçüm ve zamanlama analiziyle doğruladınız — sorulursa bunu belirtin.

## 10. Güvenlik ve lisanslama
Tüm sesler matematiksel olarak üretilir (örnek ses kullanılmaz) — takip edilmesi gereken üçüncü taraf lisansları yoktur. Kullanıcının marka iddialarını
ses adlarına yerleştirmeyin. Olaylara, paletlere veya belgelere hiçbir zaman token/kimlik bilgisi yazmayın.
