# Bibel

Kanalname: **TeachingFinanzen** (@TeachingFinanzen). Slogan: „Geldfragen, ehrlich nachgerechnet.“ (Vorschlag)
Markenfarben: Nachtblau #020F20, Hellblau #6FCEFF, Tiefblau #1E88D2, Weiß. Schrift der Marke: Figtree.
Versprechen: „Was wäre, wenn …“ mit deinem Geld. Eine Szene, eine echte Rechnung, eine Pointe.

## Format
- Shorts 1080x1920, 30 fps, 30 bis 45 Sekunden (eigene Festlegung, Länge der Vorbild-Shorts ist nicht belegt).
- Später 16:9 mit etwa 3 Minuten.

## Figur und Welt
- **Du**: nie als Gesicht, nur Hände, Zimmer, Handy, Einkaufswagen.
- **Bon**: ein Kassenbon auf dünnen Beinen, höflich, unausweichlich. Seine Regel: „Ich stelle nur zusammen.“ Kostet etwas, wird er länger.
- Kein Günter, kein Hut, keine laufende Landkarte, keine Figur im gelben Hoodie.

## Look
- Flaches 2D-Motion-Design. Grund Mattschwarz #0E1116, Geld Babyblau #8FD3FF, Verlust Rot #FF4D4D, Papier #F4F1E8.
- Schrift: Archivo Black für große Wörter, Inter für Kleines.
- HUD oben: immer ein Eurowert, der sich sichtbar ändert.
- Untertitel 1 bis 4 Wörter, Schlüsselwort blau, Verlust rot.
- Sichere Zone: x 120 bis 888, y 288 bis 1248, unter y 840 nur bis x 780.

## Hook-Regeln
1. Bild 0 zeigt Betrag und Szene, keine leere Fläche, kein Logo, keine Begrüßung.
2. In 2 Sekunden: Lage und Zahl. Bis Sekunde 5: der Widerspruch.
3. Die Auflösung kommt frühestens nach zwei Dritteln.

## Aufbau
Lage und Zahl, Widerspruch, zwei falsche Verdächtige mit Stempel, Beweis (Rechnung sichtbar), Pointe mit Fachwort, A/B/C-Frage.
Mindestens alle 3 Sekunden ändert sich das Bild deutlich.

## Titel-Formel
**Lage. Zahl. Störung.** 6 bis 12 Wörter, höchstens ein Emoji. Fachwörter nie im Titel.

Ab Folge 3: Hinter dem Titel stehen immer genau zwei passende Hashtags, einer zum Thema und `#finanzen`, zum Beispiel `#abo #finanzen`. Die Hashtags zählen nicht zu den 6 bis 12 Wörtern, der ganze Titel bleibt unter 100 Zeichen. Die Hashtags am Ende der Beschreibung bleiben zusätzlich.

## Thumbnail
Ein Motiv, ein Eurobetrag, höchstens 4 Wörter, genau ein rotes Element.

## Zahlen und Ehrlichkeit
- Jede Zahl mit Quelle, Zeitraum und Stand in der Beschreibung. Annahmen heißen im Bild „Annahme“.
- Erklären, keine Anlageberatung, keine Produktempfehlung, keine Panik.
- Szenen sind erfunden und als Trickfilm erkennbar. Wirkt etwas realistisch: Häkchen für synthetische Inhalte setzen.
- Jede Folge braucht eigene Szene, eigene Rechnung, eigene Pointe.

## Sprache und Stimme
- Vollständige, natürliche Sätze. Laut lesen: Würde man das so sagen?
- Keine Verkürzungen wie „unterm“, keine gesprochenen Jahreszahlen, höchstens ein langes Zahlwort pro Satz.
- Sprechtempo normal, nicht künstlich beschleunigt.
- Jeder Satz wird per Spracherkennung gegengeprüft (bau/wahl.py). Was sie falsch versteht, wird umformuliert.

## Gefühl und Mimik (ab Folge 2)
- Jede Folge beginnt bei einem Gefühl, das jeder mit Geld kennt: Stress, Scham, Ärger, Erleichterung.
- Bon zeigt deutliche Mimik: genervt, mitleidig, ertappt, triumphierend.
- Vorschaubild: 2 bis 3 große Wörter, ein Gesicht mit klarem Ausdruck, wenige Farben.

## Sprechpausen

Pausen folgen dem Sinn, nicht dem Zufall der Stimme. Richtwerte (Stille in der Tonspur):

- Komma oder Sinnschritt im Satz: 0,15 bis 0,2 s
- Satzende: 0,45 bis 0,6 s, im Einstieg etwas knapper (ab 0,35 s)
- Vor einer Pointe oder nach einer Frage: 0,55 bis 0,7 s
- Antworten A, B, C: zwischen den Antworten 0,5 s, zwischen Buchstabe und Zahl nur 0,2 s
- Nie mitten in einem Laut schneiden. Geräusche liegen in der Pause, nicht auf dem Wort.

Werkzeug: `folge02/bau/pausen.py` setzt die Pausen nach der Aufnahme. Danach immer messen (silencedetect) und per Spracherkennung gegenprüfen.

## Schluss

Nach der A/B/C-Frage folgt immer ein gesprochener Satz wie „Schreib deinen Tipp in die Kommentare.“, mit sichtbarer Kommentarblase. Die Auflösung wird im Video nicht verraten.

Ab Folge 3 kommt danach ein kurzer Abo-Satz, höchstens zwei Sekunden, immer mit einem Grund und passend zum Thema der Folge, zum Beispiel „Und abonnier, dann verpasst du Bons nächste Rechnung nicht.“ Jede Folge formuliert ihn neu. Der Like wird nicht gesprochen, sondern nur gezeigt, etwa als Daumen von Bon.

Nie am Anfang oder mitten in der Geschichte um Abo oder Like bitten. Nichts versprechen, was nicht kommt. In der Beschreibung steht dazu eine Zeile: „Abonnier TeachingFinanzen für die nächste Rechnung.“

Für Folge 3 (vergessene Abos) bietet sich an: „Und dieses Abo kostet wirklich nichts.“ mit Bon neben einem Abo-Knopf.

## Immer andere Zahlen

Jede Folge nutzt soweit möglich andere Ausgangsbeträge, Ergebnisse und Antwortwerte als alle früheren. Vor dem Skript die Liste „Schon benutzte Beträge“ in `serienplan.md` lesen, danach ergänzen. Auch der richtige Buchstabe wechselt. Ausnahme: amtliche Werte wie Zinssätze oder Freigrenzen bleiben, wie sie sind.
