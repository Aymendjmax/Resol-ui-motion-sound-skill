
# वास्तुकला

```mermaid
flowchart LR
  V[silent video] --> A[analyze_video.py<br/>motion energy · peaks · contact sheets]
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

| मॉड्यूल | ज़िम्मेदारी |
|---|---|
| `soundkit/voices.py` | हर ध्वनि स्रोत: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (बस, पैनिंग, रीवर्ब सेंड), इवेंट डिस्पैच, जनरेटर (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), पैड बेड, मास्टर फ़िल्टर |
| `soundkit/notes.py` | नोट का नाम → Hz, सेमीटोन ट्रांसपोज़िशन सहित |
| `palettes/*.json` | पहचान: ट्रांसपोज़िशन, वॉइस टिम्बर, रीवर्ब, पैड, मास्टर टार्गेट |
| `scripts/*.py` | इंजन से जुड़े कमांड-लाइन टूल |

**डिज़ाइन संबंधी विकल्प**
- *इवेंट शीट डेटा हैं।* AI (या कोई व्यक्ति) JSON संपादित करता है; इंजन नियतात्मक है (`meta.seed`)।
- *सब कुछ प्रक्रियात्मक है।* कोई सैंपल नहीं: लाइसेंसिंग की ज़रूरत नहीं, रिपॉज़िटरी छोटी, हर पैरामीटर समझाने योग्य।
- *दो परतें।* `main` (ट्यून किया हुआ, ऊपरी रजिस्टर) और `depth` (गर्म, ≥ 90 Hz) को हर पैलेट के लिए टॉगल किया जा सकता है।
- *अनुमान न लगाएँ, मापें।* `master_mux.py` और `verify.py` लाउडनेस, बैंड बैलेंस और सिंक को स्पष्ट बनाते हैं।
