
# Mülakat soru bankası (yalnızca eksik olanları sorun — en fazla 3 soru, tek mesaj)

İlke: kullanıcılar **sesi, fiziksel bir şey ya da his olarak tanımlar**, asla ses terimleriyle değil. Referans projedeki başarılı tanım tek bir cümleydi: *"yeni, kusursuz, mühendislik ürünü bir dişliyi çeviriyormuşsun gibi — hafif, yumuşak, pürüzsüz."*
Görevin, bu cümleyi (ya da benzerini) ≤ 1 gidiş-dönüşte ortaya çıkarmaktır.

Biçim: varsa sunucunun dokunulabilir seçenekler aracını, yoksa numaralı bir liste kullan. Her zaman "ya da kendi sözcüklerinle anlat" seçeneğini ekle.
Kullanıcının dilinde sor (aşağıdaki örnekler iki dillidir). Videoda görülebilen şeyler hakkında soru sorma.

## Q1 — Nesne (duygu)  *(metafor verilmediyse neredeyse her zaman bunu sorun)*
EN: "If this sound were a physical object, which is closest?"  
AR: "لو كان الصوت شيئاً ملموساً، أيّهم الأقرب؟"
1. ترس جديد مثالي / نقرات من الخشب والمعدن، ناعمة — **ترس جديد ناعم** → `soft_gear`
2. زجاج / قطرات ماء / هوائي — **زجاج وماء وهواء** → `glass_minimal`
3. حلوى / فقاعات / نابض بالحياة — **فقاعات ومرح** → `playful_pop`
4. مخمل / سينمائي / فاخر — **مخمل وسينمائي وفخم** → `premium_dark`
5. (نص حر) مثال: "ورق"، "لوحة مفاتيح"، "بيانو"، "قماش"، "سحر"

## Q2 — Enerji ve yoğunluk
EN: "Ne kadar yoğun olsun?"  AR: "كم تريد الصوت مزدحماً؟"
1. Sakin — yalnızca önemli anlar → yoğunluk ×0.5 (tik seslerini atla, geçişleri ve logoyu koru)
2. Akıcı ve yumuşak — her hareket için yumuşak bir ses (varsayılan) → referanstaki gibi
3. Zengin ve canlı — katmanlı, her ayrıntının bir sesi var → her ortaya çıkışa tik sesleri, her öğeye tıngırtılar, parıltılar ekle

## Q3 — Derinlik / gövde
EN: "Hafif ve ferah mı, yoksa sıcak ve güçlü bir alt tonla mı?"  AR: "خفيف وهوائي، أم مع دفء وعمق سفلي؟"
1. Yalnızca hafif ve ferah → `depth_enabled:false`
2. Altta biraz sıcaklık (varsayılan) → önemli vuruşlarda derinlik olayları, `depth_gain_db 0`
3. Derin ve sinematik → çok sayıda derinlik olayı, `depth_gain_db +2`, geçişlerin altında açılma

## İsteğe bağlı (yalnızca yanıt kararları etkileyecekse sorun)
- Nerede çalacak? (telefon / sosyal medya reels videosu / web sitesi ana görseli / büyük ekran) → ses yüksekliği hedefi (-14 sosyal medya, -16.5 varsayılan, -18 sinema)
- Dış ses veya müzik var mı? → ducking uygulayın, 1–4 kHz aralığını boş bırakın, stem dosyasını isteyin
- Beğendiğiniz bir referans var mı? (bir ürün sesi, uygulama, film) → adını belirtmelerini isteyin; bunu bir ses paletine eşleyip ince ayar yapın
- Marka sıfatları (3 kelime) → metaforları adlandırırken bunları kontrol listesi olarak kullanın
- *Yeni*, *güvenilir*, *eğlenceli*, *lüks* hissettirmeli mi? → eğlenceli: +3..+5 transpoze edin; güvenilir: majör ton, uyumsuz parlaklık yok; lüks: daha pes, daha uzun kuyruk

## Metafor sözlüğü (kullanıcı sözcükleri → tasarım)
| Sözcükler (EN / AR) | Sesteki anlamı | Palet / ayar |
|---|---|---|
| gear, mechanism, engineered / ترس، ميكانيكي مثالي | sıralı tıkırtılar, kilitlenen mandallar | `soft_gear` (varsayılan) |
| soft, silky, smooth / ناعم، حريري، سلس | yavaş ataklar, alçak geçiren filtre, üst üste binen kuyruklar | `master.lp` 12–14 kHz, uzun yankı kuyruğu |
| glass, crystal / زجاج، كريستال | armonik olmayan kısmi tonlara sahip çanlar, havadar tizler | `glass_minimal` |
| water, drops / ماء، قطرات | yukarı doğru kayan patlamalar, akışkan hışırtılar | `glass_minimal` + daha fazla `pop` |
| paper, fabric / ورق، قماش | `paper` patlamaları, kuru ve kısa kuyruk | özel: ahşap↑ yankı↓ |
| keyboard, typing / كيبورد | `keytick`/`text_burst`, düşük sesli | herhangi biri |
| magic, sparkle / سحر، لمعان | ışıltılar (tiz çan, ters çevrilmiş akorlar), pad yükselmeleri | `glass_minimal` + `reverse` akorları |
| premium, expensive / فخم | ölçülülük, düşük perde aralığı, uzun kuyruklar, boşluk | `premium_dark` |
| playful, kids / مرح، أطفال | yüksek perde aralığı, patlamalar, kısa kuyruk | `playful_pop` |
| tech, AI, futuristic / تقني، ذكاء اصطناعي | sıkı vuruş, gliss yükselmeleri, kuru oda | `mechanical_tech` |
| deep, warm, cozy / عميق، دافئ | derinlik katmanı, kabarma, düşük pad | derinlik +2 |
| comfortable, relaxing / مريح | az sayıda vuruş, uzun pad, tizlerde -26 dB'nin üzerinde hiçbir şey yok | sakin yoğunluk |

## Please provide the Markdown heading text you’d like translated.
Asla “ne düşünüyorsun?” diye sormayın. Somut bir sonraki adım önerin: *"geçişlerde daha fazla derinlik mi, yoksa daha yumuşak tizler mi istersin?"*
Referans projenin v2 sürümü (“derinlik katmanı”), kullanıcının şu cümlesinden doğdu:
"hafif tiz tondan farklı, derinliği çok değiştiren küçük yumuşak sesler ekle."
