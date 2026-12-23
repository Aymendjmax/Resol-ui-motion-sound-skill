<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/brand/resolui-logo-dark.svg">
  <img alt="Resolui" src="../../assets/brand/resolui-logo-light.svg" width="300">
</picture>

# Wie das Beispiel erstellt wurde

**Von einem 63-KB-Theorieleitfaden und einem stummen 17-Sekunden-Werbespot zu einer wiederverwendbaren KI-Fähigkeit – eine Zusammenfassung der echten Arbeitssitzung.**

[← Zurück zum README](../README.md) · [العربية](../../ar/guides/how-we-built-it.md)
</div>

---

## Das Ergebnis in Zahlen

| | |
|---|---|
| Quelle | 17.48 s · 1276×718 · 30-fps-Produktwerbung, kein brauchbarer Ton ([`source_silent.mp4`](../../../../examples/clyro/source_silent.mp4)) |
| Ergebnis | [`result_v2_with_sound.mp4`](../../../../examples/clyro/result_v2_with_sound.mp4) — Videostream unverändert kopiert, neuer Ton |
| Ereignisse | 110 Soundereignisse (≈ 75 Hauptebene + 35 Tiefenebene), ein tonaler Schlüssel, ein Pad-Teppich |
| Lautheit | −16.5 LUFS integriert · LRA ≈ 6 LU · True Peak −1.7 dBFS |
| Synchronisierung | Audio-Transienten liegen innerhalb von ±50 ms zu den gemessenen Bewegungspeaks (Anschläge nach dem Tippen erfolgen bewusst später) |
| Renderzeit | ≈ 3 Sekunden auf einer Laptop-CPU |

## Die Reise in sieben Schritten

### 1 · Von der Theorie ausgehen, nicht von Voreinstellungen
Die Sitzung begann mit einem ausführlichen Leitfaden zum Sounddesign ([`sound-design-guide-ar.md`](sound-design-guide-ar.md))
und einer Anweisung: *die Idee verstehen und dann mehr zu den Themen recherchieren, die in diesem Leitfaden behandelt werden.* Die zusätzliche Recherche brachte
drei Dinge hervor, die alles Weitere prägten: die Prinzipien **„den Klang aus der Bewegung heraus gestalten“** aus Apples Vortrag *Designing Sound*
(sparsam, sanft und an die Interaktion gebunden), **framebasierte Audiotaktung** wie in Remotion und **Lautheitspraktiken** für
Kurzvideos (−14…−16 LUFS, True Peak ≤ −1 dBFS; eine Konvention, keine Regel).

### 2 · Verstehe die Metapher, nicht die Spezifikationen
Der Nutzer beschrieb keine Frequenzen. Sinngemäß sagte er: *Verstehe zuerst die Marke und entwickle dann sehr weiche, angenehme
Sounds im Stil von 2026 – sanft, ineinander übergehend, „als würde man ein neues, mechanisch perfekt gefertigtes Zahnrad drehen, mit einem leichten, sanften Geräusch.“*
Dieser eine Satz wurde zum Design-Briefing und zum Ursprung des **Interview-Schritts** in der Skill: Menschen beschreiben Klänge anhand von
*Objekten und Gefühlen*, deshalb muss die KI nach dem Objekt fragen.

### 3 · Lies das Video wie eine Partitur
Ohne etwas zu hören, erstellte die KI eine „Bewertung“ des Bildes:
1. Kontaktbögen alle 0.5 s, um die Geschichte zu verstehen (ein Laden, der sich selbst aufbaut → „einen Entwickler einstellen“ → „sieben Apps“ → Prompt → Übertragung → Logo);
2. **Bewegungsenergie pro Einzelbild**, um genaue Momente zu finden (ein harter Schnitt liegt bei ~100, das Landen eines Elements bei ~10, ein Textwechsel bei ~3);
3. Zoom-Montagen (10 Einzelbilder rund um eine Sekunde), um mehrdeutige Momente zu klären – z. B. eine blaue Pille, die *in den Bildschirm hineinwächst*, statt eines Schnitts.

Aus den Einzelbildern abgeleitete Identität: Creme + Elektroblau, abgerundete Groteskschrift, ein freundliches Wolken-Maskottchen, glasartige UI-Karten → *freundlich, modern, ruhig*.

### 4 · Entwirf eine kleine Klangsprache
Eine Tonart (D-Dur-Pentatonik), sodass jede Überlagerung harmonisch klingt, und eine Klangsprache:

| Bild | Klang |
|---|---|
| Element erscheint | sanftes Plopp + hölzernes Einrasten + winziges Glitzern wie Glas |
| getipptes Wort | leises Tastenklacken → ein ansteigendes „Einrasten“ (pro Wort eine Tonstufe höher) |
| Vollbildübergang | ansteigendes Luft-Whoosh → umgekehrter Akkord, der *am Schnitt* endet → dumpfer Kissenschlag |
| 0→100 % Ladeanzeige | Ratschen, die genau wie der Prozentzähler schneller wird |
| Logo | langsamer werdende Ratsche → **Einrasten** im Bild der Einblendung → warmer Dadd9-Akkord |
| die „alte Methode“ (Rechnung) | tiefer, trockener, Papierknistern — der Kontrast lässt die Lösung strahlender wirken |
| Verbindung | ein Flächenteppich, dessen Akkord sich pro Abschnitt ändert und bei Übergängen anschwillt |

### 5 · Rendern → messen → beheben
Alles wird mit NumPy/SciPy synthetisiert (keine Samples, keine Lizenzgebühren). Der erste Render klang auf dem Papier gut, scheiterte jedoch
bei den Messungen – deshalb gehört die Überprüfung zum Skill:

| Befund | Korrektur |
|---|---|
| Hall war *lauter als der trockene Klang* (−20 gegenüber −33 dB RMS) → matschig | Wet-Anteil auf ≈ −8 dB skaliert |
| Der Moment mit den 7-Plinks („sieben Apps“) sprang um +9 dB nach oben | jeder Plink −3 dB, Akkord −2 dB |
| Pad bei −47 dBFS war nicht hörbar | auf −23 dB unter den Ereignissen angehoben |
| Limiter griff bei > 2 dB ein | die lautesten Ereignisse abgesenkt, statt sich auf den Limiter zu verlassen |

Finaler Master: Gain auf −16.5 LUFS, Limiter bei −1.5 dBFS, 24-bit/48 kHz WAV, AAC 256k gemuxt mit dem unveränderten Videostream.

![Spektrogramm des finalen Mixes mit Bewegungsspitzen](../../../../assets/media/qa-spectrogram.png)

### 6 · Ein einziger Satz Feedback machte v2
Die Reaktion des Nutzers auf v1 war *„ausgezeichnet“* plus eine präzise Bitte: *kleine, sanfte Klänge hinzufügen, die sich von dem etwas hohen
Ton unterscheiden und die Tiefe verändern.* → eine **Tiefenschicht** (warme tiefe `tock`s, `bloom`s und Pulse ≥ 90 Hz) unter den Schlüsselmomenten:
das Aufploppen der Pill, das Einrasten jedes getippten Wortes, das Aufsteigen des Maskottchens, der Shopify-Schnapp, der Herzschlag des Loaders, das Einrasten des Logos.
Die Bandbalance wurde im Bereich von 80–300 Hz von −6.3 → −4.4 dB verschoben, bei etwas abgesenkten Höhen — wärmer, nicht lauter.

### 7 · Verwandle es in ein Produkt
Das einmalige Skript wurde zu einer **Ereignisblatt-Engine**: `events.json` (was wann passiert) + eine **Palette** (wie die Marke
klingt) → rendern. Dann wurden der Leitfaden, die Interviewfragen, die Identitätsrezepte und ein Betriebshandbuch geschrieben, damit
eine andere KI den Prozess bei *jedem* stummen Video wiederholen kann. Schließlich erhielt das Projekt seine Identität: **Resolui** — zwei hohle Töne
(*Re*, *Sol*), die warten, und ein voller Ton (*Do*), der sich gesetzt hat: das Gefühl, das die Fähigkeit für ein Video erzeugt.

## Was aus dieser Sitzung kopiert werden soll

1. **Bitte um eine Metapher**, nicht um Parameter.
2. **Zuerst ansehen**: Bewegungsmaxima + Frames vor jedem Ton.
3. **Ein Schlüssel, eine Grammatik**, wenige Stimmen, weiche Anschläge.
4. **Alles messen** (LUFS, Spektrum, Einsatzversätze) — niemals ungemessenes Audio liefern.
5. **Mit einem konkreten Satz iterieren** („mehr Tiefe“, „sanftere Höhen“) und Versionen beibehalten.

### Prompt-Vorlage, die diesen Workflow reproduziert
> *Hier ist ein stummes Video und unser Leitfaden für das Sounddesign. Erfasse zuerst anhand der Einzelbilder die Markenidentität. Gestalte dann einen sanften, angenehmen, modernen Klang — fließend und ineinander übergehend — wie **[your metaphor]**. Stimme ihn auf die Bewegung ab, mastere ihn auf
> −16.5 LUFS und gib mir das Video mit Ton sowie die WAV-Datei.*
