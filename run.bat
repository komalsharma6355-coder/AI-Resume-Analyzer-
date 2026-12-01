@echo off
cd /d "%~dp0"

echo =====================================
echo    AI Resume Analyzer Starting...
echo =====================================

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

call venv\Scripts\activate.bat

python -m pip install -r requirements.txt

python -m streamlit run app.py

pause