
# Mimari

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

| Modül | Sorumluluk |
|---|---|
| `soundkit/voices.py` | her ses kaynağı: `detent`, `bell`, `chord`, `plink`, `pop`, `keytick`, `paper`, `whoosh`, `gliss`, `thump`, `tock`, `bloom` |
| `soundkit/render.py` | `Mixer` (bus'lar, panlama, reverb gönderimleri), olay dağıtımı, üreteçler (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`), pad arka planı, ana filtreler |
| `soundkit/notes.py` | yarım ses transpozisyonuyla nota adı → Hz |
| `palettes/*.json` | kimlik: transpozisyon, ses rengi, reverb, pad, ana hedefler |
| `scripts/*.py` | motorla ilgili komut satırı araçları |

**Tasarım tercihleri**
- *Olay sayfaları veridir.* Bir yapay zekâ (veya insan) JSON'u düzenler; motor deterministiktir (`meta.seed`).
- *Her şey prosedüre dayalıdır.* Örnek yok: lisanslama gerektirmez, depo boyutu küçüktür, her parametre açıklanabilir.
- *İki katman.* `main` (akortlu, üst frekans aralığı) ve `depth` (sıcak, ≥ 90 Hz) her palet için açılıp kapatılabilir.
- *Tahmin etme, ölç.* `master_mux.py` ve `verify.py` ses yüksekliğini, frekans bandı dengesini ve senkronizasyonu açıkça belirtir.
