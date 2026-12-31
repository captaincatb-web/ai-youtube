#!/bin/bash
# 처음 한 번: 무료 3D 프로그램 블렌더(파이썬 꾸러미 bpy, 약 430MB)를 설치한다.
set -e; T=${SHORTS_TOOLS:-$HOME/.shorts-tools}; mkdir -p $T
$T/bl/bin/python -c "import bpy" 2>/dev/null || { which uv >/dev/null || pip install -q --break-system-packages uv; uv venv -q --clear -p 3.13 $T/bl; uv pip install -q -p $T/bl/bin/python bpy==5.3.1; }
$T/bl/bin/python -c "import bpy;print('BLENDER_READY',bpy.app.version_string)"
