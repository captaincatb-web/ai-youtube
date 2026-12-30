#!/bin/bash
# 첫 장면을 HyperFrames(무료·Apache-2.0)로 더 역동적으로 바꾼다. 사용법: bash hf.sh 편번호 (render.sh 다음에) → w/편번호/final.mp4 를 바꾼다. 원본은 base.mp4
# hf/편번호/index.html 이 있어야 한다(본보기: hf/26123101). 길이는 data-duration, 자막 위(y 0~948)만 덮는다.
set -e; cd "$(dirname "$0")"; e=$1; E=$PWD; T=${SHORTS_TOOLS:-$HOME/.shorts-tools}; V=0.10.82
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_SKIP_SKILLS=1
mkdir -p $T; [ -x $T/node_modules/.bin/hyperframes ] || (cd $T; echo '{"name":"shorts-tools","private":true}' > package.json; npm i --ignore-scripts --no-fund --no-audit hyperframes@$V gsap@3.15.0 >/dev/null)
export HYPERFRAMES_BROWSER_PATH=${HYPERFRAMES_BROWSER_PATH:-$(python3 -c "from playwright.sync_api import sync_playwright as P
with P() as p:print(p.chromium.executable_path)")}
D=$E/w/$e/hf; rm -rf $D; mkdir -p $D; cp -r hf/$e/. $D/; cp pr.woff2 $T/node_modules/gsap/dist/gsap.min.js $D/
cd $T; node_modules/.bin/hyperframes render $D --fps 30 --output $D/open.mp4 2>&1 | tail -4; cd $E
[ -f w/$e/base.mp4 ] || cp w/$e/final.mp4 w/$e/base.mp4
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/open.mp4)
ffmpeg -v error -y -i w/$e/base.mp4 -i $D/open.mp4 -filter_complex "[1:v]crop=1080:948:0:0[o];[0:v][o]overlay=0:0:eof_action=pass:enable='lt(t,$L)'[v]" -map "[v]" -map 0:a -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a copy -movflags +faststart w/$e/final.mp4 && echo HF_OK $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 w/$e/final.mp4)
