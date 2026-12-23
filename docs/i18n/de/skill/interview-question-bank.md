
# Fragenkatalog für Interviews (nur fehlende Informationen abfragen – max. 3 Fragen, eine Nachricht)

Prinzip: Nutzer beschreiben **Klang als etwas Körperliches oder als Gefühl**, niemals mit Audiobegriffen. Das überzeugende Briefing aus
dem Referenzprojekt war ein einziger Satz: *"als würdest du ein neues, perfektes, präzisionsgefertigtes Zahnrad drehen — leicht, weich, geschmeidig."*
Deine Aufgabe ist es, diesen Satz (oder eine ähnliche Formulierung) in ≤ 1 Austausch herauszulocken.

Format: Verwende das Tool des Hosts für antippbare Auswahlmöglichkeiten, falls vorhanden, andernfalls eine nummerierte Liste. Füge immer „oder beschreibe es auf deine Weise“ hinzu.
Frage in der Sprache des Nutzers (Beispiele unten sind zweisprachig). Frage nicht nach Dingen, die im Video zu sehen sind.

## Q1 — Das Objekt (Gefühl)  *(diese Frage fast immer stellen, sofern keine Metapher vorgegeben wurde)*
EN: "Wenn dieser Klang ein physischer Gegenstand wäre, welchem käme er am nächsten?"  
AR: "لو كان الصوت شيئاً ملموساً، أيّهم الأقرب؟"
1. Perfektes neues Getriebe / Klicks aus Holz und Metall, weich — **ترس جديد ناعم** → `soft_gear`
2. Glas / Wassertropfen / luftig — **زجاج وماء وهواء** → `glass_minimal`
3. Süßigkeiten / Blasen / federnd — **فقاعات ومرح** → `playful_pop`
4. Samt / filmisch / luxuriös — **مخمل وسينمائي وفخم** → `premium_dark`
5. (Freitext) z. B. „Papier“, „Tastatur“, „Klavier“, „Stoff“, „Magie“

## Q2 — Energie & Dichte
EN: "Wie belebt soll es klingen?"  AR: "كم تريد الصوت مزدحماً؟"
1. Ruhig — nur die wichtigen Momente → Dichte ×0.5 (Ticks auslassen, Übergänge und Logo beibehalten)
2. Sanft und fließend — ein weicher Klang für jede Bewegung (Standard) → wie in der Referenz
3. Reichhaltig und lebhaft — vielschichtig, jedes Detail hat einen Klang → Ticks zu jeder Einblendung, Plinks zu jedem Element und Glitzern hinzufügen

## Q3 — Tiefe / Körper
EN: "Leicht und luftig oder mit warmer Tiefe im Bassbereich?"  AR: "خفيف وهوائي، أم مع دفء وعمق سفلي؟"
1. Nur leicht und luftig → `depth_enabled:false`
2. Etwas Wärme im Untergrund (Standard) → Tiefenereignisse an wichtigen Stellen, `depth_gain_db 0`
3. Tief und filmisch → viele Tiefenereignisse, `depth_gain_db +2`, Aufblühen bei Übergängen

## Optional (nur nachfragen, wenn die Antwort Entscheidungen beeinflusst)
- Wo wird es abgespielt? (Telefon / Social-Reel / Website-Hero / große Leinwand) → Lautheitsziel (-14 Social, -16.5 Standard, -18 Kino)
- Gibt es Voice-over oder Musik? → Ducking, 1–4 kHz freihalten, nach dem Stem fragen
- Eine Referenz, die dir gefällt? (ein Produkt-Sound, eine App, ein Film) → um eine konkrete Nennung bitten; einer Klangpalette zuordnen + anpassen
- Markenadjektive (3 Wörter) → beim Benennen von Metaphern als Checkliste verwenden
- Soll es sich *neu*, *vertrauenswürdig*, *spaßig*, *luxuriös* anfühlen? → spaßig: um +3..+5 transponieren; vertrauenswürdig: Dur-Tonart, kein dissonantes Funkeln; luxuriös: tiefer, längeres Ausklingen

## Metaphernwörterbuch (Nutzerwörter → Design)
| Wörter (EN / AR) | Bedeutung im Klang | Palette / Anpassung |
|---|---|---|
| Getriebe, Mechanismus, konstruiert / ترس، ميكانيكي مثالي | regelmäßige Klicks, einrastende Ratschen | `soft_gear` (Standard) |
| weich, seidig, sanft / ناعم، حريري، سلس | langsame Einschwingvorgänge, tiefpassgefiltert, überlappende Ausklänge | `master.lp` 12–14 kHz, langer Hallausklang |
| Glas, Kristall / زجاج، كريستال | Glocken mit inharmonischen Teiltönen, luftige Höhen | `glass_minimal` |
| Wasser, Tropfen / ماء، قطرات | Plopps mit aufwärts gleitender Tonhöhe, fließende Zischlaute | `glass_minimal` + mehr `pop` |
| Papier, Stoff / ورق، قماش | `paper`-Ausbrüche, trockener kurzer Ausklang | benutzerdefiniert: Holz↑ Hall↓ |
| Tastatur, Tippen / كيبورد | `keytick`/`text_burst`, leise | beliebig |
| Magie, Glitzern / سحر، لمعان | Glitzern (hohe Glocke, umgekehrte Akkorde), anschwellende Pads | `glass_minimal` + `reverse`-Akkorde |
| Premium, teuer / فخم | Zurückhaltung, tiefe Lage, lange Ausklänge, Raum | `premium_dark` |
| verspielt, Kinder / مرح، أطفال | hohe Lage, Plopps, kurzer Ausklang | `playful_pop` |
| Technik, KI, futuristisch / تقني، ذكاء اصطناعي | knackiger Schlag, Glissando-Riser, trockener Raum | `mechanical_tech` |
| tief, warm, gemütlich / عميق، دافئ | Tiefenschicht, Aufblühen, tiefes Pad | Tiefe +2 |
| komfortabel, entspannend / مريح | wenige Anschläge, langes Pad, nichts über -26 dB in den Höhen | ruhige Dichte |

## Nach der Auslieferung — EINE gezielte Rückfrage stellen

Welchen Markdown-Überschriftentext soll ich übersetzen?
Niemals „Was denkst du?“. Biete einen konkreten nächsten Schritt an: *„Möchtest du mehr Tiefe bei den Übergängen oder weichere Höhen?“*
Die v2 des Referenzprojekts (die „Tiefenebene“) entstand aus einem solchen Satz des Nutzers:
„Füge leise, sanfte Klänge hinzu, die sich vom leicht hohen Ton unterscheiden und die Tiefe stark verändern.“
