@echo off
title LPU Local AI Assistant
echo ========================================================
echo   Starting LPU Local AI Assistant (Ollama + Streamlit)
echo ========================================================
echo.

cd /d "%~dp0"

echo [1/3] Checking Ollama AI engine...
powershell -Command "if (-not (Get-Process -Name 'ollama*' -ErrorAction SilentlyContinue)) { Write-Host 'Starting Ollama service in background...'; Start-Process 'ollama' -ArgumentList 'serve' -WindowStyle Hidden; Start-Sleep -Seconds 3 } else { Write-Host 'Ollama service is already active.' }"

echo [2/3] Opening browser at http://localhost:8501 ...
start "" "http://localhost:8501"

echo [3/3] Launching Streamlit web server...
python -m streamlit run ui/app.py --server.headless false

pause
