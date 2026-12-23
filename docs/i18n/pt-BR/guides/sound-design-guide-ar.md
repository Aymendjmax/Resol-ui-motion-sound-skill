O guia completo de design e criação de efeitos sonoros para anúncios de UI e motion graphics

Modern Product Sound Design · UI Motion Graphics · Audio Production

Versão: 1.0
Idioma: árabe
Objetivo: aprender a criar e projetar efeitos sonoros do zero, em vez de apenas baixar efeitos prontos.

---

Sumário

1. Que área vamos aprender?
2. Entendendo a relação entre imagem e som
3. Fundamentos do som que você precisa entender
4. Famílias de efeitos sonoros
5. Métodos de criação de som
6. Criação de som por síntese eletrônica Synthesis
7. Criação de som por gravação Foley & Field Recording
8. Construção de som em camadas Sound Layering
9. Processamento de áudio Audio Processing
10. Design de movimento sonoro Whoosh & Sweep
11. Design de sons para interfaces de usuário UI Sound Design
12. Design da identidade sonora do produto
13. Sincronização do som com o movimento Animation Sync
14. Ferramentas e programas
15. Fontes gratuitas de áudio
16. Licenças e direitos de uso
17. Organização da biblioteca de efeitos
18. Fluxo de trabalho completo para produzir um anúncio
19. Exercícios práticos passo a passo
20. Mixagem e exportação
21. Erros comuns
22. Plano de treinamento do zero
23. Exercícios práticos
24. Critérios para avaliar o resultado
25. Glossário de termos
26. Lista de verificação final
27. Referências

---

1. Que área vamos aprender?

A área abordada neste guia é uma combinação de várias disciplinas:

- Sound Design: design dos sons e criação de sua identidade.
- UI Sound Design: design dos sons de interação com interfaces.
- Product Sound Design: design do som que expressa a personalidade do produto digital.
- Motion Graphics Sound Design: design dos sons que acompanham movimentos, transições e elementos animados.
- Foley: gravação de sons realistas e seu uso na criação de novos efeitos.
- Sound Synthesis: geração de sons eletrônicos do zero.
- Audio Post-production: processamento, mixagem e preparação do áudio para o vídeo final.

Essas disciplinas não são idênticas, mas se sobrepõem na produção de um anúncio digital profissional.

1.1 Qual resultado queremos alcançar?

Imagine um anúncio de um aplicativo:

- O logotipo do aplicativo aparece.
- Um cartão se move de um lado da tela.
- O usuário pressiona um botão.
- Uma nova janela aparece.
- Os números das estatísticas mudam rapidamente.
- O estado de um botão muda de OFF para ON.
- Uma mensagem de sucesso aparece.
- O anúncio termina com a exibição do logotipo.

A tarefa não é adicionar um único som a todos esses eventos.

A tarefa é criar um conjunto de sons coerente, cada um com uma função, uma personalidade e um timing adequado.

Por exemplo:

Evento visual| Ideia sonora
Aparição do logotipo| Som curto e característico da marca
Aparição de um cartão| Pop suave com sensação de movimento
Pressionamento de um botão| Click ou Tap preciso
Ativação de Toggle| Tick ou Switch
Aparição de uma janela| Whoosh leve com Pop
Contador animado| Digital Ticks ou Data Blips
Sucesso da operação| Confirmation Tone
Transição entre cenas| Sweep ou Transition
Desaparecimento de um elemento| Reverse ou Soft Tail

Esses são apenas exemplos; não há uma regra que diga que todo botão precisa emitir um som.

1.2 O que torna um som bom?

Um bom som nessa área deve ser:

1. Claro: fácil de distinguir sem precisar aumentar muito o volume.
2. Adequado: reflete a natureza do movimento que vemos.
3. Coerente: pertence à mesma identidade sonora.
4. Curto quando necessário: não se sobrepõe à cena.
5. Com o timing correto: acontece no momento certo.
6. Não irritante: não se torna cansativo quando repetido.
7. Limpo: não contém ruído ou clipping não intencional.

As diretrizes de design de som da Apple destacam a importância de o som ser adequado à estética do produto, claro e não irritante, além de ser usado com moderação. Elas também apontam que o silêncio é uma parte importante do design, e não apenas a ausência de som.

---

2. Entendendo a relação entre imagem e som

Antes de criar qualquer som, você precisa entender o que está acontecendo visualmente.

2.1 O som não é decoração

O som desempenha diferentes funções:

Primeira função: Feedback

Informar ao espectador que um evento aconteceu.

Exemplo: um Click após o pressionamento de um botão.

Segunda função: Emphasis

Destacar um evento visual importante.

Exemplo: a aparição de um cartão principal é seguida por um Pop leve.

Terceira função: Movement

Dar ao movimento uma sensação de velocidade ou direção.

Exemplo: a transição de uma janela da esquerda para a direita é acompanhada por um Sweep curto.

Quarta função: Personality

Dar personalidade sonora ao produto.

Exemplo: um aplicativo financeiro pode usar sons limpos e precisos, enquanto um aplicativo criativo pode usar sons mais divertidos.

Quinta função: Hierarchy

Definir a importância dos elementos.

Não faz sentido que o som de aparição de um botão pequeno tenha a mesma importância que o som de aparição do logotipo da empresa.

2.2 Comece analisando o movimento

Ao assistir ao anúncio, pergunte:

- Qual elemento se moveu?
- Ele apareceu de repente ou gradualmente?
- Moveu-se rápido ou devagar?
- Parou de repente ou de forma gradual?
- Houve uma colisão ou um contato?
- O elemento é pesado ou leve?
- O movimento é principal ou secundário?
- Precisamos mesmo de um som?

Exemplo:

Um cartão aparece de baixo e para no meio da tela.

Análise:

1. Início do movimento: precisa de uma sensação de impulso.
2. Durante o movimento: pode precisar de um Whoosh suave.
3. No momento da parada: pode precisar de um Pop ou Tap leve.
4. Depois da parada: pode ser adicionado um Tail muito curto.

Não é necessário usar sempre as quatro camadas.

2.3 Sound Map

O mapa de som é uma tabela que associa os eventos visuais aos sons.

Exemplo:

Tempo| Evento| Som| Prioridade
00:00| Aparição do logotipo| Logo Sound| Alta
00:01| Aparição do título| Soft Pop| Média
00:02| Transição de tela| Whoosh| Média
00:03| Pressionamento de um botão| Click| Alta
00:04| Aparição do cartão| Pop + Tick| Média
00:06| Movimento dos números| Data Blips| Baixa
00:08| Mensagem de sucesso| Confirmation| Alta
00:10| Fim do anúncio| Logo Sound| Alta

Esse mapa evita a aleatoriedade e ajuda a distribuir os sons.

---

3. Fundamentos do som que você precisa entender

Você não precisa estudar engenharia de áudio acadêmica antes de começar, mas há conceitos básicos que afetam diretamente a qualidade do seu trabalho.

3.1 Frequency — frequência

Frequência é o número de oscilações da onda sonora por segundo, medido em Hertz ou Hz.

De forma simplificada:

- Frequência baixa: som grave.
- Frequência média: som mais nítido e presente.
- Frequência alta: som agudo ou brilhante.

Exemplos aproximados:

Faixa| Impressão comum
20–100 Hz| Muito grave
100–300 Hz| Corpo e preenchimento
300–2000 Hz| Parte importante da clareza de muitos sons
2000–6000 Hz| Detalhes e presença
6000–12000 Hz| Brilho e detalhes agudos
12000 Hz ou mais| Ar e detalhes agudos

Essas divisões são aproximadas e não são limites fixos para todos os sons.

Em efeitos de UI, as frequências médias e altas podem ser importantes para destacar os detalhes, enquanto as frequências baixas nem sempre são úteis, especialmente ao ouvir em alto-falantes pequenos de celular.

3.2 Amplitude — amplitude

A amplitude está relacionada à intensidade do sinal de áudio.

Quanto maior a amplitude, maior o nível do sinal, mas isso não significa necessariamente que o som ficou melhor.

Um som alto demais pode ser irritante ou causar Clipping.

3.3 Decibel — decibel

A unidade dB é usada para expressar os níveis de áudio ou suas variações.

Nos programas digitais, você verá com frequência dBFS, uma medida do nível do sinal em relação ao limite digital máximo.

- 0 dBFS é o limite máximo.
- Valores negativos indicam um nível mais baixo.
- Ultrapassar o limite digital causa Clipping.

3.4 Waveform — forma de onda

A onda é uma representação visual da variação do sinal de áudio ao longo do tempo.

Algumas formas básicas:

- Sine Wave: onda suave e simples.
- Square Wave: onda rica em harmônicos, que dá um caráter digital ou agudo.
- Sawtooth Wave: onda rica em harmônicos.
- Triangle Wave: semelhante à onda senoidal, mas com um conteúdo harmônico diferente.
- Noise: sinal não periódico que contém uma ampla gama de componentes de frequência.

Essas formas são importantes na geração de sons eletrônicos.

3.5 Envelope — envelope do som

O envelope descreve como o nível do som varia ao longo do tempo.

Um dos modelos mais conhecidos é o ADSR:

- Attack: tempo que o som leva para atingir o nível de pico.
- Decay: queda do pico até o nível de sustentação.
- Sustain: nível do som enquanto o evento continua.
- Release: tempo que o som leva para desaparecer depois que o evento termina.

Exemplo:

Um Click curto pode ter um Attack muito rápido e um Release curto.

Já o som de uma janela eletrônica pode ter um Attack rápido e um Release um pouco mais longo.

3.6 Transient — transiente

O Transient é a parte inicial e rápida do som, e muitas vezes ajuda a definir o momento em que ele acontece.

Por exemplo:

- O início de um clique.
- Uma batida leve.
- Uma pequena colisão.
- O começo do som de uma tecla.

Se o som for muito suave e não tiver um Transient nítido, pode parecer indefinido.

Se for agudo demais, pode se tornar irritante.

3.7 Timbre — timbre

É o que faz dois sons parecerem diferentes, mesmo quando têm aproximadamente a mesma frequência e o mesmo nível.

O som pode ser:

- Metálico.
- Vítreo.
- Plástico.
- Suave.
- Digital.
- Aéreo.
- Amadeirado.
- Mecânico.

Escolher o timbre é um dos elementos mais importantes da identidade sonora de um produto.

3.8 Pitch — altura sonora

Pitch é a percepção de um som como mais agudo ou mais grave.

Aumentar o Pitch pode deixar o som menor, mais leve ou mais agudo, enquanto reduzi-lo pode deixá-lo mais grave ou pesado.

Mas o efeito depende do material original e do método de processamento.

3.9 Duration — duração

A duração é um elemento fundamental da identidade de um efeito.

O mesmo som pode parecer:

- Rápido e direto quando é curto.
- Suave quando dura um pouco mais.
- Pesado quando tem uma cauda mais longa.
- Tenso quando aumenta gradualmente e depois é interrompido.

Não existe uma duração única para todos os efeitos.

---

4. Famílias de efeitos sonoros

Estas são as principais famílias de sons de que você precisará em anúncios de programas, aplicativos e motion graphics.

4.1 Click / Tap / Tick

Sons muito curtos que indicam interação ou contato.

Usos:

- Pressionar um botão.
- Clicar em um elemento.
- Ativar uma opção.
- Selecionar um elemento.
- Confirmar uma pequena escolha.

Características possíveis:

- Curta duração.
- Início nítido.
- Corpo sonoro pequeno.
- Cauda curta ou inexistente.

Diferença aproximada:

- Click: clique.
- Tap: toque mais suave.
- Tick: som preciso, semelhante ao movimento de um pequeno mecanismo.

4.2 Pop

Som curto que dá a sensação de algo aparecendo ou se expandindo.

Usos:

- Aparição de um cartão.
- Aparição de uma janela.
- Saída de um elemento de um botão.
- Aparição de uma notificação.
- Movimento de um elemento até sua posição.

O Pop pode ser:

- Suave.
- Plástico.
- Digital.
- Aéreo.
- Um pouco grave.

4.3 Confirmation Sounds

Sons que confirmam o sucesso ou a conclusão de um evento.

Usos:

- Sucesso de uma operação.
- Salvamento de um arquivo.
- Conclusão de um upload.
- Ativação de uma configuração.
- Login bem-sucedido.

O som pode ser uma nota única ou duas notas curtas.

O importante é que seja claro e diferente dos sons comuns de navegação.

4.4 Whoosh / Sweep

Sons de movimento e transição.

Usos:

- Transição de cena.
- Movimento de um cartão.
- Entrada de um elemento pela lateral da tela.
- Saída de um elemento.
- Movimento de câmera.
- Movimento rápido de um título.

O som pode ser:

- Air Whoosh.
- Digital Sweep.
- Soft Sweep.
- Reverse Sweep.
- Short Transition.

4.5 Mechanical / Detent / Latch

Sons que dão a sensação de um mecanismo mecânico.

Usos:

- Toggle.
- Slider.
- Switch.
- Fixação de um cartão.
- Travamento ou abertura de um elemento.
- Movimento de uma interface com aparência tecnológica.

Podem ser criados a partir de sons gravados ou de camadas sintetizadas.

4.6 Digital Blips

Sons eletrônicos curtos.

Usos:

- Mudança dos números.
- Dados.
- Estatísticas.
- Exibição de informações.
- Interfaces de inteligência artificial.
- Carregamento.
- Movimento de indicadores.

Podem ser uma nota curta ou uma sequência de notas.

4.7 Data / Count-up

Sons que acompanham a mudança dos números.

Exemplo:

Um contador passa de 0 a 1000.

Você pode usar uma série de Ticks ou Blips cuja velocidade ou altura muda durante o movimento.

Não faça necessariamente cada número emitir um som; isso pode virar ruído.

4.8 Air / Texture

Camadas sonoras leves que acrescentam uma sensação de movimento ou espaço.

Por exemplo:

- Air.
- Soft Hiss.
- Subtle Noise.
- Texture.
- Light Rumble.

Use com muito cuidado, geralmente em nível baixo.

4.9 Reverse Sounds

Sons que parecem puxar o movimento em direção a um momento específico.

Às vezes são usados antes de:

- Aparição de um logotipo.
- Transição importante.
- Revelação de um elemento.
- Colisão visual.
- Início de uma cena.

Podem ser produzidos invertendo outro som ou gerados a partir de Noise e Volume Envelope.

4.10 Logo Stings

Som curto que representa a marca.

Não é apenas um impacto sonoro forte, mas uma assinatura sonora reconhecível.

Pode ser composto de:

- Uma nota.
- Pop.
- Digital Blip.
- Camada aérea.
- Movimento curto de frequência.

---

5. Métodos de criação de som

Há quatro métodos principais que você deve aprender.

5.1 Synthesis — síntese

Criar um som eletrônico do zero usando geradores de som.

Indicado para:

- Clicks.
- Blips.
- Tones.
- Digital Pops.
- Sweeps.
- Rises.
- Alguns sons de movimento.

5.2 Foley — gravação realista

Gravar objetos reais e depois modificá-los.

Por exemplo:

- Pressionar botões.
- Tocar em plástico.
- Abrir uma embalagem.
- Mexer em papel.
- Colidir com um objeto leve.
- Tocar em vidro.
- Mover uma chave.

Uma gravação de algo comum pode parecer inadequada no início, mas, depois de cortada, modificada e processada, pode se tornar um excelente efeito digital.

5.3 Sampling — uso de amostras

Usar uma gravação existente e depois modificá-la.

A fonte pode ser:

- Uma biblioteca gratuita.
- Sua gravação pessoal.
- Uma amostra licenciada.
- Um som gerado anteriormente.

5.4 Layering — combinação de camadas

Combinar mais de um som para criar um novo.

Por exemplo:

Click + Plastic Tap + Digital Tone = UI Click composto.

Esse método é muito importante porque permite criar um som personalizado em vez de usar um arquivo pronto como está.

---

6. Criação de som por síntese eletrônica Synthesis

Esta etapa vai ensinar você a criar sons mesmo quando não tem nenhum arquivo de áudio pronto.

6.1 Ferramentas básicas

Você pode usar o Audacity para gerar:

- Tone.
- Noise.
- Chirp.
- Silence.
- Rhythm.
- Pluck.
- Alguns tipos de efeitos adicionais por meio de Plugins.

Consulte a lista oficial de geradores do Audacity:

https://www.audacityteam.org/manual/generators/

6.2 Criação de Digital Blip

Objetivo: uma nota digital curta.

Método:

1. Abra o Audacity.
2. Crie um novo projeto.
3. Abra Generate e depois Tone.
4. Escolha Sine para começar.
5. Defina uma frequência adequada.
6. Defina uma duração curta.
7. Gere o som.
8. Corte o início e o fim, se necessário.
9. Use um Fade Out curto.
10. Experimente alterar a frequência até chegar ao caráter desejado.

Você também pode usar Square ou Triangle, mas eles podem soar mais agudos.

Não trate um único valor de frequência como uma receita fixa; o ouvido é quem decide.

6.3 Criação de Click eletrônico

Objetivo: um som de clique digital.

Método simplificado:

1. Gere um Noise muito curto.
2. Reduza sua duração.
3. Faça com que o início seja rápido.
4. Use um Fade Out rápido.
5. Experimente um High-pass Filter para remover a parte grave indesejada.
6. Adicione uma nota muito curta se quiser um caráter digital.
7. Reduza o nível para que não fique agudo demais.

O resultado depende da duração, do espectro e do formato do envelope.

6.4 Criação de Pop

Você pode começar com duas camadas:

Camada 1: Body

- Nota curta grave ou média.
- Dá corpo ao som.

Camada 2: Transient

- Click ou Noise curto.
- Dá clareza ao momento da aparição.

Em seguida:

1. Faça a camada aguda começar primeiro.
2. Coloque o corpo logo depois ou junto dela.
3. Corte a cauda
https://www.audacityteam.org/ https://www.reaper.fm/ https://www.blackmagicdesign.com/products/davinciresolve https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://kenney.nl/ https://freesound.org/ https://pixabay.com/sound-effects/ https://developer.apple.com/videos/play/wwdc2017/803/ https://www.acoustics.asn.au/conference_proceedings/AAS2025/papers/p125.pdf https://onlinelibrary.wiley.com/doi/10.1155/hbe2/5925146 https://pub.dega-akustik.de/ICA2019/data/articles/000354.pdf https://m2.material.io/design/sound/about-sound.html https://design.samsung.com/global/contents/one-ui/download/oneui_design_guide_eng.pdf https://www.audacityteam.org/manual/generators/ https://www.audacityteam.org/manual/menu-bar/generate/ https://www.audacityteam.org/manual/effects/noise-removal-and-repair/noise-reduction/ https://support.audacityteam.org/audio-editing/reducing-dynamic-range-compressor-limiter https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://freesound.org/ https://freesound.org/help/faq/ https://pixabay.com/sound-effects/