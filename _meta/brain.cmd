@echo off
rem The brain harness from PowerShell or cmd: `_meta\brain.cmd <command> ...`. The py launcher is asked first,
rem because plain `python` is often the Microsoft Store placeholder, which runs nothing.
setlocal
where py >nul 2>nul
if errorlevel 1 (set "BRAIN_PY=python") else (set "BRAIN_PY=py -3")
%BRAIN_PY% -X utf8 "%~dp0brain" %*
exit /b %errorlevel%
