
# Resolui 品牌

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**构想。** 名字里有 *Re* 和 *Sol*——两个音符，引领耳朵走向 *Do*。标记就是 *Do*：名字始终未曾说出的那个休止。
两个空心音符静候着；实心音符落入它的回声环中。这就是这项技能为视频所做的事：找到画面落定的那一刻，
并为它配上一个圆满收束的声音。

![Resolui 品牌视觉规范](../../../../assets/brand/brand-sheet.png)

## 文件（`assets/brand/`）
| 文件 | 用途 |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | 水平版徽标，透明背景。**浅色** = 用于浅色背景，**深色** = 用于深色背景 |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | 同上，带品牌背景 |
| `resolui-mark-*.svg/.png` | 不带文字标志的图标（头像、≥ 32 px 的网站图标） |
| `resolui-icon-*.svg/.png` | 圆角应用/头像图标 |
| `social-preview.png` | 1280×640 — 在 *设置 → 社交预览* 中上传 |
| `brand-sheet.png` | 概览 |

在 Markdown 中使用徽标，使其遵循查看者的主题：
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# 颜色
| 名称 | 十六进制 | 用途 |
|---|---|---|
| Dusk | `#1F1B33` | 浅色背景上的墨色，深色背景 |
| Haze | `#F2EFF5` | 浅色背景上的纸色，深色背景上的墨色 |
| Sol（浅色） | `#D26C14` | 浅色背景上的定格音符——仅用于形状（3.1:1） |
| Sol（深色） | `#F2A33A` | 深色背景上的定格音符（8:1） |
| Tone | `#A9A6B2` / `#5E5B6D` | 回声环和次要形状——绝不用作文本 |

规则：Sol 仅在解析瞬间出现 · 不使用阴影或渐变 · 字标为 *Resol*（半粗体）+ *ui*（常规）。
字体：**Google Sans**（SIL OFL）。SVG 包含轮廓化文本，因此无需字体即可显示。
使用 `python tools/build_brand_assets.py --font GoogleSans.ttf` 重新生成所有内容。
