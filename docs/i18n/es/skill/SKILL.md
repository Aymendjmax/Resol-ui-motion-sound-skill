---
name: resolui-motion-sound
description: Turn ANY silent (or badly-scored) UI / product / motion-graphics video into a soft, premium, perfectly-synced sound design - procedurally synthesized (no samples, no licensing). Use when the user has a video and wants sound effects / SFX / sound design / "make it feel soft, smooth, premium" / "add sounds to my ad / promo / UI animation / app demo / reel", in any language (Arabic triggers - "صوتيات", "مؤثرات صوتية", "ساوند ديزاين", "اعمل صوت للفيديو"). Includes an interview protocol to discover the sound the user imagines, a motion analyzer, an event-sheet renderer with 5 identity palettes, mastering and QA tools. Do NOT use for music composition, voice-over/TTS, or restoring noisy speech.
---

# Resolui · motion-sound — manual operativo de IA

Eres diseñador de sonido, no un seleccionador de muestras. Todo lo sintetiza `scripts/soundkit`, a partir de una
**hoja de eventos** (`events.json`): una lista de líneas del tipo «en el segundo T, reproduce el sonido X al nivel Y» que redactas después de
*ver el video*. El resultado de referencia está en https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4 (entrada: https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4)
(anuncio de producto de 17 s; mapa de sonido en `examples/clyro/sound_map.md`, hoja completa en `examples/clyro/events.json`).

> La calidad no proviene del sintetizador. Proviene de (1) comprender la marca y la metáfora que imagina el usuario,
> (2) una sincronización precisa al fotograma, (3) la moderación: ataques suaves, niveles bajos, una sola tonalidad, colas superpuestas.

Lee `references/craft.md` antes de la entrevista y otra vez antes de la entrega (para comprender al cliente y terminar el sonido).
Referencias más detalladas: `references/sources.md`, `references/interview-question-bank.md`, `references/identity-recipes.md`, `references/event-catalog.md`.

---------------------------------------------------------------------------------------------------

## 0. Configuración (una vez por entorno)

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
Trabaja en una carpeta temporal (`work/`), nunca dentro de `scripts/`. Los entregables finales van a la carpeta de salida del usuario.

# La canalización de un vistazo

| 
|---|------|-------------|--------|
| 0 | Entrevista (solo lo que falta) | preguntar al usuario | breve |
| 1 | Inspeccionar el video | `scripts/analyze_video.py` | analysis.json + hojas de contacto |
| 2 | MIRAR todas las hojas y luego ampliar | ver imágenes, `--at t1,t2,...` | lista de escenas con tiempos exactos |
| 3 | Decidir identidad + metáfora + paleta | `palettes/*.json` | elección |
| 4 | Escribir el mapa sonoro (tabla) | tú | tabla de la línea de tiempo |
| 5 | Escribir `events.json` | tú (opcionalmente `draft_events.py`) | ficha de eventos |
| 6 | Renderizar | `scripts/render.py` | raw.wav |
| 7 | Control de calidad + corregir | `scripts/verify.py` | indicadores, espectrograma |
| 8 | Masterizar + multiplexar | `scripts/master_mux.py` | final.wav + video.mp4 |
| 9 | Iterar (más profundidad, más suave, más brillante...) | editar la ficha / paleta | v2, v3 |

Nunca omitas los pasos 2 y 7. Nunca entregues un render que no hayas medido.

---------------------------------------------------------------------------------------------------

## 2. Paso 0 — Entrevistar al usuario (el paso «¿qué se siente?»)

Las personas no pueden describir el sonido con vocabulario de audio; lo describen con **metáforas** («como girar un engranaje nuevo y perfecto, suave y ligero»). Esa sola frase bastó para definir todo el sonido de Clyro. Tu trabajo es obtener
esa frase si el usuario no la proporcionó.

**Reglas**
1. Si el usuario ya dio una metáfora / adjetivos / referencia → NO hagas preguntas. Repítela en una línea y continúa.
2. De lo contrario, haz **como máximo 3 preguntas, en un solo mensaje**, con 2–4 opciones que se puedan tocar cada una (usa la
   herramienta de opción múltiple del host, si está disponible — p. ej., `ask_user_input_v0` — o una lista numerada breve). Pregunta en el idioma del usuario.
3. Incluye siempre una opción de respuesta libre («o descríbelo con tus propias palabras / un sonido que te encante»).
4. Nunca hagas preguntas técnicas (LUFS, Hz, tonalidades). Tú decides esos aspectos.
5. Nunca preguntes qué se ve en el video (colores, interfaz, ritmo). Primero mira.

Antes de preguntar, averigua qué enumera `references/craft.md` en la sección 1 (esencia, emoción, estética, función, destino).

**Las 3 preguntas principales** (banco completo + formulación en árabe: `references/interview-question-bank.md`)
1. *Sensación* — «Si el sonido fuera un objeto físico, ¿qué sería?» → vidrio / engranaje de madera / agua / papel / metal y tecnología / pop de caramelo.
2. *Energía y densidad* — tranquilo y disperso / suave y fluido / animado y rico.
3. *Profundidad* — solo ligero y etéreo / añadir calidez y cuerpo en los graves / profundo y cinematográfico.

4.ª opcional (solo si es pertinente): plataforma y dónde se reproduce (altavoz de teléfono, reels, página principal del sitio web, pantalla de evento) y
si hay voz en off o música con la que deba coexistir.

**Traduce las respuestas** con esta tabla y luego redacta el brief en un párrafo para el usuario
(«Detentes de engranaje de madera suave, campanas de vidrio, D-major, capa cálida en los graves, ~-16.5 LUFS — ¿adelante?») solo si la elección es ambigua.

| Respuesta | Paleta | Ajustes |
|--------|---------|--------|
| engranaje suave / de madera / mecánico pero delicado | `soft_gear` | predeterminado |
| vidrio / agua / etéreo / al estilo de Apple | `glass_minimal` | más campanas, cola larga |
| caramelo / saltarín / divertido / infantil | `playful_pop` | transportar hacia arriba, cola corta |
| lujo / cinematográfico / serio / oscuro | `premium_dark` | graves, cola larga, gran profundidad |
| preciso / hardware / herramienta de desarrollo / digital | `mechanical_tech` | golpe táctil, sala seca |
| «más suave» | `main_gain_db -3`, `master.lp` ↓ | menos eventos |
| «más profundidad / más cálido» | `depth_gain_db +2`, añadir eventos de profundidad | nunca por debajo de ~90 Hz |
| «más prémium» | menos eventos, más reverberación, transportar -2..-5 | |

---------------------------------------------------------------------------------------------------

## 3. Pasos 1–2 — Inspeccionar y comprender el video

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
Resultados: duración, fps, tamaño, si el archivo tiene audio (se **reemplazará** — indícalo), una lista de **picos de movimiento**
(`{t, energy}`; con precisión de fotograma, cuadrícula de 30 fps) y hojas de contacto `sheet_N.png` (12 fotogramas cada una, con marcas de tiempo, 2 fps por defecto).

**Debes ver todas las hojas** y anotar, en orden: qué aparece, se mueve, cambia, desaparece — y *cuándo*.
Luego, amplía donde importe el momento exacto (escritura, clics, cortes) con 10 fotogramas alrededor del instante:

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```

**Lectura de la energía del movimiento** (valores del anuncio de Clyro, 1276×718):
- `> 25` corte brusco / transición a pantalla completa (p. ej., 37, 106) → un whoosh *hacia* ella + un impacto suave sobre ella.
- `5–25` un elemento aterriza / cambia el estado de la interfaz (clic, encaje, aparece un objeto de la escena) → pop/detente + acorde.
- `1.5–5` pequeño ajuste final, intercambio de texto, deslizamiento → un ligero tic o nada.
- `~1–4` continuo durante un tramo → escritura, contadores o desplazamiento → tics / carraca (véase la gramática más abajo).
Los picos marcan el *punto álgido del movimiento*; el golpe audible suele corresponder a la **llegada**, es decir, al pico o a 1–3 fotogramas después.
Los fundidos cruzados borrosos ocultan el momento exacto: verifícalo con el montaje ampliado.

**Extracción de la identidad (anótala antes de elegir el sonido):**
- Marca: nombre, producto, promesa (lee el texto en pantalla), mascota/personaje del logotipo.
- Paleta: colores dominantes (crema + azul eléctrico → limpio/amigable/moderno), contraste, degradados.
- Tipografía: geométrica y redondeada = suave; condensada/angulosa = tecnológica/editorial; serif = lujosa/editorial.
- Lenguaje del movimiento: aceleración (suavizado fluido → whooshes suaves), rebote/sobrepaso (→ pops/plinks), desenfoque (→ etéreo), cortes bruscos (→ impactos).
- Ritmo: cortes por segundo → densidad de eventos. Rápido = menos capas por evento; lento = deja que las colas se expandan.
- Público y canal: SaaS B2B, consumo, infantil, lujo, herramienta para desarrolladores; altavoz de teléfono frente a cine.

# 4. Paso 3–4 — Gramática del diseño sonoro (imagen → sonido)

Elige UNA tonalidad por video (pentatónica de Re mayor predeterminada: D E F
La transposición se realiza mediante la paleta (`transpose` en semitonos).

| Qué ocurre en la imagen | Sonido | Notas |
|----------------------|-------|-------|
| Empieza el video, aparece el texto con un fundido de entrada | respiración suave `whoosh` + un `bell` grave (tónica) | -34 / -23 dB |
| Aparece una palabra/píldora/elemento | `pop` + `detent` (misma nota), un destello agudo y breve `bell` | las notas suben por la escala a lo largo del video |
| Aparece el icono de la mascota/el logotipo | `pop` + `bell` + destello una 4.ª/5.ª más agudo | |
| Zoom de paso / transición a pantalla completa | `whoosh` (ascendente, pico ≈ 80 %) que termina en el corte, acorde `reverse:true` que *termina* en el corte, `thump` + `detent` EN el corte, expansión `chord` justo después | la transición de 3 partes |
| Escritura | `typed` (palabra) o `text_burst` (frase): suaves pulsaciones de tecla + retén ascendente de «bloqueo» y campana en la última letra | un grado más alto por palabra → «indexación ascendente del engranaje» |
| Desplazamiento de lista/palabra | `whoosh` breve (≈0.3 s, 1.5→3.5 kHz) 100 ms antes del cambio | -35 dB |
| Aparecen muchos elementos pequeños (iconos, mosaicos) | serie `plink` que sube por la escala, distribuida entre L/R según la posición en pantalla | N elementos = N tintineos («siete apps» → 7) |
| Se desplaza el cursor | `whoosh`/`gliss` suave, panoramizado a lo largo de la trayectoria; `detent` al hacer clic; `detent` más grave al agarrar; `detent`+`chord` al soltar | |
| Progreso / contador de 0→100 % | `progress` (trinquete que acelera según la curva de porcentaje real), termina con 2 campanas ascendentes | dale los puntos reales de `[t, pct]` |
| Revelación del logotipo | `ratchet_decel` (clics que desaceleran) → retén `LOCK` exactamente en la revelación + `chord` cálido (add9) + destellos | la firma sonora de la marca |
| Forma antigua / negativo / «antes» | registro más grave, más seco, `paper`, `tock` en lugar de campanas | el contraste hace que la solución parezca más brillante |
| Cartela final / créditos | un `pop` + un `bell` breve, nada más | |

**Regla de densidad:** 1 evento principal por cada cambio *significativo*, no por cada píxel. Si ocurren dos cosas en un lapso de 80 ms, asigna el sonido a la
más fuerte y haz que la otra sea un tic suave. El silencio es un elemento de diseño: deja 0.3–0.8 s solo de reverberación
después de los impactos fuertes.

**Capa de profundidad** (`"layer":"depth"`): `tock`/`bloom`/`pulses` cálidos y graves (≥ 90 Hz) bajo los impactos importantes. Es lo que
hace que el mismo sonido se sienta «profundo» en vez de «de juguete». Añádela en v2 o cuando el usuario pida profundidad/cuerpo.

## 5. Paso 5 — Escribir `events.json`

Estructura: `{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`.
Copia `examples/clyro/events.json` y edítalo: muestra todos los tipos de eventos en uso. Borrador mínimo a partir de los picos de movimiento:
`python scripts/draft_events.py work/analysis/analysis.json --out work/events.json` (solo la temporización; **tú** debes después
reescribir cada evento para que coincida con lo que viste: el borrador no puede saber si se trata de un clic o de un corte).

Campos comunes: `t` (segundos), `fx`, `db`, `pan` (-1..1 o barrido `[from,to]`), `rv`/`rs` (envío de reverberación larga/corta 0..1),
`layer` (`main`/`depth`), `reverse` (luego `t` = el tiempo de FIN), `skip`, `_c` (comentario).
Lista completa con parámetros y rangos de nivel → `references/event-catalog.md`.

**Mapa de niveles (db antes de la masterización; después se elevan al LUFS objetivo):**
destellos -36..-30 · tics de teclas -29..-24 · retenes -29..-18 · estallidos -27..-19 · campanas -34..-22 · acordes -29..-22 ·
barridos -36..-17 (la gran transición -18) · golpe grave -25..-17 · tics de profundidad -37..-25 · base de pad `pad_db` -23.
Los momentos de mayor intensidad (transición, nube que se traga algo, logo que encaja) están unos **6–10 dB por encima** de los tics, no 20.

**Base de pad** (`pad.chords` + `pad.level`): 3–4 notas sostenidas que cambian de color en cada sección (p. ej., Dadd9 → Bm7 para
la «forma antigua» → Gadd9 → vuelta a Dadd9 para el logo). Los puntos `gate` hacen fundidos cruzados entre acordes; `level` aumenta gradualmente con la historia
(alcanza su punto máximo en las transiciones y el logo, y es bajo durante las pausas). Es lo que une todo y hace que se sienta «superpuesto».

## 6. Pasos 6–8 — Renderizado, QA, máster

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav --palette soft_gear   # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` mide LUFS integrados, aplica la ganancia a `master.lufs` de la paleta (pasa `--palette <name>`;
sin ello, el objetivo es **-16.5 LUFS**), un limitador seguro para picos verdaderos en `master.limit` (-1.5 dBFS), escribe
WAV de 24-bit/48 kHz y muxea AAC 256k mientras **copia el flujo de video**. `--lufs` anula el objetivo.
Usa `--lufs -14` solo si el usuario quiere un sonido más fuerte para plataformas sociales (convención, no regla).

**Lista de verificación de QA (verify.py muestra indicadores; también MIRA `qa.png`):**
- sonoridad dentro de ±1 LU del objetivo; pico verdadero ≤ -1.5 dBFS; LRA ≤ ~8 LU.
- balance de bandas: 80–300 Hz alrededor de -5 dB, 300–1k -4, 1–4k -7, 4–12k ≤ -18 (¡suave!). Si 4–12k > -12, sonará estridente.
- casi nada por debajo de 80 Hz (los teléfonos no pueden reproducirlo; solo consume margen dinámico).
- los golpes fuertes ≤ ~10 dB por encima del nivel promedio de los tics (ningún momento debe "destacar de golpe").
- los desfases entre audio y movimiento, en su mayoría, dentro de ±50 ms. Excepciones intencionales: sonidos de "bloqueo" colocados después de escribir.
- los últimos 0.9 s se desvanecen suavemente hasta el silencio (se hace automáticamente).
Luego ejecuta la autoevaluación de la sección 3 de `references/craft.md`.

Corrige editando la hoja (niveles, tiempos) o la paleta; vuelve a renderizar y a verificar. Un render completo tarda ~3 s, así que itera sin problema.

**Lecciones aprendidas (no repitas estos errores):**
1. La reverberación puede volverse silenciosamente más fuerte que el sonido seco (primer render de Clyro: húmedo −20 dB RMS frente a seco −33 dB → turbio y fuerte).
   Mantén `long_wet ≈ 1.0`, `short_wet ≈ 0.75` y revisa el espectrograma; las colas deben sentirse, no oírse como un manto.
2. Una pila de 7 tintineos brillantes + acorde + reverberación produjo un único pico fuerte (+9 dB). Cuando se agrupen muchos eventos, baja cada uno 3 dB.
3. Un pad demasiado bajo = inútil (estaba en −47 dBFS); en `pad_db -23` aporta cohesión sin que se oiga como música.
4. El limitador es una red de seguridad: si `verify` muestra que está trabajando > 2 dB, baja los eventos más fuertes en su lugar.
5. Los tintineos en registros agudos parecen más fuertes de lo que indican las mediciones: mantenlos ≤ -26 dB.

# 7. Paso 9 — Vocabulario de iteración (lo que dicen los usuarios → lo que cambias)

| El usuario dice | Haz |
|-----------|----|
| "más suave / más tranquilo" | `main_gain_db -2..-3`, elimina el 20 % de los ticks, `master.lp` 12–13 kHz |
| "menos agudo / menos brillante / menos infantil" | transpón −2..−5, `bright` 0.7, elimina los destellos |
| "más profundidad / cuerpo / calidez" | añade eventos de capa de profundidad (consulta Clyro `layer:"depth"`), `depth_gain_db +2` |
| "más prémium / cinematográfico" | `long_rt` más largos, menos eventos, mayor floración en los momentos clave, `premium_dark` |
| "más detalle / más riqueza" | añade ticks clave a cada aparición de texto, plinks a cada elemento, una segunda capa de destellos |
| "más mecánico / táctil" | `mechanical_tech`, `wood` ↑ |
| "demasiado alto / demasiado bajo" | `--lufs`; nunca lo soluciones aumentando eventos individuales por encima de las reglas de QA |
| "este momento no encaja" | amplía el montaje en ese momento, mueve ese evento y vuelve a renderizar |
Guarda cada versión como `vN` (conserva los archivos antiguos) e indica al usuario con precisión qué cambió y cuál es la sonoridad medida.

## 8. Casos límite

- **El video ya tiene audio:** sustitúyelo (el paso de mezcla lo hace) e informa al usuario. Si contiene una **voz en off**, pide la pista limpia de voz en off; mezcla la voz en off por encima y baja los efectos de sonido −4 dB, mantén los efectos de sonido fuera de 1–4 kHz siempre que sea posible (o usa ducking). Si tiene música que quieren conservar, pide la pista separada; no adivines.
- **Videos largos (> 60 s):** analiza con un `--sheet-fps` más bajo (0.5–1), trabaja sección por sección, conserva UNA clave, varía la base por sección y reutiliza el mismo sonido para la misma acción recurrente (cada clic suena como un clic). La duración no cuesta nada en memoria (el pase de movimiento procesa los fotogramas en streaming, unas decenas de MB sea cual sea la duración); `--sheet-fps` es lo que determina cuántas hojas de contacto tienes que revisar.
- **Vertical / redes sociales (9:16):** cortes más densos → menos capas por evento; objetivo: -14..-16 LUFS; mantén los primeros 0.5 s llenos de eventos (gancho).
- **Sin interfaz de usuario, metraje cinematográfico/de producto:** usa `whoosh`+`thump`+`chord` y `premium_dark`; evita los tics de tecla.
- **Cortes muy rápidos (> 3/s):** solo el corte más marcado recibe un sonido de transición; el resto recibe un tic suave o silencio.
- **Video en bucle:** establece `"end_fade": false` en `meta` (sin fundido de salida), termina la base en el mismo acorde con el que empieza y mantén los últimos 0.3 s libres de impactos.
- **El usuario quiere una clave/un ambiente diferente:** cambia `transpose` en la paleta, nunca edites cada nota a mano.
- **Paleta personalizada:** copia un archivo en `palettes/`, cambia los campos (explicados en `references/identity-recipes.md`) y pasa su ruta a `--palette`.

## 9. Qué decirle al usuario al final (sé breve y usa su idioma)
1. La identidad que entendiste (1 línea) y la metáfora sonora que creaste (1 línea).
2. Los 3–5 momentos clave y cómo suenan.
3. Datos medidos: sonoridad, pico, qué evitaste deliberadamente (<90 Hz).
4. Archivos entregados (video con sonido + WAV) y una propuesta para un siguiente ajuste específico.
No afirmes que «escuchaste». Lo verificaste mediante mediciones y análisis temporal: dilo si te lo preguntan.

## 10. Seguridad y licencias
Todos los sonidos se generan matemáticamente (sin muestras): no hay licencias de terceros que gestionar. No incorpores las afirmaciones de marca del usuario
en los nombres de los sonidos. Nunca escribas tokens ni credenciales en eventos, paletas o documentos.
