# البدء السريع

## 1. المتطلبات
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- أداتا `ffmpeg` و`ffprobe` ضمن `PATH`

## 2. جرّب المثال المرفق (نحو 10 ثوانٍ)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
تحصل على `result.mp4`، وهو الإعلان الصامت بعد إضافة تصميم الصوت، مع تقرير فحص مقيس.

## 3. أضف الصوت إلى فيديوك
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # ثم انظر إلى الصور: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # مسودة للتوقيت فقط
# عدّل `events.json` ليطابق ما تراه فعلاً، وراجع references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
مجلد `work/` متجاهَل في git.

## 4. دع الذكاء الاصطناعي يقوم بذلك
ثبّت مجلد `resolui/` كمهارة (انظر README) ثم قل مثلاً:

> *أضف صوتاً ناعماً وفاخراً لهذا الفيديو، مثل تدوير ترس جديد مثالي.*

يتبع الذكاء الاصطناعي الملف التالي: مقابلة ← تحليل ← ورقة أحداث ← تصيير ← تحقق ← تسليم.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
