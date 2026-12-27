@echo off
cd /d "%~dp0"

rem Never let an update touch config.json (TVDB key, cookies, settings):
rem save it first and put it back untouched afterwards.
set "CFG=src\utils\config\config.json"
set "BAK=%TEMP%\anime_dl_config.json.bak"
if exist "%CFG%" copy /y "%CFG%" "%BAK%" >nul

git fetch
git pull

if exist "%BAK%" (
    copy /y "%BAK%" "%CFG%" >nul
    del "%BAK%"
)
