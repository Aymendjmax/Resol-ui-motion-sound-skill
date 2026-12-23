
# Registro de alterações
Todas as mudanças notáveis neste projeto estão documentadas aqui. Formato: [Keep a Changelog](https://keepachangelog.com/), as versões seguem [SemVer](https://semver.org/).

## Não lançado
- Competência: novos `references/craft.md` (compreensão do cliente, finalização) e `references/sources.md`; o guia de teoria em árabe foi movido para `docs/guides/`.
- Documentação agrupada por tipo (`start/`, `guides/`, `project/`), uma pasta por idioma em `docs/i18n/`; o guia de primeiros passos foi traduzido para todos os idiomas.
- Site reconstruído como páginas estáticas pré-renderizadas: primeira renderização mais rápida, fundo que se adapta à rolagem sem filtros de desfoque, reprodutor de antes/depois contínuo, barra lateral de documentação agrupada e código destacado.
- `analyze_video.py`: a etapa de movimento transmite os quadros de `ffmpeg` em vez de armazenar o clipe em buffer, então o pico de memória
  permanece constante (~220 MB) qualquer que seja a duração: um clipe de 2 minutos costumava ser encerrado por falta de memória. Um vídeo `ffprobe` que não pode ser lido agora
  é encerrado com uma mensagem clara em vez de um `KeyError`.

## [1.0.0] — 2026-12-21
### Adicionado
- Marca **Resolui**: logotipo (claro/escuro, SVG + PNG, texto contornado), símbolo, ícone do app, prévia para redes sociais, guia da marca.
- Repositório reestruturado em torno de uma pasta de skill instalável `resolui/` (`SKILL.md`, `references/`, `palettes/`, `scripts/`).
- README multilíngue (13 idiomas) gerado a partir de um único modelo (`tools/build_readmes.py`).
- Exemplo: vídeo original sem som + resultado com som + mapa de sons + folha de eventos + scripts originais.
- Texto “Como o exemplo foi feito” (inglês, árabe), guia de introdução, arquitetura, diretrizes da marca.
- Testes de fumaça e CI com GitHub Actions; modelos de issues/PRs; documentos de contribuição, segurança e conduta.

### Motor (do protótipo pré-lançamento)
- Renderizador de folhas de eventos com 5 paletas de identidade, camada de profundidade, base de pads, geradores (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`).
- Ferramentas: `analyze_video`, `draft_events`, `render`, `master_mux` (LUFS + limitador + mux), `verify` (espectro, deslocamentos de sincronização, sinalizadores).
