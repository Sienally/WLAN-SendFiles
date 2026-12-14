@echo off


echo %CD%
call .venv/Scripts/activate
pyinstaller -F -i "ciallo.png" main.py
