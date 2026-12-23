
# Banco de perguntas para entrevistas (pergunte apenas o que estiver faltando — no máximo 3 perguntas, em uma única mensagem)

Princípio: os usuários descrevem **o som como uma coisa física ou uma sensação**, nunca usando termos de áudio. O briefing vencedor do projeto de referência foi uma única frase: *"como se você estivesse girando uma engrenagem nova, perfeita e projetada com precisão — leve, macia, suave."*
Seu trabalho é elicitar essa frase (ou uma semelhante) em ≤ 1 rodada de ida e volta.

Formato: use a ferramenta de escolhas tocáveis do host, se houver; caso contrário, uma lista numerada. Sempre acrescente "ou descreva do seu jeito".
Pergunte no idioma do usuário (os exemplos abaixo são bilíngues). Não pergunte sobre coisas visíveis no vídeo.

## Q1 — O objeto (sentimento)  *(quase sempre pergunte isso, a menos que uma metáfora tenha sido fornecida)*
EN: "Se este som fosse um objeto físico, qual seria o mais próximo?"  
AR: "لو كان الصوت شيئاً ملموساً، أيّهم الأقرب؟"
1. Equipamento novo perfeito / cliques suaves de madeira e metal — **ترس جديد ناعم** → `soft_gear`
2. Vidro / gotas d'água / etéreo — **زجاج وماء وهواء** → `glass_minimal`
3. Doce / bolhas / saltitante — **فقاعات ومرح** → `playful_pop`
4. Veludo / cinematográfico / luxuoso — **مخمل وسينمائي وفخم** → `premium_dark`
5. (texto livre) por exemplo, "papel", "teclado", "piano", "tecido", "magia"

## Q2 — Energia e densidade
EN: "Quão movimentado deve ser?"  AR: "كم تريد الصوت مزدحماً؟"
1. Calmo — apenas os momentos importantes → densidade ×0.5 (ignore os tiques, mantenha as transições e o logo)
2. Suave e fluido — um som delicado para cada movimento (padrão) → como na referência
3. Rico e animado — em camadas, cada detalhe tem um som → adicione tiques a cada revelação, plinks a cada item e brilhos sonoros

## Q3 — Profundidade / corpo
EN: "Leve e arejado, ou com corpo quente e grave?"  AR: "خفيف وهوائي، أم مع دفء وعمق سفلي؟"
1. Apenas leve e arejado → `depth_enabled:false`
2. Um pouco de calor nos graves (padrão) → eventos de profundidade nos momentos-chave, `depth_gain_db 0`
3. Profundo e cinematográfico → muitos eventos de profundidade, `depth_gain_db +2`, expansão sob as transições

## Opcional (pergunte apenas se a resposta afetar as decisões)
- Onde será reproduzido? (celular / reel de rede social / destaque do site / telão) → meta de loudness (-14 para redes sociais, -16.5 padrão, -18 cinema)
- Há narração ou música? → ducking, deixar a faixa de 1–4 kHz livre, pedir os stems
- Tem alguma referência de que você gosta? (um som de produto, um app, um filme) → pedir que a nomeiem; associá-la a uma paleta + ajuste
- Adjetivos da marca (3 palavras) → usá-los como lista de verificação ao nomear metáforas
- Precisa parecer *novo*, *confiável*, *divertido*, *luxuoso*? → divertido: transpor +3..+5; confiável: tonalidade maior, sem brilho dissonante; luxuoso: mais grave, cauda mais longa

## Dicionário de metáforas (palavras do usuário → design)
| Palavras (EN / AR) | Significado em termos sonoros | Paleta / ajuste |
|---|---|---|
| engrenagem, mecanismo, projetado / ترس، ميكانيكي مثالي | cliques indexados, catracas que travam | `soft_gear` (padrão) |
| macio, sedoso, suave / ناعم، حريري، سلس | ataques lentos, frequências altas filtradas, caudas sobrepostas | `master.lp` 12–14 kHz, cauda longa de reverberação |
| vidro, cristal / زجاج، كريستال | sinos com parciais inarmônicas, agudos etéreos | `glass_minimal` |
| água, gotas / ماء، قطرات | estalos com deslize ascendente, whooshes fluidos | `glass_minimal` + mais `pop` |
| papel, tecido / ورق، قماش | rajadas de `paper`, cauda curta e seca | personalizado: madeira↑ reverberação↓ |
| teclado, digitação / كيبورد | `keytick`/`text_burst`, suave | qualquer |
| magia, brilho / سحر، لمعان | brilhos (sino agudo, acordes invertidos), crescendos de pad | `glass_minimal` + acordes `reverse` |
| premium, caro / فخم | contenção, registro grave, caudas longas, espaço | `premium_dark` |
| divertido, infantil / مرح، أطفال | registro agudo, estalos, cauda curta | `playful_pop` |
| tecnologia, IA, futurista / تقني، ذكاء اصطناعي | batida precisa, risers em glissando, sala seca | `mechanical_tech` |
| profundo, acolhedor / عميق، دافئ | camada de profundidade, florescimento, pad grave | profundidade +2 |
| confortável, relaxante / مريح | poucos impactos, pad longo, nada acima de -26 dB nos agudos | densidade calma |

## Após a entrega — faça UMA pergunta de acompanhamento direcionada

Qual texto de título você gostaria que eu traduzisse?
Nunca pergunte “o que você acha?”. Ofereça um próximo passo concreto: *"quer mais profundidade nos médios-graves ou agudos mais suaves?"*
A v2 do projeto de referência (a “camada de profundidade”) surgiu de uma frase como essa dita pelo usuário:
"adicione sons suaves e discretos, diferentes do tom levemente agudo, que alterem bastante a profundidade."
