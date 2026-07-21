@echo off
echo ====================================
echo   File Manager Pro Setup
echo ====================================

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Running File Manager Pro...
streamlit run app.py

pause