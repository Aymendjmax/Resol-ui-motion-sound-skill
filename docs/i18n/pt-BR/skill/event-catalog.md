
# Catálogo de eventos (`scripts/soundkit/render.py`)

Todos os eventos: `{"t": seconds, "fx": "...", "db": level, ...}`. Campos opcionais comuns:
`pan` (−1 à esquerda … +1 à direita, ou `[from,to]` para percorrer a duração do som) · `rv` envio para reverberação longa (0–1) ·
`rs` envio para sala curta (0–1) · `layer` `"main"|"depth"` · `reverse:true` (o som é reproduzido ao contrário e **termina** em `t`) ·
`skip:true` · `_c` comentário · os nomes das notas seguem a notação científica de altura (`D5`, `F#4`, `Bb3`) ou Hz brutos.
A paleta `transpose` desloca todos os nomes das notas (e os Hz em `gliss`) juntos.

## Com altura definida / tátil (camada principal)
| fx | Parâmetros | Som | dB típico |
|----|-----------|-------|-----------|
| `detent` | `note`, `vel`(0–1), `dur`(.5), `wood`, `bright` | clique suave de engrenagem de precisão: batida de madeira + ressonância afinada + ar | −29…−18 |
| `bell` | `note`, `dur`(1.6), `bright`, `detune` | sino de vidro, microdessintonia estéreo | −36…−22 |
| `chord` | `notes[]`, `dur`, `bright` | vários sinos somados (florescimento, cintilação reversa quando `reverse`) | −29…−22 |
| `plink` | `note`, `dur`(.7) | dedilhado curto e cristalino para itens/azulejos | −29…−22 |
| `pop` | `note`, `dur`(.25) | estouro arredondado de bolha (deslizamento ascendente) | −27…−19 |
| `keytick` | `note`, `vel` | minúsculo toque suave de teclado | −29…−24 |
| `paper` | `dur` | farfalhar suave de papel (3-4 rajadas) | −30…−26 |

## Movimento
| fx | Parâmetros | Som | db |
|----|-----------|-------|----|
| `whoosh` | `dur`, `f0`, `f1`, `peak`(posição do ponto mais alto entre 0–1), `q`(.8) | ruído passando por uma passagem de banda deslizante = varredura de ar. Varredura ascendente antes de um corte (pico .8–.95), descendente depois (pico .25) | −36…−17 |
| `gliss` | `f0`,`f1` (Hz ou nota), `dur`, `peak`, `vib` | deslizamento tonal (crescendo cintilante, atração magnética) | −34…−28 |

## Profundidade (baixa, quente; mantenha ≥ ~90 Hz) — use `"layer":"depth"`
| efeito | Parâmetros | Som | dB |
|----|-----------|-------|----|
| `thump` | `f0`(120), `f1`(52), `dur` | impacto suave de travesseiro, com frequências altas atenuadas a 260 Hz | −25…−17 |
| `tock` | `note`(D3…D4), `dur` | corpo de madeira quente e arredondado | −37…−25 |
| `bloom` | `note`, `dur`, `attack` | tom grave de crescendo lento (sopro sob uma elevação / logotipo) | −33…−26 |
| `pulses` | `t_start`,`t_end`,`count` ou `times[]`, `pool[]`, `dur`, `pan[]` | uma sequência de toques secos | −37 |

## Geradores (expandem em muitos sons)
| fx | Parâmetros | Uso |
|----|-----------|-----|
| `typed` | `times[]` ou `t_start,t_end,count`, `pool[]` (notas), `lock_note`, `lock_t`, `lock_bell_note`, `pan[]`, `db` | uma palavra digitada: tiques suaves + detente de "travamento" ascendente e sino |
| `text_burst` | `text`, `t_start`, `t_end`, `pool[]`, `space_note`, `pan[]` | uma frase digitada rapidamente; os espaços recebem um tique mais grave e firme |
| `ratchet_decel` | `end_t`, `note`, `dt0`(.085), `ratio`(.8), `min_dt`, `vel0`,`vel1`,`db0`,`db1` | cliques que desaceleram e param exatamente em `end_t` (travamento do logotipo) |
| `progress` | `points[[t,pct]…]`, `step`(2.5), `scale[]`, `db0`,`db1`, `pan[]`; ou `voice:"tock"`, `base_note`, `rise` | um tique a cada N % seguindo a curva REAL do contador: ele acelera à medida que a barra acelera |

## Base de preenchimento (nível superior `pad`)
```json
"pad": {"chords": {"A": {"notes": ["D3","A3","E4","F#4"], "gate": [[0,1],[5.2,1],[5.9,0],[30,1]]}},
        "level":  [[0,0],[1.2,.45],[5.34,1.0],[17.5,.15],[30,0]]}
```
`gate` = pontos de envelope por acorde de 0..1 (os acordes fazem crossfade); `level` = curva geral de crescendo (pico nas transições e no logo).
A paleta `pad_db` define o volume da base em relação aos eventos (padrão −23).

# Convenções de temporização
- `t` é a linha do tempo do vídeo em segundos. 1 quadro a 30 fps = 33 ms. Faça os impactos coincidirem com o quadro de chegada (±1 quadro).
- Os sons de antecipação (crescendo, acorde reverso) começam 0.3–0.6 s antes e TERMINAM no impacto; use `reverse:true` com `t` = horário do impacto.
- Os sons de trava/acentos após a digitação podem vir 20–40 ms depois da última letra de propósito.
- Atrase em 5–40 ms os sons em camadas de um único impacto (detente → acorde → brilho) para que não se misturem em um único bloco.
