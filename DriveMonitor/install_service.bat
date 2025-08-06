@echo off
cd /d %~dp0
python drive_service.py install
python drive_service.py start
pause
