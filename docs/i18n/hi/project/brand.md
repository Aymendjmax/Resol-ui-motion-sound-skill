
# Resolui ब्रांड

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="420">
</picture>

**विचार।** नाम में *Re* और *Sol* हैं — दो स्वर जो कान को *Do* की ओर खींचते हैं। चिह्न *Do* है: वह विश्राम जिसका नाम कभी ज़िक्र नहीं करता।
दो खोखले स्वर प्रतीक्षा करते हैं; ठोस स्वर अपनी प्रतिध्वनि के घेरे में स्थिर हो जाता है। वीडियो के लिए यह कौशल यही करता है: यह वह क्षण खोजता है
जहाँ दृश्य ठहरता है और उसे ऐसा स्वर देता है जो समाधान तक पहुँचता है।

![Resolui ब्रांड शीट](../../../../assets/brand/brand-sheet.png)

## फ़ाइलें (`assets/brand/`)
| फ़ाइल | उपयोग |
|---|---|
| `resolui-logo-light.svg/.png` · `resolui-logo-dark.svg/.png` | क्षैतिज लोगो, पारदर्शी। **हल्के** = हल्की पृष्ठभूमियों के लिए, **गहरे** = गहरी पृष्ठभूमियों के लिए |
| `resolui-logo-light-on-light.png` · `resolui-logo-dark-on-dark.png` | वही, ब्रांड की पृष्ठभूमि के साथ |
| `resolui-mark-*.svg/.png` | शब्द-चिह्न के बिना नोट्स (अवतार, favicons ≥ 32 px) |
| `resolui-icon-*.svg/.png` | गोल ऐप/अवतार आइकन |
| `social-preview.png` | 1280×640 — *Settings → Social preview* में अपलोड करें |
| `brand-sheet.png` | अवलोकन |

Markdown में लोगो का उपयोग करना, ताकि वह दर्शक की थीम के अनुसार दिखे:
```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="assets/brand/resolui-logo-light.svg" width="420">
</picture>
```

# रंग
| नाम | हेक्स | उपयोग |
|---|---|---|
| Dusk | `#1F1B33` | हल्के रंग पर स्याही, गहरी पृष्ठभूमि |
| Haze | `#F2EFF5` | हल्के रंग पर कागज़, गहरे रंग पर स्याही |
| Sol (light) | `#D26C14` | हल्की पृष्ठभूमियों पर स्थिर हुआ नोट — केवल आकार (3.1:1) |
| Sol (dark) | `#F2A33A` | गहरी पृष्ठभूमियों पर स्थिर हुआ नोट (8:1) |
| Tone | `#A9A6B2` / `#5E5B6D` | प्रतिध्वनि वलय और द्वितीयक आकार — कभी भी पाठ नहीं |

नियम: Sol केवल समाधान के क्षण में दिखाई देता है · कोई छाया या ग्रेडिएंट नहीं · वर्डमार्क *Resol* (सेमीबोल्ड) + *ui* (रेगुलर) है।
टाइपफेस: **Google Sans** (SIL OFL)। SVG में आउटलाइन किया हुआ पाठ है, इसलिए उन्हें प्रदर्शित करने के लिए किसी फ़ॉन्ट की आवश्यकता नहीं है।
`python tools/build_brand_assets.py --font GoogleSans.ttf` के साथ सब कुछ फिर से जनरेट करें।
