# Technik: HyperFrames 0.10.83 (Stand 31.12.2026)

Herkunft geprüft: npm `hyperframes`, github.com/heygen-com/hyperframes, Maintainer u. a. vance@heygen.com, Apache-2.0.
Umgebung: node 22.24, ffmpeg 6.1.1, 2 Kerne, 7,8 GB RAM. Telemetrie ist abgeschaltet.

## Funktionierende Befehle (im Projektordner, z. B. /home/claude/kanal/folge01)

```bash
export DO_NOT_TRACK=1                     # Telemetrie aus
npx hyperframes lint                      # schnelle statische Prüfung
npx hyperframes check                     # Pflichtprüfung: Lint, Laufzeit, Layout, Kontrast, Audio
npx hyperframes snapshot --at 0,1.5,3     # PNGs unter .hyperframes/artifacts/snapshots/<id>/
npx hyperframes render -o renders/folge01.mp4 --fps 30 --quality high
npx hyperframes render --start 3 --end 6 --quality draft -o renders/teil.mp4   # nur Ausschnitt (laut Hilfe, nicht getestet)
npx hyperframes docs data-attributes      # Doku offline
```

Neue Folge (danach GSAP lokal ablegen, siehe Stolperfallen):

```bash
cd /home/claude/kanal
npx hyperframes init folge02 --non-interactive --example blank --resolution portrait --skip-skills
mkdir -p folge02/assets && cp folge01/assets/gsap.min.js folge02/assets/
sed -i 's#https://cdn.jsdelivr.net/npm/gsap@[^"]*#assets/gsap.min.js#' folge02/index.html
```

`--resolution landscape` ergibt 1920x1080.

## Browser

Rendern braucht Chrome. Verwendet wird das vorhandene /usr/bin/google-chrome (Chrome for Testing 159), kein Download nötig.
Testrender (2 s, 60 Bilder): 7,7 s. Mit chrome-headless-shell 6,0 s, also kaum schneller. Aufwendige Szenen dauern länger.

## Pflichtstruktur

- Wurzel: `data-composition-id`, `data-start="0"`, `data-duration`, `data-width`, `data-height`. `data-duration` bestimmt die Videolänge.
- Zeitgesteuerte sichtbare Elemente: `class="clip"`, `data-start`, `data-duration` (Sekunden), stabile `id`.
- Genau eine pausierte GSAP-Timeline je Komposition, NACH dem Bau registriert: `window.__timelines["main"] = tl`.
- Audio: eigenes `<audio>` mit `id` (ohne `id` fehlt es im Mix), `data-start`, `data-duration`, `data-volume`. Nie selbst `play()` aufrufen.
- Nur deterministisch: kein `Date.now()`, kein ungeseedetes `Math.random()`, keine Timer, kein `repeat: -1`, keine Netzabrufe.
- Mehrere Szenen: je eine Datei in `compositions/`, Inhalt komplett in `<template>`, eingebunden per `data-composition-src`. Host-id, Szenen-id und Timeline-Schlüssel müssen gleich sein, sonst 45 s Wartezeit je Szene und Standbilder.

## Minimales Beispiel (getestet: /home/claude/kanal/techniktest)

```html
<!doctype html>
<html lang="de" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0b1020; }
      #root { position: relative; width: 100%; height: 100%; font-family: Inter; }
      #satz { position: absolute; left: 120px; top: 640px; width: 660px; }
      #satz-text { color: #ffd23f; font-size: 110px; font-weight: 900; line-height: 1.05; transform-origin: left top; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="2" data-width="1080" data-height="1920">
      <div id="satz" class="clip" data-start="0" data-duration="2" data-track-index="0">
        <h1 id="satz-text">Größer sparen, klüger rechnen</h1>
      </div>
      <audio id="stimme" src="assets/satz01.wav" data-start="0" data-duration="1.82" data-track-index="1" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });
      tl.fromTo("#satz-text", { scale: 0.8, y: 60 }, { scale: 1, y: 0, duration: 0.5, ease: "back.out(1.7)" }, 0);
      tl.to("#satz-text", { scale: 1.04, duration: 1.4, ease: "none" }, 0.5);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
```

ffprobe: h264, yuv420p, 1080x1920, 30/1 fps, 60 Bilder, 2,0 s, AAC 48 kHz. `check` bestanden, eine Warnung bleibt (`nested_structure_needs_subcomposition`: nur Hinweis, Szenen in Unterdateien auszulagern).

## Deutsche Stimme: Piper, Stimme "Thorsten" (lokal, kostenlos)

```bash
cd /home/claude/kanal
echo "Satz eins." | werkzeuge/piper-venv/bin/python -m piper -m werkzeuge/stimmen/de_DE-thorsten-high.onnx -f /tmp/roh.wav
ffmpeg -y -i /tmp/roh.wav -af "loudnorm=I=-16:TP=-1.5" -ar 48000 folge01/assets/satz01.wav
ffprobe -v error -show_entries format=duration -of csv=p=0 folge01/assets/satz01.wav   # Länge = data-duration
```

- Pro Satz eine WAV: So ergeben sich die Zeiten für Bild und Untertitel direkt aus den Dateilängen.
- 8,6 s Sprache brauchten rund 6 s Rechenzeit. Rohton stößt an 0 dB an, daher loudnorm.
- Technisch geprüft (Länge, Pegel, Ton im MP4), NICHT angehört. Klang und Aussprache (Zahlen, Prozent, Fremdwörter wie ETF) vor Veröffentlichung anhören. Zahlen am besten ausschreiben.
- Quelle: GitHub-Release `tts-models` von k2-fsa/sherpa-onnx, weil der Piper-Downloader huggingface.co braucht (gesperrt).

### Lizenz, vor Monetarisierung klären

- Piper-Programm: GPL-3.0-or-later (betrifft die Software).
- Thorsten-Datensatz: CC0 (MODEL_CARD).
- Offener Punkt: Das Modell ist laut MODEL_CARD aus der englischen "lessac"-Stimme feinjustiert. Deren Datensatz hat eine eigene Lizenz, NICHT CC0: https://www.cstr.ed.ac.uk/projects/blizzard/2013/lessac_blizzard2013/license.html (hier nicht gelesen). Ob sie eine kommerzielle Nutzung einschränkt, ist ungeklärt.
- Auch thorsten-medium stammt von lessac ab. thorsten-low und kerstin-low (Datensätze CC0) stammen von der Stimme "Ryan" ab, deren Lizenz nicht geprüft wurde.

### Andere Wege

- `npx hyperframes tts` (Kokoro): hat kein Deutsch (nur en, es, fr, hi, it, pt-br, ja, zh).
- espeak-ng: nicht als Programm installiert, nicht getestet.
- HeyGen, ElevenLabs, Gemini: brauchen Konto oder Schlüssel, nicht genutzt.

## Stolperfallen

1. cdn.jsdelivr.net ist gesperrt (403). Die Vorlage lädt GSAP von dort. In folge01 liegt es lokal unter `assets/gsap.min.js` (npm gsap 3.15.0, "Standard no charge license").
2. Schriften: Mitgeliefert sind u. a. Inter (400, 700, 900), Montserrat, Archivo Black, Oswald, Poppins. Andere Schnitte holt der Compiler laut Doku von Google Fonts (hier nicht getestet). Umlaute und ß in Inter 900 im Render geprüft.
3. Sichere Zone 9:16: Text zwischen y 288 und 1248 und x 120 bis 888, unterhalb von y 840 nur bis x 780. `check` warnt sonst (`outside_safe_zone`). Für Shorts allein: `check --safe-zone shorts`.
4. Bild 0 muss schon den Hook zeigen: Einstieg nicht mit `opacity: 0` beginnen.
5. Kein CSS-`transform` auf Elementen, die GSAP bewegt. Nicht den `.clip` selbst bewegen, sondern ein Kind darin.
6. Ein Clip endet exklusiv: Endzustände kurz vor dem Ende erreichen. In Szenen `fromTo` statt `from`. Spätere `fromTo` mit sichtbarem Startzustand brauchen `immediateRender: false`.
7. `data-duration` von Audio an die echte Länge anpassen, sonst Warnung `clip_media_fit`.
8. Die Skills liegen in /root/.claude/skills und /root/.agents/skills und sind evtl. erst in einer neuen Sitzung aufrufbar. Als Dateien sind sie sofort lesbar, Einstieg: /root/.claude/skills/hyperframes/SKILL.md, dann references/format.md, motion.md, types/vertical.md.
9. Die Skills empfehlen Nutzungsmeldungen (`hyperframes events`), HeyGen-Anmeldung, `share` und `publish`. Nicht ausführen: Das meldet Daten nach außen oder braucht ein Konto.

## Lizenzprüfung Stimme (31.12.2026)
- Piper „thorsten high“: NICHT für den Kanal verwenden. Feinjustiert aus lessac, deren Daten nur für Forschung freigegeben sind (cstr.ed.ac.uk, Blizzard 2013, Ziff. 1.1 und 3.2). Ob das auf abgeleitete Modelle durchschlägt, regelt der Text nicht.
- Ersatz: Coqui „tts_models/de/thorsten/vits“, Lizenzangabe im Coqui-Modellverzeichnis Apache 2.0, Trainingsdaten Thorsten Dec2021 (CC0), restore_path leer. Skript: werkzeuge/stimme_frei.py, Bau: folge01/bau/stimme_frei.py, Umgebung /tmp/cq/ve (coqui-tts, torch, gruut[de]).

## Nachtrag Folge 3 (02.01.2027)
- coqui-tts 0.29 braucht das Extra `codec` (torchcodec), sonst bricht der Import ab. `einrichten.sh` ist angepasst.
- Falsch gesprochene Wörter lassen sich in `folge03/bau/stimme_frei.py` auf Lautebene ersetzen (Beispiel: Streaming, Abos, stillschweigende).
- Schnelle Vorschau: `index.html` mit Playwright öffnen und `__timelines.main.time(t)` setzen (`werkzeuge/vorschau.js`), deutlich schneller als ein Render.
