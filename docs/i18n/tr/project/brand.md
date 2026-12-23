
# Resolui markası

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**Fikir.** Adı *Re* ve *Sol* der — kulağı *Do*'ya çeken iki nota. İşaret *Do*'dur: adın hiç söylemediği geri kalan.
İçi boş iki nota bekler; dolu nota yankı halkasının içine yerleşir. Bu becerinin bir video için yaptığı şey budur: görüntünün oturduğu anı bulur
ve ona uyumlu bir sona ulaşan ses verir.

![Resolui marka sayfası](../../../../assets/brand/brand-sheet.png)

## Dosyalar (`assets/brand/`)
| Dosya | Kullanım |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | yatay logo, şeffaf. **Light** = açık arka planlar için, **Dark** = koyu arka planlar için |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | aynı, marka arka planıyla |
| `resolui-mark-*.svg/.png` | sözcük işareti olmadan notalar (avatarlar, favicon'lar ≥ 32 px) |
| `resolui-icon-*.svg/.png` | yuvarlak uygulama/avatar simgesi |
| `social-preview.png` | 1280×640 — *Settings → Social preview* bölümüne yükleyin |
| `brand-sheet.png` | genel bakış |

Logonun Markdown'da görüntüleyenin temasını izleyecek şekilde kullanılması:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# Renkler
| Ad | Hex | Kullanım |
|---|---|---|
| Dusk | `#1F1B33` | açık zeminde mürekkep, koyu arka plan |
| Haze | `#F2EFF5` | açık zeminde kâğıt, koyu zeminde mürekkep |
| Sol (light) | `#D26C14` | açık arka planlarda çözümlenmiş nota — yalnızca şekiller (3.1:1) |
| Sol (dark) | `#F2A33A` | koyu arka planlarda çözümlenmiş nota (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | yankı halkası ve ikincil şekiller — asla metin değil |

Kurallar: Sol yalnızca çözülme anında görünür · gölge veya gradyan yok · wordmark *Resol* (semibold) + *ui* (regular) şeklindedir.
Yazı tipi: **Google Sans** (SIL OFL). SVG'ler ana hatları belirlenmiş metin içerir; bu nedenle görüntülemek için yazı tipi gerekmez.
`python tools/build_brand_assets.py --font GoogleSans.ttf` ile her şeyi yeniden oluşturun.
