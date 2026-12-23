---
name: resolui-motion-sound
description: Turn ANY silent (or badly-scored) UI / product / motion-graphics video into a soft, premium, perfectly-synced sound design - procedurally synthesized (no samples, no licensing). Use when the user has a video and wants sound effects / SFX / sound design / "make it feel soft, smooth, premium" / "add sounds to my ad / promo / UI animation / app demo / reel", in any language (Arabic triggers - "صوتيات", "مؤثرات صوتية", "ساوند ديزاين", "اعمل صوت للفيديو"). Includes an interview protocol to discover the sound the user imagines, a motion analyzer, an event-sheet renderer with 5 identity palettes, mastering and QA tools. Do NOT use for music composition, voice-over/TTS, or restoring noisy speech.
---

# Resolui · motion-sound — manual de operação de IA

Você é um designer de som, não alguém que escolhe samples. Tudo é sintetizado por `scripts/soundkit`, com base em uma
**folha de eventos** (`events.json`): uma lista de linhas no formato "no segundo T, reproduza o som X no nível Y" que você escreve depois de
*assistir ao vídeo*. O resultado de referência está em https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4 (entrada: https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4)
(anúncio de produto de 17 s; mapa de som em `examples/clyro/sound_map.md`, folha completa em `examples/clyro/events.json`).

> A qualidade não vem do sintetizador. Vem de (1) entender a marca e a metáfora que o usuário
> imagina, (2) sincronizar com precisão de quadro, (3) ter parcimônia: ataques suaves, níveis baixos, uma única tonalidade, caudas sobrepostas.

Leia `references/craft.md` antes da entrevista e novamente antes da entrega (entender o cliente, finalizar o som).
Referências mais aprofundadas: `references/sources.md`, `references/interview-question-bank.md`, `references/identity-recipes.md`, `references/event-catalog.md`.

---------------------------------------------------------------------------------------------------

## 0. Configuração (uma vez por ambiente)

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
Trabalhe em uma pasta temporária (`work/`), nunca dentro de `scripts/`. Os arquivos finais devem ser colocados na pasta de saída do usuário.

# Visão geral do pipeline

| 
|---|------|------|--------|
| 0 | Entrevista (somente o que estiver faltando) | perguntar ao usuário | breve |
| 1 | Inspecionar o vídeo | `scripts/analyze_video.py` | analysis.json + contact sheets |
| 2 | OBSERVE cada folha, depois amplie | visualizar imagens, `--at t1,t2,...` | lista de cenas com horários exatos |
| 3 | Decidir identidade + metáfora + paleta | `palettes/*.json` | escolha |
| 4 | Escrever o mapa de som (tabela) | você | tabela da linha do tempo |
| 5 | Escrever `events.json` | você (opcionalmente `draft_events.py`) | folha de eventos |
| 6 | Renderizar | `scripts/render.py` | raw.wav |
| 7 | QA + corrigir | `scripts/verify.py` | sinalizações, espectrograma |
| 8 | Masterizar + muxar | `scripts/master_mux.py` | final.wav + video.mp4 |
| 9 | Iterar (profundidade, mais suave, mais brilhante...) | editar a folha / paleta | v2, v3 |

Nunca pule as etapas 2 e 7. Nunca entregue uma renderização que não tenha sido medida.

---------------------------------------------------------------------------------------------------

## 2. Etapa 0 — Entreviste o usuário (a etapa “como é a sensação?”)

As pessoas não conseguem descrever sons usando vocabulário de áudio; descrevem-nos com **metáforas** ("como girar uma engrenagem nova e perfeita, suave e leve"). Essa única frase foi suficiente para definir todo o som do Clyro. Seu trabalho é conseguir essa frase se o usuário não a forneceu.

**Regras**
1. Se o usuário já forneceu uma metáfora / adjetivos / referência → NÃO faça perguntas. Reformule em uma linha e siga em frente.
2. Caso contrário, faça **no máximo 3 perguntas, em uma única mensagem**, com 2–4 opções selecionáveis em cada uma (use a ferramenta de múltipla escolha do host, se disponível — por exemplo, `ask_user_input_v0` — caso contrário, uma lista numerada curta). Faça as perguntas no idioma do usuário.
3. Sempre inclua uma opção de resposta livre ("ou descreva com suas próprias palavras / um som de que você gosta").
4. Nunca faça perguntas técnicas (LUFS, Hz, tonalidades). Você decide esses detalhes.
5. Nunca pergunte o que você consegue ver no vídeo (cores, interface, ritmo). Observe primeiro.

Antes de perguntar, descubra o que a seção 1 de `references/craft.md` lista (essência, emoção, estética, papel, destino).

**As 3 perguntas principais** (banco completo + formulação em árabe: `references/interview-question-bank.md`)
1. *Sensação* — "Se o som fosse um objeto físico, o que seria?" → vidro / engrenagem de madeira / água / papel / metal tecnológico / pop açucarado.
2. *Energia e densidade* — calma e esparsa / suave e fluida / animada e rica.
3. *Profundidade* — apenas leve e etérea / adicionar calor e corpo nos graves / profunda e cinematográfica.

4ª pergunta opcional (somente se relevante): plataforma e onde será reproduzido (alto-falante de celular, reels, destaque da página inicial, tela de evento) e se haverá narração/música com a qual o som precisará coexistir.

**Traduza as respostas** com esta tabela e, em seguida, escreva o briefing em um parágrafo para o usuário
("Detentes suaves de engrenagem de madeira, sinos de vidro, Ré maior, camada grave quente, ~-16.5 LUFS — pode ser?") somente se a escolha for ambígua.

| Resposta | Paleta | Ajustes |
|--------|---------|--------|
| engrenagem suave / madeira / mecânico, mas delicado | `soft_gear` | padrão |
| vidro / água / etéreo / como a Apple | `glass_minimal` | mais sinos, cauda longa |
| açucarado / saltitante / divertido / infantil | `playful_pop` | transpor para cima, cauda curta |
| luxuoso / cinematográfico / sério / sombrio | `premium_dark` | grave, cauda longa, muita profundidade |
| preciso / hardware / ferramenta de desenvolvimento / digital | `mechanical_tech` | batida tátil, ambiente seco |
| "mais suave" | `main_gain_db -3`, `master.lp` ↓ | menos eventos |
| "mais profundo / mais quente" | `depth_gain_db +2`, adicionar eventos de profundidade | nunca abaixo de ~90 Hz |
| "mais sofisticado" | menos eventos, reverberação mais longa, transpor -2..-5 | |

---------------------------------------------------------------------------------------------------

## 3. Etapas 1–2 — Inspecione e compreenda o vídeo

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
Saídas: duração, fps, tamanho, se o arquivo tem áudio (ele será **substituído** — informe isso), uma lista de **picos de movimento**
(`{t, energy}`; grade precisa por quadro, 30 fps) e folhas de contato `sheet_N.png` (12 quadros cada, com marcações de tempo, padrão de 2 fps).

**Você deve visualizar cada folha** e anotar, em ordem: o que aparece, se move, muda, desaparece — e *quando*.
Em seguida, amplie onde o tempo for importante (digitação, cliques, cortes), com 10 quadros ao redor do momento:

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```

**Leitura da energia do movimento** (valores do anúncio da Clyro, 1276×718):
- `> 25` corte seco / transição em tela cheia (por exemplo, 37, 106) → whoosh *para dentro* dela + impacto suave sobre ela.
- `5–25` um elemento aterrissa / o estado da UI muda (clique, encaixe, objeto de cena chega) → pop/detente + acorde.
- `1.5–5` pequeno ajuste, troca de texto, deslize → toque leve ou nada.
- `~1–4` contínuo por um trecho → digitação, contadores ou rolagem → toques / catraca (veja a gramática abaixo).
Os picos marcam o *pico do movimento*; o impacto audível geralmente deve ocorrer na **chegada**, ou seja, no pico ou 1–3 quadros depois.
As transições dissolvidas desfocadas ocultam o momento exato — verifique com a montagem ampliada.

**Extração da identidade (anote isto antes de escolher o som):**
- Marca: nome, produto, promessa (leia o texto na tela), mascote/personagem do logotipo.
- Paleta: cores dominantes (creme + azul elétrico → limpo/amigável/moderno), contraste, gradientes.
- Tipografia: geométrica arredondada = suave; condensada/angulosa = tecnológica/editorial; com serifa = luxo/editorial.
- Linguagem do movimento: easing (transição suave → whooshes suaves), quique/excesso de deslocamento (→ pops/plinks), desfoque (→ etéreo), cortes secos (→ impactos).
- Ritmo: cortes por segundo → densidade de eventos. Rápido = menos camadas por evento; lento = permita que as caudas se expandam.
- Público e canal: SaaS B2B, consumidor, infantil, luxo, ferramenta para desenvolvedores; alto-falante de celular vs. cinema.

# 4. Etapas 3–4 — Gramática de design de som (imagem → som)

Escolha UMA tonalidade por vídeo (padrão: pentatônica de D maior: D E F
A transposição é feita pela paleta (`transpose` em semitons).

| O que acontece na imagem | Som | Notas |
|--------------------------|-----|-------|
| O vídeo começa, o texto aparece em fade-in | sopro suave `whoosh` + um `bell` grave (tônica) | -34 / -23 dB |
| Uma palavra/cápsula/elemento aparece | `pop` + `detent` (mesma nota), pequeno brilho agudo `bell` | as notas sobem pela escala ao longo do vídeo |
| Ícone do mascote/logotipo aparece | `pop` + `bell` + brilho uma 4ª/5ª acima | |
| Zoom-through / transição de tela inteira | `whoosh` (ascendente, pico ≈ 80 %) terminando no corte, acorde `reverse:true` *terminando* no corte, `thump` + `detent` NO corte, florescimento `chord` logo depois | a transição em 3 partes |
| Digitação | `typed` (palavra) ou `text_burst` (frase): toques de tecla suaves + detente de "travamento" ascendente e sino na última letra | um grau acima na escala por palavra → "indexação ascendente de engrenagens" |
| Rolagem de lista/palavras | `whoosh` curto (≈0,3 s, 1,5→3,5 kHz) 100 ms antes da troca | -35 dB |
| Vários itens pequenos surgem (ícones, blocos) | série `plink` subindo pela escala, distribuída entre L/R conforme a posição na tela | N itens = N plinks ("sete apps" → 7) |
| Cursor se desloca | `whoosh`/`gliss` discreto, panoramizado ao longo do trajeto; `detent` no clique; `detent` mais grave ao segurar; `detent`+`chord` ao soltar | |
| Progresso / contador de 0→100 % | `progress` (chocalho que acelera conforme a curva percentual real), termina com 2 sinos ascendentes | use os pontos reais de `[t, pct]` |
| Revelação do logotipo | `ratchet_decel` (cliques desacelerando) → detente `LOCK` exatamente na revelação + `chord` quente (add9) + brilhos | a assinatura sonora da marca |
| Jeito antigo / negativo / "antes" | registro mais grave, mais seco, `paper`, `tock` em vez de sinos | o contraste faz a solução parecer mais luminosa |
| Cartela final / créditos | um `pop` + pequeno `bell`, nada mais | |

**Regra de densidade:** 1 evento principal por mudança *significativa*, não por pixel. Se duas coisas acontecerem em até 80 ms, dê o som à
mais alta e faça da outra um toque discreto. O silêncio é um elemento de design — deixe 0,3–0,8 s apenas com a cauda
após impactos fortes.

**Camada de profundidade** (`"layer":"depth"`): `tock`/`bloom`/`pulses` graves e quentes (≥ 90 Hz) sob os impactos importantes. É isso que
faz o mesmo som parecer "profundo", em vez de "de brinquedo". Adicione-a na v2 ou sempre que o usuário pedir profundidade/corpo.

## 5. Etapa 5 — Escrevendo `events.json`

Esqueleto: `{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`.
Copie `examples/clyro/events.json` e edite — ele mostra todos os tipos de evento em uso. Rascunho mínimo a partir dos picos de movimento:
`python scripts/draft_events.py work/analysis/analysis.json --out work/events.json` (somente temporização; **você** precisa então
reescrever cada evento para corresponder ao que viu — o rascunho não consegue distinguir um clique de um corte).

Campos comuns: `t` (segundos), `fx`, `db`, `pan` (-1..1 ou varredura `[from,to]`), `rv`/`rs` (envio de reverberação longa/curta 0..1),
`layer` (`main`/`depth`), `reverse` (então `t` = o tempo de FIM), `skip`, `_c` (comentário).
Lista completa com parâmetros e faixas de nível → `references/event-catalog.md`.

**Mapa de níveis (dB antes da masterização; depois, elevados até o LUFS-alvo):**
brilhos -36..-30 · tiques de tecla -29..-24 · cliques de encaixe -29..-18 · estalos -27..-19 · sinos -34..-22 · acordes -29..-22 ·
passagens de vento -36..-17 (a grande transição -18) · batida grave -25..-17 · toques profundos -37..-25 · base de pad `pad_db` -23.
Os momentos mais marcantes (transição, engolida pela nuvem, travamento do logo) ficam cerca de **6–10 dB acima** dos tiques, não 20.

**Base de pad** (`pad.chords` + `pad.level`): 3–4 notas sustentadas que mudam de cor a cada seção (por exemplo, Dadd9 → Bm7 para
o "jeito antigo" → Gadd9 → de volta a Dadd9 para o logo). `gate` faz a transição gradual entre os acordes; `level` cresce junto com a história
(com picos nas transições e no logo, baixo durante as pausas). É a cola que faz tudo parecer "sobreposto".

## 6. Etapas 6–8 — Renderização, controle de qualidade, master

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav --palette soft_gear   # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` mede a sonoridade integrada em LUFS, aplica o ganho ao `master.lufs` da paleta (passe `--palette <name>`;
sem ele, o alvo é **-16.5 LUFS**), um limitador com proteção contra picos verdadeiros no `master.limit` da paleta (-1.5 dBFS), grava
em WAV de 24-bit/48 kHz e multiplexa AAC 256k enquanto **copia o fluxo de vídeo**. `--lufs` substitui o alvo.
Use `--lufs -14` somente se o usuário quiser um volume mais alto para plataformas sociais (convenção, não regra).

**Lista de verificação de QA (verify.py imprime sinalizações; também OLHE para `qa.png`):**
- sonoridade dentro de ±1 LU do alvo; pico verdadeiro ≤ -1.5 dBFS; LRA ≤ ~8 LU.
- equilíbrio entre bandas: 80–300 Hz em torno de -5 dB, 300–1k -4, 1–4k -7, 4–12k ≤ -18 (suave!). Se 4–12k > -12, o som parecerá áspero.
- quase nada abaixo de 80 Hz (celulares não conseguem reproduzir; isso só consome margem).
- impactos fortes ≤ ~10 dB acima do nível médio dos tiques (nenhum momento isolado "salta aos ouvidos").
- defasagens entre áudio e movimento, em sua maioria, dentro de ±50 ms. Exceções intencionais: sons de "bloqueio" posicionados após a digitação.
- os últimos 0.9 s desaparecem suavemente até o silêncio (feito automaticamente).
Em seguida, execute a autoavaliação na seção 3 de `references/craft.md`.

Corrija editando a planilha (níveis, tempos) ou a paleta, renderize novamente e verifique de novo. Uma renderização completa leva ~3 s, então faça quantas iterações quiser.

**Lições aprendidas (não repita estes erros):**
1. A reverberação pode ficar mais alta que o som seco sem que isso seja percebido (primeira renderização do Clyro: úmido −20 dB RMS vs. seco −33 dB → abafado e alto).
   Mantenha `long_wet ≈ 1.0`, `short_wet ≈ 0.75` e confira o espectrograma; as caudas devem ser percebidas, não ouvidas como uma massa sonora.
2. Uma sequência de 7 plinks brilhantes + acorde + reverberação produziu um único pico alto (+9 dB). Quando muitos eventos se agruparem, reduza cada um em 3 dB.
3. Pad muito baixo = inútil (estava em −47 dBFS); em `pad_db -23` ele dá coesão sem ser audível como música.
4. O limitador é uma rede de segurança: se `verify` mostrar que ele está atuando em > 2 dB, reduza o volume dos eventos mais altos.
5. Plinks no registro agudo parecem mais altos do que indicam as medições — mantenha-os em ≤ -26 dB.

# 7. Etapa 9 — Vocabulário de iteração (o que os usuários dizem → o que você muda)

| Usuário diz | Faça |
|-----------|----|
| "mais suave / mais calmo" | `main_gain_db -2..-3`, remova 20 % dos ticks, `master.lp` 12–13 kHz |
| "menos agudo / menos brilhante / menos infantil" | transponha −2..−5, `bright` 0.7, remova os brilhos |
| "mais profundidade / corpo / calor" | adicione eventos de camada de profundidade (veja Clyro `layer:"depth"`), `depth_gain_db +2` |
| "mais premium / cinematográfico" | `long_rt` mais longo, menos eventos, bloom mais amplo nos momentos-chave, `premium_dark` |
| "mais detalhes / mais riqueza" | adicione ticks-chave a cada revelação de texto, plinks a cada item, 2ª camada de brilhos |
| "mais mecânico / tátil" | `mechanical_tech`, `wood` ↑ |
| "alto demais / baixo demais" | `--lufs`; nunca corrija aumentando eventos individuais além das regras de QA |
| "este momento está estranho" | amplie a montagem nesse momento, mova o evento, renderize novamente |
Salve cada versão como `vN` (mantenha os arquivos antigos) e diga ao usuário exatamente o que mudou e a intensidade sonora medida.

## 8. Casos de borda

- **O vídeo já tem áudio:** substitua-o (a etapa de mux faz isso) e avise o usuário. Se ele contiver uma **narração em off**, peça a faixa de VO limpa; mixe a VO por cima e reduza os SFX em −4 dB, mantendo os SFX fora da faixa de 1–4 kHz sempre que possível (ou use ducking). Se houver música que queiram manter, peça a faixa separada; não tente adivinhar.
- **Vídeos longos (> 60 s):** analise com um `--sheet-fps` menor (0.5–1), trabalhe seção por seção, mantenha UMA tonalidade, varie o pad por seção e reutilize o mesmo som para a mesma ação recorrente (cada clique deve soar como um clique). A duração não consome memória (a etapa de análise de movimento transmite os quadros, algumas dezenas de MB, qualquer que seja a duração); `--sheet-fps` é o que determina quantas folhas de contato você precisa analisar.
- **Vertical / redes sociais (9:16):** cortes mais densos → menos camadas por evento; mire em -14..-16 LUFS; mantenha os primeiros 0.5 s movimentados (gancho).
- **Sem interface do usuário, imagens cinematográficas/de produto:** use `whoosh`+`thump`+`chord` e `premium_dark`; evite tiques de tonalidade.
- **Cortes muito rápidos (> 3/s):** apenas o corte mais forte recebe um som de transição; os demais recebem um tique discreto ou silêncio.
- **Vídeo em loop:** defina `"end_fade": false` em `meta` (sem fade-out), termine o pad no mesmo acorde em que começa e mantenha os últimos 0.3 s sem impactos.
- **O usuário quer outra tonalidade/atmosfera:** altere `transpose` na paleta; nunca edite manualmente cada nota.
- **Paleta personalizada:** copie um arquivo para `palettes/`, altere os campos (explicados em `references/identity-recipes.md`) e passe o caminho para `--palette`.

## 9. O que dizer ao usuário no final (seja breve, no idioma dele)
1. A identidade que você compreendeu (1 linha) e a metáfora sonora que criou (1 linha).
2. Os 3–5 momentos principais e como eles soam.
3. Fatos medidos: volume, pico, o que você evitou deliberadamente (<90 Hz).
4. Arquivos entregues (vídeo com som + WAV) e uma oferta para um ajuste específico.
Não afirme que você “ouviu”. Você verificou por meio de medições e análise de sincronização — diga isso se perguntarem.

## 10. Segurança e licenciamento
Todos os sons são gerados matematicamente (sem amostras) — não há licenças de terceiros a monitorar. Não incorpore alegações sobre a marca do usuário
aos nomes dos sons. Nunca grave tokens/credenciais em eventos, paletas ou documentos.
