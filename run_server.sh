#!/bin/bash
# ChillMCP 서버 실행 스크립트

# 스크립트가 있는 디렉토리로 이동
cd "$(dirname "$0")"

# 가상환경 활성화
source venv/bin/activate

# 서버 실행
exec python3 main.py "$@"
