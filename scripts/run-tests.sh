#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -v
python3 experiments/sql_demo.py
node experiments/round-robin.js
