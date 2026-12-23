
# Catálogo de eventos (`scripts/soundkit/render.py`)

Todos los eventos: `{"t": seconds, "fx": "...", "db": level, ...}`. Campos opcionales comunes:
`pan` (−1 izquierda … +1 derecha, o `[from,to]` para recorrer la duración del sonido) · `rv` envío de reverberación larga (0–1) ·
`rs` envío de sala corta (0–1) · `layer` `"main"|"depth"` · `reverse:true` (el sonido se reproduce al revés y **termina** en `t`) ·
`skip:true` · `_c` comentario · los nombres de las notas usan el tono científico (`D5`, `F#4`, `Bb3`) o Hz sin procesar.
La paleta `transpose` desplaza juntos todos los nombres de las notas (y los Hz en `gliss`).

## De tono definido / táctil (capa principal)
| fx | Parámetros | Sonido | dB típicos |
|----|-----------|-------|-----------|
| `detent` | `note`, `vel`(0–1), `dur`(.5), `wood`, `bright` | clic suave de engranaje de precisión: golpe de madera + resonancia afinada + aire | −29…−18 |
| `bell` | `note`, `dur`(1.6), `bright`, `detune` | campana de cristal, microdesafinación estéreo | −36…−22 |
| `chord` | `notes[]`, `dur`, `bright` | varias campanas sumadas (florecimiento, brillo inverso cuando `reverse`) | −29…−22 |
| `plink` | `note`, `dur`(.7) | punteo breve y cristalino para elementos/teselas | −29…−22 |
| `pop` | `note`, `dur`(.25) | estallido redondeado de burbuja (deslizamiento ascendente) | −27…−19 |
| `keytick` | `note`, `vel` | pequeño y suave tictac de teclado | −29…−24 |
| `paper` | `dur` | suave crujido de papel (3-4 ráfagas) | −30…−26 |

## Movimiento
| fx | Parámetros | Sonido | db |
|----|-----------|-------|----|
| `whoosh` | `dur`, `f0`, `f1`, `peak`(0–1 posición del punto más alto), `q`(.8) | ruido a través de un paso de banda deslizante = barrido de aire. Barrido ascendente antes de un corte (pico .8–.95), descendente después (pico .25) | −36…−17 |
| `gliss` | `f0`,`f1` (Hz o nota), `dur`, `peak`, `vib` | deslizamiento tonal (crescendo brillante, atracción magnética) | −34…−28 |

## Profundidad (baja, cálida; mantener ≥ ~90 Hz) — usar `"layer":"depth"`
| fx | Parámetros | Sonido | db |
|----|-----------|-------|----|
| `thump` | `f0`(120), `f1`(52), `dur` | impacto suave de almohada, filtrado paso bajo a 260 Hz | −25…−17 |
| `tock` | `note`(D3…D4), `dur` | cuerpo de madera cálido y redondeado | −37…−25 |
| `bloom` | `note`, `dur`, `attack` | tono grave de crecimiento lento (aliento bajo un ascenso / logotipo) | −33…−26 |
| `pulses` | `t_start`,`t_end`,`count` or `times[]`, `pool[]`, `dur`, `pan[]` | una secuencia de toques | −37 |

## Generadores (se expanden en muchos sonidos)
| fx | Parámetros | Uso |
|----|-----------|-----|
| `typed` | `times[]` o `t_start,t_end,count`, `pool[]` (notas), `lock_note`, `lock_t`, `lock_bell_note`, `pan[]`, `db` | una palabra escrita: suaves tics + un retén «lock» ascendente y una campana |
| `text_burst` | `text`, `t_start`, `t_end`, `pool[]`, `space_note`, `pan[]` | una frase escrita rápidamente; los espacios producen un tic más grave y firme |
| `ratchet_decel` | `end_t`, `note`, `dt0`(.085), `ratio`(.8), `min_dt`, `vel0`,`vel1`,`db0`,`db1` | clics que se ralentizan y caen exactamente en `end_t` (bloqueo del logo) |
| `progress` | `points[[t,pct]…]`, `step`(2.5), `scale[]`, `db0`,`db1`, `pan[]`; o `voice:"tock"`, `base_note`, `rise` | un tic por cada N % siguiendo la curva REAL del contador: se acelera a medida que se acelera la barra |

## Cama de almohadillas (`pad` de nivel superior)
```json
"pad": {"chords": {"A": {"notes": ["D3","A3","E4","F#4"], "gate": [[0,1],[5.2,1],[5.9,0],[30,1]]}},
        "level":  [[0,0],[1.2,.45],[5.34,1.0],[17.5,.15],[30,0]]}
```
`gate` = puntos de envolvente de 0..1 por acorde (los acordes se funden); `level` = curva de crescendo general (pico en las transiciones y el logo).
La paleta `pad_db` establece el volumen del fondo en relación con los eventos (predeterminado −23).

# Convenciones de temporización
- `t` es la línea de tiempo del video en segundos. 1 fotograma a 30 fps = 33 ms. Haz que los impactos coincidan con el fotograma de llegada (±1 fotograma).
- Los sonidos de anticipación (crescendo, acorde invertido) empiezan 0.3–0.6 s antes y TERMINAN con el impacto; usa `reverse:true` con `t` = tiempo del impacto.
- Los sonidos de bloqueo o acento posteriores a la escritura pueden prolongarse intencionadamente 20–40 ms después de la última letra.
- Escalona los sonidos superpuestos de un mismo impacto con 5–40 ms de diferencia (clic de retén → acorde → destello) para que no se fundan en una sola masa.
