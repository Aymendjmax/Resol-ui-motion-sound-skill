
# Değişiklik Günlüğü
Bu projedeki kayda değer tüm değişiklikler burada belgelenmiştir. Biçim: [Keep a Changelog](https://keepachangelog.com/), sürümler [SemVer](https://semver.org/) standardını izler.

## Yayımlanmamış
- Beceri: yeni `references/craft.md` (istemciyi anlama, tamamlama) ve `references/sources.md`; Arapça teori kılavuzu `docs/guides/` konumuna taşındı.
- Belgeler türe göre gruplandırıldı (`start/`, `guides/`, `project/`), `docs/i18n/` altında her dil için bir klasör oluşturuldu; başlangıç kılavuzu tüm dillere çevrildi.
- Web sitesi, önceden oluşturulmuş statik sayfalar olarak yeniden kuruldu: daha hızlı ilk çizim, bulanıklık filtreleri olmadan kaydırmaya uyum sağlayan arka plan, kesintisiz önce/sonra oynatıcı, gruplandırılmış belgeler kenar çubuğu ve vurgulanmış kod.
- `analyze_video.py`: hareket aşaması, klibi arabelleğe almak yerine `ffmpeg` kaynağından kareleri akış olarak alıyor; böylece en yüksek bellek kullanımı
  her uzunlukta sabit kalıyor (~220 MB): 2 dakikalık bir klip eskiden OOM nedeniyle sonlandırılıyordu. Video `ffprobe` artık okuyamadığında,
  `KeyError` yerine anlaşılır bir mesajla çıkıyor.

## [1.0.0] — 2026-12-21
### Eklendi
- **Resolui** markası: logo (açık/koyu, SVG + PNG, metin ana hatlara dönüştürülmüş), amblem, uygulama simgesi, sosyal medya önizlemesi, marka sayfası.
- Kurulum yapılabilir beceri klasörü `resolui/` (`SKILL.md`, `references/`, `palettes/`, `scripts/`) etrafında yeniden yapılandırılmış depo.
- Tek bir şablondan oluşturulan çok dilli README (13 dil) (`tools/build_readmes.py`).
- Örnek: sessiz kaynak video + sesli sonuç + ses haritası + olay sayfası + orijinal betikler.
- "Örneğin nasıl oluşturulduğu" yazısı (İngilizce, Arapça), başlangıç kılavuzu, mimari, marka yönergeleri.
- Duman testleri ve GitHub Actions CI; issue/PR şablonları; katkıda bulunma, güvenlik ve davranış belgeleri.

### Motor (ön sürüm prototipinden)
- 5 kimlik paleti, derinlik katmanı, pad yatağı ve üreteçlere sahip etkinlik sayfası oluşturucusu (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`).
- Araçlar: `analyze_video`, `draft_events`, `render`, `master_mux` (LUFS + sınırlayıcı + çoklayıcı), `verify` (spektrum, eşitleme kaymaları, bayraklar).
