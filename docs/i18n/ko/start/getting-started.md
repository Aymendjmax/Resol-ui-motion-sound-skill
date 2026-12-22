# 시작하기

## 1. 요구 사항
- Python 3.9+ · `pip install -r resolui/requirements.txt` (numpy, scipy, matplotlib)
- `PATH`에 `ffmpeg`와 `ffprobe`

## 2. 포함된 예제 실행 (약 10초)
```bash
cd resolui
python scripts/render.py --project ../examples/clyro/events.json --palette soft_gear --out /tmp/raw.wav
python scripts/master_mux.py --raw /tmp/raw.wav --video ../examples/clyro/source_silent.mp4 \
       --out-wav /tmp/final.wav --out-video /tmp/result.mp4
python scripts/verify.py /tmp/final.wav --png /tmp/qa.png
```
사운드 디자인이 입혀진 `result.mp4`와 측정된 품질 보고서를 얻습니다.

## 3. 내 영상에 사운드 입히기
```bash
cd resolui
python scripts/analyze_video.py my_video.mp4 --out ../work/analysis     # 그다음 이미지를 직접 확인하세요: ../work/analysis/sheet_*.png
python scripts/draft_events.py ../work/analysis/analysis.json --out ../work/events.json   # 타이밍만 담은 초안
# 실제로 보이는 장면에 맞게 `events.json`을 수정하세요. 참고: references/event-catalog.md
python scripts/render.py --project ../work/events.json --palette glass_minimal --out ../work/raw.wav
python scripts/master_mux.py --raw ../work/raw.wav --video my_video.mp4 --out-wav ../work/final.wav --out-video ../work/my_video_sound.mp4
python scripts/verify.py ../work/final.wav --analysis ../work/analysis/analysis.json
```
`work/`는 git에서 제외됩니다.

## 4. AI에게 맡기기
`resolui/` 폴더를 스킬로 설치하고(README 참고) 예를 들어 이렇게 말하세요:

> *이 영상에 새 톱니바퀴를 돌리는 듯한 부드럽고 고급스러운 소리를 넣어 줘.*

AI는 다음 파일을 따릅니다: 인터뷰 → 분석 → 이벤트 시트 → 렌더 → 검증 → 전달.

[`resolui/SKILL.md`](../../../../resolui/SKILL.md)
