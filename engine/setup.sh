#!/bin/bash
# 처음 한 번: 파이썬 패키지와 무료 음성 모델(약 480MB)을 내려받는다.
set -e
cd "$(dirname "$0")"
python3 -c "import sherpa_onnx,parselmouth,pedalboard,pyloudnorm,soundfile,scipy,playwright" 2>/dev/null || pip install -q --break-system-packages sherpa-onnx praat-parselmouth pedalboard pyloudnorm soundfile scipy numpy pillow playwright
M=${SHORTS_MODELS:-$HOME/.shorts-models}; mkdir -p $M/tts $M/asr
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -f $M/tts/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/voice.bin ] || curl -sSL --retry 3 $R/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C $M/tts
[ -f $M/asr/sherpa-onnx-zipformer-korean-2024-06-24/tokens.txt ] || curl -sSL --retry 3 $R/asr-models/sherpa-onnx-zipformer-korean-2024-06-24.tar.bz2 | tar xj -C $M/asr
which ffmpeg >/dev/null || { apt-get install -y -q ffmpeg >/dev/null; }
ls /opt/pw-browsers >/dev/null 2>&1 || python3 -m playwright install chromium
echo READY
