@echo off


@REM 激活当前pip环境
echo %CD%
call .venv\Scripts\activate


@REM  装包pip
pip install -r packs.txt -i https://pypi.tuna.tsinghua.edu.cn/simple


pause