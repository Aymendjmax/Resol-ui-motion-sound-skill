
# Ereigniskatalog (`scripts/soundkit/render.py`)

Alle Ereignisse: `{"t": seconds, "fx": "...", "db": level, ...}`. Häufige optionale Felder:
`pan` (−1 links … +1 rechts oder `[from,to]`, um über die Länge des Sounds zu fahren) · `rv` Send für langen Hall (0–1) ·
`rs` Send für kurzen Raumhall (0–1) · `layer` `"main"|"depth"` · `reverse:true` (der Sound wird rückwärts abgespielt und **endet** bei `t`) ·
`skip:true` · `_c` Kommentar · Notennamen in wissenschaftlicher Notation (`D5`, `F#4`, `Bb3`) oder rohe Hz.
Die Palette `transpose` verschiebt alle Notennamen (und Hz in `gliss`) gemeinsam.

## Tonhöhenbasiert / taktil (Hauptebene)
| fx | Parameter | Klang | Typische dB |
|----|-----------|-------|-----------|
| `detent` | `note`, `vel`(0–1), `dur`(.5), `wood`, `bright` | sanftes Klicken eines Präzisionsgetriebes: hölzernes Klopfen + gestimmter Nachklang + Luft | −29…−18 |
| `bell` | `note`, `dur`(1.6), `bright`, `detune` | Glasglocke, leicht verstimmt in Stereo | −36…−22 |
| `chord` | `notes[]`, `dur`, `bright` | mehrere summierte Glocken (Aufblühen, rückwärts verlaufendes Schimmern bei `reverse`) | −29…−22 |
| `plink` | `note`, `dur`(.7) | kurzer gläserner Zupfklang für Elemente/Kacheln | −29…−22 |
| `pop` | `note`, `dur`(.25) | rundes Blubb-Plopp (aufwärts gleitend) | −27…−19 |
| `keytick` | `note`, `vel` | winziger, sanfter Tastatur-Tick | −29…−24 |
| `paper` | `dur` | sanftes Papierknistern (3-4 Stöße) | −30…−26 |

## Bewegung
| fx | Parameter | Klang | db |
|----|-----------|-------|----|
| `whoosh` | `dur`, `f0`, `f1`, `peak`(0–1 Position des lautesten Punkts), `q`(.8) | Rauschen durch einen gleitenden Bandpass = Luft-Sweep. Aufwärts-Sweep vor einem Schnitt (Peak .8–.95), Abwärts-Sweep danach (Peak .25) | −36…−17 |
| `gliss` | `f0`,`f1` (Hz oder Note), `dur`, `peak`, `vib` | Tonaler Glide (Shimmer-Riser, magnetische Anziehung) | −34…−28 |

## Tiefe (niedrig, warm; ≥ ~90 Hz beibehalten) — verwende `"layer":"depth"`
| fx | Parameter | Klang | db |
|----|-----------|-------|----|
| `thump` | `f0`(120), `f1`(52), `dur` | sanfter, gedämpfter Aufprall, bei 260 Hz tiefpassgefiltert | −25…−17 |
| `tock` | `note`(D3…D4), `dur` | warmer, abgerundeter Holzkörper | −37…−25 |
| `bloom` | `note`, `dur`, `attack` | langsam anschwellender tiefer Ton (Atem unter einem Anstieg / Logo) | −33…−26 |
| `pulses` | `t_start`,`t_end`,`count` or `times[]`, `pool[]`, `dur`, `pan[]` | eine Folge von Tock-Lauten | −37 |

## Generatoren (in viele Klänge aufteilen)
| fx | Parameter | Verwendung |
|----|-----------|-----|
| `typed` | `times[]` oder `t_start,t_end,count`, `pool[]` (Notizen), `lock_note`, `lock_t`, `lock_bell_note`, `pan[]`, `db` | ein getipptes Wort: leise Ticks + ansteigende „Lock“-Rastung und Glocke |
| `text_burst` | `text`, `t_start`, `t_end`, `pool[]`, `space_note`, `pan[]` | ein schnell getippter Satz; bei Leerzeichen ertönt ein tieferer, kräftigerer Tick |
| `ratchet_decel` | `end_t`, `note`, `dt0`(.085), `ratio`(.8), `min_dt`, `vel0`,`vel1`,`db0`,`db1` | Klicks, die langsamer werden und genau auf `end_t` (Logo-Rastung) enden |
| `progress` | `points[[t,pct]…]`, `step`(2.5), `scale[]`, `db0`,`db1`, `pan[]`; oder `voice:"tock"`, `base_note`, `rise` | ein Tick pro N %, entsprechend der REAL-Zählerkurve: Er wird schneller, wenn sich der Balken schneller bewegt |

## Pad-Bett (oberste Ebene `pad`)
```json
"pad": {"chords": {"A": {"notes": ["D3","A3","E4","F#4"], "gate": [[0,1],[5.2,1],[5.9,0],[30,1]]}},
        "level":  [[0,0],[1.2,.45],[5.34,1.0],[17.5,.15],[30,0]]}
```
`gate` = 0..1-Hüllkurvenpunkte pro Akkord (Akkorde überblenden); `level` = Gesamtswellkurve (Spitzen bei Übergängen und Logo).
Palette `pad_db` legt fest, wie laut das Klangbett im Verhältnis zu Ereignissen ist (Standard −23).

# Zeitkonventionen
- `t` ist die Videotimeline in Sekunden. 1 Frame bei 30 fps = 33 ms. Platziere Treffer auf dem Ankunftsframe (±1 Frame).
- Antizipationsklänge (Riser, umgekehrter Akkord) beginnen 0.3–0.6 s vorher und ENDEN beim Treffer; verwende `reverse:true` mit `t` = Trefferzeit.
- Sperr- und Akzentklänge nach dem Tippen dürfen absichtlich 20–40 ms nach dem letzten Buchstaben einsetzen.
- Staffel die geschichteten Klänge eines Treffers um 5–40 ms (Rastung → Akkord → Funkeln), damit sie nicht zu einem einzigen Klangbrei verschwimmen.
