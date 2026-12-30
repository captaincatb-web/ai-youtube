#!/bin/bash
# B 디자인으로 전체 영상을 만든다(HyperFrames, 무료·Apache-2.0). 사용법: bash hfb.sh 편번호 [render]
#   인자 하나: 화면 조립 + 검사 + sheet.jpg   /   render: 최종 영상 w/편번호/final.mp4 (약 2~3분)
set -e; cd "$(dirname "$0")"; e=$1; E=$PWD; T=${SHORTS_TOOLS:-$HOME/.shorts-tools}; V=0.10.82
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_SKIP_SKILLS=1
mkdir -p $T; [ -x $T/node_modules/.bin/hyperframes ] || (cd $T; echo '{"name":"shorts-tools","private":true}' > package.json; npm i --ignore-scripts --no-fund --no-audit hyperframes@$V gsap@3.15.0 >/dev/null)
mkdir -p w/$e/hfb; cp $T/node_modules/gsap/dist/gsap.min.js w/$e/hfb/; python3 hfb/build.py $e
[ "$2" = render ] || { python3 hfb/check.py $e; exit; }
export HYPERFRAMES_BROWSER_PATH=${HYPERFRAMES_BROWSER_PATH:-$(python3 -c "from playwright.sync_api import sync_playwright as P
with P() as p:print(p.chromium.executable_path)")}
rm -f w/$e/hfb.mp4; cd $T; node_modules/.bin/hyperframes render $E/w/$e/hfb --fps 30 -w 2 --crf 18 --quiet --output $E/w/$e/hfb.mp4 2>&1 | tail -3; cd $E
ffmpeg -v error -y -i w/$e/hfb.mp4 -i w/$e/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart w/$e/final.mp4 </dev/null && echo RENDER_OK $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 w/$e/final.mp4)
