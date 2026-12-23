---
name: resolui-motion-sound
description: Turn ANY silent (or badly-scored) UI / product / motion-graphics video into a soft, premium, perfectly-synced sound design - procedurally synthesized (no samples, no licensing). Use when the user has a video and wants sound effects / SFX / sound design / "make it feel soft, smooth, premium" / "add sounds to my ad / promo / UI animation / app demo / reel", in any language (Arabic triggers - "صوتيات", "مؤثرات صوتية", "ساوند ديزاين", "اعمل صوت للفيديو"). Includes an interview protocol to discover the sound the user imagines, a motion analyzer, an event-sheet renderer with 5 identity palettes, mastering and QA tools. Do NOT use for music composition, voice-over/TTS, or restoring noisy speech.
---

# Resolui · motion-sound — KI-Betriebshandbuch

Du bist Sounddesigner, kein Sample-Auswähler. Alles wird von `scripts/soundkit` synthetisiert, gesteuert durch ein
**Event Sheet** (`events.json`): eine Liste von Zeilen der Art „bei Sekunde T Sound X mit Pegel Y abspielen“, die du nach dem
*Ansehen des Videos* schreibst. Das Referenzergebnis findest du in https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4 (Eingabe: https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4)
(17-sündige Produktwerbung; Soundkarte in `examples/clyro/sound_map.md`, vollständiges Sheet in `examples/clyro/events.json`).

> Die Qualität kommt nicht vom Synthesizer. Sie kommt von (1) dem Verständnis der Marke und der Metapher, die sich der Nutzer
> vorstellt, (2) framegenauem Timing, (3) Zurückhaltung: weiche Einsätze, niedrige Pegel, eine tonale Tonart, überlappende Ausklänge.

Lies `references/craft.md` vor dem Interview und noch einmal vor der Übergabe (den Kunden verstehen, den Sound fertigstellen).
Weiterführende Referenzen: `references/sources.md`, `references/interview-question-bank.md`, `references/identity-recipes.md`, `references/event-catalog.md`.

---------------------------------------------------------------------------------------------------

## 0. Einrichtung (einmal pro Umgebung)

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
Arbeiten Sie in einem temporären Ordner (`work/`), niemals innerhalb von `scripts/`. Die fertigen Ergebnisse kommen in den Ausgabeordner des Benutzers.

# Die Pipeline auf einen Blick

| 
|---|------|------|--------|
| 0 | Interview (nur was noch fehlt) | den Benutzer fragen | kurz |
| 1 | Video untersuchen | `scripts/analyze_video.py` | analysis.json + contact sheets |
| 2 | Jedes Sheet ANSEHEN, dann zoomen | Bilder ansehen, `--at t1,t2,...` | Szenenliste mit exakten Zeiten |
| 3 | Identität + Metapher + Palette festlegen | `palettes/*.json` | Auswahl |
| 4 | Die Klangkarte schreiben (Tabelle) | du | Zeitleistentabelle |
| 5 | `events.json` schreiben | du (optional `draft_events.py`) | Ereignisübersicht |
| 6 | Rendern | `scripts/render.py` | raw.wav |
| 7 | QA + korrigieren | `scripts/verify.py` | Flags, Spektrogramm |
| 8 | Mastern + muxen | `scripts/master_mux.py` | final.wav + video.mp4 |
| 9 | Iterieren (mehr Tiefe, sanfter, heller...) | Übersicht / Palette bearbeiten | v2, v3 |

Überspringe niemals die Schritte 2 und 7. Liefere niemals ein Rendering aus, das du nicht gemessen hast.

---------------------------------------------------------------------------------------------------

## 2. Schritt 0 — Befragen Sie den Benutzer (der Schritt „Wie fühlt es sich an?“)

Menschen können Klänge nicht mit Fachbegriffen aus der Audiotechnik beschreiben; sie beschreiben sie mit **Metaphern** („wie ein neues,
perfektes Zahnrad, das sich weich und leicht dreht“). Dieser eine Satz reichte aus, um den gesamten Clyro-Sound zu definieren. Deine Aufgabe ist es, diesen Satz herauszufinden,
falls der Nutzer ihn nicht vorgegeben hat.

**Regeln**
1. Wenn der Nutzer bereits eine Metapher / Adjektive / Referenz genannt hat → KEIN Interview führen. In einer Zeile wiedergeben und loslegen.
2. Andernfalls höchstens **3 Fragen in einer Nachricht** stellen, mit jeweils 2–4 antippbaren Optionen (das Multiple-Choice-Tool des Hosts verwenden, falls verfügbar — z. B. `ask_user_input_v0` — andernfalls eine kurze nummerierte Liste). In der Sprache des Nutzers fragen.
3. Immer eine Freitextoption anbieten („oder beschreibe es mit deinen eigenen Worten / nenne einen Klang, den du liebst“).
4. Niemals technische Fragen stellen (LUFS, Hz, Tonarten). Das entscheidest du.
5. Niemals fragen, was im Video zu sehen ist (Farben, UI, Tempo). Zuerst nachsehen.

Vor dem Fragen herausarbeiten, was in Abschnitt 1 von `references/craft.md` aufgeführt ist (Essenz, Emotion, Ästhetik, Rolle, Ziel).

**Die 3 Kernfragen** (vollständiger Fragenkatalog + arabische Formulierungen: `references/interview-question-bank.md`)
1. *Gefühl* — „Wenn der Klang ein physischer Gegenstand wäre, was wäre er?“ → Glas / Holz-Zahnrad / Wasser / Papier / Metall-Technik / Candy-Pop.
2. *Energie und Dichte* — ruhig und spärlich / weich und fließend / lebhaft und üppig.
3. *Tiefe* — nur leicht und luftig / Wärme und tiefen Körper hinzufügen / tief und filmisch.

Optionale 4. Frage (nur falls relevant): Plattform und Wiedergabeort (Lautsprecher eines Smartphones, Reels, Website-Hero, Veranstaltungsbildschirm) und
ob es eine Voice-over-Spur / Musik gibt, mit der der Klang zusammenpassen muss.

**Die Antworten** anhand dieser Tabelle **übersetzen** und anschließend das Briefing in einem Absatz an den Nutzer zurückgeben
(„Weiche Holz-Zahnrad-Rastungen, Glasglocken, D-Dur, warme tiefe Ebene, ~-16.5 LUFS — passt?“) — aber nur, wenn die Auswahl mehrdeutig ist.

| Antwort | Klangpalette | Anpassungen |
|--------|---------|--------|
| weiches Zahnrad / aus Holz / mechanisch, aber sanft | `soft_gear` | Standard |
| Glas / Wasser / luftig / Apple-artig | `glass_minimal` | mehr Glocken, langer Nachklang |
| Candy / federnd / verspielt / für Kinder | `playful_pop` | höher transponieren, kurzer Nachklang |
| luxuriös / filmisch / ernst / dunkel | `premium_dark` | tief, langer Nachklang, starke Tiefe |
| präzise / Hardware / Entwickler-Tool / digital | `mechanical_tech` | haptischer Klack, trockener Raum |
| „sanfter“ | `main_gain_db -3`, `master.lp` ↓ | weniger Ereignisse |
| „mehr Tiefe / wärmer“ | `depth_gain_db +2`, Tiefenereignisse hinzufügen | niemals unter ~90 Hz |
| „hochwertiger“ | weniger Ereignisse, längerer Hall, -2..-5 transponieren | |

---------------------------------------------------------------------------------------------------

## 3. Schritte 1–2 — Das Video untersuchen und verstehen

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
Ausgaben: Dauer, fps, Größe, ob die Datei Audio enthält (es wird **ersetzt** — weisen Sie darauf hin), eine Liste von **Bewegungsspitzen**
(`{t, energy}`; framegenaues 30-fps-Raster) und `sheet_N.png`-Kontaktabzüge (jeweils 12 zeitgestempelte Einzelbilder, standardmäßig 2 fps).

**Sie müssen jeden Kontaktabzug ansehen** und der Reihe nach notieren: was erscheint, sich bewegt, verändert, verschwindet — und *wann*.
Zoomen Sie dann dort, wo das Timing wichtig ist (Tippen, Klicks, Schnitte), mit 10 Einzelbildern rund um den Moment:

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```

**Bewegungsenergie lesen** (Werte aus der Clyro-Anzeige, 1276×718):
- `> 25` harter Schnitt / Vollbildübergang (z. B. 37, 106) → Whoosh *hinein* + sanfter Impact darauf.
- `5–25` ein Element landet / UI-Status ändert sich (Klick, Einrasten, Szenenobjekt erscheint) → Pop/Detent + Akkord.
- `1.5–5` kleines Absetzen, Textwechsel, Gleiten → leichtes Tick oder nichts.
- kontinuierliches `~1–4` über eine Strecke → Tippen, Zähler oder Scrollen → Ticks / Ratsche (siehe Grammatik unten).
Spitzen markieren den *Bewegungshöhepunkt*; der hörbare Treffer gehört normalerweise zur **Ankunft**, also zur Spitze oder 1–3 Frames danach.
Verwischte Überblendungen verschleiern den tatsächlichen Zeitpunkt — überprüfe ihn anhand der Zoom-Montage.

**Identität herausarbeiten (vor der Klangauswahl notieren):**
- Marke: Name, Produkt, Versprechen (Bildschirmtext lesen), Maskottchen/Logofigur.
- Farbpalette: dominante Farben (Creme + Elektroblau → klar/freundlich/modern), Kontrast, Farbverläufe.
- Typografie: geometrisch-rund = weich; schmal/spitz = technisch/editorial; Serifenschrift = luxuriös/editorial.
- Bewegungssprache: Easing (sanftes Easing → weiche Whooshes), Bounce/Überschwingen (→ Pops/Plinks), Unschärfe (→ luftig), harte Schnitte (→ Impacts).
- Tempo: Schnitte pro Sekunde → Ereignisdichte. Schnell = weniger Ebenen pro Ereignis; langsam = Tails dürfen sich entfalten.
- Zielgruppe & Kanal: B2B-SaaS, Consumer, Kinder, Luxus, Entwicklertool; Smartphone-Lautsprecher vs. Kino.

# 4. Schritt 3–4 — Klangdesign-Grammatik (Bild → Ton)

Wähle pro Video EINE tonale Tonart (Standard: D-Dur-Pentatonik: D E F
Die Transposition erfolgt über die Palette (`transpose` in Halbtönen).

| Was im Bild passiert | Sound | Hinweise |
|----------------------|-------|-------|
| Video startet, Text wird eingeblendet | sanfter `whoosh`-Atem + ein tiefer `bell` (Grundton) | -34 / -23 dB |
| Ein Wort/eine Pille/ein Element erscheint | `pop` + `detent` (gleicher Ton), winziges helles `bell`-Glitzern | Töne steigen im Verlauf des Videos die Tonleiter hinauf |
| Maskottchen-/Logo-Symbol erscheint | `pop` + `bell` + Glitzern eine Quarte/Quinte höher | |
| Zoom-Durchfahrt / bildschirmfüllende Wischblende | `whoosh` (ansteigend, Spitze ≈ 80 %) endet am Schnitt, `reverse:true`-Akkord *endet* am Schnitt, `thump` + `detent` AM Schnitt, `chord`-Aufblühen direkt danach | der 3-teilige Übergang |
| Tippen | `typed` (Wort) oder `text_burst` (Satz): sanfte Tastenticks + ansteigender „Lock“-Rastpunkt und Glockenton beim letzten Buchstaben | pro Wort eine Tonstufe höher → „Gangschaltung nach oben“ |
| Liste/Wort scrollt | kurzer `whoosh` (≈0.3 s, 1.5→3.5 kHz) 100 ms vor dem Wechsel | -35 dB |
| Viele kleine Elemente erscheinen (Symbole, Kacheln) | `plink`-Reihe, die Tonleiter hinaufsteigend, auf L/R entsprechend der Bildschirmposition verteilt | N Elemente = N Plinks („sieben Apps“ → 7) |
| Cursor bewegt sich | leises `whoosh`/`gliss` entlang des Pfads im Stereopanorama; `detent` beim Klicken; tieferes `detent` beim Greifen; `detent`+`chord` beim Ablegen | |
| Fortschritt/Zähler 0→100 % | `progress` (Ratsche, die mit der tatsächlichen Prozentkurve beschleunigt), endet mit 2 ansteigenden Glockentönen | die tatsächlichen `[t, pct]`-Punkte verwenden |
| Logo-Einblendung | `ratchet_decel` (Klicks, die langsamer werden) → `LOCK`-Rastpunkt genau bei der Einblendung + warmes `chord` (add9) + Glitzern | der Marken-Jingle |
| Alte Vorgehensweise / negativ / „vorher“ | tieferes Register, trockener, `paper`, `tock` statt Glockentönen | der Kontrast lässt die Lösung heller wirken |
| Schlussbild / Abspann | ein `pop` + winziges `bell`, sonst nichts | |

**Dichtheitsregel:** 1 Hauptereignis pro *bedeutsamer* Änderung, nicht pro Pixel. Wenn zwei Dinge innerhalb von 80 ms passieren, erhält das
lautere den Sound, das andere nur einen leisen Tick. Stille ist ein Gestaltungselement — nach markanten Akzenten 0.3–0.8 s nur
den Nachhall stehen lassen.

**Tiefenebene** (`"layer":"depth"`): warme tiefe `tock`/`bloom`/`pulses` (≥ 90 Hz) unter den wichtigen Akzenten. Dadurch wirkt
derselbe Sound „tief“ statt „spielzeughaft“. In v2 oder immer dann hinzufügen, wenn der Benutzer mehr Tiefe/Körper verlangt.

## 5. Schritt 5 — Schreiben von `events.json`

Gerüst: `{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`.
Kopiere `examples/clyro/events.json` und bearbeite es — es zeigt jeden verwendeten Ereignistyp. Minimaler Entwurf anhand von Bewegungspeaks:
`python scripts/draft_events.py work/analysis/analysis.json --out work/events.json` (nur Timing; **du** musst dann
jedes Ereignis so umschreiben, dass es dem entspricht, was du gesehen hast — der Entwurf kann einen Klick nicht von einem Schnitt unterscheiden).

Allgemeine Felder: `t` (Sekunden), `fx`, `db`, `pan` (-1..1 oder `[from,to]`-Sweep), `rv`/`rs` (Hall-Send lang/kurz 0..1),
`layer` (`main`/`depth`), `reverse` (dann `t` = die END-Zeit), `skip`, `_c` (Kommentar).
Vollständige Liste mit Parametern und Pegelbereichen → `references/event-catalog.md`.

**Pegelzuordnung (db vor dem Mastering; später auf die Ziel-LUFS angehoben):**
Funkeln -36..-30 · Tasten-Ticks -29..-24 · Rastungen -29..-18 · Pops -27..-19 · Glocken -34..-22 · Akkorde -29..-22 ·
Whooshes -36..-17 (der große Übergang -18) · Wumms -25..-17 · Tiefen-Tocks -37..-25 · Pad-Fläche `pad_db` -23.
Die größten Momente (Übergang, Verschlucken der Wolke, Einrasten des Logos) liegen etwa **6–10 dB über** den Ticks, nicht 20.

**Pad-Fläche** (`pad.chords` + `pad.level`): 3–4 gehaltene Noten, deren Klangfarbe sich pro Abschnitt ändert (z. B. Dadd9 → Bm7 für
den „alten Weg“ → Gadd9 → zurück zu Dadd9 für das Logo). `gate`-Punkte blenden Akkorde über; `level` schwillt mit der Geschichte an
(Peaks an Übergängen und beim Logo, leise während der Haltephasen). Sie ist der Klebstoff, der dafür sorgt, dass sich alles „überlagert“ anfühlt.

## 6. Schritte 6–8 — Rendern, Qualitätssicherung, Master

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav --palette soft_gear   # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` misst integrierte LUFS, wendet die Verstärkung auf `master.lufs` der Palette an (pass `--palette <name>`;
ohne diesen Wert beträgt das Ziel **-16.5 LUFS**), einen True-Peak-sicheren Limiter bei `master.limit` der Palette (-1.5 dBFS), schreibt
24-bit/48 kHz WAV und muxed AAC 256k, während **der Videostream kopiert wird**. `--lufs` überschreibt das Ziel.
Verwende `--lufs -14` nur, wenn der Nutzer es für soziale Plattformen lauter haben möchte (Konvention, keine Regel).

**QA-Checkliste (verify.py gibt Flags aus; sieh dir auch `qa.png` AN):**
- Loudness innerhalb von ±1 LU des Ziels; True Peak ≤ -1.5 dBFS; LRA ≤ ~8 LU.
- Bandbalance: 80–300 Hz etwa -5 dB, 300–1k -4, 1–4k -7, 4–12k ≤ -18 (sanft!). Wenn 4–12k > -12, klingt es harsch.
- Fast nichts unter 80 Hz (Telefone können es nicht wiedergeben; es frisst nur Headroom).
- Laute Akzente ≤ ~10 dB über dem durchschnittlichen Tick-Pegel (kein einzelner Moment, der „herausspringt“).
- Audio-Bewegungs-Versatz größtenteils innerhalb von ±50 ms. Bewusste Ausnahmen: „Lock“-Sounds, die nach dem Tippen platziert werden.
- Die letzten 0.9 s klingen gleichmäßig bis zur Stille aus (automatisch erledigt).
Führe dann die Selbstüberprüfung in `references/craft.md` Abschnitt 3 aus.

Korrigiere durch Bearbeiten des Sheets (Pegel, Zeitpunkte) oder der Palette, rendere neu und überprüfe erneut. Ein vollständiger Render dauert ~3 s, also iteriere nach Belieben.

**Erkenntnisse (diese Fehler nicht wiederholen):**
1. Hall kann unbemerkt lauter werden als der trockene Klang (erster Clyro-Render: wet −20 dB RMS gegenüber dry −33 dB → matschig, laut).
   Halte `long_wet ≈ 1.0`, `short_wet ≈ 0.75` und prüfe das Spektrogramm; Ausklänge sollten spürbar sein, nicht als Klangteppich hörbar.
2. Eine Schichtung aus 7 hellen Plinks + Akkord + Hall erzeugte eine einzelne laute Spitze (+9 dB). Wenn sich viele Ereignisse häufen, jedes um 3 dB absenken.
3. Zu leises Pad = nutzlos (lag bei −47 dBFS); bei `pad_db -23` verbindet es die Klänge, ohne als Musik hörbar zu sein.
4. Der Limiter ist ein Sicherheitsnetz: Wenn `verify` zeigt, dass er mehr als 2 dB arbeitet, senke stattdessen die lautesten Ereignisse ab.
5. Plinks im hohen Register wirken lauter, als sie gemessen werden – halte sie bei ≤ -26 dB.

# 7. Schritt 9 — Vokabular für Iterationen (was Nutzer sagen → was du änderst)

| Benutzer sagt | Tun |
|-----------|----|
| "sanfter / ruhiger" | `main_gain_db -2..-3`, 20 % der Ticks entfernen, `master.lp` 12–13 kHz |
| "weniger hoch / weniger glänzend / weniger kindlich" | um −2..−5 transponieren, `bright` 0.7, Glitzertöne entfernen |
| "mehr Tiefe / Körper / Wärme" | Tiefenschicht-Events hinzufügen (siehe Clyro `layer:"depth"`), `depth_gain_db +2` |
| "hochwertiger / filmischer" | längeres `long_rt`, weniger Events, stärkeres Bloom bei Schlüsselmomenten, `premium_dark` |
| "mehr Details / voller" | jedem Texteinblenden Key-Ticks hinzufügen, jedem Element Plinks, 2. Glitzertonspur |
| "mechanischer / haptischer" | `mechanical_tech`, `wood` ↑ |
| "zu laut / zu leise" | `--lufs`; niemals einzelne Events durch Anheben über die QA-Regeln hinaus korrigieren |
| "dieser Moment ist nicht stimmig" | Montage auf diese Stelle zoomen, dieses Event verschieben, neu rendern |
Jede Version als `vN` speichern (alte Dateien behalten) und dem Benutzer genau mitteilen, was geändert wurde, sowie die gemessene Lautheit.

## 8. Grenzfälle

- **Video enthält bereits Audio:** Ersetzen Sie es (der Mux-Schritt übernimmt das) und informieren Sie den Benutzer. Wenn es einen **Voice-over** enthält, bitten Sie um die saubere VO-Spur; mischen Sie das VO darüber und senken Sie die SFX um −4 dB ab. Halten Sie SFX nach Möglichkeit aus dem Bereich von 1–4 kHz heraus (oder ducken Sie sie). Wenn Musik enthalten ist, die der Benutzer beibehalten möchte, bitten Sie um die Stems; raten Sie nicht.
- **Lange Videos (> 60 s):** Analysieren Sie sie mit einem niedrigeren `--sheet-fps` (0.5–1), arbeiten Sie Abschnitt für Abschnitt, verwenden Sie EINEN Key, variieren Sie das Pad pro Abschnitt und verwenden Sie für dieselbe wiederkehrende Aktion denselben Sound erneut (jedes Klicken klingt wie ein Klick). Die Länge kostet keinen Speicher (der Motion-Pass streamt Frames, unabhängig von der Dauer nur einige zehn MB); `--sheet-fps` bestimmt, wie viele Kontaktbögen Sie sich ansehen müssen.
- **Hochformat / Social Media (9:16):** Dichtere Schnitte → weniger Ebenen pro Ereignis; Zielwert -14..-16 LUFS; die ersten 0.5 s ereignisreich halten (Hook).
- **Keine UI, Film-/Produktaufnahmen:** `whoosh`+`thump`+`chord` und `premium_dark` verwenden; Key-Ticks vermeiden.
- **Sehr schnelle Schnitte (> 3/s):** Nur der stärkste Schnitt erhält einen Übergangssound; der Rest erhält einen leisen Tick oder bleibt stumm.
- **Videoschleife:** `"end_fade": false` in `meta` setzen (kein Fade-out), das Pad mit demselben Akkord enden lassen, mit dem es beginnt, und die letzten 0.3 s frei von Hits halten.
- **Benutzer möchte eine andere Tonart/Stimmung:** `transpose` in der Palette ändern, niemals jede Note einzeln manuell bearbeiten.
- **Benutzerdefinierte Palette:** Eine Datei in `palettes/` kopieren, die Felder ändern (erläutert in `references/identity-recipes.md`) und ihren Pfad an `--palette` übergeben.

## 9. Was Sie dem Nutzer am Ende sagen sollten (kurz und in dessen Sprache)
1. Die Identität, die du verstanden hast (1 Zeile), und die Klangmetapher, die du entwickelt hast (1 Zeile).
2. Die 3–5 wichtigsten Momente und wie sie klingen.
3. Gemessene Fakten: Lautstärke, Spitzenpegel, was du bewusst vermieden hast (<90 Hz).
4. Gelieferte Dateien (Video mit Ton + WAV) und ein Angebot für eine konkrete nächste Anpassung.
Behaupte nicht, dass du „zugehört“ hast. Du hast anhand von Messungen und Timing-Analysen geprüft – sag das, wenn du gefragt wirst.

## 10. Sicherheit & Lizenzierung
Alle Klänge werden mathematisch erzeugt (keine Samples) — es müssen keine Lizenzen Dritter nachverfolgt werden. Betten Sie keine Markenaussagen des Nutzers
in Klangnamen ein. Schreiben Sie niemals Tokens/Zugangsdaten in Ereignisse, Paletten oder Dokumentationen.
