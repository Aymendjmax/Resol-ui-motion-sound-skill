# هوية Resolui البصرية

**الفكرة.** الاسم يقول *Re* و*Sol*: نغمتان تشدّان الأذن نحو *Do*. والرمز هو *Do*: القرار الذي لا ينطقه الاسم. نغمتان مفرغتان تنتظران، والنغمة المصمتة تستقر داخل حلقة صداها. وهذا ما تفعله المهارة بالفيديو: تجد اللحظة التي تستقر فيها الصورة وتعطيها صوتاً يُحَلّ.

## الملفات (`assets/brand/`)
| الملف | الاستعمال |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | الشعار الأفقي بخلفية شفافة. **Light** للخلفيات الفاتحة و**Dark** للداكنة |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | الشعار نفسه مع خلفية العلامة |
| `resolui-mark-*.svg/.png` | النغمات دون الاسم (للصور الرمزية وأيقونات المواقع ≥ 32 px) |
| `resolui-icon-*.svg/.png` | أيقونة مستديرة للتطبيق أو الحساب |
| `social-preview.png` | ‏1280×640، ارفعها من *Settings → Social preview* |
| `brand-sheet.png` | نظرة شاملة |

استعمال الشعار في Markdown ليتبع سمة المشاهد:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

## الألوان
| الاسم | Hex | الاستعمال |
|---|---|---|
| Dusk | `#1F1B33` | الحبر على الفاتح، والخلفية الداكنة |
| Haze | `#F2EFF5` | الورق في الفاتح، والحبر على الداكن |
| Sol (فاتح) | `#D26C14` | النغمة المستقرة على الخلفيات الفاتحة، للأشكال فقط (3.1:1) |
| Sol (داكن) | `#F2A33A` | النغمة المستقرة على الخلفيات الداكنة (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | حلقة الصدى والأشكال الثانوية، وليس للنص أبداً |

القواعد: لا يظهر Sol إلا في لحظة الاستقرار · بلا ظلال أو تدرجات · الاسم المكتوب *Resol* (شبه غليظ) مع *ui* (عادي).
الخط: **Google Sans** (رخصة SIL OFL). ملفات SVG تحوي النص كمسارات، فلا يلزم خط لعرضها.
أعد توليد كل شيء بالأمر `python tools/build_brand_assets.py --font GoogleSans.ttf`.
