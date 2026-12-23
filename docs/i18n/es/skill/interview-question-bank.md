
# Banco de preguntas para entrevistas (pregunta solo lo que falte — máximo 3 preguntas, un mensaje)

Principio: los usuarios describen **el sonido como algo físico o una sensación**, nunca con términos de audio. La descripción más acertada del proyecto de referencia fue una sola frase: *«como si estuvieras girando un engranaje nuevo, perfecto y de ingeniería precisa: ligero, suave, fluido»*.
Tu tarea es obtener esa frase (o algo muy parecido) en ≤ 1 intercambio.

Formato: usa la herramienta de opciones pulsables del anfitrión, si la hay; de lo contrario, una lista numerada. Añade siempre «o descríbelo a tu manera».
Pregunta en el idioma del usuario (los ejemplos de abajo son bilingües). No preguntes por cosas que se vean en el video.

## Q1 — El objeto (sentimiento)  *(casi siempre pregunta esto a menos que se haya dado una metáfora)*
EN: "إذا كان هذا الصوت جسماً مادياً، فأيّها أقرب إليه؟"  
AR: "لو كان الصوت شيئاً ملموساً، أيّهم الأقرب؟"
1. ترس جديد مثالي / نقرات خشبية ومعدنية، ناعمة — **ترس جديد ناعم** → `soft_gear`
2. زجاج / قطرات ماء / أجواء هوائية — **زجاج وماء وهواء** → `glass_minimal`
3. حلوى / فقاعات / ارتدادية — **فقاعات ومرح** → `playful_pop`
4. مخمل / سينمائي / فاخر — **مخمل وسينمائي وفخم** → `premium_dark`
5. (نص حر) مثل "ورق" أو "لوحة مفاتيح" أو "بيانو" أو "قماش" أو "سحر"

## Q2 — Energía y densidad
EN: "How busy should it be?"  AR: "كم تريد الصوت مزدحماً؟"
1. Tranquilo — solo los momentos importantes → densidad ×0.5 (omitir los tics, conservar las transiciones y el logotipo)
2. Fluido y dinámico — un sonido suave para cada movimiento (predeterminado) → como en la referencia
3. Rico y animado — en capas, cada detalle tiene un sonido → añadir tics a cada aparición, tintineos a cada elemento, destellos

## Q3 — Profundidad / cuerpo
EN: "¿Ligero y etéreo, o con calidez y profundidad en los graves?"  AR: "خفيف وهوائي، أم مع دفء وعمق سفلي؟"
1. Solo ligero y etéreo → `depth_enabled:false`
2. Un poco de calidez en los graves (predeterminado) → eventos de profundidad en los momentos clave, `depth_gain_db 0`
3. Profundo y cinematográfico → muchos eventos de profundidad, `depth_gain_db +2`, expansión bajo las transiciones

## Opcional (preguntar solo si la respuesta cambia las decisiones)
- ¿Dónde se reproducirá? (teléfono / reel para redes sociales / encabezado del sitio web / pantalla grande) → objetivo de sonoridad (-14 para redes sociales, -16.5 predeterminado, -18 cine)
- ¿Hay voz en off o música? → ducking, deja libre el rango de 1–4 kHz, pide el stem
- ¿Alguna referencia que te encante? (un sonido de producto, una app, una película) → pídeles que la nombren; tradúcela a una paleta + ajuste
- Adjetivos de marca (3 palabras) → úsalos como lista de comprobación al nombrar metáforas
- ¿Debe sentirse *nuevo*, *confiable*, *divertido*, *lujoso*? → divertido: transpón +3..+5; confiable: tonalidad mayor, sin destellos disonantes; lujoso: más grave, cola más larga

## Diccionario de metáforas (palabras del usuario → diseño)
| Palabras (EN / AR) | Significado en el sonido | Paleta / ajuste |
|---|---|---|
| gear, mechanism, engineered / ترس، ميكانيكي مثالي | clics indexados, trinquetes que encajan | `soft_gear` (predeterminado) |
| soft, silky, smooth / ناعم، حريري، سلس | ataques lentos, filtrado de paso bajo, colas superpuestas | `master.lp` 12–14 kHz, cola de reverberación larga |
| glass, crystal / زجاج، كريستال | campanas con parciales inarmónicos, agudos etéreos | `glass_minimal` |
| water, drops / ماء، قطرات | chasquidos con deslizamiento ascendente, silbidos fluidos | `glass_minimal` + más `pop` |
| paper, fabric / ورق، قماش | ráfagas `paper`, cola corta y seca | personalizado: madera↑ reverberación↓ |
| keyboard, typing / كيبورد | `keytick`/`text_burst`, bajo volumen | cualquiera |
| magic, sparkle / سحر، لمعان | destellos (campana aguda, acordes invertidos), fundidos de pad | `glass_minimal` + acordes `reverse` |
| premium, expensive / فخم | moderación, registro bajo, colas largas, espacio | `premium_dark` |
| playful, kids / مرح، أطفال | registro agudo, chasquidos, cola corta | `playful_pop` |
| tech, AI, futuristic / تقني، ذكاء اصطناعي | golpe seco y compacto, risers de glissando, sala seca | `mechanical_tech` |
| deep, warm, cozy / عميق، دافئ | capa de profundidad, bloom, pad grave | profundidad +2 |
| comfortable, relaxing / مريح | pocos golpes, pad largo, nada por encima de -26 dB en los agudos | densidad calmada |

## Después de la entrega — haz UNA pregunta de seguimiento específica
Nunca preguntes «¿qué te parece?». Ofrece un siguiente paso concreto: *«¿quieres más profundidad en las transiciones o agudos más suaves?»*
La v2 del proyecto de referencia (la «capa de profundidad») surgió de una frase como esta del usuario:
«añade sonidos suaves y sutiles, distintos del tono ligeramente agudo, que cambien mucho la profundidad».
