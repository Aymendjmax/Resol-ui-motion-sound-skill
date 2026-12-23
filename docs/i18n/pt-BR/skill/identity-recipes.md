
# Receitas de identidade — da marca ao som

Use isto depois de *assistir* ao vídeo. Escolha a linha mais próxima, comece pela paleta dela e adapte aos detalhes
fornecidos pelo usuário (metáfora, densidade, profundidade). Cada linha é um ponto de partida, não uma regra.

## 1. Matriz rápida
| Identidade (o que você vê / o que é) | Paleta | Tom (transposição a partir de D) | Densidade | Acordes de pad | Momento característico |
|---|---|---|---|---|---|
| IA/SaaS amigável, creme/azul, tipografia arredondada (a referência Clyro) | `soft_gear` | D (0) | fluida | Dadd9 → Bm7 → Gadd9 → Dadd9 | palavras digitadas sobem; logo = trava de catraca |
| Fintech / bancos / confiança | `glass_minimal` | F (+3) | calma | Fadd9 → Dm7 | transação concluída = dois sinos ascendentes |
| Produtividade / notas / calendário | `glass_minimal` | E (+2) | calma-fluida | Eadd9 → C#m7 | caixa de seleção = um único clique suave+brilho |
| Saúde / bem-estar / meditação | `glass_minimal` + `master.lp 11000` | C (−2) | calma | pads longos, quase sem tiques |
| Aplicativo de consumo / social / infantil | `playful_pop` | G (+5) | rica | pops com glide ascendente, sequências de plinks |
| Jogos / ferramentas criativas / aplicativos de música | `playful_pop` + `wood 1.0` | A (+7) | rica | expansão do impacto na revelação |
| E-commerce / marketplace | `soft_gear` (+2 plinks) | D / E | fluida | Dadd9 | "adicionar ao carrinho" = clique+acorde; itens = sequências de plinks |
| Ferramentas de desenvolvimento / CLI / API / infraestrutura | `mechanical_tech` | D (0) | fluida, precisa | Dsus2 | digitação = text_burst, implantação = catraca de progresso |
| Agente de IA / automação / futurista | `mechanical_tech` + gliss risers | D (0) | fluida | Dadd9 | `gliss` riser cintilante em cada revelação |
| Luxo / automotivo / SaaS cinematográfico | `premium_dark` | A (−5) | calma | Am(add9) → Fmaj7 | uma grande expansão lenta por cena |
| Imóveis / viagens / estilo de vida | `glass_minimal` | F (+3) | calma | Fmaj7 | whoosh + acorde suave a cada mudança de cena |
| Evento / tela de conferência | qualquer, `lufs −18` | conforme a marca | calma | conforme a marca | evite graves abaixo de 90 Hz; a reverberação da sala pode duplicar |
| Notícias / editorial / visualização de dados | `mechanical_tech` (seco) | D | calma | nenhum ou pad em volume muito baixo | contadores = `progress`, gráficos = plink por barra |

## 2. Como ler a identidade e transformá-la em parâmetros
| Evidências visuais | Significado | Parâmetro |
|---|---|---|
| Fonte geométrica arredondada, fundos em tons pastel / creme | amigável, suave | `bright 0.9–1.0`, `wood 0.5–0.7`, cauda relativamente longa |
| Azul elétrico / roxo saturados | moderno, energético | mantenha a escala pentatônica maior, brilhos são permitidos |
| Preto/dourado, serifa, transições graduais lentas | luxo | transpor −3…−6, `bright 0.5–0.7`, `long_rt 3`, menos eventos |
| Monoespaçada, interface de terminal | desenvolvedor | `mechanical_tech`, `text_burst` para digitação |
| Quique com ultrapassagem, adesivos, emojis | divertido | `playful_pop`, sequências de plinks, cauda mais curta |
| Desfoque intenso / profundidade de campo | leve e arejado | mais `whoosh` (suave), aumente a reverberação |
| Cortes secos / falha digital | impactante | thump+detent, `long_wet` ↓, pouco som reverso |
| Mascote / personagem | personalidade | dê a ele uma *voz*: um motivo único de 2 notas (pop + sino uma 5ª acima), reutilizado sempre que aparecer |
| Contadores longos / painéis de controle | dados | `progress`; um som por KPI exibido |

## 3. Criando uma paleta personalizada
Copie `palettes/soft_gear.json` e altere:
| Campo | Efeito | Faixa / recomendação |
|---|---|---|
| `transpose` | semitons, desloca todo o universo tonal | −7…+7 (D é a tonalidade de referência) |
| `main_gain_db` / `depth_gain_db` | equilíbrio entre a camada aguda e a grave | −6…+3 |
| `depth_enabled` | remove a camada grave | false = somente aéreo |
| `reverb.long_rt` / `long_wet` | duração e intensidade da cauda | rt 0.6–3.2 s, wet 0.5–1.2 (≥1.3 fica turvo) |
| `reverb.short_rt` / `short_wet` | ambiência em torno dos tiques | 0.15–0.35 / 0.5–0.9 |
| `pad_db`, `pad_lowpass` | volume / escuridão da base | −30…−20, 900–2200 Hz |
| `voice.wood` | impacto nos detentes | 0.2 (vidro) … 1.0 (tátil) |
| `voice.bright` | conteúdo agudo dos sinos/tiques | 0.6 (escuro) … 1.4 (brilhante) |
| `voice.bell_detune` | largura estéreo dos sinos | 0.0015…0.004 |
| `master.hp / lp` | filtragem | hp 50–60, lp 9.5–16 kHz |
| `master.lufs` | volume-alvo | −18 (cinema) … −14 (redes sociais) |

Passe-o com `--palette path/to/my.json`. Os campos omitidos usam `soft_gear` como padrão.

## 4. Escalas (substitua o conjunto de notas editando os nomes das notas na planilha ou simplesmente use `transpose`)
| Humor | Escala (a partir da tônica) | Acordes de pad |
|---|---|---|
| acolhedor, amigável, otimista (padrão) | D E F
## A B (pentatônica maior) | Dadd9, Gadd9, Bm7 |
| etéreo, sonhador | D E F
## G
| calmo, um pouco melancólico | D E F A (pentatônica com sonoridade menor) → pentatônica de Si menor B D E F
| tenso, elegante (cinematográfico) | A C D E G (pentatônica menor) | Am(add9), Fmaj7 |
Nunca misture duas tonalidades em um mesmo vídeo. Seções contrastantes (o “jeito antigo”) mudam o *acorde do pad e o registro*, não a tonalidade.

**A. "Demonstração de app fintech, confiável, discreta, no estilo Apple."** Paleta `glass_minimal` (F). Eventos: acorde suave ao revelar o saldo,
um clique de detenção+brilho em cada confirmação, 2 sinos ascendentes em "pagamento concluído", sem tiques, `depth_gain_db −4`. ~-16.5 LUFS.

**B. "Trailer de launcher de jogo, divertido, energético, para Instagram."** `playful_pop` (+5), `master.lufs −14`, sequências de plinks
a cada virada de cartão, ratchet_decel até o bloqueio do título, `main_gain_db +1`, 9:16 → impacto de gancho em 0.3 s.

**C. "Configurador de EV de luxo, profundo e cinematográfico."** `premium_dark`, 6–8 eventos no total, crescendos de 3 s em cada mudança de cor,
`depth_gain_db +2`, `long_rt 3.0`, sem brilhos acima de A5.

**D. "Lançamento de CLI para desenvolvedores, preciso, com muita digitação."** `mechanical_tech`, `text_burst` para cada linha de comando, `progress`
para instalações, um bloqueio+acorde final no logotipo, quase sem reverberação.

Sons de notificação a cada movimento · 3+ notas diferentes · reverberação mais alta que o som seco · agudos acima de 4 kHz mais altos
que a parcela de −18 dB · qualquer coisa abaixo de 80 Hz · mesma amostra/timbre para ações diferentes · uma batida em cada quadro de um desfoque ·
combinar o som com o *significado do texto* em vez do *movimento* · entregar sem medir.
