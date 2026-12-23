
# Änderungsprotokoll
Alle wesentlichen Änderungen an diesem Projekt werden hier dokumentiert. Format: [Keep a Changelog](https://keepachangelog.com/), Versionen folgen [SemVer](https://semver.org/).

## Unveröffentlicht
- Skill: neu `references/craft.md` (Kundenverständnis, Fertigstellung) und `references/sources.md`; der arabische Theorie-Leitfaden wurde nach `docs/guides/` verschoben.
- Dokumentation nach Typ gruppiert (`start/`, `guides/`, `project/`), mit je einem Ordner pro Sprache unter `docs/i18n/`; die Einführung wurde in alle Sprachen übersetzt.
- Website als vorgerenderte statische Seiten neu aufgebaut: schnellerer erster Bildaufbau, scrolladaptiver Hintergrund ohne Weichzeichnerfilter, nahtloser Vorher-/Nachher-Player, gruppierte Dokumentationsseitenleiste, hervorgehobener Code.
- `analyze_video.py`: Der Motion-Durchlauf streamt Frames aus `ffmpeg`, statt den Clip zwischenzuspeichern, sodass der Spitzen-Speicherverbrauch
  bei jeder Länge konstant bleibt (~220 MB): Ein 2-minütiger Clip wurde früher wegen Speichermangels beendet. Wenn ein Video `ffprobe` jetzt nicht gelesen werden kann, wird der Vorgang
  mit einer klaren Meldung beendet statt mit einem `KeyError`.

## [1.0.0] — 2026-12-21
### Hinzugefügt
- **Resolui**-Marke: Logo (hell/dunkel, SVG + PNG, Text in Pfade umgewandelt), Markenzeichen, App-Symbol, Social-Media-Vorschau, Markenübersicht.
- Repository um einen installierbaren Skill-Ordner `resolui/` (`SKILL.md`, `references/`, `palettes/`, `scripts/`) herum neu strukturiert.
- Mehrsprachige README (13 Sprachen), aus einer Vorlage generiert (`tools/build_readmes.py`).
- Beispiel: stummes Quellvideo + Ergebnis mit Ton + Tonzuordnung + Ereignisübersicht + Originalskripte.
- Dokumentation „Wie das Beispiel erstellt wurde“ (Englisch, Arabisch), Schnellstart, Architektur, Markenrichtlinien.
- Smoke-Tests und GitHub-Actions-CI; Issue-/PR-Vorlagen; Dokumente zu Beiträgen, Sicherheit und Verhaltensregeln.

### Engine (aus dem Vorabversions-Prototyp)
- Ereignisblatt-Renderer mit 5 Identitätspaletten, Tiefenebene, Pad-Bett, Generatoren (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`).
- Werkzeuge: `analyze_video`, `draft_events`, `render`, `master_mux` (LUFS + Limiter + Mux), `verify` (Spektrum, Sync-Versätze, Flags).
