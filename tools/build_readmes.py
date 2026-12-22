#!/usr/bin/env python3
"""Generate README.md (English) and docs/i18n/README.<lang>.md from one template + tools/readme_strings.py.
   python tools/build_readmes.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from readme_strings import LANGS, S

ROOT = os.path.join(os.path.dirname(__file__), "..")
BADGE = "https://img.shields.io/badge/{}-D26C14?labelColor=1F1B33"
TOPICS_NOTE = ""


def lang_bar(cur, P):
    out = []
    for code, name, _ in LANGS:
        if code == cur:
            out.append(f"**{name}**")
        else:
            out.append(f"[{name}]({P}README.md)" if code == "en" else f"[{name}]({P}docs/i18n/{code}/README.md)")
    return " · ".join(out)


def doc(code, P, rel):
    """Link to the translated page when it exists, else the English one."""
    tr = f"docs/i18n/{code}/{rel}"
    return P + (tr if os.path.exists(os.path.join(ROOT, tr)) else f"docs/{rel}")


def build(code, rtl):
    s = S[code]; P = "" if code == "en" else "../../../"
    built = doc(code, P, "guides/how-we-built-it.md")
    badges = " ".join(f"![{t}]({BADGE.format(u)})" for t, u in [
        ("license", "license-MIT"), ("python", "python-3.9%2B"), ("AI skill", "AI%20skill-ready"),
        ("audio", "audio-100%25%20synthesized"), ("docs", f"docs-{len(LANGS)}%20languages")])
    head = f'''<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="{P}assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="{P}assets/brand/resolui-logo-light.svg" width="460">
</picture>

### {s["tagline"]}

{lang_bar(code, P)}

{badges}

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---
'''
    body = f'''
{s["intro"]}

- {s["f1"]}
- {s["f2"]}
- {s["f3"]}
- {s["f4"]}

## 🎧 {s["h_hear"]}

<table>
<tr>
<td align="center" width="50%">
<a href="{P}examples/clyro/source_silent.mp4"><img src="{P}assets/media/poster-before.png" alt="{s["before"]}"></a><br>
<b>{s["before"]}</b><br>
<a href="{P}examples/clyro/source_silent.mp4">{s["w_before"]}</a>
</td>
<td align="center" width="50%">
<a href="{P}examples/clyro/result_v2_with_sound.mp4"><img src="{P}assets/media/poster-after.png" alt="{s["after"]}"></a><br>
<b>{s["after"]}</b><br>
<a href="{P}examples/clyro/result_v2_with_sound.mp4">{s["w_after"]}</a>
</td>
</tr>
</table>

{s["hear_note"]} [`sound_map.md`]({P}examples/clyro/sound_map.md)

## 🧭 {s["h_how"]}

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

{s["how_txt"]} [{s["d_arch"]}]({doc(code, P, "project/architecture.md")})

## 🚀 {s["h_quick"]}

{s["quick_txt"]}

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \\
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [{s["d_start"]}]({doc(code, P, "start/getting-started.md")})

## 🧩 {s["h_skill"]}

{s["skill_txt"]} [`resolui/SKILL.md`]({P}resolui/SKILL.md)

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

## 🎛️ {s["h_pal"]}

| {s["pal_cols"].split(" | ")[0]} | {s["pal_cols"].split(" | ")[1]} |
|---|---|
| `soft_gear` | {s["p1"]} |
| `glass_minimal` | {s["p2"]} |
| `playful_pop` | {s["p3"]} |
| `premium_dark` | {s["p4"]} |
| `mechanical_tech` | {s["p5"]} |

## 🗂️ {s["h_map"]}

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

## 📚 {s["h_docs"]}

| | |
|---|---|
| 🤖 [{s["d_ai"]}]({P}resolui/SKILL.md) | 🚀 [{s["d_start"]}]({doc(code, P, "start/getting-started.md")}) |
| 🎤 [{s["d_int"]}]({P}resolui/references/interview-question-bank.md) | 🏗️ [{s["d_arch"]}]({doc(code, P, "project/architecture.md")}) |
| 🎨 [{s["d_rec"]}]({P}resolui/references/identity-recipes.md) | 📖 [{s["d_built"]}]({built}) |
| 🧾 [{s["d_cat"]}]({P}resolui/references/event-catalog.md) | 🖼️ [{s["d_brand"]}]({doc(code, P, "project/brand.md")}) |
| 🎓 [{s["d_theory"]}]({P}resolui/references/sound-design-guide-ar.md) | |

## 🛠️ {s["h_made"]}

1. {s["m1"]}
2. {s["m2"]}
3. {s["m3"]}
4. {s["m4"]}

**[{s["made_link"]}]({built})**

## 🎨 {s["h_brand"]}

{s["brand_txt"]} [{s["brand_link"]}]({doc(code, P, "project/brand.md")})

![brand sheet]({P}assets/brand/brand-sheet.png)

## 🤝 {s["h_contrib"]}

{s["contrib_txt"]} [CONTRIBUTING.md]({P}CONTRIBUTING.md).

## 📄 {s["h_license"]}

{s["license_txt"]}

<div align="center">

<sub>{s["footer"]}</sub>

</div>
'''
    if rtl:
        body = '\n<div dir="rtl" align="right">\n' + body + '\n</div>\n'
    return head + body


def main():
    os.makedirs(os.path.join(ROOT, "docs", "i18n"), exist_ok=True)
    for code, name, rtl in LANGS:
        path = os.path.join(ROOT, "README.md") if code == "en" else os.path.join(ROOT, "docs", "i18n", code, "README.md")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(build(code, rtl))
    print("wrote", len(LANGS), "READMEs")


if __name__ == "__main__":
    main()
