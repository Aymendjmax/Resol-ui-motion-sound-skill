<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="300">
</picture>

# Cómo se creó el ejemplo

**De una guía teórica de 63 KB y un anuncio silencioso de 17 segundos a una habilidad de IA reutilizable: resumen de la sesión de trabajo real.**

[← Volver al README](../README.md) · [العربية](../../ar/guides/how-we-built-it.md)
</div>

---

## El resultado en cifras

| | |
|---|---|
| Fuente | 17.48 s · 1276×718 · anuncio de producto a 30 fps, sin audio útil ([`source_silent.mp4`](../../../../examples/clyro/source_silent.mp4)) |
| Resultado | [`result_v2_with_sound.mp4`](../../../../examples/clyro/result_v2_with_sound.mp4) — flujo de vídeo copiado sin cambios, audio nuevo |
| Eventos | 110 eventos de sonido (≈ 75 capa principal + 35 capa de profundidad), una nota tonal, una base de pads |
| Sonoridad | −16.5 LUFS integrados · LRA ≈ 6 LU · pico verdadero −1.7 dBFS |
| Sincronización | los transitorios de audio coinciden con los picos de movimiento medidos con un margen de ±50 ms (los cierres tras la escritura se sitúan deliberadamente más tarde) |
| Tiempo de renderizado | ≈ 3 segundos en la CPU de un portátil |

## El recorrido en siete pasos

### 1 · Empieza por la teoría, no por los ajustes preestablecidos
La sesión comenzó con una extensa guía de diseño de sonido ([`sound-design-guide-ar.md`](sound-design-guide-ar.md))
y una instrucción: *entender la idea y luego investigar más sobre lo que enseña esta guía.* La investigación adicional aportó
tres cosas que dieron forma a todo lo que vino después: los principios de **«diseñar el sonido a partir del movimiento»** de la charla *Designing Sound*
de Apple (escaso, suave y vinculado a la interacción), la **sincronización de audio basada en fotogramas** como se hace en Remotion y las **prácticas de sonoridad** para
vídeos cortos (−14…−16 LUFS, pico verdadero ≤ −1 dBFS; una convención, no una regla).

### 2 · Capta la metáfora, no las especificaciones
El usuario no describió frecuencias. Dijo, en esencia: *primero entiende la marca y luego crea sonidos muy suaves y cómodos, al estilo de 2026: fluidos, superpuestos, «como si estuvieras girando un engranaje nuevo y mecánicamente perfecto, con un sonido ligero y suave».*
Esa única frase se convirtió en el encargo de diseño y en el origen del **paso de entrevista** de la habilidad: las personas describen el sonido mediante
*objetos y sensaciones*, así que la IA debe preguntar por el objeto.

### 3 · Lee el video como una partitura
Sin oír nada, la IA creó un «guion» de la imagen:
1. hojas de contacto cada 0.5 s para entender la historia (una tienda que se construye sola → «contrata a un desarrollador» → «siete aplicaciones» → prompt → transferencia → logotipo);
2. **energía de movimiento por fotograma** para encontrar los momentos exactos (un corte brusco es ~100, la llegada de un elemento ~10, el cambio de texto ~3);
3. montajes con zoom (10 fotogramas alrededor de un segundo) para aclarar momentos ambiguos; por ejemplo, una píldora azul que *crece hasta llenar* la pantalla, no un corte.

La identidad que se percibe en los fotogramas: crema + azul eléctrico, tipografía grotesca redondeada, una mascota de nube amigable, tarjetas de interfaz translúcidas → *amigable, moderna, serena*.

### 4 · Diseña un pequeño lenguaje sonoro
Una tonalidad (pentatónica de Re mayor), así que cualquier superposición es consonante, y una gramática:

| Imagen | Sonido |
|---|---|
| aparece un elemento | pop suave + retén de madera + destello diminuto de cristal |
| palabra escrita | suaves clics de teclas → un clic ascendente de «bloqueo» (un grado más alto de la escala por palabra) |
| transición a pantalla completa | ráfaga de aire ascendente → acorde invertido que *termina* con el corte → golpe amortiguado |
| cargador de 0→100 % | trinquete que se acelera exactamente al ritmo del contador de porcentaje |
| logotipo | trinquete que desacelera → **bloqueo** en el fotograma de la revelación → acorde cálido de Readd9 |
| la «forma antigua» (factura) | más grave, más seco, con crujido de papel: el contraste hace que la solución resulte más brillante |
| pegamento | una base de pads que cambia de acorde en cada sección y crece durante las transiciones |

### 5 · Renderizar → medir → corregir
Todo está sintetizado con NumPy/SciPy (sin muestras ni licencias). La primera renderización sonaba bien en teoría, pero no superó
las mediciones; por eso la verificación forma parte de la habilidad:

| Hallazgo | Solución |
|---|---|
| la reverberación era *más fuerte que el sonido seco* (−20 frente a −33 dB RMS) → sonido turbio | nivel de señal húmeda reducido a ≈ −8 dB |
| el momento de los 7 plinks de «siete aplicaciones» subió +9 dB | cada plink a −3 dB, acorde a −2 dB |
| el pad a −47 dBFS era inaudible | subido a −23 dB por debajo de los eventos |
| el limitador actuó > 2 dB | se bajó el volumen de los eventos más fuertes en lugar de depender del limitador |

Master final: ganancia a −16.5 LUFS, limitador a −1.5 dBFS, WAV de 24 bits/48 kHz, AAC a 256k multiplexado con la pista de vídeo intacta.

![Espectrograma de la mezcla final con picos de movimiento](../../../../assets/media/qa-spectrogram.png)

### Una sola frase de comentarios creó v2
La reacción del usuario a v1 fue *«excelente»*, junto con una petición precisa: *añadir sonidos suaves y sutiles, distintos del tono ligeramente agudo, que cambien la profundidad.* → una **capa de profundidad** (`tock`s cálidos y graves, `bloom`s y pulsos ≥ 90 Hz) bajo los momentos clave:
el estallido de la píldora, el bloqueo de cada palabra escrita, la subida de la mascota, el chasquido de Shopify, el latido del cargador, el bloqueo del logotipo.
El balance de bandas pasó de −6.3 → −4.4 dB en la banda de 80–300 Hz, con los agudos ligeramente más bajos: más cálido, no más fuerte.

### 7 · Conviértelo en un producto
El script puntual se convirtió en un **motor de hojas de eventos**: `events.json` (qué sucede y cuándo) + una **paleta** (cómo suena la marca) → renderizar. Después se escribieron la guía, las preguntas de entrevista, las recetas de identidad y un manual operativo para que otra IA pueda repetir el proceso con *cualquier* video sin sonido. Finalmente, el proyecto obtuvo su identidad: **Resolui** — dos notas huecas (*Re*, *Sol*) que esperan y una nota sólida (*Do*) que se ha asentado: la sensación que la habilidad crea para un video.

## Qué copiar de esta sesión

1. **Pide una metáfora**, no parámetros.
2. **Mira primero**: picos de movimiento + fotogramas antes de cualquier sonido.
3. **Una tecla, una gramática**, pocas voces, ataques suaves.
4. **Mide todo** (LUFS, espectro, desfases de inicio) — nunca entregues audio sin medir.
5. **Itera con una frase concreta** ("más profundidad", "agudos más suaves") y conserva las versiones.

### Plantilla de prompt que reprodujo este flujo de trabajo
> *Aquí hay un video sin sonido y nuestra guía de diseño de sonido. Primero comprende la identidad de marca a partir de los fotogramas. Después diseña
> un sonido suave, agradable y actual —fluido y superpuesto— como **[your metaphor]**. Sincronízalo con el movimiento, masterízalo a
> −16.5 LUFS y entrégame el video con sonido y el WAV.*
