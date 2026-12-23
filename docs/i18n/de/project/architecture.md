
# Architektur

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

| Modul | Zuständigkeit |
|---|---|
| `soundkit/voices.py` | jede Klangquelle: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (Busse, Panning, Reverb-Sends), Ereignisverteilung, Generatoren (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), Pad-Bett, Masterfilter |
| `soundkit/notes.py` | Notenname → Hz mit Halbtontransposition |
| `palettes/*.json` | Identität: Transposition, Stimmklang, Reverb, Pad, Masterziele |
| `scripts/*.py` | Kommandozeilenwerkzeuge für die Engine |

**Designentscheidungen**
- *Event-Sheets sind Daten.* Eine KI (oder ein Mensch) bearbeitet JSON; die Engine ist deterministisch (`meta.seed`).
- *Alles ist prozedural.* Keine Samples: keine Lizenzen, winziges Repository, jeder Parameter ist erklärbar.
- *Zwei Ebenen.* `main` (gestimmt, hohe Lage) und `depth` (warm, ≥ 90 Hz) lassen sich pro Palette umschalten.
- *Messen, nicht raten.* `master_mux.py` und `verify.py` machen Lautstärke, Frequenzbandbalance und Synchronisation explizit.
