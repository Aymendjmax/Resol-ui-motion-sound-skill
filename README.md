# ui-motion-sound · سكيل تصميم الصوتيات للفيديو

**EN —** An AI skill that turns any silent UI / product / motion-graphics video into a soft, premium, frame-synced sound
design. Sounds are *synthesized* (no samples, no licensing). The AI interviews the user for the "feeling", analyzes the
video's motion and identity, writes an event sheet, renders, measures and delivers video + WAV.

**AR —** سكيل ذكاء اصطناعي يحوّل أي فيديو بلا صوت (إعلان / UI / موشن) إلى صوتيات ناعمة وفخمة متزامنة مع الصورة بدقة الإطار.
الأصوات **مولَّدة برمجياً** (لا عيّنات ولا حقوق). يسأل المستخدم أسئلة بسيطة ليفهم "الإحساس" (مثل: ترس جديد ناعم)، يحلل
حركة الفيديو وهويته، يكتب خريطة الأحداث، يصيّر الصوت، يقيسه، ويسلّم الفيديو مع الصوت وملف WAV.

> **ابدأ من هنا:** [`SKILL.md`](SKILL.md) — دليل التشغيل الكامل للـ AI (الخطوات، الاستجواب، القواعد، الأخطاء الشائعة).

## Layout / الهيكل
```
SKILL.md                      ← AI operating manual (entry point)
README.md
requirements.txt
docs/
  sound-design-guide-ar.md    ← الدليل الشامل لتصميم المؤثرات الصوتية (المرجع النظري)
  interview-question-bank.md  ← أسئلة الاستجواب + قاموس الاستعارات
  identity-recipes.md         ← وصفات الهويات (فنتك، ألعاب، فخامة...) + بناء Palette مخصص
  event-catalog.md            ← كل أنواع الأحداث وبارامتراتها
palettes/                     ← soft_gear · glass_minimal · playful_pop · premium_dark · mechanical_tech
scripts/
  analyze_video.py            ← تحليل الفيديو (حركة، قمم، contact sheets)
  draft_events.py             ← مسودة أحداث أولية من قمم الحركة
  render.py                   ← events.json + palette → raw.wav
  master_mux.py               ← ضبط الجهارة + limiter + دمج مع الفيديو
  verify.py                   ← فحص موضوعي (LUFS، طيف، محاذاة مع الحركة)
  soundkit/                   ← المحرك (voices.py, render.py, notes.py)
examples/clyro/
  events.json                 ← خريطة الأحداث الكاملة لإعلان Clyro (110 حدث)
  sound_map.md                ← جدول مقروء: الصورة ↔ الصوت
  original_scripts/           ← السكربتات الأصلية التي صُنع بها المرجع (v1 ثم v2 + طبقة العمق)
reference/
  clyro_ad_v2_with_sound.mp4  ← الفيديو المرجعي (النسخة v2 مع الصوت)
```

## Quick start
```bash
pip install -r requirements.txt            # + ffmpeg on PATH
python scripts/analyze_video.py my.mp4 --out work/analysis       # then LOOK at work/analysis/sheet_*.png
cp examples/clyro/events.json work/events.json                   # edit to match YOUR video
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --video my.mp4 --out-wav out.wav --out-video my_with_sound.mp4
python scripts/verify.py out.wav --analysis work/analysis/analysis.json --png qa.png
```

## Using it as a Claude skill
Put this folder where your Claude environment loads skills (e.g. `.claude/skills/ui-motion-sound/` or upload as a
custom skill). The `description` in `SKILL.md` front-matter triggers it when someone asks for sound design for a video.

## Reference result
Clyro ad, 17.5 s, −16.5 LUFS, true-peak −1.7 dBFS, one key (D major pentatonic), two layers (main + depth), pad bed.
Watch/listen: `reference/clyro_ad_v2_with_sound.mp4`.
