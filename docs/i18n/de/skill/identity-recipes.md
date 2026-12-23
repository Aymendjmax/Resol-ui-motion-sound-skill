
# Identitätsrezepte — von der Marke zum Klang

Verwenden Sie dies, nachdem Sie sich das Video *angesehen* haben. Wählen Sie die passendste Zeile, beginnen Sie mit deren Palette und passen Sie sie dann an die Details an,
die der Benutzer angegeben hat (Metapher, Dichte, Tiefe). Jede Zeile ist ein Ausgangspunkt, keine Regel.

## 1. Kompakte Matrix
| Identität (was Sie sehen / wer es ist) | Palette | Tonart (transponiert von D) | Dichte | Pad-Akkorde | Markanter Moment |
|---|---|---|---|---|---|
| Freundliche KI/SaaS, Creme/Blau, abgerundete Schrift (die Clyro-Referenz) | `soft_gear` | D (0) | fließend | Dadd9 → Bm7 → Gadd9 → Dadd9 | getippte Wörter steigen auf; Logo = Ratschenverriegelung |
| Fintech / Banking / Vertrauen | `glass_minimal` | F (+3) | ruhig | Fadd9 → Dm7 | Transaktion erfolgreich = zwei aufsteigende Glockentöne |
| Produktivität / Notizen / Kalender | `glass_minimal` | E (+2) | ruhig-fließend | Eadd9 → C#m7 | Kontrollkästchen = einzelner sanfter Rastklick+Funkeln |
| Gesundheit / Wellness / Meditation | `glass_minimal` + `master.lp 11000` | C (−2) | ruhig | lange Pads, fast keine Ticks |
| Verbraucher-App / Social / Kinder | `playful_pop` | G (+5) | üppig | Pops mit aufwärts gleitendem Ton, Plink-Läufe |
| Spiele / Kreativtools / Musik-Apps | `playful_pop` + `wood 1.0` | A (+7) | üppig | Impact-Aufblühen beim Einblenden |
| E-Commerce / Marktplatz | `soft_gear` (+2 Plinks) | D / E | fließend | Dadd9 | „Zum Warenkorb hinzufügen“ = Rastklick+Akkord; Artikel = Plink-Läufe |
| Entwicklertools / CLI / API / Infrastruktur | `mechanical_tech` | D (0) | fließend, präzise | Dsus2 | Tippen = text_burst, Bereitstellung = Fortschrittsratsche |
| KI-Agent / Automatisierung / futuristisch | `mechanical_tech` + Glissando-Riser | D (0) | fließend | Dadd9 | `gliss`-Schimmer-Riser vor jedem Einblenden |
| Luxus / Automobil / cineastische SaaS | `premium_dark` | A (−5) | ruhig | Am(add9) → Fmaj7 | ein einziges großes, langsames Aufblühen pro Szene |
| Immobilien / Reisen / Lifestyle | `glass_minimal` | F (+3) | ruhig | Fmaj7 | Whoosh + sanfter Akkord bei jedem Szenenwechsel |
| Event / Konferenzbildschirm | beliebig, `lufs −18` | je nach Marke | ruhig | je nach Marke | Dröhnen unter 90 Hz vermeiden; Raumhall kann sich addieren |
| Nachrichten / Editorial / Datenvisualisierung | `mechanical_tech` (trocken) | D | ruhig | kein oder sehr leises Pad | Zähler = `progress`, Diagramme = Plink pro Takt |

## 2. So lesen Sie die Identität und wandeln sie in Parameter um
| Visuelle Hinweise | Bedeutung | Parameter |
|---|---|---|
| Abgerundete geometrische Schrift, pastellfarbene / cremefarbene Hintergründe | freundlich, sanft | `bright 0.9–1.0`, `wood 0.5–0.7`, eher langer Nachklang |
| Kräftiges elektrisches Blau / Violett | modern, energiegeladen | pentatonisches Dur beibehalten, Glitzern erlaubt |
| Schwarz/Gold, Serifenschrift, langsame Überblendungen | Luxus | um −3…−6 transponieren, `bright 0.5–0.7`, `long_rt 3`, weniger Ereignisse |
| Monospace, Terminal-UI | Entwickler | `mechanical_tech`, `text_burst` fürs Tippen |
| Federndes Überschwingen, Sticker, Emojis | verspielt | `playful_pop`, Pling-Läufe, kürzerer Nachklang |
| Starke Unschärfe / Tiefenschärfe | luftig | mehr `whoosh` (weich), Hall verstärken |
| Harte Schnitte / Glitch | prägnant | Wumms+Rastung, `long_wet` ↓, wenig Rückwärtsklang |
| Maskottchen / Figur | Persönlichkeit | gib ihm eine *Stimme*: ein einzigartiges 2-Noten-Motiv (Plopp + Glocke eine Quinte höher), das bei jedem Auftritt wiederverwendet wird |
| Lange Zähler / Dashboards | Daten | `progress`; ein Klang pro KPI-Einblendung |

## 3. Eine benutzerdefinierte Palette erstellen
Kopiere `palettes/soft_gear.json` und ändere:
| Feld | Wirkung | Bereich / Empfehlung |
|---|---|---|
| `transpose` | Halbtöne, verschiebt die gesamte Klangwelt | −7…+7 (D ist die Referenztonart) |
| `main_gain_db` / `depth_gain_db` | Balance zwischen hoher und tiefer Ebene | −6…+3 |
| `depth_enabled` | tiefe Ebene ausblenden | false = nur luftig |
| `reverb.long_rt` / `long_wet` | Nachhallfahne: Länge & Anteil | rt 0.6–3.2 s, wet 0.5–1.2 (≥1.3 wird matschig) |
| `reverb.short_rt` / `short_wet` | Raum um die Ticks | 0.15–0.35 / 0.5–0.9 |
| `pad_db`, `pad_lowpass` | Lautstärke / Dunkelheit des Klangbetts | −30…−20, 900–2200 Hz |
| `voice.wood` | Anschlag in den Rastungen | 0.2 (glasig) … 1.0 (haptisch) |
| `voice.bright` | Höhenanteil von Glocken/Ticks | 0.6 (dunkel) … 1.4 (glänzend) |
| `voice.bell_detune` | Stereobreite der Glocken | 0.0015…0.004 |
| `master.hp / lp` | Filterung | hp 50–60, lp 9.5–16 kHz |
| `master.lufs` | Ziellautheit | −18 (Kino) … −14 (Social Media) |

Übergib es mit `--palette path/to/my.json`. Nicht angegebene Felder erhalten den Standardwert `soft_gear`.

## 4. Tonleitern (ersetzen Sie den Tonvorrat, indem Sie die Notennamen im Sheet bearbeiten, oder verwenden Sie einfach `transpose`)
| Stimmung | Tonleiter (beginnend beim Grundton) | Pad-Akkorde |
|---|---|---|
| warm, freundlich, optimistisch (Standard) | D E F
## A B (Dur-Pentatonik) | Dadd9, Gadd9, Bm7 |
| luftig, verträumt | D E F
## G
| ruhig, leicht melancholisch | D E F A (mollartige Pentatonik) → B-Moll-Pentatonik B D E F
| angespannt, elegant (filmisch) | A C D E G (Moll-Pentatonik) | Am(add9), Fmaj7 |
Mische niemals zwei Tonarten in einem Video. Kontrastierende Abschnitte (der „alte Weg“) ändern den *Pad-Akkord und die Lage*, nicht die Tonart.

**A. „Fintech-App-Demo, vertrauenswürdig, dezent, Apple-artig.“** Palette `glass_minimal` (F). Ereignisse: sanfter Akkord beim Anzeigen des Kontostands,
ein einzelnes Einrasten+Funkeln bei jeder Bestätigung, 2 aufsteigende Glockentöne bei „Zahlung erfolgreich“, keine Ticks, `depth_gain_db −4`. ~-16.5 LUFS.

**B. „Game-Launcher-Trailer-Reel, unterhaltsam, energiegeladen, für Instagram.“** `playful_pop` (+5), `master.lufs −14`, Plink-Läufe bei
jedem Kartenwechsel, ratchet_decel bis zum Einrasten des Titels, `main_gain_db +1`, 9:16 → Hook-Hit bei 0.3 s.

**C. „Luxus-EV-Konfigurator, tief und filmisch.“** `premium_dark`, insgesamt 6–8 Ereignisse, 3 s lange Anschwellungen bei jedem Farbwechsel,
`depth_gain_db +2`, `long_rt 3.0`, keine Funkelklänge über A5.

**D. „Developer-CLI-Launch, präzise, viel Tippen.“** `mechanical_tech`, `text_burst` für jede Befehlszeile, `progress`
für Installationen, ein abschließendes Einrasten+Akkord beim Logo, fast kein Hall.

Benachrichtigungstöne bei jeder Bewegung · 3+ verschiedene Tasten · Hall lauter als das Direktsignal · Höhen über 4 kHz mit einem Anteil lauter
als −18 dB · alles unter 80 Hz · dasselbe Sample/Timbre für verschiedene Aktionen · ein Treffer bei jedem Frame einer Unschärfe ·
den Klang an der *Textbedeutung* statt an der *Bewegung* ausrichten · ohne Messungen ausliefern.
