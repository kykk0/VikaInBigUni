@echo off
setlocal

if defined VIKA_RENPY if exist "%VIKA_RENPY%" goto launch

if exist "%USERPROFILE%\Downloads\renpy-8.6.2-sdk\renpy.exe" (
    set "VIKA_RENPY=%USERPROFILE%\Downloads\renpy-8.6.2-sdk\renpy.exe"
    goto launch
)
if exist "%USERPROFILE%\Downloads\renpy-8.5.3-sdk\renpy.exe" (
    set "VIKA_RENPY=%USERPROFILE%\Downloads\renpy-8.5.3-sdk\renpy.exe"
    goto launch
)
if exist "C:\renpy\renpy.exe" (
    set "VIKA_RENPY=C:\renpy\renpy.exe"
    goto launch
)

echo Ren'Py SDK not found. Set VIKA_RENPY environment variable to renpy.exe path.
pause
exit /b 1

:launch
start "" /d "%~dp0." "%VIKA_RENPY%" "%~dp0."
