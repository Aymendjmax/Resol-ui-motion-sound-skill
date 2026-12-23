
# Zu Resolui beitragen

Danke, dass du dabei hilfst, Videos so gut klingen zu lassen, wie sie aussehen. Gute erste Beiträge:

| Beitrag | Wo |
|---|---|
| Neue **Identitätspalette** (z. B. `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + eine Zeile in `resolui/references/identity-recipes.md` |
| Neue **Stimme** (Klangquelle) | `resolui/scripts/soundkit/voices.py` + Dispatch in `render.py` + Eintrag in `event-catalog.md` |
| Ein **ausgearbeitetes Beispiel** (ein weiteres stummes Video → Ereignisse → Ergebnis) | `examples/<name>/` (Quelle, Ergebnis, `events.json`, `sound_map.md`) — nur Medien, die dir gehören oder die du teilen darfst |
| **Übersetzung** | einen Block in `tools/readme_strings.py` hinzufügen, `python tools/build_readmes.py` ausführen |
| Interviewfragen / Metaphern | `resolui/references/interview-question-bank.md` |
| Fehlerberichte, Probleme mit Timing/Lautstärke | ein Issue mit der Vorlage eröffnen |

## Einrichtung
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

# Grundregeln
1. **Alles bleibt prozedural** — keine Samples, kein Audio von Drittanbietern. Halte das Repo lizenzkonform.
2. **Standardmäßig sanft.** Neue Stimmen müssen eine Attack-Zeit von ≥ 1 ms haben, tiefpassgefiltert sein (< ~9 kHz) und im Frequenzband von 4–12 kHz leise bleiben.
3. **Messen.** Führe `verify.py` für jedes Beispiel aus, das du änderst; füge Lautstärke und Flags in den PR ein.
4. **Die Doku folgt dem Code.** Aktualisiere `SKILL.md` / `event-catalog.md`, wenn du Ereignistypen oder Felder hinzufügst.
5. **Niemals Geheimnisse committen** (Tokens, Schlüssel). Niemals private Medien einfügen.
6. Halte PRs fokussiert; beschreibe bei neuen Rezepten, *was das Video macht* und *was der Sound macht*.

Mit deinem Beitrag stimmst du zu, dass deine Arbeit unter der MIT-Lizenz veröffentlicht wird.
