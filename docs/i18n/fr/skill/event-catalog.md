# Catalogue des événements (`scripts/soundkit/render.py`)

Tous les événements : `{"t": seconds, "fx": "...", "db": level, ...}`. Champs facultatifs communs :
`pan` (−1 gauche … +1 droite, ou `[from,to]` pour balayer sur la durée du son) · `rv` envoi vers la réverbération longue (0–1) ·
`rs` envoi vers la petite pièce (0–1) · `layer` `"main"|"depth"` · `reverse:true` (le son est inversé et **finit** à `t`) ·
`skip:true` · `_c` commentaire · les notes sont en notation scientifique (`D5`, `F#4`, `Bb3`) ou en Hz.
Le `transpose` de la palette déplace toutes les notes (et les Hz de `gliss`).

## Accordés / tactiles (couche principale)
| fx | Paramètres | Son | dB typiques |
|----|-----------|-------|-----------|
| `detent` | `note`, `vel`(0–1), `dur`(.5), `wood`, `bright` | clic doux d’engrenage de précision : choc de bois + résonance accordée + air | −29…−18 |
| `bell` | `note`, `dur`(1.6), `bright`, `detune` | cloche de verre, micro-désaccord stéréo | −36…−22 |
| `chord` | `notes[]`, `dur`, `bright` | plusieurs cloches additionnées (épanouissement, scintillement inversé avec `reverse`) | −29…−22 |
| `plink` | `note`, `dur`(.7) | pincement vitreux court pour éléments et tuiles | −29…−22 |
| `pop` | `note`, `dur`(.25) | bulle ronde (glissé montant) | −27…−19 |
| `keytick` | `note`, `vel` | petit tic de clavier doux | −29…−24 |
| `paper` | `dur` | froissement de papier doux (3-4 rafales) | −30…−26 |

## Mouvement
| fx | Paramètres | Son | dB |
|----|-----------|-------|----|
| `whoosh` | `dur`, `f0`, `f1`, `peak`(position du point le plus fort, 0–1), `q`(.8) | bruit dans un passe-bande glissant = balayage d’air. Montant avant une coupe (peak .8–.95), descendant après (peak .25) | −36…−17 |
| `gliss` | `f0`,`f1` (Hz ou note), `dur`, `peak`, `vib` | glissé tonal (montée scintillante, attraction magnétique) | −34…−28 |

## Profondeur (grave et chaud ; rester ≥ ~90 Hz) : utiliser `"layer":"depth"`
| fx | Paramètres | Son | dB |
|----|-----------|-------|----|
| `thump` | `f0`(120), `f1`(52), `dur` | impact d’oreiller doux, passe-bas à 260 Hz | −25…−17 |
| `tock` | `note`(D3…D4), `dur` | corps de bois chaud et rond | −37…−25 |
| `bloom` | `note`, `dur`, `attack` | note grave qui enfle lentement (souffle sous une montée ou un logo) | −33…−26 |
| `pulses` | `t_start`,`t_end`,`count` or `times[]`, `pool[]`, `dur`, `pan[]` | une suite de tocks | −37 |

## Générateurs (se déploient en de nombreux sons)
| fx | Paramètres | Usage |
|----|-----------|-----|
| `typed` | `times[]` or `t_start,t_end,count`, `pool[]` (notes), `lock_note`, `lock_t`, `lock_bell_note`, `pan[]`, `db` | un mot tapé : tics doux + « verrou » montant detent et bell |
| `text_burst` | `text`, `t_start`, `t_end`, `pool[]`, `space_note`, `pan[]` | une phrase tapée vite ; les espaces ont un tic plus grave et ferme |
| `ratchet_decel` | `end_t`, `note`, `dt0`(.085), `ratio`(.8), `min_dt`, `vel0`,`vel1`,`db0`,`db1` | clics qui ralentissent et tombent exactement sur `end_t` (verrou du logo) |
| `progress` | `points[[t,pct]…]`, `step`(2.5), `scale[]`, `db0`,`db1`, `pan[]` ; ou `voice:"tock"`, `base_note`, `rise` | un tic tous les N % suivant la courbe RÉELLE du compteur : il accélère avec la barre |

## Nappe (`pad` au premier niveau)
```json
"pad": {"chords": {"A": {"notes": ["D3","A3","E4","F#4"], "gate": [[0,1],[5.2,1],[5.9,0],[30,1]]}},
        "level":  [[0,0],[1.2,.45],[5.34,1.0],[17.5,.15],[30,0]]}
```
`gate` = points d’enveloppe 0..1 par accord (fondu entre accords) ; `level` = courbe d’ensemble (maximum aux transitions et au logo).
`pad_db` de la palette règle le niveau de la nappe par rapport aux événements (défaut −23).

## Conventions de minutage
- `t` est la chronologie de la vidéo en secondes. 1 image à 30 i/s = 33 ms. Placez les impacts sur l’image d’arrivée (±1 image).
- Les sons d’anticipation (montée, accord inversé) commencent 0,3–0,6 s avant et FINISSENT sur l’impact ; utilisez `reverse:true` avec `t` = instant de l’impact.
- Les verrous après la frappe peuvent suivre la dernière lettre de 20–40 ms, volontairement.
- Décalez les couches d’un même impact de 5–40 ms (detent → chord → éclat) pour éviter la bouillie.
