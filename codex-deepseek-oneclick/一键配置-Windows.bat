@echo off
chcp 65001 >nul
cd /d %~dp0
where python >nul 2>nul && (python scripts\setup.py) || (where py >nul 2>nul && (py scripts\setup.py) || (echo 没检测到 Python，正在打开下载页，安装时勾选 Add to PATH & start https://www.python.org/downloads/ & pause))
pause
