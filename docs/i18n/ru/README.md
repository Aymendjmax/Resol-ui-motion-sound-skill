<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Мягкий саунд-дизайн, синхронизированный с кадром, для любого видео без звука — в виде навыка для ИИ.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · **Русский** · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** учит ИИ делать то, что делает саунд-дизайнер: понимать бренд по кадрам, спрашивать, какое *ощущение* должен создавать звук, писать покадровую карту событий, синтезировать каждый звук с нуля (без сэмплов и лицензий), измерять результат и отдавать видео со звуком.

- 🎬 **Читает картинку** — пики движения, сцены и айдентику любого немого видео интерфейса, продукта или моушена.
- 🗣️ **Спрашивает об ощущении, а не о параметрах** — достаточно «как поворачивать новую идеальную шестерёнку».
- 🎹 **Синтезирует всё** — мягкие щелчки, стеклянные колокольчики, вздохи воздуха, тёплая глубина; одна тональность, перекрывающиеся хвосты.
- 📏 **Измеряет перед сдачей** — LUFS, истинный пик, спектр и сдвиги синхронизации, всё проверено.

## 🎧 Услышьте разницу

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="До — немой исходник"></a><br>
<b>До — немой исходник</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ Смотреть немой исходник</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="После — Resolui v2"></a><br>
<b>После — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ Смотреть со звуком</a>
</td>
</tr>
</table>

Та же видеодорожка, новый звук: −16,5 LUFS, одна тональность (мажорная пентатоника ре), 110 звуковых событий. Полная карта звука: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 Как это работает

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Интервью → анализ → карта событий → рендер → мастеринг → проверка. Подробнее: [Архитектура](../../../docs/project/architecture.md)

## 🚀 Быстрый старт

Нужны Python 3.9+ и `ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Быстрый старт](../../../docs/i18n/ru/start/getting-started.md)

## 🧩 Используйте как навык для ИИ

Папка `resolui/` — самодостаточный навык. Его точка входа объясняет ИИ, как опрашивать пользователя, анализировать видео, выбирать палитру и сдавать результат: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

```bash
# Claude Code (project: .claude/skills)
cp -r resolui ~/.claude/skills/resolui-motion-sound
# create the parent folder first: mkdir -p <skills folder>
# Codex (project: .agents/skills)
cp -r resolui ~/.agents/skills/resolui-motion-sound
# Antigravity (project: .agents/skills)
cp -r resolui ~/.gemini/config/skills/resolui-motion-sound
# Cursor
cp -r resolui ~/.cursor/skills/resolui-motion-sound
# Other agents / claude.ai: zip the `resolui/` folder (or point the agent at resolui/SKILL.md)
```

> *“Add soft, premium sound to this video — like turning a new, perfect gear.”*

## 🎛️ Палитры айдентики

| Палитра | Ощущение |
|---|---|
| `soft_gear` | Мягкая, округлая, «новая идеальная шестерёнка»: деревянные щелчки, стеклянные колокольчики, тёплый низкий слой (по умолчанию) |
| `glass_minimal` | Воздушная и чистая, в духе Apple: больше стекла, длинный мягкий хвост |
| `playful_pop` | Упругая и дружелюбная: выше и ярче, короткий чёткий хвост |
| `premium_dark` | Низкая, тёплая, кинематографичная: сдержанная, длинный хвост, много глубины |
| `mechanical_tech` | Чёткая, тактильная, сухая комната: dev-инструменты, железо, автоматизация |

## 🗂️ Структура репозитория

```text
Resol-ui-motion-sound-skill/
├── resolui/                  # ← the skill (install this folder)
│   ├── SKILL.md              #   AI operating manual (entry point)
│   ├── references/           #   interview bank · identity recipes · event catalog · theory guide
│   ├── palettes/             #   soft_gear · glass_minimal · playful_pop · premium_dark · mechanical_tech
│   ├── scripts/              #   analyze_video · draft_events · render · master_mux · verify · soundkit/
│   └── requirements.txt
├── examples/clyro/           # silent source · result v2 · events.json · sound_map · original scripts
├── docs/                     # start/ · guides/ · project/ · i18n/<lang>/
├── assets/                   # brand logos (light/dark, SVG + PNG) · media posters
├── tests/                    # smoke tests (CI)
├── tools/                    # brand-asset and README generators
└── .github/                  # CI, issue and PR templates
```

## 📚 Документация

| | |
|---|---|
| 🤖 [Руководство по работе для ИИ](../../../resolui/SKILL.md) | 🚀 [Быстрый старт](../../../docs/i18n/ru/start/getting-started.md) |
| 🎤 [Банк вопросов для интервью](../../../resolui/references/interview-question-bank.md) | 🏗️ [Архитектура](../../../docs/project/architecture.md) |
| 🎨 [Рецепты айдентики](../../../resolui/references/identity-recipes.md) | 📖 [Как сделан пример](../../../docs/guides/how-we-built-it.md) |
| 🧾 [Каталог событий](../../../resolui/references/event-catalog.md) | 🖼️ [Руководство по бренду](../../../docs/project/brand.md) |
| 🎓 [Теория саунд-дизайна (на арабском)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ Как сделан пример (кратко)

1. Начали с большого руководства по саунд-дизайну и одной метафоры: «как поворачивать новую идеальную шестерёнку — мягко и легко».
2. Читали видео кадр за кадром (пики движения, увеличенные монтажи), прежде чем выбрать хоть один звук.
3. Отрендерили, измерили, нашли, что реверберация громче прямого звука, исправили — затем добавили низкий *слой глубины* после одной фразы обратной связи.
4. Разовый скрипт превратился в движок карт событий + палитры + интервью, чтобы любое видео шло тем же путём.

**[Читать всю историю →](../../../docs/guides/how-we-built-it.md)**

## 🎨 Бренд

Знак Resolui — *Ре · Соль · До*: две полые ноты ждут, одна сплошная нота уже осела. Логотипы адаптируются к светлой и тёмной темам. [Руководство по бренду](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 Участие

Новые палитры, рецепты событий, переводы и отчёты об ошибках приветствуются — см. [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 Лицензия

MIT © участники Resolui. Надпись логотипа набрана Google Sans (SIL OFL) и переведена в кривые.

<div align="center">

<sub>Сделано с заботой для тех, кто хочет, чтобы видео звучало так же хорошо, как выглядит.</sub>

</div>
