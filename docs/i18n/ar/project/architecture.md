# البنية

```mermaid
flowchart LR
  V[فيديو صامت] --> A[analyze_video.py<br/>motion energy · peaks · contact sheets]
  A --> L[AI looks at frames<br/>identity + scene list]
  I[interview<br/>metaphor · density · depth] --> P[palette JSON]
  L --> E[events.json<br/>what happens when]
  P --> R
  E --> R[render.py<br/>soundkit engine]
  R --> M[master_mux.py<br/>LUFS · limiter · mux]
  M --> Q[verify.py<br/>spectrum · offsets · flags]
  Q -- fix --> E
  Q --> O[video with sound + WAV]
```

| الوحدة | المسؤولية |
|---|---|
| `soundkit/voices.py` | كل مصادر الأصوات: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (القنوات، التوزيع، إرسال الصدى)، وتوزيع الأحداث، والمولّدات (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`)، وطبقة الخلفية، ومرشحات الماستر |
| `soundkit/notes.py` | تحويل اسم النغمة إلى هرتز مع النقل بأنصاف النغمات |
| `palettes/*.json` | الهوية: النقل، طابع الصوت، الصدى، الخلفية، أهداف الماستر |
| `scripts/*.py` | أدوات سطر الأوامر حول المحرك |

**قرارات التصميم**
- *أوراق الأحداث بيانات.* يعدّل الذكاء الاصطناعي (أو الإنسان) ملف JSON، والمحرك حتمي النتائج (`meta.seed`).
- *كل شيء مولّد برمجياً.* دون عينات: لا تراخيص، ومستودع صغير، وكل معامل قابل للشرح.
- *طبقتان.* `main` (منغّمة، في الطبقة العليا) و`depth` (دافئة، من 90 هرتز فأعلى)، ويمكن تشغيلهما أو إيقافهما لكل هوية.
- *قِس ولا تخمّن.* يجعل `master_mux.py` و`verify.py` الجهارة وتوازن الترددات والتزامن أموراً صريحة.
