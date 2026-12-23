
# Registro de cambios
Todos los cambios destacables de este proyecto se documentan aquí. Formato: [Keep a Changelog](https://keepachangelog.com/), las versiones siguen [SemVer](https://semver.org/).

## Sin publicar
- Competencias: nuevas `references/craft.md` (comprensión del cliente, acabado) y `references/sources.md`; la guía de teoría en árabe se trasladó a `docs/guides/`.
- Documentación agrupada por tipo (`start/`, `guides/`, `project/`), con una carpeta por idioma en `docs/i18n/`; la guía de inicio se tradujo a todos los idiomas.
- Sitio web reconstruido como páginas estáticas prerenderizadas: primera renderización más rápida, fondo que se adapta al desplazamiento sin filtros de desenfoque, reproductor fluido de antes y después, barra lateral de documentación agrupada y código resaltado.
- `analyze_video.py`: el proceso de movimiento transmite fotogramas desde `ffmpeg` en lugar de almacenar el clip en búfer, por lo que el uso máximo de memoria
  se mantiene estable (~220 MB) con cualquier duración: antes, un clip de 2 minutos provocaba la terminación por falta de memoria. Un video que `ffprobe` no puede leer ahora
  termina con un mensaje claro en lugar de un `KeyError`.

## [1.0.0] — 2026-12-21
### Añadido
- Marca **Resolui**: logotipo (claro/oscuro, SVG + PNG, texto delineado), símbolo, icono de la aplicación, vista previa para redes sociales, hoja de marca.
- Repositorio reestructurado en torno a una carpeta de habilidades instalable `resolui/` (`SKILL.md`, `references/`, `palettes/`, `scripts/`).
- README multilingüe (13 idiomas) generado a partir de una plantilla (`tools/build_readmes.py`).
- Ejemplo: vídeo fuente sin sonido + resultado con sonido + mapa de sonido + hoja de eventos + guiones originales.
- Artículo «Cómo se hizo el ejemplo» (inglés, árabe), guía de inicio, arquitectura, directrices de marca.
- Pruebas de humo y CI de GitHub Actions; plantillas de incidencias/PR; documentos de contribución, seguridad y conducta.

### Motor (del prototipo previo al lanzamiento)
- Renderizador de hojas de eventos con 5 paletas de identidad, capa de profundidad, base de pads y generadores (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`).
- Herramientas: `analyze_video`, `draft_events`, `render`, `master_mux` (LUFS + limitador + multiplexor), `verify` (espectro, desfases de sincronización, indicadores).
