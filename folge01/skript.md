# Folge 1: 10.000 € unterm Bett

Titel: **10.000 € unterm Bett. Niemand war dran. 1.797 € fehlen.**

| # | Satz | Bild | HUD |
|---|---|---|---|
| 1 | Was passiert, wenn zehntausend Euro fünf Jahre unter deinem Bett liegen? | Bett, Scheine flattern in den Karton, Kalender reißt 2020 bis 2025 ab | 10.000 € |
| 2 | Niemand war dran. Aber es fehlen fast achtzehnhundert Euro. | Karton zu, HUD zuckt rot | -1.797 € |
| 3 | Der erste Verdächtige: ein Einbrecher. Nein, denn auf dem Karton liegt dicker Staub. | Schatten mit Taschenlampe, Stempel UNSCHULDIG | Verdächtiger 1 von 3 |
| 4 | Der zweite Verdächtige: Das bist du. Auch nicht. Du hattest den Karton schon lange vergessen. | Zwei Hände, Stempel UNSCHULDIG | 2 von 3 |
| 5 | Also zählst du nach. Zehntausend Euro. Jeder Schein ist noch da. | Scheine fächern auf, Haken | 10.000 € |
| 6 | Dann gehst du einkaufen. Und dort wartet schon der Kassenbon. | Bon tritt ins Bild und wird länger | 3 von 3 |
| 7 | Ein Einkauf für hundert Euro kostet fünf Jahre später im Schnitt fast hundertzweiundzwanzig Euro. | Zwei Balken 100 und 121,90 | Preise 2020 bis 2025 |
| 8 | Für deine zehntausend Euro bekommst du also nur noch so viel wie früher für achttausendzweihundert. | 10.000 : 1,219 = 8.203 sichtbar | Kaufkraft 8.203 € |
| 9 | Im Haus war nie ein Dieb. Der Täter heißt Inflation. | Bon verbeugt sich, Wort INFLATION | -1.797 € |
| 10 | Und was passiert auf einem Konto ohne Zinsen? Fehlt dir dort A: weniger? B: genauso viel? Oder C: mehr? | Drei Antwortkarten | A B C |

Auflösung im angepinnten Kommentar: B, denn ohne Zinsen verliert das Konto dieselbe Kaufkraft.

## Rechnung und Quelle
- Verbraucherpreisindex (2020 = 100), Jahresdurchschnitt 2025: 121,9. Statistisches Bundesamt, Tabelle Stand 10.12.2026.
- 10.000 / 1,219 = 8.203,45 €. Differenz 1.796,55 €, gerundet 1.797 €.
- Vergleich Jahresdurchschnitt 2020 mit 2025, also fünf Jahre. Durchschnittlicher Warenkorb, die persönliche Teuerung kann abweichen.

## Umsetzung (Stand Video)
- Gesprochener Text wie in der Tabelle. Für die Aussprache bekommt Piper bei „Bon“ die Schreibweise „Bong“ (sonst klingt es laut Lautschrift wie „Bohn“).
- Untertitel zeigen Zahlen als Ziffern, wiederholen aber nie den Betrag im HUD. Darum weichen sie teils vom Gesprochenen ab: Satz 1 „fünf Jahre unterm Bett“ (ab Bild 0), Satz 5 ohne „Zehntausend“, Satz 7 „im Schnitt gekostet hat“, Satz 8 „Dein Geld kauft“.
- HUD-Label am Anfang: „Was wäre, wenn …“
- Am Schluss steht zusätzlich, nicht gesprochen: „Und du? A, B oder C?“
- HUD abweichend von der Tabelle: Verdächtigenzähler steht als Schild neben dem Eurowert (Satz 3, 4: -1.797 €). Satz 6: Kassensumme zählt auf 100,00 €. Satz 7: 100,00 auf 121,90 €. Satz 10: „Unterm Bett fehlen -1.797 €“.
- Neu bauen: im Ordner bau `python3 build.py && python3 sfx.py`, danach check und render. Stimme nur bei Textänderung neu (`stimme.py`), jede Erzeugung klingt leicht anders.
