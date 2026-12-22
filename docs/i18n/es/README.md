<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Diseño de sonido suave y sincronizado al fotograma para cualquier vídeo mudo — como skill de IA.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · **Español** · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** enseña a una IA lo que hace un diseñador de sonido: entender una marca a partir de sus fotogramas, preguntar cómo debe *sentirse* el sonido, escribir una hoja de eventos precisa al fotograma, sintetizar cada sonido desde cero (sin muestras ni licencias), medir el resultado y entregar el vídeo con sonido.

- 🎬 **Lee la imagen** — picos de movimiento, escenas e identidad de cualquier vídeo mudo de UI, producto o motion.
- 🗣️ **Pide una sensación, no una ficha técnica** — «como girar un engranaje nuevo y perfecto» basta.
- 🎹 **Lo sintetiza todo** — clics suaves, campanas de cristal, soplos de aire, calidez grave; una tonalidad, colas que se superponen.
- 📏 **Mide antes de entregar** — LUFS, pico real, espectro y desfases de sincronía, verificados.

## 🎧 Escucha la diferencia

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Antes — original mudo"></a><br>
<b>Antes — original mudo</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ Ver el original mudo</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="Después — Resolui v2"></a><br>
<b>Después — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ Ver con sonido</a>
</td>
</tr>
</table>

Misma pista de vídeo, audio nuevo: −16,5 LUFS, una tonalidad (pentatónica de Re mayor), 110 eventos de sonido. Mapa de sonido completo: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 Cómo funciona

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Entrevista → análisis → hoja de eventos → render → masterización → verificación. Detalles: [Arquitectura](../../../docs/project/architecture.md)

## 🚀 Inicio rápido

Requiere Python 3.9+ y `ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Primeros pasos](../../../docs/i18n/es/start/getting-started.md)

## 🧩 Úsalo como skill de IA

La carpeta `resolui/` es un skill autónomo. Su punto de entrada indica a la IA cómo entrevistar al usuario, analizar cualquier vídeo, elegir una paleta y entregar: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ Paletas de identidad

| Paleta | Sensación |
|---|---|
| `soft_gear` | Suave, redondeada, «un engranaje nuevo y perfecto»: clics de madera, campanas de cristal, capa grave cálida (por defecto) |
| `glass_minimal` | Aireada y limpia, estilo Apple: más cristal, cola larga y suave |
| `playful_pop` | Rebotona y amable: más aguda y brillante, cola corta y nítida |
| `premium_dark` | Grave, cálida y cinematográfica: contenida, cola larga, mucha profundidad |
| `mechanical_tech` | Precisa, táctil, sala seca: herramientas de desarrollo, hardware, automatización |

## 🗂️ Mapa del repositorio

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

## 📚 Documentación

| | |
|---|---|
| 🤖 [Manual de operación para la IA](../../../resolui/SKILL.md) | 🚀 [Primeros pasos](../../../docs/i18n/es/start/getting-started.md) |
| 🎤 [Banco de preguntas de entrevista](../../../resolui/references/interview-question-bank.md) | 🏗️ [Arquitectura](../../../docs/project/architecture.md) |
| 🎨 [Recetas de identidad](../../../resolui/references/identity-recipes.md) | 📖 [Cómo se hizo el ejemplo](../../../docs/guides/how-we-built-it.md) |
| 🧾 [Catálogo de eventos](../../../resolui/references/event-catalog.md) | 🖼️ [Guía de marca](../../../docs/project/brand.md) |
| 🎓 [Guía teórica de diseño de sonido (árabe)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ Cómo se hizo el ejemplo (resumen)

1. Partimos de una larga guía de diseño de sonido y una metáfora: «como girar un engranaje nuevo y perfecto, suave y ligero».
2. Leímos el vídeo fotograma a fotograma (picos de movimiento, montajes ampliados) antes de elegir un solo sonido.
3. Renderizamos, medimos, vimos que la reverb sonaba más fuerte que el sonido directo y lo corregimos; luego añadimos una *capa de profundidad* grave tras una sola frase de feedback.
4. Convertimos el script puntual en un motor de hojas de eventos + paletas + entrevista, para que cualquier vídeo siga el mismo camino.

**[Lee la historia completa →](../../../docs/guides/how-we-built-it.md)**

## 🎨 Marca

La marca de Resolui es *Re · Sol · Do*: dos notas huecas que esperan y una nota sólida que ya se asentó. Los logotipos se adaptan a los temas claro y oscuro. [Guía de marca](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 Contribuir

Se agradecen nuevas paletas, recetas de eventos, traducciones e informes de errores — consulta [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 Licencia

MIT © colaboradores de Resolui. El texto del logotipo usa Google Sans (SIL OFL), convertido a trazados.

<div align="center">

<sub>Hecho con cariño para quienes quieren que un vídeo suene tan bien como se ve.</sub>

</div>
