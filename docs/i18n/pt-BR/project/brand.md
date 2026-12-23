
# Marca Resolui

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**Ideia.** O nome diz *Ré* e *Sol* — duas notas que atraem o ouvido para *Dó*. A marca é *Dó*: o descanso que o nome nunca diz.
Duas notas vazadas esperam; a nota sólida se acomoda dentro de seu anel de eco. É isso que a habilidade faz por um vídeo: encontra o momento
em que a imagem se fixa e lhe dá um som que se resolve.

![Folha da marca Resolui](../../../../assets/brand/brand-sheet.png)

## Arquivos (`assets/brand/`)
| Arquivo | Uso |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | logotipo horizontal, transparente. **Claro** = para fundos claros, **Escuro** = para fundos escuros |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | o mesmo, com o fundo da marca |
| `resolui-mark-*.svg/.png` | o símbolo sem o logotipo (avatares, favicons ≥ 32 px) |
| `resolui-icon-*.svg/.png` | ícone arredondado de app/avatar |
| `social-preview.png` | 1280×640 — envie em *Configurações → Prévia social* |
| `brand-sheet.png` | visão geral |

Usando o logotipo em Markdown para que ele acompanhe o tema de quem visualiza:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# Cores
| Name | Hex | Uso |
|---|---|---|
| Dusk | `#1F1B33` | tinta sobre claro, fundo escuro |
| Haze | `#F2EFF5` | papel sobre claro, tinta sobre escuro |
| Sol (light) | `#D26C14` | a nota resolvida sobre fundos claros — apenas formas (3.1:1) |
| Sol (dark) | `#F2A33A` | a nota resolvida sobre fundos escuros (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | anel de eco e formas secundárias — nunca texto |

Regras: Sol aparece apenas no momento da resolução · sem sombras ou gradientes · o logotipo é *Resol* (semibold) + *ui* (regular).
Tipografia: **Google Sans** (SIL OFL). Os SVGs contêm texto convertido em contornos, portanto nenhuma fonte é necessária para exibi-los.
Gere tudo novamente com `python tools/build_brand_assets.py --font GoogleSans.ttf`.
