#!/usr/bin/env bash
set -e
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo "To run: source venv/bin/activate && uvicorn main:app --reload --port 8000"
