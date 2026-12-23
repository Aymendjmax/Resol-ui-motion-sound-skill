
# Recetas de identidad — de la marca al sonido

Úsalo después de haber *visto* el video. Elige la fila más parecida, parte de su paleta y luego adáptala a los detalles
que haya indicado el usuario (metáfora, densidad, profundidad). Cada fila es un punto de partida, no una regla.

## 1. Matriz rápida
| Identidad (lo que ves / quién es) | Paleta | Tonalidad (transposición desde D) | Densidad | Acordes de pad | Momento distintivo |
|---|---|---|---|---|---|
| IA/SaaS amigable, crema/azul, tipografía redondeada (la referencia de Clyro) | `soft_gear` | D (0) | fluida | Dadd9 → Bm7 → Gadd9 → Dadd9 | las palabras tecleadas ascienden; el logo = cierre de trinquete |
| Fintech / banca / confianza | `glass_minimal` | F (+3) | tranquila | Fadd9 → Dm7 | éxito de transacción = dos campanas ascendentes |
| Productividad / notas / calendario | `glass_minimal` | E (+2) | tranquila-fluida | Eadd9 → C#m7 | casilla marcada = un solo clic suave+destello |
| Salud / bienestar / meditación | `glass_minimal` + `master.lp 11000` | C (−2) | tranquila | Cadd9 → Am7 | pads largos, casi sin clics |
| Aplicación de consumo / redes sociales / infantil | `playful_pop` | G (+5) | rica | Gadd9 → Em7 | sonidos emergentes con deslizamiento ascendente, series de notas brillantes |
| Juegos / herramientas creativas / aplicaciones de música | `playful_pop` + `wood 1.0` | A (+7) | rica | Aadd9 → F#m7 | crescendo de impacto al revelarse |
| Comercio electrónico / marketplace | `soft_gear` (+2 sonidos de notas) | D / E | fluida | Dadd9 | «añadir al carrito» = clic+acorde; artículos = series de notas brillantes |
| Herramientas para desarrolladores / CLI / API / infraestructura | `mechanical_tech` | D (0) | fluida, precisa | Dsus2 | escritura = text_burst, implementación = trinquete de progreso |
| Agente de IA / automatización / futurista | `mechanical_tech` + gliss ascendentes | D (0) | fluida | Dadd9 | `gliss` crescendo brillante ascendente antes de cada revelación |
| Lujo / automoción / SaaS cinematográfico | `premium_dark` | A (−5) | tranquila | Am(add9) → Fmaj7 | un único crescendo lento y enorme por escena |
| Bienes raíces / viajes / estilo de vida | `glass_minimal` | F (+3) | tranquila | Fmaj7 | barrido + acorde suave por cambio de escena |
| Pantalla de evento / conferencia | cualquiera, `lufs −18` | según la marca | tranquila | según la marca | evitar graves retumbantes <90 Hz; la reverberación de la sala puede duplicarse |
| Noticias / editorial / visualización de datos | `mechanical_tech` (seco) | D | tranquila | ninguno o pad muy bajo | contadores = `progress`, gráficos = una nota brillante por barra |

## 2. Cómo leer la identidad y convertirla en parámetros
| Evidencia visual | Significado | Parámetro |
|---|---|---|
| Tipografía geométrica redondeada, fondos pastel / crema | amigable, suave | `bright 0.9–1.0`, `wood 0.5–0.7`, cola algo larga |
| Azul eléctrico / morado saturados | moderno, enérgico | mantener la escala mayor pentatónica, se permiten destellos |
| Negro/dorado, tipografía serif, fundidos lentos | lujo | transponer −3…−6, `bright 0.5–0.7`, `long_rt 3`, menos eventos |
| Monoespaciado, interfaz de terminal | desarrollador | `mechanical_tech`, `text_burst` para escribir |
| Rebote con sobreimpulso, pegatinas, emojis | juguetón | `playful_pop`, secuencias de plinks, cola más corta |
| Desenfoque intenso / profundidad de campo | etéreo | más `whoosh` (suave), subir la reverberación |
| Cortes bruscos / glitch | contundente | golpe+detente, `long_wet` ↓, poco sonido inverso |
| Mascota / personaje | personalidad | darle una *voz*: un motivo único de 2 notas (pop + campana una 5.ª más arriba) que se reutilice cada vez que aparece |
| Contadores largos / paneles | datos | `progress`; un sonido por cada KPI que aparece |

## 3. Creación de una paleta personalizada
Copia `palettes/soft_gear.json` y cambia:
| Campo | Efecto | Rango / recomendación |
|---|---|---|
| `transpose` | semitonos, desplaza todo el mundo tonal | −7…+7 (D es la tonalidad de referencia) |
| `main_gain_db` / `depth_gain_db` | equilibrio entre la capa superior y la inferior | −6…+3 |
| `depth_enabled` | elimina la capa inferior | false = solo aire |
| `reverb.long_rt` / `long_wet` | duración y cantidad de la cola | rt 0.6–3.2 s, wet 0.5–1.2 (≥1.3 se vuelve turbio) |
| `reverb.short_rt` / `short_wet` | espacio alrededor de los tics | 0.15–0.35 / 0.5–0.9 |
| `pad_db`, `pad_lowpass` | volumen / oscuridad de la base | −30…−20, 900–2200 Hz |
| `voice.wood` | golpe en las posiciones de retención | 0.2 (cristal) … 1.0 (táctil) |
| `voice.bright` | contenido de altas frecuencias de campanas/tics | 0.6 (oscuro) … 1.4 (brillante) |
| `voice.bell_detune` | amplitud estéreo de las campanas | 0.0015…0.004 |
| `master.hp / lp` | filtrado | hp 50–60, lp 9.5–16 kHz |
| `master.lufs` | sonoridad objetivo | −18 (cine) … −14 (redes sociales) |

Pásalo con `--palette path/to/my.json`. Los campos que omitas vuelven a `soft_gear`.

## 4. Escalas (reemplaza el conjunto de notas editando los nombres de las notas en la hoja, o simplemente usa `transpose`)
| Estado de ánimo | Escala (comenzando por la tónica) | Acordes de pad |
|---|---|---|
| cálido, amigable, optimista (predeterminado) | D E F
## A B (pentatónica mayor) | Dadd9, Gadd9, Bm7 |
| etéreo, soñador | D E F
## G
| tranquilo, con un toque melancólico | D E F A (pentatónica de aire menor) → pentatónica de si menor B D E F
| tenso, elegante (cinematográfico) | A C D E G (pentatónica menor) | Am(add9), Fmaj7 |
Nunca mezcles dos tonalidades en un mismo video. Las secciones contrastantes (la «forma antigua») cambian el *acorde de pad y el registro*, no la tonalidad.

**A. "Demo de una app fintech, confiable, sobria, al estilo Apple."** Paleta `glass_minimal` (F). Eventos: acorde suave al mostrar el saldo,
un clic de retención+destello en cada confirmación, 2 campanillas ascendentes en "pago exitoso", sin tics, `depth_gain_db −4`. ~-16.5 LUFS.

**B. "Reel de tráiler de un lanzador de juegos, divertido, enérgico, para Instagram."** `playful_pop` (+5), `master.lufs −14`, secuencias de sonidos agudos al voltear
cada tarjeta, ratchet_decel hasta el bloqueo del título, `main_gain_db +1`, 9:16 → impacto de enganche a los 0.3 s.

**C. "Configurador de vehículos eléctricos de lujo, profundo y cinematográfico."** `premium_dark`, 6–8 eventos en total, crescendos de 3 s en cada cambio de color,
`depth_gain_db +2`, `long_rt 3.0`, sin destellos por encima de A5.

**D. "Lanzamiento de CLI para desarrolladores, preciso, con mucho tecleo."** `mechanical_tech`, `text_burst` por cada línea de comando, `progress`
para las instalaciones, un bloqueo+acorde final en el logotipo, casi sin reverberación.

Ding de estilo notificación en cada movimiento · 3+ teclas diferentes · reverberación más alta que el sonido seco · agudos por encima de 4 kHz más fuertes
que la proporción de −18 dB · cualquier cosa por debajo de 80 Hz · misma muestra/timbre para acciones diferentes · un impacto en cada fotograma de un desenfoque ·
ajustar el sonido al *significado del texto* en lugar de al *movimiento* · entregar sin medir.
