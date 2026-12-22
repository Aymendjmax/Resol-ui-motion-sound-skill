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

| Module | Rôle |
|---|---|
| `soundkit/voices.py` | toutes les sources sonores : `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (bus, panoramique, envois de réverbération), répartition des événements, générateurs (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), nappe, filtres de master |
| `soundkit/notes.py` | nom de note → Hz avec transposition en demi-tons |
| `palettes/*.json` | identité : transposition, timbre, réverbération, nappe, cibles de master |
| `scripts/*.py` | outils en ligne de commande autour du moteur |

**Choix de conception**
- *Les feuilles d’événements sont des données.* Une IA (ou un humain) modifie du JSON ; le moteur est déterministe (`meta.seed`).
- *Tout est procédural.* Aucun échantillon : pas de licences, dépôt léger, chaque paramètre s’explique.
- *Deux couches.* `main` (accordée, registre haut) et `depth` (chaude, ≥ 90 Hz), activables par palette.
- *Mesurer, pas deviner.* `master_mux.py` et `verify.py` rendent explicites volume, équilibre et synchro.
