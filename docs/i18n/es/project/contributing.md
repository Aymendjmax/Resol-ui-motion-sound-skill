
# Contribuir a Resolui

Gracias por ayudar a que el sonido de los videos sea tan bueno como su aspecto. Buenas primeras contribuciones:

| Contribución | Dónde |
|---|---|
| Nueva **paleta de identidad** (p. ej., `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + una fila en `resolui/references/identity-recipes.md` |
| Nueva **voz** (fuente de sonido) | `resolui/scripts/soundkit/voices.py` + despacho en `render.py` + entrada en `event-catalog.md` |
| Un **ejemplo completo** (otro video sin sonido → eventos → resultado) | `examples/<name>/` (fuente, resultado, `events.json`, `sound_map.md`) — solo contenido multimedia que poseas o puedas compartir |
| **Traducción** | añade un bloque en `tools/readme_strings.py`, ejecuta `python tools/build_readmes.py` |
| Preguntas para entrevistas / metáforas | `resolui/references/interview-question-bank.md` |
| Informes de errores, problemas de sincronización/volumen | abre un informe con la plantilla |

## Configuración
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# Reglas básicas
1. **Todo sigue siendo procedural** — sin muestras ni audio de terceros. Mantén el repositorio libre de problemas de licencias.
2. **Suave por defecto.** Las voces nuevas deben tener un ataque de ≥ 1 ms, estar filtradas con un paso bajo (< ~9 kHz) y mantenerse a bajo volumen en la banda de 4–12 kHz.
3. **Mide.** Ejecuta `verify.py` en cualquier ejemplo que modifiques; pega los valores de sonoridad / las advertencias en el PR.
4. **La documentación sigue al código.** Actualiza `SKILL.md` / `event-catalog.md` cuando añadas tipos de eventos o campos.
5. **Nunca confirmes secretos** (tokens, claves). Nunca incluyas archivos multimedia privados.
6. Mantén los PR enfocados; describe *qué hace el video* y *qué hace el sonido* en las nuevas recetas.

Al contribuir, aceptas que tu trabajo se publique bajo la licencia MIT.
