
# Resolui에 기여하기

영상이 보이는 만큼 좋은 소리를 낼 수 있도록 도와주셔서 감사합니다. 좋은 첫 기여 방법은 다음과 같습니다.

| 기여 | 위치 |
|---|---|
| 새로운 **정체성 팔레트**(예: `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + `resolui/references/identity-recipes.md`에 한 행 추가 |
| 새로운 **음성**(음원) | `resolui/scripts/soundkit/voices.py` + `render.py`에 디스패치 추가 + `event-catalog.md`에 항목 추가 |
| **작업 예제**(또 다른 무음 동영상 → 이벤트 → 결과) | `examples/<name>/`(소스, 결과, `events.json`, `sound_map.md`) — 본인이 소유하거나 공유할 수 있는 미디어만 사용 |
| **번역** | `tools/readme_strings.py`에 블록을 추가하고 `python tools/build_readmes.py` 실행 |
| 인터뷰 질문 / 비유 | `resolui/references/interview-question-bank.md` |
| 버그 보고, 타이밍/음량 문제 | 템플릿을 사용해 이슈 등록 |

## 설정
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# 기본 원칙
1. **모든 것은 절차적으로 유지합니다** — 샘플이나 타사 오디오는 사용하지 않습니다. 저장소의 라이선스 상태를 깨끗하게 유지합니다.
2. **기본적으로 부드럽게.** 새 음성은 어택이 1 ms 이상이어야 하고, 저역 통과 필터를 적용해(< ~9 kHz) 4–12 kHz 대역에서 조용하게 유지해야 합니다.
3. **측정합니다.** 변경한 예시에는 무엇이든 `verify.py`를 실행하고, PR에 라우드니스 / 플래그를 붙여 넣습니다.
4. **문서는 코드를 따릅니다.** 이벤트 유형이나 필드를 추가할 때는 `SKILL.md` / `event-catalog.md`를 업데이트합니다.
5. **비밀 정보는 절대 커밋하지 않습니다** (토큰, 키). 비공개 미디어도 절대 포함하지 않습니다.
6. PR의 초점을 명확히 유지하고, 새 레시피에서는 *영상이 하는 일*과 *사운드가 하는 일*을 설명합니다.

기여하면 해당 작업이 MIT 라이선스로 공개되는 데 동의하는 것입니다.
