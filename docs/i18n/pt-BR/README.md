<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### Design de som suave e sincronizado quadro a quadro para qualquer vídeo mudo — como skill de IA.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · **Português (BR)** · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** ensina uma IA a fazer o que um designer de som faz: entender uma marca pelos seus quadros, perguntar como o som deve *soar*, escrever uma planilha de eventos precisa ao quadro, sintetizar cada som do zero (sem samples nem licenças), medir o resultado e entregar o vídeo com som.

- 🎬 **Lê a imagem** — picos de movimento, cenas e identidade de qualquer vídeo mudo de interface, produto ou motion.
- 🗣️ **Pergunta uma sensação, não uma especificação** — “como girar uma engrenagem nova e perfeita” basta.
- 🎹 **Sintetiza tudo** — cliques suaves, sinos de vidro, sopros de ar, calor grave; uma tonalidade, caudas que se sobrepõem.
- 📏 **Mede antes de entregar** — LUFS, pico real, espectro e defasagens de sincronia, verificados.

## 🎧 Ouça a diferença

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Antes — fonte muda"></a><br>
<b>Antes — fonte muda</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ Ver a fonte muda</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="Depois — Resolui v2"></a><br>
<b>Depois — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ Ver com som</a>
</td>
</tr>
</table>

Mesma faixa de vídeo, áudio novo: −16,5 LUFS, uma tonalidade (pentatônica de Ré maior), 110 eventos de som. Mapa sonoro completo: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 Como funciona

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

Entrevista → análise → planilha de eventos → renderização → masterização → verificação. Detalhes: [Arquitetura](../../../docs/project/architecture.md)

## 🚀 Início rápido

Requer Python 3.9+ e `ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [Primeiros passos](../../../docs/i18n/pt-BR/start/getting-started.md)

## 🧩 Use como skill de IA

A pasta `resolui/` é um skill autônomo. O ponto de entrada diz à IA como entrevistar o usuário, analisar qualquer vídeo, escolher uma paleta e entregar: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ Paletas de identidade

| Paleta | Sensação |
|---|---|
| `soft_gear` | Suave, arredondada, “uma engrenagem nova e perfeita”: cliques de madeira, sinos de vidro, camada grave quente (padrão) |
| `glass_minimal` | Arejada e limpa, estilo Apple: mais vidro, cauda longa e suave |
| `playful_pop` | Saltitante e amigável: mais aguda e brilhante, cauda curta e nítida |
| `premium_dark` | Grave, quente e cinematográfica: contida, cauda longa, muita profundidade |
| `mechanical_tech` | Precisa, tátil, sala seca: ferramentas de dev, hardware, automação |

## 🗂️ Mapa do repositório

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

## 📚 Documentação

| | |
|---|---|
| 🤖 [Manual de operação para a IA](../../../resolui/SKILL.md) | 🚀 [Primeiros passos](../../../docs/i18n/pt-BR/start/getting-started.md) |
| 🎤 [Banco de perguntas da entrevista](../../../resolui/references/interview-question-bank.md) | 🏗️ [Arquitetura](../../../docs/project/architecture.md) |
| 🎨 [Receitas de identidade](../../../resolui/references/identity-recipes.md) | 📖 [Como o exemplo foi feito](../../../docs/guides/how-we-built-it.md) |
| 🧾 [Catálogo de eventos](../../../resolui/references/event-catalog.md) | 🖼️ [Guia da marca](../../../docs/project/brand.md) |
| 🎓 [Guia teórico de design de som (árabe)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ Como o exemplo foi feito (resumo)

1. Começamos com um longo guia de design de som e uma metáfora: “como girar uma engrenagem nova e perfeita — suave e leve”.
2. Lemos o vídeo quadro a quadro (picos de movimento, montagens ampliadas) antes de escolher qualquer som.
3. Renderizamos, medimos, achamos o reverb mais alto que o som direto e corrigimos — depois adicionamos uma *camada de profundidade* grave após uma frase de feedback.
4. Transformamos o script avulso em um motor de planilhas de eventos + paletas + entrevista, para que qualquer vídeo siga o mesmo caminho.

**[Leia a história completa →](../../../docs/guides/how-we-built-it.md)**

## 🎨 Marca

O símbolo da Resolui é *Ré · Sol · Dó*: duas notas vazadas esperando, uma nota cheia que se assentou. Os logos se adaptam aos temas claro e escuro. [Guia da marca](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 Contribuir

Novas paletas, receitas de eventos, traduções e relatos de bugs são bem-vindos — veja [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 Licença

MIT © colaboradores da Resolui. O texto do logo usa Google Sans (SIL OFL), convertido em curvas.

<div align="center">

<sub>Feito com carinho para quem quer que o vídeo soe tão bem quanto parece.</sub>

</div>
