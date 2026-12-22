# La marque Resolui

**L’idée.** Le nom dit *Re* et *Sol*, deux notes qui attirent l’oreille vers *Do*. Le signe est *Do* : le repos que le nom ne prononce jamais. Deux notes creuses attendent ; la note pleine se pose dans son anneau d’écho. C’est ce que la compétence fait à une vidéo : trouver l’instant où l’image se pose et lui donner un son qui se résout.

## Fichiers (`assets/brand/`)
| Fichier | Usage |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | logo horizontal transparent. **Light** pour fonds clairs, **Dark** pour fonds sombres |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | le même avec le fond de marque |
| `resolui-mark-*.svg/.png` | les notes sans le nom (avatars, favicons ≥ 32 px) |
| `resolui-icon-*.svg/.png` | icône arrondie |
| `social-preview.png` | 1280×640, à téléverser dans *Settings → Social preview* |
| `brand-sheet.png` | vue d’ensemble |

Pour que le logo suive le thème du lecteur en Markdown :
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

## Couleurs
| Nom | Hex | Usage |
|---|---|---|
| Dusk | `#1F1B33` | encre sur clair, fond sombre |
| Haze | `#F2EFF5` | papier en clair, encre en sombre |
| Sol (clair) | `#D26C14` | la note posée sur fond clair, formes seulement (3,1:1) |
| Sol (sombre) | `#F2A33A` | la note posée sur fond sombre (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | anneau d’écho et formes secondaires, jamais pour le texte |

Règles : Sol n’apparaît qu’au moment de la résolution · ni ombres ni dégradés · le nom s’écrit *Resol* (demi-gras) + *ui* (normal).
Police : **Google Sans** (SIL OFL). Les SVG contiennent le texte vectorisé : aucune police n’est nécessaire.
Tout régénérer avec `python tools/build_brand_assets.py --font GoogleSans.ttf`.
