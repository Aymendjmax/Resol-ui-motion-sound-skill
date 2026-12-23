<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="300">
</picture>

# Örnek nasıl oluşturuldu

**63 KB'lık bir teori kılavuzundan ve sessiz 17 saniyelik bir reklamdan yeniden kullanılabilir bir yapay zekâ becerisine — gerçek çalışma oturumunun özeti.**

[← README'ye geri dön](../README.md) · [العربية](../../ar/guides/how-we-built-it.md)
</div>

---

## Rakamlarla sonuç

| | |
|---|---|
| Kaynak | 17.48 s · 1276×718 · 30 fps ürün reklamı, kullanışlı ses yok ([`source_silent.mp4`](../../../../examples/clyro/source_silent.mp4)) |
| Sonuç | [`result_v2_with_sound.mp4`](../../../../examples/clyro/result_v2_with_sound.mp4) — video akışı dokunulmadan kopyalandı, yeni ses eklendi |
| Olaylar | 110 ses olayı (≈ 75 ana katman + 35 derinlik katmanı), bir tonal anahtar, bir pad zemini |
| Ses yüksekliği | −16.5 LUFS entegre · LRA ≈ 6 LU · gerçek tepe −1.7 dBFS |
| Senkronizasyon | ses transientleri, ölçülen hareket tepelerinin ±50 ms aralığına denk geliyor (yazma sonrası kilitlenmeler bilerek daha geç) |
| Render süresi | bir dizüstü bilgisayar CPU'sunda ≈ 3 saniye |

## Yedi adımda yolculuk

### 1 · Hazır ayarlarla değil, teoriyle başlayın
Oturum, uzun bir ses tasarımı kılavuzuyla ([`sound-design-guide-ar.md`](sound-design-guide-ar.md))
ve tek bir talimatla başladı: *fikri anla, ardından bu kılavuzun öğrettikleri hakkında daha fazla araştırma yap.* Ek araştırmalar,
sonraki her şeyi şekillendiren üç şey ekledi: Apple'ın *Designing Sound*
konuşmasındaki **"sesi hareketten tasarla"** ilkeleri (seyrek, yumuşak, etkileşime bağlı), Remotion'da uygulandığı şekliyle **kare tabanlı ses zamanlaması** ve
kısa videolar için **ses yüksekliği uygulamaları** (−14…−16 LUFS, gerçek tepe ≤ −1 dBFS; bir kural değil, teamül).

### Teknik özellikleri değil, metaforu kavrayın
Kullanıcı frekanslardan söz etmedi. Özünde şunu söyledi: *önce markayı anla, sonra çok yumuşak, rahat,
2026 tarzı sesler üret — pürüzsüz, üst üste binen, "sanki yeni, mekanik açıdan kusursuz bir dişliyi hafif ve yumuşak bir sesle çeviriyormuşsun gibi."*
Bu tek cümle, tasarım brifine ve becerideki **görüşme adımının** çıkış noktasına dönüştü: insanlar sesi
*nesneler ve hisler* üzerinden tarif eder, dolayısıyla yapay zekâ nesneyi sormalıdır.

### 3 · Videoyu bir partisyon gibi okuyun
Hiçbir şey işitmeden AI, görüntünün bir “puanını” çıkardı:
1. hikâyeyi anlamak için her 0.5 s'de bir iletişim sayfası (kendini inşa eden bir mağaza → "hire a developer" → "seven apps" → istem → aktarım → logo);
2. tam anları bulmak için **kare başına hareket enerjisi** (sert bir kesme ~100, bir öğenin yerine oturması ~10, metin değişimi ~3);
3. belirsiz anları netleştirmek için yakınlaştırılmış montajlar (bir saniyenin çevresindeki 10 kare) — ör. ekrana kesmeyle gelmeyen, *büyüyerek* ekrana yayılan mavi bir hap.

Karelerden okunan kimlik: krem + elektrik mavisi, yuvarlak grotesk yazı tipi, sevimli bir bulut maskotu, cam görünümlü kullanıcı arayüzü kartları → *sevecen, modern, sakin*.

### 4 · Küçük bir ses dili tasarlayın
Tek bir dizi (Re majör pentatonik); böylece her örtüşme uyumludur ve tek bir ses dili:

| Görsel | Ses |
|---|---|
| öğe belirir | yumuşak bir pat sesi + ahşap tıkırtı + minicik cam parıltısı |
| yazılan kelime | hafif tuş tıkırtıları → yükselen bir "kilit" tıklaması (her kelimede bir dizi basamağı yükselir) |
| tam ekran geçişi | yükselen bir hava uğultusu → kesme noktasında *biten* ters çevrilmiş bir akor → yastık gibi bir gümbürtü |
| 0→100 % yükleyici | yüzde sayacıyla tam olarak aynı hızda hızlanan bir mandal sesi |
| logo | yavaşlayan mandal sesi → görünme karesinde **kilit** → sıcak bir Readd9 akoru |
| "eski yöntem" (fatura) | daha pes, daha kuru, kâğıt hışırtısı — kontrast, çözümü daha parlak kılar |
| yapıştırıcı | her bölümde akor değiştiren ve geçişlerde yükselen bir pad katmanı |

### 5 · Oluştur → ölç → düzelt
Her şey NumPy/SciPy ile sentezleniyor (örnek sesler veya lisanslama yok). İlk render kâğıt üzerinde kulağa iyi geldi, ancak ölçümleri geçemedi
— bu yüzden doğrulama becerinin bir parçası:

| Bulgu | Düzeltme |
|---|---|
| yankı *kuru sesten daha yüksekti* (−20’e karşı −33 dB RMS) → bulanık | ıslak ses ≈ −8 dB’ye ölçeklendi |
| 7 tıklamalı "seven apps" anında ses +9 dB sıçradı | her tıklama −3 dB, akor −2 dB |
| −47 dBFS’deki pad duyulmuyordu | olayların altında −23 dB’ye yükseltildi |
| sınırlayıcı > 2 dB devreye girdi | sınırlayıcıya yüklenmek yerine en yüksek sesli olayların düzeyi düşürüldü |

Son master: kazanç −16.5 LUFS’ye ayarlandı, sınırlayıcı −1.5 dBFS’de, 24-bit/48 kHz WAV, AAC 256k, değiştirilmemiş video akışıyla birleştirildi.

![Hareket zirvelerinin bulunduğu son miksin spektrogramı](../../../../assets/media/qa-spectrogram.png)

### 6 · Tek cümlelik geri bildirim v2'yi oluşturdu
Kullanıcının v1'e tepkisi *"mükemmel"* oldu ve ardından net bir istekte bulundu: *derinliği değiştiren, hafif tiz tondan farklı, küçük ve yumuşak sesler ekle.* → önemli anların altına bir **derinlik katmanı** (sıcak, düşük `tock`'lar, `bloom`'lar ve ≥ 90 Hz darbeler):
hapın patlaması, yazılan her sözcüğün kilitlenmesi, maskotun yükselmesi, Shopify'ın şaklaması, yükleyicinin kalp atışı, logonun kilitlenmesi.
Bant dengesi, üst frekanslar biraz düşürülerek 80–300 Hz bandında −6.3 dB'den −4.4 dB'ye taşındı — daha sıcak, daha yüksek sesli değil.

### 7 · Onu bir ürüne dönüştürün
Tek seferlik betik bir **olay çizelgesi motoruna** dönüştü: `events.json` (ne zaman ne olur) + bir **palet** (markanın nasıl
bir tınısı olduğu) → render. Ardından kılavuz, röportaj soruları, kimlik tarifleri ve bir kullanım kılavuzu yazıldı; böylece
başka bir yapay zekâ bu süreci *herhangi bir* sessiz videoda yineleyebilir. Son olarak projeye kendi kimliği verildi: **Resolui** — bekleyen iki boş nota
(*Re*, *Sol*) ve yerini bulmuş tek bir dolu nota (*Do*); becerinin bir video için yarattığı his.

## Bu oturumdan neler kopyalanmalı

1. **Parametreler yerine bir metafor isteyin**.
2. **Önce bakın**: herhangi bir sesten önce hareket zirveleri + kareler.
3. **Tek bir tuş, tek bir gramer**, az sayıda ses, yumuşak ataklar.
4. **Her şeyi ölçün** (LUFS, spektrum, başlangıç ofsetleri) — ölçülmemiş ses teslim etmeyin.
5. **Tek bir somut cümleyle yineleyin** ("daha fazla derinlik", "daha yumuşak tizler") ve sürümleri saklayın.

### Bu iş akışını yeniden üreten istem şablonu
> *İşte sessiz bir video ve ses tasarımı rehberimiz. Önce karelerden marka kimliğini anlayın. Ardından **[metaforunuz]** gibi yumuşak, rahat ve çağdaş bir ses tasarlayın — akıcı ve iç içe geçen. Hareketle senkronize edin, −16.5 LUFS düzeyinde master’layın ve bana sesli videoyla birlikte WAV dosyasını gönderin.*
