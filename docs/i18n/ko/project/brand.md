
# Resolui 브랜드

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**아이디어.** 이름은 *Re*와 *Sol*을 말합니다 — 귀를 *Do* 쪽으로 끌어당기는 두 음입니다. 표식은 *Do*입니다. 이름이 한 번도 말하지 않는 나머지 음이죠.
속이 빈 두 음이 기다리고, 속이 꽉 찬 음은 메아리 고리 안에 자리 잡습니다. 이것이 이 스킬이 영상에 하는 일입니다. 화면이 도달하는 순간을 찾아내고, 그 장면을 매듭짓는 소리를 더합니다.

![Resolui 브랜드 시트](../../../../assets/brand/brand-sheet.png)

## 파일 (`assets/brand/`)
| 파일 | 용도 |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | 가로형 로고, 투명 배경. **Light** = 밝은 배경용, **Dark** = 어두운 배경용 |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | 동일한 로고, 브랜드 배경 포함 |
| `resolui-mark-*.svg/.png` | 워드마크가 없는 노트(아바타, 파비콘 ≥ 32 px) |
| `resolui-icon-*.svg/.png` | 둥근 앱/아바타 아이콘 |
| `social-preview.png` | 1280×640 — *Settings → Social preview*에 업로드 |
| `brand-sheet.png` | 개요 |

뷰어의 테마를 따르도록 Markdown에서 로고 사용하기:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# 색상
| 이름 | Hex | 용도 |
|---|---|---|
| Dusk | `#1F1B33` | 밝은 배경의 잉크, 어두운 배경 |
| Haze | `#F2EFF5` | 밝은 배경의 종이, 어두운 배경의 잉크 |
| Sol (light) | `#D26C14` | 밝은 배경에서 안정된 노트 — 도형에만 사용 (3.1:1) |
| Sol (dark) | `#F2A33A` | 어두운 배경에서 안정된 노트 (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | 에코 링과 보조 도형 — 텍스트에는 절대 사용하지 않음 |

규칙: Sol은 해소되는 순간에만 나타남 · 그림자나 그라데이션 없음 · 워드마크는 *Resol* (세미볼드) + *ui* (레귤러)입니다.
서체: **Google Sans** (SIL OFL). SVG에는 윤곽선으로 변환된 텍스트가 포함되어 있으므로 표시하는 데 글꼴이 필요하지 않습니다.
`python tools/build_brand_assets.py --font GoogleSans.ttf`로 모든 것을 다시 생성합니다.
