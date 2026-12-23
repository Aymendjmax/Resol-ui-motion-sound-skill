UI Reklamları ve Hareketli Grafikler İçin Ses Efektleri Tasarlama ve Üretme Kapsamlı Rehberi

Modern Product Sound Design · UI Motion Graphics · Audio Production

Sürüm: 1.0
Dil: Arapça
Amaç: Hazır ses efektleri indirmekle yetinmek yerine, ses efektleri tasarlamayı ve sıfırdan üretmeyi öğrenmek.

---

İçindekiler

1. Hangi alanı öğreniyoruz?
2. Görüntü ve ses arasındaki ilişkiyi anlamak
3. Anlaşılması gereken ses temelleri
4. Ses efekti aileleri
5. Ses üretme yöntemleri
6. Elektronik üretimle ses tasarlama Synthesis
7. Kayıtla ses üretme Foley & Field Recording
8. Ses katmanları oluşturma Sound Layering
9. Ses işleme Audio Processing
10. Ses hareketi tasarlama Whoosh & Sweep
11. Kullanıcı arayüzü sesleri tasarlama UI Sound Design
12. Ürün ses kimliğini tasarlama
13. Sesi hareketle senkronize etme Animation Sync
14. Araçlar ve yazılımlar
15. Ücretsiz ses kaynakları
16. Lisanslar ve kullanım hakları
17. Ses efekti kütüphanesini düzenleme
18. Reklam üretimi için eksiksiz iş akışı
19. Adım adım uygulamalar
20. Miksaj ve dışa aktarma
21. Yaygın hatalar
22. Sıfırdan eğitim planı
23. Uygulamalı alıştırmalar
24. Sonucu değerlendirme ölçütleri
25. Terimler sözlüğü
26. Son kontrol listesi
27. Kaynaklar

---

1. Hangi alanı öğreniyoruz?

Bu rehberin hedeflediği alan, çeşitli uzmanlıkların birleşimidir:

- Sound Design: Ses tasarlama ve ses kimliği oluşturma.
- UI Sound Design: Arayüzlerle etkileşim sesleri tasarlama.
- Product Sound Design: Dijital ürünün karakterini ifade eden sesi tasarlama.
- Motion Graphics Sound Design: Hareketlere, geçişlere ve hareketli öğelere eşlik eden sesleri tasarlama.
- Foley: Gerçekçi sesleri kaydedip yeni efektler üretmek için kullanma.
- Sound Synthesis: Elektronik sesleri sıfırdan üretme.
- Audio Post-production: Sesi işleme, miksajını yapma ve son video için hazırlama.

Bu uzmanlıklar aynı şey değildir, ancak profesyonel bir dijital reklam üretiminde iç içe geçer.

1.1 Ulaşmak istediğimiz sonuç nedir?

Bir uygulama reklamı hayal edin:

- Uygulamanın logosu görünür.
- Bir kart ekranın yan tarafından hareket eder.
- Kullanıcı bir düğmeye basar.
- Yeni bir pencere açılır.
- İstatistik rakamları hızla değişir.
- Bir düğmenin durumu OFF konumundan ON konumuna geçer.
- Bir başarı mesajı görünür.
- Reklam, logonun görünmesiyle biter.

İstenen şey, tüm bu olaylara birer ses eklemek değildir.

İstenen şey, her birinin işlevi, karakteri ve uygun zamanlaması olan, birbiriyle uyumlu sesler tasarlamaktır.

Örneğin:

Görsel olay| Ses fikri
Logonun görünmesi| Marka için ayırt edici kısa bir ses
Kartın görünmesi| Hareket hissi veren yumuşak bir Pop
Düğmeye basılması| Hassas bir Click veya Tap
Toggle'ın etkinleştirilmesi| Tick veya Switch
Pencerenin görünmesi| Hafif bir Whoosh ile Pop
Hareketli sayaç| Digital Ticks veya Data Blips
İşlemin başarılı olması| Confirmation Tone
Sahneler arasındaki geçiş| Sweep veya Transition
Bir öğenin kaybolması| Reverse veya Soft Tail

Bunlar yalnızca örneklerdir; her düğmenin ses çıkarması gerektiğine dair bir kural yoktur.

1.2 İyi bir sesi iyi yapan nedir?

Bu alandaki iyi bir ses:

1. Net olmalıdır: Sesi çok açmaya gerek kalmadan ayırt edilebilmelidir.
2. Uygun olmalıdır: Gördüğümüz hareketin niteliğini yansıtmalıdır.
3. Tutarlı olmalıdır: Aynı ses kimliğine ait olmalıdır.
4. Gerektiğinde kısa olmalıdır: Sahnenin önüne geçmemelidir.
5. Doğru zamanlanmalıdır: Doğru anda gerçekleşmelidir.
6. Rahatsız edici olmamalıdır: Tekrarlandığında yorucu hâle gelmemelidir.
7. Temiz olmalıdır: İstenmeyen parazit veya ses kırpılması içermemelidir.

Apple'ın ses tasarımı yönergeleri, sesin ürünün estetiğine uygun, net ve rahatsız edici olmaması ve ölçülü kullanılması gerektiğini vurgular. Ayrıca sessizliğin yalnızca sesin yokluğu değil, tasarımın önemli bir parçası olduğuna dikkat çeker.

---

2. Görüntü ve ses arasındaki ilişkiyi anlamak

Herhangi bir ses üretmeden önce görsel olarak ne olduğunu anlamalısınız.

2.1 Ses bir süs değildir

Ses farklı işlevler görür:

Birinci işlev: Feedback

İzleyiciye bir olayın gerçekleştiğini bildirmek.

Örnek: Bir düğmeye basılmasının ardından Click sesi gelmesi.

İkinci işlev: Emphasis

Önemli bir görsel olayı vurgulamak.

Örnek: Öne çıkan bir kartın görünmesinin ardından hafif bir Pop gelmesi.

Üçüncü işlev: Movement

Harekete hız veya yön hissi vermek.

Örnek: Bir pencerenin soldan sağa geçişine kısa bir Sweep sesinin eşlik etmesi.

Dördüncü işlev: Personality

Ürüne sesli bir kişilik kazandırmak.

Örnek: Bir finans uygulaması temiz ve hassas sesler kullanabilirken, yaratıcı bir uygulama daha eğlenceli sesler kullanabilir.

Beşinci işlev: Hierarchy

Öğelerin önemini belirlemek.

Küçük bir düğmenin görünme sesiyle şirket logosunun görünme sesinin aynı olması mantıklı değildir.

2.2 Hareketi analiz ederek başlayın

Reklamı izlerken şunları sorun:

- Hangi öğe hareket etti?
- Aniden mi yoksa yavaş yavaş mı göründü?
- Hızlı mı yoksa yavaş mı hareket etti?
- Aniden mi yoksa kademeli olarak mı durdu?
- Bir çarpışma veya temas oldu mu?
- Öğe ağır mı, hafif mi?
- Hareket temel mi, ikincil mi?
- Gerçekten bir sese ihtiyaç var mı?

Örnek:

Bir kart alttan görünür ve ekranın ortasında durur.

Analiz:

1. Hareketin başlangıcı: Bir kalkış hissi gerekebilir.
2. Hareket sırasında: Yumuşak bir Whoosh gerekebilir.
3. Durma anı: Hafif bir Pop veya Tap gerekebilir.
4. Durduktan sonra: Çok kısa bir Tail eklenebilir.

Dört katmanın tümünü her zaman kullanmak gerekmez.

2.3 Sound Map

Ses haritası, görsel olayları seslerle ilişkilendiren bir tablodur.

Örnek:

Zamanlama| Olay| Ses| Öncelik
00:00| Logonun görünmesi| Logo Sound| Yüksek
00:01| Başlığın görünmesi| Soft Pop| Orta
00:02| Ekran geçişi| Whoosh| Orta
00:03| Düğmeye basılması| Click| Yüksek
00:04| Kartın görünmesi| Pop + Tick| Orta
00:06| Rakamların hareketi| Data Blips| Düşük
00:08| Başarı mesajı| Confirmation| Yüksek
00:10| Reklamın bitişi| Logo Sound| Yüksek

Bu harita gelişigüzel seçimleri önler ve sesleri dağıtmanıza yardımcı olur.

---

3. Anlaşılması gereken ses temelleri

Başlamadan önce akademik düzeyde ses mühendisliği eğitimi almanız gerekmez; ancak çalışmanızın kalitesini doğrudan etkileyecek temel kavramlar vardır.

3.1 Frequency — frekans

Frekans, ses dalgasının saniyedeki titreşim sayısıdır ve Hertz veya Hz birimiyle ölçülür.

Basitçe:

- Düşük frekans: Derin ses.
- Orta frekans: Daha net ve belirgin ses.
- Yüksek frekans: Keskin veya parlak ses.

Yaklaşık örnekler:

Aralık| Yaygın izlenim
20–100 Hz| Çok derin
100–300 Hz| Gövde ve dolgunluk
300–2000 Hz| Birçok sesin netliğinde önemli bir bölüm
2000–6000 Hz| Ayrıntılar ve belirginlik
6000–12000 Hz| Parlaklık ve keskin ayrıntılar
12000 Hz ve üzeri| Hava ve yüksek ayrıntılar

Bunlar yaklaşık aralıklardır; her ses için sabit sınırlar değildir.

UI efektlerinde orta ve yüksek frekanslar ayrıntıları belirginleştirmek için önemli olabilir. Öte yandan, özellikle küçük telefon hoparlörlerinden dinlerken düşük frekanslar her zaman işe yaramayabilir.

3.2 Amplitude — genlik

Genlik, ses sinyalinin gücüyle ilişkilidir.

Genlik yükseldikçe sinyal düzeyi artar; ancak bu, sesin mutlaka daha güzel olduğu anlamına gelmez.

Aşırı yüksek ses rahatsız edici olabilir veya Clipping'e yol açabilir.

3.3 Decibel — desibel

Ses düzeylerini veya bunlardaki değişimleri ifade etmek için dB birimi kullanılır.

Dijital programlarda genellikle dijital üst sınıra göre sinyal düzeyini ölçen dBFS değerini görürsünüz.

- 0 dBFS üst sınırdır.
- Negatif değerler daha düşük düzey anlamına gelir.
- Dijital sınırın aşılması Clipping'e yol açar.

3.4 Waveform — dalga biçimi

Dalga biçimi, ses sinyalinin zaman içindeki değişiminin görsel gösterimidir.

Temel biçimler şunlardır:

- Sine Wave: Yumuşak ve basit bir dalga.
- Square Wave: Harmonikler açısından zengin, dijital veya keskin bir karakter veren dalga.
- Sawtooth Wave: Harmonikler açısından zengin bir dalga.
- Triangle Wave: Sinüs dalgasına benzer, ancak harmonik içeriği farklıdır.
- Noise: Geniş bir frekans aralığında bileşenler içeren, periyodik olmayan sinyal.

Bu biçimler elektronik ses üretirken önemlidir.

3.5 Envelope — ses zarfı

Zarf, ses düzeyinin zaman içinde nasıl değiştiğini açıklar.

En bilinen modellerinden biri ADSR'dir:

- Attack: Sesin tepe düzeyine ulaşmasının ne kadar sürdüğü.
- Decay: Tepe düzeyinden devam düzeyine düşüş.
- Sustain: Olay devam ederken sesin düzeyi.
- Release: Olay sona erdikten sonra sesin kaybolmasının ne kadar sürdüğü.

Örnek:

Kısa bir Click çok hızlı bir Attack'a ve kısa bir Release'e sahip olabilir.

Elektronik bir pencere sesi ise hızlı bir Attack'a ve biraz daha uzun bir Release'e sahip olabilir.

3.6 Transient — keskin başlangıç

Transient, sesin ilk ve hızlı bölümüdür; genellikle olayın ne zaman gerçekleştiğini belirlemeye yardımcı olur.

Örneğin:

- Tıklamanın başlangıcı.
- Hafif bir vuruş.
- Küçük bir çarpma.
- Bir tuş sesinin başlangıcı.

Ses çok yumuşaksa ve belirgin bir Transient içermiyorsa, ne zaman gerçekleştiği belirsiz gelebilir.

Çok keskinse rahatsız edici hâle gelebilir.

3.7 Timbre — ses karakteri

İki sesin frekansları ve düzeyleri yaklaşık olarak aynı olsa bile birbirinden farklı duyulmasını sağlar.

Ses şu karakterlerden birine sahip olabilir:

- Metalik.
- Cam gibi.
- Plastik.
- Yumuşak.
- Dijital.
- Havadar.
- Ahşap.
- Mekanik.

Ses karakterini seçmek, ürün kimliği oluşturmanın en önemli unsurlarından biridir.

3.8 Pitch — ses perdesi

Pitch, sesin yüksek veya alçak duyulmasıdır.

Pitch'i yükseltmek sesi daha küçük, daha hafif veya daha keskin; düşürmek ise daha derin veya daha ağır hissettirebilir.

Ancak etki, orijinal malzemeye ve işleme yöntemine bağlıdır.

3.9 Duration — süre

Süre, ses efektinin kimliğinde temel bir unsurdur.

Aynı ses:

- Kısa olduğunda hızlı ve doğrudan duyulabilir.
- Biraz uzadığında yumuşak hissedilebilir.
- Daha uzun bir kuyruğa sahip olduğunda ağır hissedilebilir.
- Yavaşça yükselip aniden kesildiğinde gerginlik yaratabilir.

Tüm efektler için ortak bir süre yoktur.

---

4. Ses efekti aileleri

Bunlar, yazılım ve uygulama reklamlarında ve hareketli grafiklerde ihtiyaç duyacağınız en önemli ses aileleridir.

4.1 Click / Tap / Tick

Etkileşimi veya teması belirten çok kısa sesler.

Kullanım alanları:

- Düğmeye basma.
- Bir öğeye tıklama.
- Bir seçeneği etkinleştirme.
- Bir öğeyi seçme.
- Küçük bir seçimi onaylama.

Olası özellikleri:

- Kısa süre.
- Net bir başlangıç.
- Küçük bir ses gövdesi.
- Kısa veya hiç olmayan bir kuyruk.

Yaklaşık farkları:

- Click: Tıklama.
- Tap: Daha yumuşak bir dokunuş.
- Tick: Küçük bir mekanizmanın hareketini andıran hassas bir ses.

4.2 Pop

Bir şeyin görünmesi veya genişlemesi hissi veren kısa bir ses.

Kullanım alanları:

- Kartın görünmesi.
- Pencerenin görünmesi.
- Bir öğenin düğmeden çıkması.
- Bildirimin görünmesi.
- Bir öğenin yerine oturması.

Pop şu karakterlerden birine sahip olabilir:

- Yumuşak.
- Plastik.
- Dijital.
- Havadar.
- Biraz derin.

4.3 Confirmation Sounds

Bir olayın başarılı veya tamamlanmış olduğunu onaylayan sesler.

Kullanım alanları:

- İşlemin başarılı olması.
- Dosyanın kaydedilmesi.
- Yüklemenin tamamlanması.
- Bir ayarın etkinleştirilmesi.
- Oturum açmanın başarılı olması.

Ses tek bir notadan veya iki kısa notadan oluşabilir.

Önemli olan, net olması ve sıradan gezinme seslerinden farklılaşmasıdır.

4.4 Whoosh / Sweep

Hareket ve geçiş sesleri.

Kullanım alanları:

- Sahne geçişi.
- Kart hareketi.
- Bir öğenin ekranın yanından girmesi.
- Bir öğenin çıkması.
- Kamera hareketi.
- Başlığın hızlı hareketi.

Ses şu karakterlerden birine sahip olabilir:

- Air Whoosh.
- Digital Sweep.
- Soft Sweep.
- Reverse Sweep.
- Short Transition.

4.5 Mechanical / Detent / Latch

Mekanik bir düzenek hissi veren sesler.

Kullanım alanları:

- Toggle.
- Slider.
- Switch.
- Bir kartın yerine oturması.
- Bir öğenin kilitlenmesi veya açılması.
- Teknik karakterli arayüz hareketleri.

Kayıtlı seslerden veya sentetik katmanlardan oluşturulabilir.

4.6 Digital Blips

Kısa elektronik sesler.

Kullanım alanları:

- Rakamların değişmesi.
- Veriler.
- İstatistikler.
- Bilgilerin görünmesi.
- Yapay zekâ arayüzleri.
- Yükleme.
- Göstergelerin hareketi.

Kısa bir notadan veya art arda gelen bir dizi notadan oluşabilir.

4.7 Data / Count-up

Değişen rakamlara eşlik eden sesler.

Örnek:

0'dan 1000'e çıkan sayaç.

Hareket sırasında hızı veya perdesi değişen Ticks ya da Blips sesleri kullanılabilir.

Her rakama mutlaka bir ses vermeyin; bu gürültüye dönüşebilir.

4.8 Air / Texture

Hareket veya alan hissi katan hafif ses katmanları.

Örneğin:

- Air.
- Soft Hiss.
- Subtle Noise.
- Texture.
- Light Rumble.

Bunlar çok dikkatli kullanılmalı ve genellikle düşük düzeyde tutulmalıdır.

4.9 Reverse Sounds

Hareketi belirli bir ana doğru çekiyormuş gibi duyulan sesler.

Bazen şunlardan önce kullanılır:

- Logonun görünmesi.
- Önemli bir geçiş.
- Bir öğenin ortaya çıkması.
- Görsel bir çarpışma.
- Bir sahnenin başlangıcı.

Başka bir ses ters çevrilerek veya Noise ve Volume Envelope kullanılarak üretilebilir.

4.10 Logo Stings

Markayı temsil eden kısa bir ses.

Yalnızca güçlü bir vuruş sesi değildir; ayırt edilebilen bir ses imzasıdır.

Şunlardan oluşabilir:

- Nota.
- Pop.
- Digital Blip.
- Havadar katman.
- Kısa frekans hareketi.

---

5. Ses üretme yöntemleri

Öğrenmeniz gereken dört temel yöntem vardır.

5.1 Synthesis — sentezleme

Ses üreteçleri kullanarak elektronik bir sesi sıfırdan oluşturmak.

Şunlar için uygundur:

- Clicks.
- Blips.
- Tones.
- Digital Pops.
- Sweeps.
- R
https://www.audacityteam.org/manual/generators/ https://www.audacityteam.org/ https://www.reaper.fm/ https://www.blackmagicdesign.com/products/davinciresolve https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://kenney.nl/ https://freesound.org/ https://pixabay.com/sound-effects/ https://developer.apple.com/videos/play/wwdc2017/803/ https://www.acoustics.asn.au/conference_proceedings/AAS2025/papers/p125.pdf https://onlinelibrary.wiley.com/doi/10.1155/hbe2/5925146 https://pub.dega-akustik.de/ICA2019/data/articles/000354.pdf https://m2.material.io/design/sound/about-sound.html https://design.samsung.com/global/contents/one-ui/download/oneui_design_guide_eng.pdf https://www.audacityteam.org/manual/generators/ https://www.audacityteam.org/manual/menu-bar/generate/ https://www.audacityteam.org/manual/effects/noise-removal-and-repair/noise-reduction/ https://support.audacityteam.org/audio-editing/reducing-dynamic-range-compressor-limiter https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://freesound.org/ https://freesound.org/help/faq/ https://pixabay.com/sound-effects/