#!/usr/bin/env bash
# Richtet die Werkstatt in einer frischen Umgebung ein (Stimme, Spracherkennung, HyperFrames).
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
[ -e /home/claude/kanal ] || ln -s "$REPO" /home/claude/kanal
S=/home/claude/kanal/werkzeuge
mkdir -p "$S/stimmen" /tmp/asr/m /tmp/cq/m
if [ ! -d "$S/stimmen/coqui-thorsten-vits" ]; then
  curl -fsSL -o /tmp/cq/v.zip https://github.com/coqui-ai/TTS/releases/download/v0.7.0_models/tts_models--de--thorsten--vits.zip
  python3 -m zipfile -e /tmp/cq/v.zip /tmp/cq/m
  mv /tmp/cq/m/tts_models--de--thorsten--vits "$S/stimmen/coqui-thorsten-vits"
fi
[ -x /tmp/cq/ve/bin/python ] || python3 -m venv /tmp/cq/ve
/tmp/cq/ve/bin/pip install -q "coqui-tts[codec]" torch torchaudio "gruut[de]" soundfile
[ -x "$S/piper-venv/bin/python" ] || python3 -m venv "$S/piper-venv"
"$S/piper-venv/bin/pip" install -q sherpa-onnx numpy
if [ ! -d /tmp/asr/m/sherpa-onnx-whisper-small ]; then
  curl -fsSL -o /tmp/asr/w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2
  tar xjf /tmp/asr/w.tar.bz2 -C /tmp/asr/m
fi
export DO_NOT_TRACK=1
npx --yes hyperframes --version
echo "Werkstatt bereit: /home/claude/kanal"
