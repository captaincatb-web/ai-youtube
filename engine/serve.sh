#!/bin/bash
# 화면을 그릴 때 쓰는 로컬 서버를 켠다(이미 켜져 있으면 그대로 둔다).
cd "$(dirname "$0")"; curl -s -o /dev/null http://127.0.0.1:8141/film.html || { nohup python3 -m http.server 8141 >/dev/null 2>&1 & sleep 1; }
