---
title: "Google Sheets für Anfänger: Das komplette Tutorial Schritt für Schritt"
description: "Zum ersten Mal mit Google Sheets? Lernen Sie die Grundlagen in einer Anleitung: Daten eingeben, Formeln, Formatierung, Sortieren, Filter, Teilen und nützliche Tastenkürzel."
category: google-sheets
image: /images/google-sheets-for-beginners-tutorial.png
imageAlt: "Titelillustration eines Google-Sheets-Tutorials für Anfänger mit einer Tabelle, einer Summenformel und einer Formatierungsleiste."
tags: ["Google Sheets Tutorial", "Anfänger", "Tabellenkalkulation", "Studierende"]
publishedDate: 2026-11-30
seoTitle: "Google Sheets für Anfänger: Tutorial Schritt für Schritt"
seoDescription: "Google Sheets von Grund auf lernen: Daten, SUMME und MITTELWERT, Formatierung, Sortieren, Filter, Teilen und Tastenkürzel. Klare Anleitung für Einsteiger."
featured: true
status: published
---
Google Sheets ist eine kostenlose Tabellenkalkulation, die im Browser läuft. Sie können damit ein Budget führen, Noten festhalten, einen kleinen Betrieb organisieren oder eine Aufgabenliste mit dem Team teilen. Weil die Datei automatisch gespeichert wird und online liegt, öffnen Sie dieselbe Tabelle am Smartphone, am Laptop oder am Arbeitsplatzrechner.

Dieses Tutorial führt Sie von einer leeren Tabelle zu einer nützlichen, teilbaren Übersicht. Vorkenntnisse sind nicht nötig.

## Schritt 1: Erste Tabelle erstellen

1. Öffnen Sie **sheets.google.com** und melden Sie sich mit einem Google-Konto an.
2. Klicken Sie auf **Leere Tabelle**.
3. Klicken Sie oben links auf „Unbenannte Tabelle“ und vergeben Sie einen klaren Namen, zum Beispiel `Klassennoten`.

Eine Tabelle ist ein Raster. Jedes Kästchen ist eine **Zelle**, jede waagerechte Linie eine **Zeile** (1, 2, 3) und jede senkrechte Linie eine **Spalte** (A, B, C). Die Adresse einer Zelle besteht aus Spalte und Zeile, zum Beispiel `B2`.

## Schritt 2: Daten eingeben

Klicken Sie in eine Zelle und tippen Sie. Mit **Eingabe** gehen Sie nach unten, mit **Tab** nach rechts. Geben Sie diese Tabelle ab **A1** ein:

| Name | Mathe | Naturwissenschaften | Gesamt | Durchschnitt |
|---|---|---|---|---|
| Asha | 78 | 85 | | |
| Ben | 64 | 72 | | |
| Chen | 91 | 88 | | |

Schreiben Sie die Überschriften in die erste Zeile, pro Zelle nur eine Information, und lassen Sie keine leeren Zeilen in der Tabelle. So funktionieren Sortieren, Filtern und Formeln später zuverlässig.

## Schritt 3: Die ersten Formeln

Jede Formel beginnt mit `=`. Klicken Sie auf **D2** und tippen Sie:

```text
=SUMME(B2:C2)
```

Drücken Sie die Eingabetaste. Das Ergebnis ist **163** (78 + 85). Klicken Sie nun auf **E2** und tippen Sie:

```text
=MITTELWERT(B2:C2)
```

Das Ergebnis ist **81,5**. Um die Formel nach unten zu kopieren, markieren Sie D2:E2 und ziehen das kleine Quadrat unten rechts bis Zeile 4. Sheets passt die Zellbezüge jeder Zeile automatisch an. Sie sollten Folgendes sehen:

| Name | Gesamt | Durchschnitt |
|---|---|---|
| Asha | 163 | 81,5 |
| Ben | 136 | 68 |
| Chen | 179 | 89,5 |

Probieren Sie weitere aus:

```text
=MAX(B2:B4)      → 91, die beste Mathenote
=MIN(B2:B4)      → 64, die schlechteste Mathenote
=RUNDEN(MITTELWERT(B2:B4); 1)   → 77,7, der Klassendurchschnitt in Mathe
```

<div class="callout">

**Wichtig:** Funktionsnamen und das Trennzeichen für Argumente hängen von der Sprache und den Ländereinstellungen Ihrer Tabelle ab. In deutschen Einstellungen ist das Trennzeichen meist das Semikolon (`;`). Meldet eine Formel einen Parsing-Fehler, ersetzen Sie `;` durch `,`.

</div>

## Schritt 4: Übersichtlich formatieren

- Markieren Sie die Kopfzeile und klicken Sie auf **Fett** (oder Strg + B).
- Über **Format → Zahl** zeigen Sie Währung, Prozent oder Datum an.
- Mit der Schaltfläche **Füllfarbe** färben Sie die Kopfzeile ein.
- Doppelklicken Sie auf die Linie zwischen zwei Spaltenbuchstaben, um die Breite automatisch anzupassen.

## Schritt 5: Kopfzeile fixieren

Wird die Tabelle lang, verschwinden die Überschriften beim Scrollen. Klicken Sie auf **Ansicht → Fixieren → 1 Zeile**, damit sie sichtbar bleiben.

## Schritt 6: Sortieren und filtern

- **Sortieren:** Markieren Sie die Tabelle und wählen Sie **Daten → Bereich sortieren → Erweiterte Optionen zum Sortieren von Bereichen**. Aktivieren Sie „Daten enthalten Kopfzeile“ und sortieren Sie nach Gesamt von Z bis A, um das beste Ergebnis oben zu sehen.
- **Filtern:** Markieren Sie die Tabelle und klicken Sie auf **Daten → Filter erstellen**. In den Überschriften erscheinen kleine Pfeile, mit denen Sie nur bestimmte Zeilen anzeigen.

## Schritt 7: Mit bedingter Formatierung hervorheben

Um Gesamtwerte unter 140 rot zu färben, markieren Sie **D2:D4**, wählen **Format → Bedingte Formatierung**, setzen die Regel **Ist kleiner als** `140`, wählen eine rote Füllung und klicken auf **Fertig**. Bens 136 wird hervorgehoben.

## Schritt 8: Tabelle teilen

Klicken Sie auf die grüne Schaltfläche **Teilen**, geben Sie eine E-Mail-Adresse ein und wählen Sie eine Rolle:

| Rolle | Darf bearbeiten? |
|---|---|
| Betrachter | Nein, nur lesen |
| Kommentator | Darf kommentieren, aber keine Daten ändern |
| Bearbeiter | Ja, volle Bearbeitung |

Haben Sie einen Fehler gemacht, gehen Sie über **Datei → Versionsverlauf → Versionsverlauf ansehen** zu einer früheren Fassung zurück.

## Tastenkürzel, die sich lohnen

| Windows | Mac | Funktion |
|---|---|---|
| Strg + Z | Cmd + Z | Rückgängig |
| Strg + C / V | Cmd + C / V | Kopieren und Einfügen |
| Strg + Umschalt + V | Cmd + Umschalt + V | Nur Werte einfügen |
| Strg + ; | Cmd + ; | Heutiges Datum einfügen |
| Strg + Leertaste | Ctrl + Leertaste | Spalte markieren |
| Umschalt + Leertaste | Umschalt + Leertaste | Zeile markieren |

## Häufige Anfängerfehler

- **Zahlen mit Symbolen eintippen** (etwa `50 €`). Geben Sie 50 ein und formatieren Sie die Zelle.
- **Zellen verbinden** innerhalb einer Datentabelle. Das stört Sortierung und Formeln.
- **Leere Zeilen** mitten in der Tabelle lassen.
- **Das Ergebnis statt der Formel eintippen.** Die Zahl aktualisiert sich nicht, wenn sich die Daten ändern.

## Wie es weitergeht

Wenn Sie sicher sind, lesen Sie die [10 Funktionen, die jeder Kleinunternehmer kennen sollte](/google-sheets/google-sheets-functions-small-business/) und die [12 Excel-Formeln für neue Mitarbeitende](/excel/excel-basic-formulas-for-beginners/) (beide auf Englisch).
