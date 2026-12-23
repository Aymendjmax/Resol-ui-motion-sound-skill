
# Arsitektur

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
| Modul | Tanggung jawab |
|---|---|
| `soundkit/voices.py` | setiap sumber suara: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (bus, panning, send reverb), dispatch event, generator (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), lapisan pad, filter master |
| `soundkit/notes.py` | nama not → Hz dengan transposisi semiton |
| `palettes/*.json` | identitas: transposisi, timbre suara, reverb, pad, target master |
| `scripts/*.py` | alat baris perintah untuk engine |

**Pilihan desain**
- *Lembar event adalah data.* AI (atau manusia) mengedit JSON; engine bersifat deterministik (`meta.seed`).
- *Semuanya prosedural.* Tanpa sampel: tanpa lisensi, repositori kecil, setiap parameter dapat dijelaskan.
- *Dua lapisan.* `main` (ditala, register atas) dan `depth` (hangat, ≥ 90 Hz) dapat diaktifkan atau dinonaktifkan untuk setiap palet.
- *Ukur, jangan menebak.* `master_mux.py` dan `verify.py` membuat kenyaringan, keseimbangan pita, dan sinkronisasi menjadi eksplisit.