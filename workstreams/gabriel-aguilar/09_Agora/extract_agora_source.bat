@echo off
cd /d "%~dp0"
if not exist source mkdir source
tar -xf agora_source.zip -C source
if errorlevel 1 (echo Extract failed. & pause & exit /b 1)
del agora_source.zip
echo Agora source extracted to %~dp0source
pause
(goto) 2>nul & del "%~f0"
