#!/bin/bash
# 이어 그리기: 이미 있는 장은 건너뛴다. 사용법: bash bl/run.sh 편번호 장면 장수 [가로]
cd "$(dirname "$0")/.."; ${BLPY:-$HOME/.shorts-tools/bl/bin/python} bl/spin.py $2 w/$1/bl/$2 0 $3 1 ${4:-640} 16 >/tmp/bl_$2.log 2>&1; echo DONE $2 >>/tmp/bl_$2.log
