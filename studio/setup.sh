#!/bin/bash
# Installs what the studio needs (about 2 minutes). Safe to run again.
set -e
export HB_MODELS=${HB_MODELS:-/home/claude/hb_models} HB_WORK=${HB_WORK:-/home/claude/hb_work}
mkdir -p "$HB_MODELS" "$HB_WORK"
pip install -q --break-system-packages cairocffi sherpa-onnx soundfile opencv-python-headless numpy pillow 2>&1 | grep -v WARN || true
cd "$HB_MODELS"; R=https://github.com/k2-fsa/sherpa-onnx/releases/download
# downloads to a file first and tries up to 4 times, so a broken download never leaves half a model behind
get() { [ -d "$2" ] && return; for i in 1 2 3 4; do rm -rf part && mkdir part; curl -fL -sS --retry 3 -C - -o "$2.tar.bz2" "$R/$1/$2.tar.bz2" && tar xjf "$2.tar.bz2" -C part && mv "part/$2" . && rm -rf part "$2.tar.bz2" && echo "ready: $2" && return; sleep 3; done; echo "FAILED: $2"; return 1; }
get tts-models sherpa-onnx-supertonic-3-tts-int8-2026-05-11
get tts-models vits-coqui-bn-custom_female
get asr-models sherpa-onnx-whisper-small
get asr-models sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12
# 3D engine for studio/clay (the browser and playwright are already on the machine)
[ -d "$HB_WORK/three/node_modules/three" ] || (mkdir -p "$HB_WORK/three" && cd "$HB_WORK/three" && npm init -y >/dev/null && npm i three@0.169 2>&1 | tail -1) && echo "ready: three.js"
echo "studio ready"
