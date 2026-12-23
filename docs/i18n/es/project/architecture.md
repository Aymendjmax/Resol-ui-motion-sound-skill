
# Arquitectura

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

| Módulo | Responsabilidad |
|---|---|
| `soundkit/voices.py` | cada fuente de sonido: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (buses, panoramización, envíos de reverberación), despacho de eventos, generadores (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), capa de fondo del pad, filtros maestros |
| `soundkit/notes.py` | nombre de nota → Hz con transposición por semitonos |
| `palettes/*.json` | identidad: transposición, timbre de voz, reverberación, pad, objetivos maestros |
| `scripts/*.py` | herramientas de línea de comandos en torno al motor |

**Decisiones de diseño**
- *Las hojas de eventos son datos.* Una IA (o una persona) edita JSON; el motor es determinista (`meta.seed`).
- *Todo es procedural.* Sin muestras: sin licencias, repositorio pequeño, todos los parámetros se pueden explicar.
- *Dos capas.* `main` (afinada, registro agudo) y `depth` (cálida, ≥ 90 Hz) se pueden activar o desactivar por paleta.
- *Medir, no adivinar.* `master_mux.py` y `verify.py` hacen explícitos el volumen, el equilibrio de bandas y la sincronización.
