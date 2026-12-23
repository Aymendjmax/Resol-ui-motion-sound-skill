
# Resoluiブランド

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**アイデア。** 名前には *Re* と *Sol* — 耳を *Do* へと引き寄せる二つの音がある。マークは *Do*：名前が決して口にしない休符。
二つの中空の音符が待ち、塗りつぶされた音符がそのエコーの輪の中に落ち着く。このスキルが動画に対して行うのも同じことだ。映像が着地する瞬間を見つけ、
解決へと導く音を与える。

![Resoluiのブランドシート](../../../../assets/brand/brand-sheet.png)

## ファイル（`assets/brand/`）
| ファイル | 用途 |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | 横長ロゴ、透過背景。**Light** = 明るい背景用、**Dark** = 暗い背景用 |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | 同じロゴ、ブランド背景付き |
| `resolui-mark-*.svg/.png` | ワードマークのないノーツ（アバター、32 px 以上のファビコン） |
| `resolui-icon-*.svg/.png` | 角丸のアプリアイコン／アバターアイコン |
| `social-preview.png` | 1280×640 — *Settings → Social preview* でアップロード |
| `brand-sheet.png` | 概要 |

閲覧者のテーマに合わせて表示されるように、Markdown でロゴを使用する場合：
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# 色彩
| 名前 | 16進数 | 用途 |
|---|---|---|
| Dusk | `#1F1B33` | 明るい背景ではインク、暗い背景 |
| Haze | `#F2EFF5` | 明るい背景では紙、暗い背景ではインク |
| Sol (light) | `#D26C14` | 明るい背景での定着した音 — 形状のみ (3.1:1) |
| Sol (dark) | `#F2A33A` | 暗い背景での定着した音 (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | エコーリングと二次的な形状 — テキストには使用しない |

ルール: Sol は解決の瞬間にのみ表示 · 影やグラデーションは使用しない · ワードマークは *Resol* (セミボールド) + *ui* (レギュラー)。
書体: **Google Sans** (SIL OFL)。SVG にはアウトライン化されたテキストが含まれているため、表示にフォントは不要です。
`python tools/build_brand_assets.py --font GoogleSans.ttf` ですべてを再生成してください。
