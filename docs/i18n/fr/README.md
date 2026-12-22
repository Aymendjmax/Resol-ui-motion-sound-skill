<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Un sound design doux et synchronisé à l'image pour toute vidéo muette — sous forme de skill d'IA.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · **Français** · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** apprend à une IA le métier de sound designer : comprendre une marque à partir de ses images, demander quelle *sensation* le son doit donner, écrire une feuille d'événements précise à l'image près, synthétiser chaque son de zéro (ni échantillons ni licences), mesurer le résultat et livrer la vidéo sonorisée.

- 🎬 **Lit l'image** — pics de mouvement, scènes et identité de n'importe quelle vidéo muette d'interface, de produit ou de motion.
- 🗣️ **Demande une sensation, pas une fiche technique** — « comme tourner un engrenage neuf et parfait » suffit.
- 🎹 **Synthétise tout** — déclics doux, cloches de verre, souffles d'air, chaleur grave ; une seule tonalité, des queues qui se chevauchent.
- 📏 **Mesure avant de livrer** — LUFS, crête vraie, spectre et décalages de synchro, vérifiés.

## 🎧 Écoutez la différence

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Avant — source muette"></a><br>
<b>Avant — source muette</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ Voir la source muette</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="Après — Resolui v2"></a><br>
<b>Après — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ Voir avec le son</a>
</td>
</tr>
</table>

Même piste vidéo, audio neuf : −16,5 LUFS, une seule tonalité (pentatonique de ré majeur), 110 événements sonores. Carte sonore complète : [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 Fonctionnement

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Entretien → analyse → feuille d'événements → rendu → mastering → vérification. Détails : [Architecture](../../../docs/i18n/fr/project/architecture.md)

## 🚀 Démarrage rapide

Nécessite Python 3.9+ et `ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Prise en main](../../../docs/i18n/fr/start/getting-started.md)

## 🧩 Utilisez-le comme skill d'IA

Le dossier `resolui/` est un skill autonome. Son point d'entrée explique à l'IA comment interroger l'utilisateur, analyser une vidéo, choisir une palette et livrer : [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ Palettes d'identité

| Palette | Sensation |
|---|---|
| `soft_gear` | Doux, arrondi, « un engrenage neuf et parfait » : déclics de bois, cloches de verre, couche grave chaleureuse (par défaut) |
| `glass_minimal` | Aérien et net, façon Apple : plus de verre, longue queue douce |
| `playful_pop` | Rebondissant et amical : plus aigu et brillant, queue courte et nette |
| `premium_dark` | Grave, chaleureux, cinématographique : sobre, longue queue, forte profondeur |
| `mechanical_tech` | Précis, tactile, pièce sèche : outils de dev, matériel, automatisation |

## 🗂️ Plan du dépôt

```text
Resol-ui-motion-sound-skill/
├── resolui/                  # ← the skill (install this folder)
│   ├── SKILL.md              #   AI operating manual (entry point)
│   ├── references/           #   interview bank · identity recipes · event catalog · craft · sources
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

## 📚 Documentation

| | |
|---|---|
| 🤖 [Manuel d'exploitation pour l'IA](../../../resolui/SKILL.md) | 🚀 [Prise en main](../../../docs/i18n/fr/start/getting-started.md) |
| 🎤 [Banque de questions d'entretien](../../../resolui/references/interview-question-bank.md) | 🏗️ [Architecture](../../../docs/i18n/fr/project/architecture.md) |
| 🎨 [Recettes d'identité](../../../resolui/references/identity-recipes.md) | 📖 [Comment l'exemple a été fait](../../../docs/i18n/fr/guides/how-we-built-it.md) |
| 🧾 [Catalogue d'événements](../../../resolui/references/event-catalog.md) | 🖼️ [Charte de marque](../../../docs/i18n/fr/project/brand.md) |
| 🎓 [Guide théorique du sound design (arabe)](../../../docs/guides/sound-design-guide-ar.md) | |

## 🛠️ Comment l'exemple a été fait (résumé)

1. Départ : un long guide de sound design et une métaphore : « comme tourner un engrenage neuf et parfait, doux et léger ».
2. Lecture de la vidéo image par image (pics de mouvement, montages zoomés) avant de choisir le moindre son.
3. Rendu, mesure : la réverbération couvrait le son direct, corrigé — puis ajout d'une *couche de profondeur* grave après une seule phrase de retour.
4. Le script ponctuel est devenu un moteur de feuilles d'événements + palettes + entretien, pour que toute vidéo suive le même chemin.

**[Lire toute l'histoire →](../../../docs/i18n/fr/guides/how-we-built-it.md)**

## 🎨 Marque

Le symbole de Resolui est *Ré · Sol · Do* : deux notes creuses qui attendent, une note pleine qui s'est posée. Les logos s'adaptent aux thèmes clair et sombre. [Charte de marque](../../../docs/i18n/fr/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 Contribuer

Nouvelles palettes, recettes d'événements, traductions et rapports de bugs bienvenus — voir [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 Licence

MIT © contributeurs Resolui. Le texte du logo utilise Google Sans (SIL OFL), vectorisé.

<div align="center">

<sub>Fait avec soin pour celles et ceux qui veulent qu'une vidéo sonne aussi bien qu'elle se voit.</sub>

</div>
