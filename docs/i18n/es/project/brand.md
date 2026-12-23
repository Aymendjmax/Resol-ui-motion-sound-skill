
# Marca Resolui

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**Idea.** El nombre dice *Re* y *Sol*: dos notas que atraen el oído hacia *Do*. La marca es *Do*: el silencio que el nombre nunca menciona.
Dos notas huecas esperan; la nota rellena se asienta dentro de su anillo de eco. Eso es lo que hace la habilidad por un video: encuentra el momento
en que la imagen aterriza y le da un sonido que resuelve.

![Hoja de marca de Resolui](../../../../assets/brand/brand-sheet.png)

## Archivos (`assets/brand/`)
| Archivo | Uso |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | logotipo horizontal, transparente. **Claro** = para fondos claros, **Oscuro** = para fondos oscuros |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | igual, con el fondo de marca |
| `resolui-mark-*.svg/.png` | el isotipo sin el logotipo (avatares, favicons ≥ 32 px) |
| `resolui-icon-*.svg/.png` | icono redondeado para app/avatar |
| `social-preview.png` | 1280×640 — subir en *Settings → Social preview* |
| `brand-sheet.png` | descripción general |

Usar el logotipo en Markdown para que siga el tema del visor:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# Colores
| Nombre | Hex | Uso |
|---|---|---|
| Dusk | `#1F1B33` | tinta sobre fondo claro, fondo oscuro |
| Haze | `#F2EFF5` | papel sobre fondo claro, tinta sobre fondo oscuro |
| Sol (light) | `#D26C14` | la nota resuelta sobre fondos claros — solo formas (3.1:1) |
| Sol (dark) | `#F2A33A` | la nota resuelta sobre fondos oscuros (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | anillo de eco y formas secundarias — nunca texto |

Reglas: Sol aparece solo en el momento de la resolución · sin sombras ni degradados · el logotipo es *Resol* (semibold) + *ui* (regular).
Tipografía: **Google Sans** (SIL OFL). Los SVG contienen texto trazado como contornos, por lo que no se necesita ninguna fuente para mostrarlos.
Vuelve a generarlo todo con `python tools/build_brand_assets.py --font GoogleSans.ttf`.
