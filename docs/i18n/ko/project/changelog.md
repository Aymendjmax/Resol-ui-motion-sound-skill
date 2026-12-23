
# 변경 내역
이 프로젝트의 모든 주요 변경 사항은 여기에 기록됩니다. 형식: [Keep a Changelog](https://keepachangelog.com/), 버전은 [SemVer](https://semver.org/)을 따릅니다.

## 미출시
- Skill: 새로운 `references/craft.md`(클라이언트 이해, 마무리) 및 `references/sources.md`; 아랍어 이론 가이드는 `docs/guides/`로 이동했습니다.
- 문서를 유형별로 그룹화했습니다(`start/`, `guides/`, `project/`). `docs/i18n/` 아래에 언어별 폴더를 하나씩 두었으며, 시작 가이드를 모든 언어로 번역했습니다.
- 웹사이트를 사전 렌더링된 정적 페이지로 다시 구축했습니다. 첫 페인트가 더 빨라졌고, 블러 필터 없이 스크롤에 반응하는 배경, 매끄러운 전후 비교 플레이어, 그룹화된 문서 사이드바, 강조 표시된 코드를 제공합니다.
- `analyze_video.py`: 모션 패스는 클립을 버퍼링하는 대신 `ffmpeg`에서 프레임을 스트리밍하므로, 길이에 관계없이 최대 메모리 사용량이 일정하게
  유지됩니다(~220 MB). 이전에는 2분짜리 클립에서 OOM으로 프로세스가 종료되곤 했습니다. 이제 읽을 수 없는 비디오 `ffprobe`는
  `KeyError` 대신 명확한 메시지를 표시하고 종료됩니다.

## [1.0.0] — 2026-12-21
### 추가됨
- **Resolui** 브랜드: 로고(라이트/다크, SVG + PNG, 윤곽선 텍스트), 심볼, 앱 아이콘, 소셜 미리보기, 브랜드 시트.
- 설치 가능한 스킬 폴더 `resolui/`(`SKILL.md`, `references/`, `palettes/`, `scripts/`)를 중심으로 저장소 재구성.
- 하나의 템플릿에서 생성한 다국어 README(13개 언어)(`tools/build_readmes.py`).
- 예시: 무음 원본 동영상 + 사운드가 포함된 결과물 + 사운드 맵 + 이벤트 시트 + 원본 스크립트.
- "예시 제작 방법" 문서(영어, 아랍어), 시작하기, 아키텍처, 브랜드 가이드라인.
- 스모크 테스트와 GitHub Actions CI, 이슈/PR 템플릿, 기여·보안·행동 지침 문서.

### 엔진(프리릴리스 프로토타입에서)
- 5가지 아이덴티티 팔레트, 깊이 레이어, 패드 베드, 생성기(`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`)를 갖춘 이벤트 시트 렌더러.
- 도구: `analyze_video`, `draft_events`, `render`, `master_mux`(LUFS + 리미터 + 먹스), `verify`(스펙트럼, 동기화 오프셋, 플래그).
