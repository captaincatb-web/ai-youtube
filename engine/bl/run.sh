#!/bin/bash
# 블렌더 장면 그리기. 이미 그린 장은 건너뛰므로 끊겨도 같은 명령으로 이어 간다. 장당 약 12초(CPU 2개).
# 사용법: bash bl/run.sh 편번호 장면 장수 [가로=640] [스크립트=spin.py] → w/편번호/bl/장면/0000.jpg…, list.json
cd "$(dirname "$0")/.."; T=${SHORTS_TOOLS:-$HOME/.shorts-tools}; D=w/$1/bl; mkdir -p $D
$T/bl/bin/python bl/${5:-spin.py} $2 $D/$2 0 $3 1 ${4:-640} 16 >$D/$2.log 2>&1
n=$(ls $D/$2/*.jpg 2>/dev/null | wc -l); [ "$n" -ge "$3" ] || { echo "BL_FAIL $2 $n/$3"; tail -3 $D/$2.log; exit 1; }
python3 - $D $2 $3 <<'P'
import json,sys,os
p=sys.argv[1]+'/list.json';d=json.load(open(p)) if os.path.exists(p) else {};d[sys.argv[2]]=int(sys.argv[3]);json.dump(d,open(p,'w'))
P
echo BL_OK $2 $n
