
# Handwerk: den Client verstehen und den Sound fertigstellen

Lesen Sie dies vor dem Interview und erneut vor der Auslieferung. Zahlen in Klammern verweisen auf `sources.md`.
Zeilen ohne Zahl beschreiben Resoluis eigene Arbeitsweise.

## 1. Den Client verstehen

Ein vages Briefing ist keine kreative Freiheit [2]. Finden Sie heraus, was der Kunde tatsächlich möchte, bevor Sie einen Klang auswählen.

**Finden Sie es heraus (zuerst anhand des Videos, fragen Sie dann nur nach, was noch fehlt, höchstens 3 Fragen):**
- Essenz: Worum geht es bei dem Produkt, in einem Satz? [1]
- Emotion: Was soll der Zuschauer fühlen? [1]
- Ästhetik: Welche Klänge würden zur Optik passen (Cartoon, minimalistisch, technisch)? [1][2]
- Rolle des Klangs: Trägt er das Stück oder unterstützt er Musik und Stimme? [2]
- Ausspielort: Wo wird es abgespielt und über welche Lautsprecher? [1][3]
- Referenzen: Falls vorhanden, 2-3 davon und was ihnen an jeder gefällt [3].

**Wenn Worte nicht ausreichen:** Vertonen Sie die wichtigsten 3-4 Sekunden in zwei deutlich unterschiedlichen Richtungen und
lassen Sie den Kunden wählen. Stile anhand des Bildes auszuprobieren, ist der Weg zu einem gemeinsam erstellten Styleguide [2].

**Achten Sie auf das Feedback, nicht auf die Wortwahl.** „Zu kindisch“ bezieht sich auf das Register und die Helligkeit; „leer“ kann
sich auf die Tiefe oder die Dichte beziehen. Ändern Sie pro Version eine Sache und benennen Sie sie.

**Fassen Sie das Briefing** in einem kurzen Absatz zusammen, bevor Sie einen langen Render erstellen, wenn etwas unklar ist.

## 2. Den Klang dieses bestimmten Videos beherrschen

**Den entscheidenden Moment finden.** Entscheide, welcher einzelne Moment sitzen muss (Logo, Ergebnis, Hauptaktion). Jedes andere Geräusch
bleibt darunter.

**Stille ist Teil des Designs** [1]. Setze Sound sparsam ein [1]. Der visuelle Stil bestimmt, wie viele Details das
Stück braucht: Klare, minimalistische Bilder brauchen eine spärliche Tonspur, zu viele Details führen zu Maskierung [2].
Lass Sounds weg, die ohnehin von Musik überdeckt würden [2].

**Eine Bewegung wie eine Bewegung klingen lassen.** Ein Übergang braucht ein Gefühl von Tiefe und Bewegung, mit einer Hüllkurve wie
bei etwas, das vorbeizieht; vorwärts und rückwärts müssen unterscheidbar sein [1].

**Wiederholungen überstehen.** Wiederkehrende Sounds dürfen das Ohr nicht ermüden [1]. Bei schnellem Tippen jede Taste
etwas leiser machen [1].

**Synchronisieren.** Zuschauer nehmen verfrühten Sound früher wahr als verspäteten: Broadcast-Tests ergaben eine Erkennung nach etwa 45 ms
zu früh und 125 ms zu spät sowie eine Akzeptanz bei etwa 90 ms zu früh und 185 ms zu spät [4]. Das sind Broadcast-
Grenzwerte, keine Designvorgabe. Ziele auf den Ankunftsframe, halte Abweichungen innerhalb von +/-50 ms und entscheide dich im Zweifelsfall für einen
Frame zu spät statt zu früh. Kleine Verschiebungen können verändern, wie sich eine Interaktion anfühlt – probiere sie aus [1].

**Kleine Lautsprecher.** Handy-Lautsprecher geben tiefe Frequenzen schlecht wieder; filtere daher heraus, was nicht hörbar ist, und teste
auf dem Zielgerät [1].

**Lautheit.** Der Standardwert (-16.5 LUFS, -1.5 dBTP) liegt nahe am Richtwert für kurze Online-Inhalte von bis zu
-16 LUFS mit -1 dBTP [5]. Eine Plattform- oder Kundenspezifikation hat immer Vorrang.

**Premium bedeutet Zurückhaltung.** Weniger Ereignisse und kontrollierte Ausklänge. Ein längerer Hall ist bei einem Schlüsselmoment in Ordnung, aber nur,
wenn der Ausklang vor dem nächsten Ereignis verklungen ist.

## 3. Selbstprüfung vor der Auslieferung
- Jeder Sound beantwortet die Frage: „Was auf dem Bildschirm hat diesen Sound ausgelöst?“
- Der Hero-Moment ist eindeutig am stärksten, ohne unangenehm hervorzustechen.
- Beim Stummschalten jeder Ebene würde etwas fehlen; andernfalls lösche diese Ebene.
- Ausklänge verwischen nicht das nächste Ereignis.
- Auch nach dreimaligem Abspielen hintereinander klingt nichts unangenehm (bitte den Nutzer um eine Prüfung: Du misst, er hört zu).
- Pegel und Offsets bestehen `verify.py`.

Bitte den Kunden eine Weile mit wiederholten UI- oder Benachrichtigungstönen leben lassen, bevor ihr sie festlegt [1].
