
# Resolui-Marke

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**Idee.** Der Name sagt *Re* und *Sol* — zwei Töne, die das Ohr zu *Do* ziehen. Das Zeichen ist *Do*: die Pause, die der Name nie ausspricht.
Zwei hohle Töne warten; der volle Ton findet seinen Platz in seinem Echor­ing. Genau das leistet die Fähigkeit für ein Video: Sie findet den Moment,
in dem das Bild zur Ruhe kommt, und gibt ihm einen Klang, der es auflöst.

![Resolui-Markenübersicht](../../../../assets/brand/brand-sheet.png)

## Dateien (`assets/brand/`)
| Datei | Verwendung |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | horizontales Logo, transparent. **Hell** = für helle Hintergründe, **Dunkel** = für dunkle Hintergründe |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | dasselbe, mit Markenhintergrund |
| `resolui-mark-*.svg/.png` | das Bildzeichen ohne Schriftzug (Avatare, Favicons ≥ 32 px) |
| `resolui-icon-*.svg/.png` | abgerundetes App-/Avatar-Symbol |
| `social-preview.png` | 1280×640 — in *Einstellungen → Social-Vorschau* hochladen |
| `brand-sheet.png` | Übersicht |

Das Logo in Markdown verwenden, damit es dem Design des Betrachters folgt:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# Farben
| Name | Hex | Verwendung |
|---|---|---|
| Dusk | `#1F1B33` | Tinte auf hellem, dunkler Hintergrund |
| Haze | `#F2EFF5` | Papier auf hellem, Tinte auf dunklem Hintergrund |
| Sol (light) | `#D26C14` | der feststehende Ton auf hellen Hintergründen — nur Formen (3.1:1) |
| Sol (dark) | `#F2A33A` | der feststehende Ton auf dunklen Hintergründen (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | Echoring und sekundäre Formen — niemals Text |

Regeln: Sol erscheint nur im Moment der Auflösung · keine Schatten oder Farbverläufe · das Wortzeichen ist *Resol* (halbfett) + *ui* (normal).
Schriftart: **Google Sans** (SIL OFL). Die SVGs enthalten Text in Pfadform, daher ist keine Schriftart erforderlich, um sie anzuzeigen.
Alles mit `python tools/build_brand_assets.py --font GoogleSans.ttf` neu generieren.
