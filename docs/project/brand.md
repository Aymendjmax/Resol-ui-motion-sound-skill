# Resolui brand

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**Idea.** The name says *Re* and *Sol* — two notes that pull the ear toward *Do*. The mark is *Do*: the rest the name never says.
Two hollow notes wait; the solid note settles inside its echo ring. That is what the skill does for a video: it finds the moment
where the picture lands and gives it a sound that resolves.

![Resolui brand sheet](../../assets/brand/brand-sheet.png)

## Files (`assets/brand/`)
| File | Use |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | horizontal logo, transparent. **Light** = for light backgrounds, **Dark** = for dark backgrounds |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | same, with the brand background |
| `resolui-mark-*.svg/.png` | the notes without the wordmark (avatars, favicons ≥ 32 px) |
| `resolui-icon-*.svg/.png` | rounded app/avatar icon |
| `social-preview.png` | 1280×640 — upload in *Settings → Social preview* |
| `brand-sheet.png` | overview |

Using the logo in Markdown so it follows the viewer's theme:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

## Colors
| Name | Hex | Use |
|---|---|---|
| Dusk | `#1F1B33` | ink on light, dark background |
| Haze | `#F2EFF5` | paper on light, ink on dark |
| Sol (light) | `#D26C14` | the settled note on light backgrounds — shapes only (3.1:1) |
| Sol (dark) | `#F2A33A` | the settled note on dark backgrounds (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | echo ring and secondary shapes — never text |

Rules: Sol appears only at the moment of resolution · no shadows or gradients · wordmark is *Resol* (semibold) + *ui* (regular).
Typeface: **Google Sans** (SIL OFL). The SVGs contain outlined text, so no font is needed to display them.
Regenerate everything with `python tools/build_brand_assets.py --font GoogleSans.ttf`.
