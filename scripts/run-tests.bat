@echo off
cd /d "%~dp0.."
python -m unittest discover -s tests -v || exit /b 1
python experiments\sql_demo.py || exit /b 1
node experiments\round-robin.js || exit /b 1
