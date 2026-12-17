#!/usr/bin/env sh
set -eu
cd "$(dirname "$0")"
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 &
API_PID=$!
trap 'kill "$API_PID" 2>/dev/null || true' EXIT INT TERM
python -m streamlit run frontend/app.py --server.port 8501
