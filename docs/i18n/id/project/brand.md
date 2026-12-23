
# Merek Resolui
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**Ide.** Namanya menyebut *Re* dan *Sol* — dua nada yang menarik telinga ke arah *Do*. Tandanya adalah *Do*: jeda yang tak pernah disebut oleh nama.
Dua nada kosong menunggu; nada penuh menetap di dalam lingkaran gaungnya. Itulah yang dilakukan keahlian ini untuk sebuah video: menemukan momen
saat gambar mencapai tempatnya dan memberinya suara yang terasa tuntas.

![Lembar merek Resolui](../../../../assets/brand/brand-sheet.png)
## Berkas (`assets/brand/`)
| Berkas | Penggunaan |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | logo horizontal, transparan. **Terang** = untuk latar belakang terang, **Gelap** = untuk latar belakang gelap |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | sama, dengan latar belakang merek |
| `resolui-mark-*.svg/.png` | simbol tanpa wordmark (avatar, favicon ≥ 32 px) |
| `resolui-icon-*.svg/.png` | ikon aplikasi/avatar membulat |
| `social-preview.png` | 1280×640 — unggah di *Settings → Social preview* |
| `brand-sheet.png` | ikhtisar |

Menggunakan logo dalam Markdown agar mengikuti tema penampil:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# Warna
| Nama | Heks | Penggunaan |
|---|---|---|
| Dusk | `#1F1B33` | tinta pada latar terang, latar gelap |
| Haze | `#F2EFF5` | kertas pada latar terang, tinta pada latar gelap |
| Sol (light) | `#D26C14` | not yang menetap pada latar terang — hanya bentuk (3.1:1) |
| Sol (dark) | `#F2A33A` | not yang menetap pada latar gelap (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | cincin gema dan bentuk sekunder — tidak pernah untuk teks |

Aturan: Sol hanya muncul pada momen resolusi · tanpa bayangan atau gradien · wordmark adalah *Resol* (semibold) + *ui* (regular).
Jenis huruf: **Google Sans** (SIL OFL). SVG berisi teks yang sudah diubah menjadi outline, jadi font tidak diperlukan untuk menampilkannya.
Buat ulang semuanya dengan `python tools/build_brand_assets.py --font GoogleSans.ttf`.