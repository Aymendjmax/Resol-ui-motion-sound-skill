
# 아키텍처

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

| Module | 책임 |
|---|---|
| `soundkit/voices.py` | 모든 음원: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer`(버스, 패닝, 리버브 센드), 이벤트 디스패치, 생성기(`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), 패드 베드, 마스터 필터 |
| `soundkit/notes.py` | 반음 트랜스포지션을 적용한 음이름 → Hz |
| `palettes/*.json` | 아이덴티티: 트랜스포지션, 보이스 음색, 리버브, 패드, 마스터 타깃 |
| `scripts/*.py` | 엔진 관련 명령줄 도구 |

**설계 선택**
- *이벤트 시트는 데이터입니다.* AI(또는 사람)가 JSON을 편집하고, 엔진은 결정론적으로 동작합니다(`meta.seed`).
- *모든 것이 절차적으로 생성됩니다.* 샘플이 없어 라이선스 문제가 없고, 저장소가 작으며, 모든 매개변수를 설명할 수 있습니다.
- *두 개의 레이어.* `main`(튜닝된 고음역)와 `depth`(따뜻한 음색, ≥ 90 Hz)는 팔레트별로 켜고 끌 수 있습니다.
- *추측하지 말고 측정하세요.* `master_mux.py`와 `verify.py`는 라우드니스, 대역 균형, 동기화를 명확하게 합니다.
