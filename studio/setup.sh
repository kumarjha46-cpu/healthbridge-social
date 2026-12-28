#!/bin/bash
# Installs what the studio needs (about 2 minutes). Safe to run again.
set -e
export HB_MODELS=${HB_MODELS:-/home/claude/hb_models} HB_WORK=${HB_WORK:-/home/claude/hb_work}
mkdir -p "$HB_MODELS" "$HB_WORK"
pip install -q --break-system-packages cairocffi sherpa-onnx soundfile opencv-python-headless numpy pillow 2>&1 | grep -v WARN || true
cd "$HB_MODELS"; R=https://github.com/k2-fsa/sherpa-onnx/releases/download
get() { [ -d "$2" ] || { curl -sfL "$R/$1/$2.tar.bz2" | tar xj; echo "ready: $2"; }; }
get tts-models sherpa-onnx-supertonic-3-tts-int8-2026-05-11
get tts-models vits-coqui-bn-custom_female
get asr-models sherpa-onnx-whisper-small
get asr-models sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12
echo "studio ready"
