# Ablauf für jede neue Folge

1. `git pull`, dann `bash einrichten.sh`. Danach liegt die Werkstatt unter `/home/claude/kanal`.
2. `bibel.md`, `serienplan.md`, `technik.md` und das `skript.md` der letzten Folge lesen.
3. Nächste Folge: höchste vorhandene Nummer `folgeNN` plus 1, Thema aus `serienplan.md`.
4. Skript mit eigener Szene, eigener Rechnung und eigener Pointe. Jede Zahl an der Originalquelle prüfen, Stand notieren, nachrechnen. Beträge wählen, die noch nicht in der Liste „Schon benutzte Beträge“ stehen. Nicht belegbar: Thema überspringen und das melden.
5. Neues Projekt laut `technik.md` anlegen. `folge01/bau/` ist das Muster für Technik (Sprachzeiten, Untertitel, Geräusche), nicht für Szenen.
6. Stimme nur mit `bau/stimme_frei.py` (Coqui Thorsten, Apache 2.0). Nie Piper „thorsten high“. Falsch verstandene Sätze umformulieren. Danach Sprechpausen laut `bibel.md` setzen (`folge02/bau/pausen.py`).
7. Rendern: 1080x1920, 30 fps, 30 bis 55 Sekunden. Bilder aus dem fertigen MP4 ansehen: Hook ab Bild 0, Widerspruch bis Sekunde 5, Text lesbar und in der sicheren Zone, keine leeren oder stehenden Bilder, Lautheit -16 bis -13 LUFS.
8. `videos/folgeNN.mp4`, Thumbnail, `folgeNN/skript.md` und `folgeNN/upload.md` ablegen, `serienplan.md` aktualisieren, nach `main` hochladen. Keine persönlichen Angaben, der Speicher ist öffentlich.
9. In Metricool als ENTWURF anlegen. Veröffentlicht wird erst nach Freigabe.
