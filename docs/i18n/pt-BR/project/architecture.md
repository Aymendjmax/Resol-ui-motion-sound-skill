
# Arquitetura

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

| Módulo | Responsabilidade |
|---|---|
| `soundkit/voices.py` | cada fonte sonora: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (buses, panorâmica, envios de reverberação), despacho de eventos, geradores (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), camada de pad, filtros master |
| `soundkit/notes.py` | nome da nota → Hz com transposição em semitons |
| `palettes/*.json` | identidade: transposição, timbre da voz, reverberação, pad, alvos master |
| `scripts/*.py` | ferramentas de linha de comando para a engine |

**Escolhas de design**
- *As folhas de eventos são dados.* Uma IA (ou uma pessoa) edita JSON; a engine é determinística (`meta.seed`).
- *Tudo é procedural.* Sem samples: sem licenças, repositório minúsculo, todos os parâmetros são explicáveis.
- *Duas camadas.* `main` (afinada, registro agudo) e `depth` (quente, ≥ 90 Hz) podem ser ativadas ou desativadas por paleta.
- *Meça, não adivinhe.* `master_mux.py` e `verify.py` tornam explícitos o volume, o equilíbrio entre bandas e a sincronização.
