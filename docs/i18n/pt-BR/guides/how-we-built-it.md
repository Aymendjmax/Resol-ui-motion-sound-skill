<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="300">
</picture>

# Como o exemplo foi feito

**De um guia teórico de 63 KB e um anúncio silencioso de 17 segundos a uma habilidade de IA reutilizável — um resumo da sessão de trabalho real.**

[← Voltar ao README](../README.md) · [العربية](../../ar/guides/how-we-built-it.md)
</div>

---

## O resultado em números

| | |
|---|---|
| Fonte | 17.48 s · 1276×718 · anúncio de produto a 30 fps, sem áudio útil ([`source_silent.mp4`](../../../../examples/clyro/source_silent.mp4)) |
| Resultado | [`result_v2_with_sound.mp4`](../../../../examples/clyro/result_v2_with_sound.mp4) — fluxo de vídeo copiado sem alterações, novo áudio |
| Eventos | 110 eventos sonoros (≈ 75 na camada principal + 35 na camada de profundidade), uma nota tonal, uma cama sonora |
| Loudness | −16.5 LUFS integrado · LRA ≈ 6 LU · pico verdadeiro −1.7 dBFS |
| Sincronização | os transientes de áudio ocorrem dentro de ±50 ms dos picos de movimento medidos (os sons de travamento após a digitação são intencionalmente posteriores) |
| Tempo de renderização | ≈ 3 segundos em uma CPU de laptop |

## A jornada em sete etapas

### 1 · Comece pela teoria, não pelas predefinições
A sessão começou com um longo guia de design de som ([`sound-design-guide-ar.md`](sound-design-guide-ar.md))
e uma instrução: *entenda a ideia e depois pesquise mais sobre o que este guia ensina.* A pesquisa adicional trouxe
três elementos que moldaram todo o trabalho posterior: os princípios de **"criar o som a partir do movimento"** da palestra *Designing Sound* da Apple
(esparsos, suaves e vinculados à interação), **sincronização de áudio baseada em quadros**, como é feita no Remotion, e **práticas de loudness** para
vídeos curtos (−14…−16 LUFS, pico verdadeiro ≤ −1 dBFS; uma convenção, não uma regra).

### 2 · Entenda a metáfora, não as especificações
O usuário não descreveu frequências. Em essência, disse: *entenda primeiro a marca e, depois, crie sons bem suaves e confortáveis, no estilo de 2026 — fluidos, sobrepostos, “como se você estivesse girando uma engrenagem nova, mecanicamente perfeita, com um som leve e suave”.*
Essa única frase se tornou o briefing de design e deu origem à **etapa de entrevista** na habilidade: as pessoas descrevem o som por meio de *objetos e sensações*, então a IA precisa perguntar qual é o objeto.

### 3 · Leia o vídeo como uma partitura
Sem ouvir nada, a IA criou uma “pontuação” da imagem:
1. pranchas de contato a cada 0.5 s para entender a história (uma loja que se constrói sozinha → “contrate um desenvolvedor” → “sete aplicativos” → prompt → transferência → logotipo);
2. **energia de movimento por quadro** para encontrar os momentos exatos (um corte seco é ~100, um elemento pousando é ~10, uma troca de texto é ~3);
3. montagens com zoom (10 quadros em torno de um segundo) para esclarecer momentos ambíguos — por exemplo, uma cápsula azul que *cresce até preencher* a tela, não um corte.

Identidade percebida nos quadros: creme + azul elétrico, tipografia grotesca arredondada, uma mascote de nuvem simpática, cartões de interface com aspecto vítreo → *simpático, moderno, tranquilo*.

### 4 · Projete uma pequena linguagem sonora
Uma tonalidade (pentatônica de Ré maior), então qualquer sobreposição é consonante, e uma gramática:

| Imagem | Som |
|---|---|
| elemento aparece | pop suave + detente de madeira + pequeno brilho de vidro |
| palavra digitada | toques discretos de teclas → um clique de "travamento" ascendente (um grau da escala acima por palavra) |
| transição para tela cheia | sopro de ar ascendente → acorde invertido que *termina* no corte → baque de travesseiro |
| carregamento de 0→100 % | catraca que acelera exatamente como o contador de porcentagem |
| logotipo | catraca desacelerando → **travamento** no quadro da revelação → acorde quente de Ré add9 |
| o "jeito antigo" (fatura) | mais grave, mais seco, farfalhar de papel — o contraste deixa a solução mais luminosa |
| cola | uma base de pad que muda de acorde a cada seção e cresce nas transições |

### 5 · Renderizar → medir → corrigir
Tudo é sintetizado com NumPy/SciPy (sem amostras, sem licenciamento). A primeira renderização parecia boa no papel, mas não passou
nas medições — por isso a verificação faz parte da habilidade:

| Constatação | Correção |
|---|---|
| a reverberação estava *mais alta que o som seco* (−20 vs −33 dB RMS) → abafado | nível do efeito reduzido para ≈ −8 dB |
| o momento dos 7 plinks de "sete apps" subiu +9 dB | cada plink −3 dB, acorde −2 dB |
| o pad a −47 dBFS estava inaudível | elevado para −23 dB abaixo dos eventos |
| o limitador atuou > 2 dB | os eventos mais altos foram reduzidos, em vez de depender do limitador |

Master final: ganho para −16.5 LUFS, limitador em −1.5 dBFS, WAV de 24-bit/48 kHz, AAC 256k multiplexado com o fluxo de vídeo intacto.

![Espectrograma da mixagem final com picos de movimento](../../../../assets/media/qa-spectrogram.png)

### 6 · Uma frase de feedback deu origem à v2
A reação do usuário à v1 foi *"excelente"*, acompanhada de um pedido preciso: *adicionar sons suaves e discretos, diferentes do tom ligeiramente agudo, que mudem a profundidade.* → uma **camada de profundidade** (`tock`s graves e quentes, `bloom`s e pulsos ≥ 90 Hz) sob os momentos-chave:
estouro do comprimido, confirmação de cada palavra digitada, subida do mascote, clique do Shopify, batida do coração do carregador, confirmação do logo.
O equilíbrio das bandas passou de −6.3 → −4.4 dB na banda de 80–300 Hz, com os agudos ligeiramente mais baixos — mais quente, não mais alto.

### 7 · Transforme isso em um produto
O script pontual se tornou um **mecanismo de planilha de eventos**: `events.json` (o que acontece quando) + uma **paleta** (qual é o tom da marca) → renderização. Em seguida, foram escritos o guia, as perguntas da entrevista, as receitas de identidade e um manual operacional, para que outra IA possa repetir o processo em *qualquer* vídeo sem som. Por fim, o projeto ganhou sua identidade: **Resolui** — duas notas ocas
(*Re*, *Sol*) em espera e uma nota plena (*Do*) que se assentou, a sensação que a habilidade cria para um vídeo.

## O que copiar desta sessão

1. **Peça uma metáfora**, não parâmetros.
2. **Observe primeiro**: picos de movimento + quadros antes de qualquer som.
3. **Uma tonalidade, uma gramática**, poucas vozes, ataques suaves.
4. **Meça tudo** (LUFS, espectro, deslocamentos de onset) — nunca entregue áudio sem medições.
5. **Itere com uma frase concreta** ("mais profundidade", "agudos mais suaves") e mantenha as versões.

### Modelo de prompt que reproduziu esse fluxo de trabalho
> *Este é um vídeo sem som e nosso guia de design de som. Primeiro, entenda a identidade da marca a partir dos quadros. Depois, crie
> um som suave, confortável e atual — fluido e sobreposto — como **[your metaphor]**. Sincronize-o com o movimento, faça a masterização para
> −16.5 LUFS e me entregue o vídeo com som mais o WAV.*
