<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../../assets/brand/resolui-logo-light.svg" width="460">
</picture>

### تصميم صوت ناعم ومتزامن مع الصورة لأي فيديو صامت — على شكل سكيل للذكاء الاصطناعي.

[English](../../../README.md) · **العربية** · [Español](../../../docs/i18n/es/README.md) · [Français](../../../docs/i18n/fr/README.md) · [Deutsch](../../../docs/i18n/de/README.md) · [Português (BR)](../../../docs/i18n/pt-BR/README.md) · [Русский](../../../docs/i18n/ru/README.md) · [简体中文](../../../docs/i18n/zh-CN/README.md) · [日本語](../../../docs/i18n/ja/README.md) · [한국어](../../../docs/i18n/ko/README.md) · [Türkçe](../../../docs/i18n/tr/README.md) · [हिन्दी](../../../docs/i18n/hi/README.md) · [Bahasa Indonesia](../../../docs/i18n/id/README.md)

![license](https://img.shields.io/badge/license-MIT-D26C14?labelColor=1F1B33) ![python](https://img.shields.io/badge/python-3.9%2B-D26C14?labelColor=1F1B33) ![AI skill](https://img.shields.io/badge/AI%20skill-ready-D26C14?labelColor=1F1B33) ![audio](https://img.shields.io/badge/audio-100%25%20synthesized-D26C14?labelColor=1F1B33) ![docs](https://img.shields.io/badge/docs-13%20languages-D26C14?labelColor=1F1B33)

**[aymendjmax.github.io/Resol-ui-motion-sound-skill](https://aymendjmax.github.io/Resol-ui-motion-sound-skill/)**

</div>

---

<div dir="rtl" align="right">

**Resolui** يعلّم الذكاء الاصطناعي ما يفعله مصمم الصوت: يفهم هوية العلامة من اللقطات، ويسأل عن «إحساس» الصوت المطلوب، ويكتب خريطة أحداث بدقة الإطار، ويولّد كل صوت من الصفر (بلا عيّنات ولا حقوق)، ويقيس النتيجة ثم يسلّم الفيديو بالصوت.

- 🎬 **يقرأ الصورة** — قمم الحركة والمشاهد والهوية من أي فيديو واجهات أو منتج أو موشن بلا صوت.
- 🗣️ **يسأل عن الإحساس لا المواصفات** — «كأنك تُدير ترساً جديداً مثالياً» تكفي.
- 🎹 **يولّد كل شيء** — نقرات ترس ناعمة، أجراس زجاجية، همسات هواء، عمق دافئ؛ مقام واحد وذيول متداخلة.
- 📏 **يقيس قبل أن يسلّم** — الجهارة والذروة والطيف وفروق التزامن، كلها مُتحقَّق منها.

## 🎧 اسمع الفرق

<table>
<tr>
<td align="center" width="50%">
<a href="../../../examples/clyro/source_silent.mp4"><img src="../../../assets/media/poster-before.png" alt="قبل — المصدر الصامت"></a><br>
<b>قبل — المصدر الصامت</b><br>
<a href="../../../examples/clyro/source_silent.mp4">▶ شاهد المصدر الصامت</a>
</td>
<td align="center" width="50%">
<a href="../../../examples/clyro/result_v2_with_sound.mp4"><img src="../../../assets/media/poster-after.png" alt="بعد — Resolui v2"></a><br>
<b>بعد — Resolui v2</b><br>
<a href="../../../examples/clyro/result_v2_with_sound.mp4">▶ شاهد مع الصوت</a>
</td>
</tr>
</table>

المسار المرئي نفسه وصوت جديد: ‎−16.5 LUFS‎، مقام واحد (بنتاتونيك ري الكبير)، 110 أحداث صوتية. خريطة الصوت الكاملة: [`sound_map.md`](../../../examples/clyro/sound_map.md)

## 🧭 كيف يعمل

```mermaid
flowchart LR
  A[Interview] --> B[Analyze video] --> C[Event sheet] --> D[Render] --> E[Master] --> F[Verify]
  F -- fix --> C
```

استجواب ← تحليل ← خريطة أحداث ← تصيير ← ضبط ← تحقق. التفاصيل: [البنية](../../../docs/i18n/ar/project/architecture.md)

## 🚀 بداية سريعة

يتطلب Python 3.9+ و`ffmpeg`.

```bash
pip install -r resolui/requirements.txt
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```

→ [البدء السريع](../../../docs/i18n/ar/start/getting-started.md)

## 🧩 استخدمه كسكيل للذكاء الاصطناعي

مجلد `resolui/` سكيل مستقل بذاته. نقطة دخوله تشرح للـ AI كيف يستجوب المستخدم، ويحلل أي فيديو، ويختار الـ Palette، ويسلّم النتيجة: [`resolui/SKILL.md`](../../../resolui/SKILL.md)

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

## 🎛️ هويات صوتية (Palettes)

| الـ Palette | الإحساس |
|---|---|
| `soft_gear` | ناعم ومستدير، «ترس جديد مثالي»: نقرات خشبية، أجراس زجاجية، طبقة سفلية دافئة (الافتراضي) |
| `glass_minimal` | هوائي ونظيف بأسلوب Apple: زجاج أكثر وذيل طويل لطيف |
| `playful_pop` | مرح وودود: أعلى وأسطع، ذيل قصير واضح |
| `premium_dark` | منخفض ودافئ وسينمائي: مقتصد، ذيل طويل، عمق قوي |
| `mechanical_tech` | محكم وملموس وغرفة جافة: أدوات المطورين، العتاد، الأتمتة |

## 🗂️ خريطة المستودع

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

## 📚 التوثيق

| | |
|---|---|
| 🤖 [دليل تشغيل الـ AI](../../../resolui/SKILL.md) | 🚀 [البدء السريع](../../../docs/i18n/ar/start/getting-started.md) |
| 🎤 [بنك أسئلة الاستجواب](../../../resolui/references/interview-question-bank.md) | 🏗️ [البنية](../../../docs/i18n/ar/project/architecture.md) |
| 🎨 [وصفات الهويات](../../../resolui/references/identity-recipes.md) | 📖 [كيف صُنع المثال](../../../docs/i18n/ar/guides/how-we-built-it.md) |
| 🧾 [كتالوج الأحداث](../../../resolui/references/event-catalog.md) | 🖼️ [دليل الهوية البصرية](../../../docs/i18n/ar/project/brand.md) |
| 🎓 [الدليل الشامل لتصميم الصوت (عربي)](../../../docs/guides/sound-design-guide-ar.md) | |

## 🛠️ كيف صُنع المثال (ملخص)

1. بدأنا من دليل طويل لتصميم الصوت واستعارة واحدة: «كأنك تُدير ترساً جديداً مثالياً — ناعم وخفيف».
2. قرأنا الفيديو إطاراً إطاراً (قمم الحركة ولقطات مكبّرة) قبل اختيار أي صوت.
3. صيّرنا وقسنا فوجدنا الصدى أعلى من الصوت المباشر فأصلحناه — ثم أضفنا **طبقة عمق** سفلية بعد جملة واحدة من الملاحظات.
4. حوّلنا السكربت الوحيد إلى محرك خرائط أحداث + Palettes + استجواب، ليسلك أي فيديو الطريق نفسه.

**[اقرأ القصة كاملة ←](../../../docs/i18n/ar/guides/how-we-built-it.md)**

## 🎨 الهوية

شعار Resolui هو *ري · صول · دو*: نغمتان مجوّفتان تنتظران ونغمة مصمتة استقرت. الشعار يتكيف مع الوضعين الفاتح والداكن. [دليل الهوية البصرية](../../../docs/i18n/ar/project/brand.md)

![brand sheet](../../../assets/brand/brand-sheet.png)

## 🤝 المساهمة

نرحب بالـ Palettes الجديدة ووصفات الأحداث والترجمات وبلاغات الأخطاء — راجع [CONTRIBUTING.md](../../../CONTRIBUTING.md).

## 📄 الترخيص

MIT © مساهمو Resolui. نص الشعار بخط Google Sans (SIL OFL) محوَّل إلى مسارات.

<div align="center">

<sub>صُنع بعناية لمن يريد أن يبدو الفيديو بجودة صوته.</sub>

</div>

</div>
