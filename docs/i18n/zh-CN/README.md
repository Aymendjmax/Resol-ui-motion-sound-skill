<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### 为任何无声视频打造柔和、逐帧同步的声音设计——以 AI 技能的形式。

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · **简体中文** · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** 教会 AI 做声音设计师做的事：从画面理解品牌，询问声音应带来怎样的*感觉*，写出精确到帧的事件表，从零合成每一个声音（无采样、无版权问题），测量结果并交付带声音的视频。

- 🎬 **读懂画面** —— 从任何无声的界面、产品或动态图形视频中提取运动峰值、场景与品牌气质。
- 🗣️ **询问感受，而非参数** —— “像转动一个全新而完美的齿轮”就够了。
- 🎹 **一切皆合成** —— 柔和的卡榫声、玻璃铃声、气流声、温暖的低频层；统一调性，尾音相互交叠。
- 📏 **交付前先测量** —— LUFS、真峰值、频谱与同步偏差，全部验证。

## 🎧 听听区别

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="之前——无声原片"></a><br>
<b>之前——无声原片</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ 观看无声原片</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="之后——Resolui v2"></a><br>
<b>之后——Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ 观看有声版本</a>
</td>
</tr>
</table>

同一视频流，全新音频：−16.5 LUFS，统一调性（D 大调五声音阶），110 个声音事件。完整声音地图： [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 工作原理

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

访谈 → 分析 → 事件表 → 渲染 → 母带处理 → 验证。详情： [架构](../../../docs/project/architecture.md)

## 🚀 快速开始

需要 Python 3.9+ 和 `ffmpeg`。

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [快速上手](../../../docs/i18n/zh-CN/start/getting-started.md)

## 🧩 作为 AI 技能使用

`resolui/` 文件夹是一个自包含的技能。其入口文件会告诉 AI 如何访谈用户、分析任意视频、选择调色板并交付： [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ 品牌声音调色板

| 调色板 | 感觉 |
|---|---|
| `soft_gear` | 柔和圆润，“一个完美的新齿轮”：木质卡榫、玻璃铃声、温暖低频层（默认） |
| `glass_minimal` | 通透干净，苹果风格：更多玻璃质感，悠长柔和的尾音 |
| `playful_pop` | 活泼友好：更高更亮，短而清脆的尾音 |
| `premium_dark` | 低沉温暖、电影感：克制、长尾音、深邃 |
| `mechanical_tech` | 紧凑、有触感、干燥空间：开发工具、硬件、自动化 |

## 🗂️ 仓库结构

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

## 📚 文档

| | |
|---|---|
| 🤖 [AI 操作手册](../../../resolui/SKILL.md) | 🚀 [快速上手](../../../docs/i18n/zh-CN/start/getting-started.md) |
| 🎤 [访谈问题库](../../../resolui/references/interview-question-bank.md) | 🏗️ [架构](../../../docs/project/architecture.md) |
| 🎨 [品牌声音配方](../../../resolui/references/identity-recipes.md) | 📖 [示例是如何做成的](../../../docs/guides/how-we-built-it.md) |
| 🧾 [事件目录](../../../resolui/references/event-catalog.md) | 🖼️ [品牌指南](../../../docs/project/brand.md) |
| 🎓 [声音设计理论指南（阿拉伯语）](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ 示例是如何做成的（摘要）

1. 从一份长篇声音设计指南和一个比喻开始：“像转动一个全新而完美的齿轮——柔和而轻盈”。
2. 在选择任何声音之前，先逐帧阅读视频（运动峰值、放大蒙太奇）。
3. 渲染、测量，发现混响比直达声还响，修正；随后根据一句反馈加入低频的*深度层*。
4. 把一次性脚本变成事件表引擎 + 调色板 + 访谈，让任何视频都能走同样的流程。

**[阅读完整故事 →](../../../docs/guides/how-we-built-it.md)**

## 🎨 品牌

Resolui 的标志是 *Re · Sol · Do*：两个空心音符在等待，一个实心音符已经落定。徽标会适配浅色与深色主题。 [品牌指南](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 参与贡献

欢迎提交新的调色板、事件配方、翻译和错误报告——见 [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 许可证

MIT © Resolui 贡献者。徽标文字使用 Google Sans（SIL OFL），已转为轮廓。

<div align="center">

<sub>用心打造，献给希望视频听起来和看起来一样好的人。</sub>

</div>
