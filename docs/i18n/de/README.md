<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Sanftes, bildgenau synchronisiertes Sounddesign für jedes stumme Video — als KI-Skill.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · **Deutsch** · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** bringt einer KI bei, was Sounddesigner tun: eine Marke aus ihren Bildern verstehen, fragen, wie sich der Sound *anfühlen* soll, ein bildgenaues Event-Sheet schreiben, jeden Klang von Grund auf synthetisieren (keine Samples, keine Lizenzen), das Ergebnis messen und das Video mit Ton liefern.

- 🎬 **Liest das Bild** — Bewegungsspitzen, Szenen und Identität aus jedem stummen UI-, Produkt- oder Motion-Video.
- 🗣️ **Fragt nach einem Gefühl, nicht nach Specs** — „wie ein neues, perfektes Zahnrad drehen“ genügt.
- 🎹 **Synthetisiert alles** — weiche Rasten, Glasglocken, Luftzüge, warme Tiefe; eine Tonart, sich überlagernde Ausklänge.
- 📏 **Misst vor der Lieferung** — LUFS, True Peak, Spektrum und Sync-Versatz, geprüft.

## 🎧 Den Unterschied hören

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Vorher — stumme Quelle"></a><br>
<b>Vorher — stumme Quelle</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ Stumme Quelle ansehen</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="Nachher — Resolui v2"></a><br>
<b>Nachher — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ Mit Ton ansehen</a>
</td>
</tr>
</table>

Gleiche Videospur, neuer Ton: −16,5 LUFS, eine Tonart (D-Dur-Pentatonik), 110 Klangereignisse. Vollständige Sound-Map: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 So funktioniert es

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Interview → Analyse → Event-Sheet → Rendern → Mastering → Prüfung. Details: [Architektur](../../../docs/project/architecture.md)

## 🚀 Schnellstart

Benötigt Python 3.9+ und `ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Erste Schritte](../../../docs/i18n/de/start/getting-started.md)

## 🧩 Als KI-Skill verwenden

Der Ordner `resolui/` ist ein eigenständiger Skill. Sein Einstieg erklärt der KI, wie sie Nutzer befragt, beliebige Videos analysiert, eine Palette wählt und liefert: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ Identitäts-Paletten

| Palette | Charakter |
|---|---|
| `soft_gear` | Weich, gerundet, „ein perfektes neues Zahnrad“: Holzrasten, Glasglocken, warme Tiefenschicht (Standard) |
| `glass_minimal` | Luftig und klar im Apple-Stil: mehr Glas, langer sanfter Ausklang |
| `playful_pop` | Hüpfend und freundlich: höher und heller, kurzer knackiger Ausklang |
| `premium_dark` | Tief, warm, filmisch: zurückhaltend, langer Ausklang, viel Tiefe |
| `mechanical_tech` | Straff, taktil, trockener Raum: Dev-Tools, Hardware, Automatisierung |

## 🗂️ Repository-Übersicht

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

## 📚 Dokumentation

| | |
|---|---|
| 🤖 [Betriebshandbuch für die KI](../../../resolui/SKILL.md) | 🚀 [Erste Schritte](../../../docs/i18n/de/start/getting-started.md) |
| 🎤 [Interviewfragen-Katalog](../../../resolui/references/interview-question-bank.md) | 🏗️ [Architektur](../../../docs/project/architecture.md) |
| 🎨 [Identitäts-Rezepte](../../../resolui/references/identity-recipes.md) | 📖 [Wie das Beispiel entstand](../../../docs/guides/how-we-built-it.md) |
| 🧾 [Event-Katalog](../../../resolui/references/event-catalog.md) | 🖼️ [Markenrichtlinien](../../../docs/project/brand.md) |
| 🎓 [Sounddesign-Theorieleitfaden (Arabisch)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ Wie das Beispiel entstand (Zusammenfassung)

1. Ausgangspunkt: ein langer Sounddesign-Leitfaden und eine Metapher: „wie ein neues, perfektes Zahnrad drehen — weich und leicht“.
2. Das Video Bild für Bild gelesen (Bewegungsspitzen, Zoom-Montagen), bevor ein einziger Klang gewählt wurde.
3. Gerendert, gemessen, den Hall lauter als das Direktsignal gefunden und korrigiert — dann nach einem Satz Feedback eine tiefe *Tiefenschicht* ergänzt.
4. Aus dem Einmal-Skript wurde eine Event-Sheet-Engine + Paletten + Interview, damit jedes Video denselben Weg gehen kann.

**[Die ganze Geschichte lesen →](../../../docs/guides/how-we-built-it.md)**

## 🎨 Marke

Das Resolui-Zeichen ist *Re · Sol · Do*: zwei hohle Noten warten, eine volle Note ist zur Ruhe gekommen. Logos passen sich hellem und dunklem Design an. [Markenrichtlinien](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 Mitwirken

Neue Paletten, Event-Rezepte, Übersetzungen und Fehlerberichte sind willkommen — siehe [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 Lizenz

MIT © Resolui-Mitwirkende. Der Logo-Schriftzug nutzt Google Sans (SIL OFL), in Pfade umgewandelt.

<div align="center">

<sub>Mit Sorgfalt gemacht für alle, die wollen, dass ein Video so gut klingt, wie es aussieht.</sub>

</div>
