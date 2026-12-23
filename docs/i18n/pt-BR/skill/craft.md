
# Craft: entendendo o cliente e finalizando o som

Leia isto antes da entrevista e novamente antes da entrega. Os números entre colchetes apontam para `sources.md`.
As linhas sem número são práticas de trabalho da própria Resolui.

## 1. Entenda o cliente

Um briefing vago não é liberdade criativa [2]. Descubra o que o cliente realmente quer antes de escolher um som.

**Descubra (primeiro pelo vídeo, depois pergunte apenas o que estiver faltando, no máximo 3 perguntas):**
- Essência: sobre o que é o produto, em uma frase? [1]
- Emoção: o que o espectador deve sentir? [1]
- Estética: quais sons combinariam com o visual (cartunesco, minimalista, técnico)? [1][2]
- Papel do som: ele conduz a peça ou dá suporte à música e à voz? [2]
- Destino: onde será reproduzido e em quais alto-falantes? [1][3]
- Referências: se houver, 2-3 delas, e o que agrada em cada uma [3].

**Quando as palavras não bastarem:** renderize os 3-4 segundos mais importantes em duas direções claramente diferentes e
deixe o cliente escolher. Experimentar estilos com a imagem é como se constrói um guia de estilo compartilhado [2].

**Interprete o feedback, não o vocabulário.** "Infantil demais" diz respeito ao registro e ao brilho; "vazio" pode
ser uma questão de profundidade ou de densidade. Mude uma coisa por versão e dê um nome a ela.

**Reformule o briefing** em um parágrafo curto antes de uma renderização longa quando houver qualquer ambiguidade.

## Domine o áudio deste vídeo específico

**Encontre o momento de destaque.** Decida qual único momento precisa se impor (logo, resultado, ação principal). Todos os outros sons
devem ficar abaixo dele.

**O silêncio faz parte do design** [1]. Use o som com moderação [1]. O estilo visual define de quanto detalhe a
peça precisa: imagens minimalistas e limpas pedem uma trilha esparsa, e detalhes em excesso causam mascaramento [2].
Ignore os sons que a música encobriria de qualquer forma [2].

**Dê movimento a um movimento.** Uma transição precisa transmitir profundidade e movimento, com um envelope como
o de algo passando; deve ser possível distinguir o avanço do recuo [1].

**Resista à repetição.** Sons recorrentes não devem cansar o ouvido [1]. Durante a digitação rápida, diminua um
pouco o volume de cada tecla [1].

**Sincronização.** Os espectadores percebem o som adiantado antes do som atrasado: testes de transmissão indicam detecção em cerca de 45 ms de antecedência
e 125 ms de atraso, e aceitabilidade em cerca de 90 ms de antecedência e 185 ms de atraso [4]. Esses são limites de transmissão,
não uma meta de design. Mire no quadro de chegada, mantenha os deslocamentos dentro de +/-50 ms e, em caso de dúvida, prefira
um quadro de atraso a um de antecipação. Pequenos deslocamentos podem mudar a sensação de uma interação, então experimente [1].

**Alto-falantes pequenos.** Os alto-falantes de celular reproduzem mal as frequências baixas, então filtre o que não pode ser ouvido e teste
no dispositivo-alvo [1].

**Loudness.** O padrão (-16.5 LUFS, -1.5 dBTP) fica próximo do valor de referência para conteúdo curto online, de até
-16 LUFS com -1 dBTP [5]. A especificação da plataforma ou do cliente sempre prevalece.

**Premium significa moderação.** Menos eventos e caudas controladas. Uma reverberação mais longa é aceitável em um momento-chave apenas
se a cauda desaparecer antes do próximo evento.

## 3. Revisão própria antes da entrega
- Cada som responde à pergunta "o que na tela causou isso?"
- O momento principal é claramente o mais forte, sem se destacar demais.
- Silenciar qualquer camada faria falta; caso contrário, exclua essa camada.
- As caudas não se sobrepõem ao próximo evento.
- Nada soa agressivo após três reproduções seguidas (peça ao usuário que confira: você mede, ele escuta).
- Níveis e deslocamentos passam em `verify.py`.

Peça ao cliente que conviva com sons repetidos da interface ou de notificações por um tempo antes de defini-los [1].
