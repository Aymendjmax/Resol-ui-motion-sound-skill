
# 架构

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

| 模块 | 职责 |
|---|---|
| `soundkit/voices.py` | 每个声音来源：`detent`、`bell`、`chord`、`plink`、`pop`、`keytick`、`paper`、`whoosh`、`gliss`、`thump`、`tock`、`bloom` |
| `soundkit/render.py` | `Mixer`（总线、声像、混响发送），事件分发，生成器（`typed`、`text_burst`、`ratchet_decel`、`progress`、`pulses`），铺底垫音，主滤波器 |
| `soundkit/notes.py` | 音名 → Hz，并进行半音移调 |
| `palettes/*.json` | 身份：移调、音色、混响、铺底垫音、主目标 |
| `scripts/*.py` | 引擎周边的命令行工具 |

**设计选择**
- *事件表就是数据。* AI（或人类）编辑 JSON；引擎具有确定性（`meta.seed`）。
- *一切都是程序生成的。* 没有采样：无需许可，代码库体积小，每个参数都可解释。
- *双层结构。* `main`（调谐后的高音区）和 `depth`（温暖音色，≥ 90 Hz）可针对每个音色方案单独切换。
- *测量，不猜测。* `master_mux.py` 和 `verify.py` 明确呈现响度、频段平衡和同步。
