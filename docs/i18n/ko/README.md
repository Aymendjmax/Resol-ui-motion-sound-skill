<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### 모든 무음 영상에 프레임에 맞춘 부드러운 사운드 디자인을 — AI 스킬로.

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · **한국어** · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui**는 사운드 디자이너가 하는 일을 AI에게 가르칩니다. 프레임에서 브랜드를 이해하고, 소리가 어떤 *느낌*이어야 하는지 묻고, 프레임 단위의 이벤트 시트를 작성하고, 모든 소리를 처음부터 합성하며(샘플·라이선스 없음), 결과를 측정한 뒤 소리가 입혀진 영상을 전달합니다.

- 🎬 **화면을 읽습니다** — UI·제품·모션 무음 영상에서 움직임 피크, 장면, 브랜드 정체성을 파악합니다.
- 🗣️ **사양이 아니라 느낌을 묻습니다** — “새롭고 완벽한 톱니바퀴를 돌리는 듯한”이면 충분합니다.
- 🎹 **모든 것을 합성** — 부드러운 클릭, 유리 벨, 공기 소리, 따뜻한 저음 깊이. 하나의 조성, 겹치는 여운.
- 📏 **전달 전에 측정** — LUFS, 트루 피크, 스펙트럼, 싱크 오프셋을 검증합니다.

## 🎧 차이를 들어보세요

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="Before — 무음 원본"></a><br>
<b>Before — 무음 원본</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ 무음 원본 보기</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="After — Resolui v2"></a><br>
<b>After — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ 소리와 함께 보기</a>
</td>
</tr>
</table>

같은 영상 스트림, 새로운 오디오: −16.5 LUFS, 하나의 조성(D 장조 펜타토닉), 110개의 사운드 이벤트. 전체 사운드 맵: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 작동 방식

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

인터뷰 → 분석 → 이벤트 시트 → 렌더 → 마스터링 → 검증. 자세히: [아키텍처](../../../docs/project/architecture.md)

## 🚀 빠른 시작

Python 3.9+ 와 `ffmpeg` 가 필요합니다.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [시작하기](../../../docs/i18n/ko/start/getting-started.md)

## 🧩 AI 스킬로 사용하기

`resolui/` 폴더는 독립적인 스킬입니다. 진입점 파일이 사용자 인터뷰, 영상 분석, 팔레트 선택, 전달 방법을 AI에게 알려줍니다: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ 아이덴티티 팔레트

| 팔레트 | 느낌 |
|---|---|
| `soft_gear` | 부드럽고 둥근 “새롭고 완벽한 톱니바퀴”: 나무 클릭, 유리 벨, 따뜻한 저음 레이어(기본값) |
| `glass_minimal` | 공기처럼 가볍고 깔끔한 Apple 스타일: 유리 질감 많음, 길고 부드러운 여운 |
| `playful_pop` | 통통 튀고 친근함: 더 높고 밝음, 짧고 또렷한 여운 |
| `premium_dark` | 낮고 따뜻한 시네마틱: 절제됨, 긴 여운, 깊은 울림 |
| `mechanical_tech` | 단단하고 촉각적인 드라이 룸: 개발 도구, 하드웨어, 자동화 |

## 🗂️ 저장소 구조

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

## 📚 문서

| | |
|---|---|
| 🤖 [AI 운영 매뉴얼](../../../resolui/SKILL.md) | 🚀 [시작하기](../../../docs/i18n/ko/start/getting-started.md) |
| 🎤 [인터뷰 질문 은행](../../../resolui/references/interview-question-bank.md) | 🏗️ [아키텍처](../../../docs/project/architecture.md) |
| 🎨 [아이덴티티 레시피](../../../resolui/references/identity-recipes.md) | 📖 [예제는 이렇게 만들어졌습니다](../../../docs/guides/how-we-built-it.md) |
| 🧾 [이벤트 카탈로그](../../../resolui/references/event-catalog.md) | 🖼️ [브랜드 가이드라인](../../../docs/project/brand.md) |
| 🎓 [사운드 디자인 이론 가이드(아랍어)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ 예제는 이렇게 만들어졌습니다 (요약)

1. 긴 사운드 디자인 가이드와 하나의 비유로 시작: “새롭고 완벽한 톱니바퀴를 돌리는 듯 — 부드럽고 가볍게”.
2. 소리를 하나라도 고르기 전에 영상을 프레임 단위로 읽었습니다(움직임 피크, 확대 몽타주).
3. 렌더링하고 측정하다가 리버브가 원음보다 큰 것을 발견해 수정했고, 한 문장의 피드백 뒤에 낮은 *깊이 레이어*를 추가했습니다.
4. 일회성 스크립트를 이벤트 시트 엔진 + 팔레트 + 인터뷰로 발전시켜 어떤 영상이든 같은 경로를 따르게 했습니다.

**[전체 이야기 읽기 →](../../../docs/guides/how-we-built-it.md)**

## 🎨 브랜드

Resolui의 마크는 *Re · Sol · Do* 입니다. 기다리는 두 개의 빈 음표와 자리 잡은 하나의 채워진 음표. 로고는 라이트/다크 테마에 맞게 바뀝니다. [브랜드 가이드라인](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 기여하기

새 팔레트, 이벤트 레시피, 번역, 버그 제보를 환영합니다 — 참고: [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 라이선스

MIT © Resolui contributors. 로고 문자는 Google Sans(SIL OFL)를 윤곽선으로 변환한 것입니다.

<div align="center">

<sub>보이는 만큼 좋은 소리를 원하는 분들을 위해 정성껏 만들었습니다.</sub>

</div>
