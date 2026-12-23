
# Архитектура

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

| Модуль | Назначение |
|---|---|
| `soundkit/voices.py` | все источники звука: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (шины, панорамирование, посылы реверберации), диспетчеризация событий, генераторы (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), подложка пада, мастер-фильтры |
| `soundkit/notes.py` | название ноты → Гц с транспонированием на полутоны |
| `palettes/*.json` | идентификация: транспонирование, тембр голоса, реверберация, пад, целевые параметры мастера |
| `scripts/*.py` | инструменты командной строки для работы с движком |

**Проектные решения**
- *Листы событий — это данные.* ИИ (или человек) редактирует JSON; движок работает детерминированно (`meta.seed`).
- *Всё процедурное.* Без сэмплов: нет проблем с лицензированием, репозиторий занимает мало места, все параметры можно объяснить.
- *Два слоя.* `main` (настроенный, верхний регистр) и `depth` (тёплый, ≥ 90 Hz) можно включать и отключать для каждой палитры.
- *Измеряйте, а не гадайте.* `master_mux.py` и `verify.py` позволяют явно контролировать громкость, баланс частотных полос и синхронизацию.
