
# Craft: comprender al cliente y dar los toques finales al sonido

Lee esto antes de la entrevista y de nuevo antes de la entrega. Los números entre corchetes remiten a `sources.md`.
Las líneas sin número describen la propia práctica de trabajo de Resolui.

## Comprender al cliente

Un encargo vago no es libertad creativa [2]. Averigua qué quiere realmente el cliente antes de elegir un sonido.

**Averigua (primero a partir del video y luego pregunta solo lo que falte, como máximo 3 preguntas):**
- Esencia: ¿de qué trata el producto, en una frase? [1]
- Emoción: ¿qué debería sentir quien ve el video? [1]
- Estética: ¿qué sonidos encajarían con el aspecto visual (caricaturesco, minimalista, técnico)? [1][2]
- Función del sonido: ¿lleva el peso de la pieza o acompaña a la música y la voz? [2]
- Destino: ¿dónde se reproducirá y en qué altavoces? [1][3]
- Referencias: si tiene alguna, 2-3, y qué le gusta de cada una [3].

**Cuando las palabras no bastan:** crea una versión de los 3-4 segundos más importantes en dos propuestas claramente distintas y
deja que el cliente elija. Probar estilos sobre la imagen es la forma de crear una guía de estilo compartida [2].

**Interpreta los comentarios, no el vocabulario.** «Demasiado infantil» se refiere al registro y al brillo; «vacío» puede referirse a la profundidad o a la densidad. Cambia una cosa por versión y ponle un nombre.

**Reformula el encargo** en un párrafo breve antes de una renderización larga si algo no está claro.

## 2. Domina el sonido de este video en particular

**Encuentra el momento estelar.** Decide qué único momento debe destacar (logotipo, resultado, acción principal). Todos los demás sonidos deben quedar por debajo.

**El silencio forma parte del diseño** [1]. Usa el sonido con moderación [1]. El estilo visual determina cuánto detalle necesita la pieza: las imágenes limpias y minimalistas requieren una pista escasa, y demasiado detalle provoca enmascaramiento [2].
Omite los sonidos que la música cubriría de todos modos [2].

**Haz que un movimiento suene como tal.** Una transición necesita transmitir profundidad y movimiento, con una envolvente como la de algo que pasa; el avance y el retroceso deben distinguirse [1].

**Resiste la repetición.** Los sonidos que se repiten no deben cansar el oído [1]. Al escribir rápido, baja ligeramente el volumen de cada tecla [1].

**Sincronización.** Los espectadores notan antes un sonido adelantado que uno atrasado: las pruebas de emisión sitúan la detección en unos 45 ms de adelanto y 125 ms de retraso, y la aceptabilidad en unos 90 ms de adelanto y 185 ms de retraso [4]. Esos son límites de emisión, no un objetivo de diseño. Procura que el sonido coincida con el fotograma de llegada, mantén los desfases dentro de +/-50 ms y, si tienes dudas, retrásalo un fotograma en vez de adelantarlo. Pequeños desplazamientos pueden cambiar cómo se siente una interacción, así que pruébalos [1].

**Altavoces pequeños.** Los altavoces de los teléfonos reproducen mal las frecuencias bajas, así que filtra lo que no se pueda oír y prueba en el dispositivo de destino [1].

**Sonoridad.** El valor predeterminado (-16.5 LUFS, -1.5 dBTP) se aproxima a la referencia para contenido breve en línea, de hasta -16 LUFS con -1 dBTP [5]. Las especificaciones de la plataforma o del cliente siempre prevalecen.

**Lo prémium requiere contención.** Menos eventos y colas controladas. Una reverberación más larga está bien en un momento clave, solo si la cola se ha desvanecido antes del siguiente evento.

## 3. Revisión personal antes de la entrega
- Cada sonido responde a «¿qué lo causó en pantalla?»
- El momento estelar es claramente el más destacado, sin sobresalir demasiado.
- Silenciar cualquier capa haría perder algo; de lo contrario, elimina esa capa.
- Las colas no se solapan con el evento siguiente.
- Nada resulta estridente tras tres reproducciones seguidas (pídele al usuario que lo compruebe: tú mides, ellos escuchan).
- Los niveles y desplazamientos cumplen `verify.py`.

Pídele al cliente que conviva un tiempo con los sonidos repetidos de la interfaz de usuario o de notificación antes de fijarlos [1].
