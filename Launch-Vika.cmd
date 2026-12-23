@echo off
chcp 65001 >nul
setlocal
set "VIKA_RENPY=D:\Ростелеком\tmp\build\renpy\renpy-8.5.3-sdk\renpy.exe"
if not exist "%VIKA_RENPY%" (
    echo Ren'Py SDK not found: "%VIKA_RENPY%"
    pause
    exit /b 1
)
start "" /d "%~dp0." "%VIKA_RENPY%" "%~dp0."
