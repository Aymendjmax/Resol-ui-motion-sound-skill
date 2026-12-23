
# Contribuindo para o Resolui

Obrigado por ajudar a fazer com que o som dos vídeos fique tão bom quanto a imagem. Boas primeiras contribuições:

| Contribuição | Onde |
|---|---|
| Nova **paleta de identidade** (por exemplo, `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + uma linha em `resolui/references/identity-recipes.md` |
| Nova **voz** (fonte sonora) | `resolui/scripts/soundkit/voices.py` + encaminhamento em `render.py` + entrada em `event-catalog.md` |
| Um **exemplo completo** (outro vídeo sem som → eventos → resultado) | `examples/<name>/` (fonte, resultado, `events.json`, `sound_map.md`) — apenas mídias que você possui ou pode compartilhar |
| **Tradução** | adicione um bloco em `tools/readme_strings.py`, execute `python tools/build_readmes.py` |
| Perguntas de entrevista / metáforas | `resolui/references/interview-question-bank.md` |
| Relatórios de bugs, problemas de temporização/volume | abra uma issue usando o modelo |

## Configuração
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# Regras básicas
1. **Tudo permanece procedural** — sem samples, sem áudio de terceiros. Mantenha o repositório livre de problemas de licença.
2. **Suave por padrão.** Novas vozes devem ter um ataque de ≥ 1 ms, ser filtradas com passa-baixa (< ~9 kHz) e permanecer com volume baixo na faixa de 4–12 kHz.
3. **Meça.** Execute `verify.py` em qualquer exemplo que você alterar; inclua a sonoridade / flags na PR.
4. **A documentação acompanha o código.** Atualize `SKILL.md` / `event-catalog.md` ao adicionar tipos de evento ou campos.
5. **Nunca faça commit de segredos** (tokens, chaves). Nunca inclua mídia privada.
6. Mantenha as PRs focadas; descreva *o que o vídeo faz* e *o que o som faz* para novas receitas.

Ao contribuir, você concorda que seu trabalho será lançado sob a licença MIT.
