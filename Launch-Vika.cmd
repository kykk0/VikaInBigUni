@echo off
chcp 65001 >nul
setlocal

if defined VIKA_RENPY if exist "%VIKA_RENPY%" goto :launch

for %%P in (
    "%USERPROFILE%\Downloads\renpy-8.6.2-sdk\renpy.exe"
    "%USERPROFILE%\Downloads\renpy-8.5.3-sdk\renpy.exe"
    "C:\renpy\renpy.exe"
    "D:\Ростелеком\tmp\build\renpy\renpy-8.5.3-sdk\renpy.exe"
) do (
    if exist "%%~P" (
        set "VIKA_RENPY=%%~P"
        goto :launch
    )
)

echo Ren'Py SDK not found. Set VIKA_RENPY environment variable to renpy.exe path.
pause
exit /b 1

:launch
start "" /d "%~dp0." "%VIKA_RENPY%" "%~dp0."
