#!/bin/bash
# 완성 영상을 media 브랜치에 올리고 공개 주소를 출력한다. 최근 6개만 남긴다. 사용법: bash media.sh 편번호
set -e; cd "$(dirname "$0")"; F=$PWD/w/$1/final.mp4; U=$(git remote get-url origin); D=$(mktemp -d); cd $D
git init -q -b media; git remote add origin $U; git fetch -q --depth 1 origin media 2>/dev/null && git checkout -q FETCH_HEAD -- . 2>/dev/null || true
cp $F $1.mp4; ls *.mp4 | sort | head -n -6 | xargs -r rm -f; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "업로드용 영상"; git push -q -f origin media
sleep 4; L=https://raw.githubusercontent.com/captaincatb-web/ai-youtube/media/$1.mp4; curl -sIL $L | grep -iE '^HTTP|^content-length'; echo $L
