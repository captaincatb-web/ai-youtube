#!/bin/bash
# 최종 영상(약 3~4분). 사용법: bash render.sh 편번호 → w/편번호/final.mp4
cd "$(dirname "$0")"; bash serve.sh; e=$1; N=$(python3 -c "import json;print(int(json.load(open('w/$e/tl.json'))['end']*30))");H=$((N/2)); rm -f w/$e/a.mp4 w/$e/b.mp4 w/$e/base.mp4
python3 rf.py $e a 0 $H & P1=$!; python3 rf.py $e b $H $N & P2=$!; wait $P1 && wait $P2 || { echo RENDER_FAIL; exit 1; }
printf "file a.mp4\nfile b.mp4\n" > w/$e/l.txt
ffmpeg -v error -y -f concat -i w/$e/l.txt -i w/$e/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart w/$e/final.mp4 </dev/null && echo RENDER_OK $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 w/$e/final.mp4)
