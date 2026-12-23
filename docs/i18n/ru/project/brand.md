
# Бренд Resolui

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**Идея.** Название говорит *Ре* и *Соль* — две ноты, которые ведут слух к *До*. Знак — *До*: нота, о которой название умалчивает.
Две пустые ноты ждут; полная нота звучит внутри кольца эха. Так этот навык работает с видео: находит момент,
когда изображение обретает опору, и наделяет его звуком, который разрешается.

![Фирменный лист Resolui](../../../../assets/brand/brand-sheet.png)

## Файлы (`assets/brand/`)
| Файл | Назначение |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | горизонтальный логотип, прозрачный. **Light** = для светлого фона, **Dark** = для тёмного фона |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | то же, с фирменным фоном |
| `resolui-mark-*.svg/.png` | ноты без словесного знака (аватары, фавиконы ≥ 32 px) |
| `resolui-icon-*.svg/.png` | скруглённая иконка приложения/аватара |
| `social-preview.png` | 1280×640 — загрузите в *Settings → Social preview* |
| `brand-sheet.png` | обзор |

Использование логотипа в Markdown, чтобы он подстраивался под тему просмотрщика:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# Цвета
| Название | Hex | Использование |
|---|---|---|
| Сумрак | `#1F1B33` | чернила на светлом, тёмный фон |
| Дымка | `#F2EFF5` | бумага на светлом, чернила на тёмном |
| Соль (светлая) | `#D26C14` | утихшая нота на светлых фонах — только формы (3.1:1) |
| Соль (тёмная) | `#F2A33A` | утихшая нота на тёмных фонах (8:1) |
| Тон | `#A9A6B2` / `#5E5B6D` | кольцо эха и второстепенные формы — никогда текст |

Правила: Соль появляется только в момент разрешения · никаких теней или градиентов · словесный знак — *Resol* (полужирный) + *ui* (обычный).
Гарнитура: **Google Sans** (SIL OFL). В SVG текст преобразован в кривые, поэтому для их отображения шрифт не нужен.
Перегенерируйте всё с помощью `python tools/build_brand_assets.py --font GoogleSans.ttf`.
