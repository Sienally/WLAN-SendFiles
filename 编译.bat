@echo off


echo %CD%
call .venv\Scripts\activate
pyinstaller -F -i "./page/ciallo.png" main.py

del main.spec

pause