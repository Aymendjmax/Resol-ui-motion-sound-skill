<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### किसी भी मूक वीडियो के लिए नर्म, फ़्रेम से सिंक किया हुआ साउंड डिज़ाइन — AI स्किल के रूप में।

[English](../../../README.md) · [العربية](../../../docs/i18n/ar/README.md) · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · **हिन्दी** · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

**Resolui** AI को वही सिखाता है जो एक साउंड डिज़ाइनर करता है: फ़्रेम से ब्रांड को समझना, पूछना कि आवाज़ कैसी *महसूस* होनी चाहिए, फ़्रेम-सटीक इवेंट शीट लिखना, हर आवाज़ शून्य से सिंथेसाइज़ करना (न सैंपल, न लाइसेंस), नतीजे को मापना और आवाज़ वाला वीडियो सौंपना।

- 🎬 **तस्वीर पढ़ता है** — किसी भी मूक UI, प्रोडक्ट या मोशन वीडियो से मूवमेंट पीक, दृश्य और पहचान निकालता है।
- 🗣️ **स्पेसिफ़िकेशन नहीं, एहसास पूछता है** — “जैसे कोई नया, बिल्कुल सही गियर घुमा रहा हो” काफ़ी है।
- 🎹 **सब कुछ सिंथेसाइज़** — नर्म क्लिक, काँच की घंटियाँ, हवा की फुहार, गर्म गहराई; एक ही सुर-सप्तक, आपस में घुलती गूँज।
- 📏 **सौंपने से पहले मापता है** — LUFS, ट्रू-पीक, स्पेक्ट्रम और सिंक का अंतर, सब जाँचा हुआ।

## 🎧 फ़र्क़ सुनिए

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="पहले — मूक स्रोत"></a><br>
<b>पहले — मूक स्रोत</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ मूक स्रोत देखें</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="बाद में — Resolui v2"></a><br>
<b>बाद में — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ आवाज़ के साथ देखें</a>
</td>
</tr>
</table>

वही वीडियो स्ट्रीम, नई ऑडियो: −16.5 LUFS, एक ही सुर (डी मेजर पेंटाटोनिक), 110 साउंड इवेंट। पूरा साउंड मैप: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 यह कैसे काम करता है

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

इंटरव्यू → विश्लेषण → इवेंट शीट → रेंडर → मास्टरिंग → सत्यापन। विवरण: [आर्किटेक्चर](../../../docs/project/architecture.md)

## 🚀 जल्दी शुरू करें

Python 3.9+ और `ffmpeg` चाहिए।

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [शुरुआत](../../../docs/i18n/hi/start/getting-started.md)

## 🧩 AI स्किल के रूप में इस्तेमाल करें

`resolui/` फ़ोल्डर एक स्वतंत्र स्किल है। इसका प्रवेश-बिंदु AI को बताता है कि यूज़र का इंटरव्यू कैसे लेना है, वीडियो का विश्लेषण कैसे करना है, पैलेट कैसे चुनना है और डिलीवर कैसे करना है: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ आइडेंटिटी पैलेट

| पैलेट | एहसास |
|---|---|
| `soft_gear` | नर्म, गोल, “एक नया बेहतरीन गियर”: लकड़ी के क्लिक, काँच की घंटियाँ, गर्म निचली परत (डिफ़ॉल्ट) |
| `glass_minimal` | हवादार और साफ़, Apple जैसा: ज़्यादा काँच, लंबी कोमल गूँज |
| `playful_pop` | उछलता-कूदता और दोस्ताना: ऊँचा और चमकीला, छोटी साफ़ गूँज |
| `premium_dark` | गहरा, गर्म, सिनेमाई: संयमित, लंबी गूँज, भरपूर गहराई |
| `mechanical_tech` | कसा हुआ, स्पर्श जैसा, सूखा कमरा: डेव टूल्स, हार्डवेयर, ऑटोमेशन |

## 🗂️ रिपॉज़िटरी का नक्शा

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

## 📚 दस्तावेज़

| | |
|---|---|
| 🤖 [AI संचालन मैनुअल](../../../resolui/SKILL.md) | 🚀 [शुरुआत](../../../docs/i18n/hi/start/getting-started.md) |
| 🎤 [इंटरव्यू प्रश्न बैंक](../../../resolui/references/interview-question-bank.md) | 🏗️ [आर्किटेक्चर](../../../docs/project/architecture.md) |
| 🎨 [आइडेंटिटी रेसिपी](../../../resolui/references/identity-recipes.md) | 📖 [उदाहरण कैसे बना](../../../docs/guides/how-we-built-it.md) |
| 🧾 [इवेंट कैटलॉग](../../../resolui/references/event-catalog.md) | 🖼️ [ब्रांड दिशानिर्देश](../../../docs/project/brand.md) |
| 🎓 [साउंड डिज़ाइन सिद्धांत गाइड (अरबी)](../../../resolui/references/sound-design-guide-ar.md) | |

## 🛠️ उदाहरण कैसे बना (सारांश)

1. एक लंबी साउंड डिज़ाइन गाइड और एक उपमा से शुरुआत: “जैसे कोई नया, बिल्कुल सही गियर घुमा रहा हो — नर्म और हल्का”।
2. कोई भी आवाज़ चुनने से पहले वीडियो को फ़्रेम-दर-फ़्रेम पढ़ा (मूवमेंट पीक, ज़ूम मोंताज)।
3. रेंडर किया, मापा, पाया कि रिवर्ब सीधी आवाज़ से ज़्यादा तेज़ है और ठीक किया — फिर एक वाक्य की प्रतिक्रिया के बाद निचली *गहराई परत* जोड़ी।
4. एक बार का स्क्रिप्ट इवेंट-शीट इंजन + पैलेट + इंटरव्यू बन गया, ताकि कोई भी वीडियो यही रास्ता अपना सके।

**[पूरी कहानी पढ़ें →](../../../docs/guides/how-we-built-it.md)**

## 🎨 ब्रांड

Resolui का चिह्न *रे · सोल · दो* है: दो खोखले स्वर इंतज़ार में और एक ठोस स्वर जो ठहर गया। लोगो हल्के और गहरे थीम के अनुसार बदलते हैं। [ब्रांड दिशानिर्देश](../../../docs/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 योगदान

नए पैलेट, इवेंट रेसिपी, अनुवाद और बग रिपोर्ट का स्वागत है — देखें [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 लाइसेंस

MIT © Resolui योगदानकर्ता। लोगो का पाठ Google Sans (SIL OFL) में है, आउटलाइन में बदला हुआ।

<div align="center">

<sub>उनके लिए बनाया गया जो चाहते हैं कि वीडियो जितना अच्छा दिखे, उतना ही अच्छा सुनाई भी दे।</sub>

</div>
