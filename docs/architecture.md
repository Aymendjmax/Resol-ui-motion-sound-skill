# Architecture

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

| Module | Responsibility |
|---|---|
| `soundkit/voices.py` | every sound source: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (buses, panning, reverb sends), event dispatch, generators (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), pad bed, master filters |
| `soundkit/notes.py` | note name → Hz with semitone transposition |
| `palettes/*.json` | identity: transposition, voice timbre, reverb, pad, master targets |
| `scripts/*.py` | command-line tools around the engine |

**Design choices**
- *Event sheets are data.* An AI (or a human) edits JSON; the engine is deterministic (`meta.seed`).
- *Everything is procedural.* No samples: no licensing, tiny repo, every parameter is explainable.
- *Two layers.* `main` (tuned, upper register) and `depth` (warm, ≥ 90 Hz) can be toggled per palette.
- *Measure, don't guess.* `master_mux.py` and `verify.py` make loudness, band balance and sync explicit.
