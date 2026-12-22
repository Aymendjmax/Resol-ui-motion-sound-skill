# शुरुआत करें

## 1. आवश्यकताएँ
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- आपके `PATH` में `ffmpeg` और `ffprobe`

## 2. साथ दिया गया उदाहरण आज़माएँ (लगभग 10 सेकंड)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
आपको `result.mp4` (ध्वनि डिज़ाइन वाला विज्ञापन) और मापी गई गुणवत्ता रिपोर्ट मिलती है।

## 3. अपने वीडियो में ध्वनि जोड़ें
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # फिर चित्रों को देखें: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # केवल समय वाला मसौदा
# जो वास्तव में दिखता है उसके अनुसार `events.json` बदलें; देखें references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/` को git अनदेखा करता है।

## 4. यह काम AI से कराएँ
`resolui/` फ़ोल्डर को कौशल के रूप में इंस्टॉल करें (README देखें) और उदाहरण के लिए कहें:

> *इस वीडियो में मुलायम, प्रीमियम ध्वनि जोड़ो, जैसे कोई नया, सटीक गियर घूम रहा हो।*

AI इस फ़ाइल का पालन करता है: साक्षात्कार → विश्लेषण → इवेंट शीट → रेंडर → जाँच → डिलीवरी।

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
