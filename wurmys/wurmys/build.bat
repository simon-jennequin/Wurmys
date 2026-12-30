@echo off
setlocal
cd /d "%~dp0"
set "VENV=%~dp0.venv-build"

if not exist "%VENV%\Scripts\python.exe" (
    py -3.13 -m venv "%VENV%" || py -3.12 -m venv "%VENV%" || goto :erreur
)
"%VENV%\Scripts\python.exe" -m pip install --disable-pip-version-check -q pygame pyinstaller || goto :erreur
"%VENV%\Scripts\python.exe" -m PyInstaller --noconfirm --distpath "%~dp0." --workpath "%VENV%\work" wurmys.spec || goto :erreur

echo.
echo Termine : "%~dp0Wurmys.exe"
if not defined NOPAUSE pause
exit /b 0

:erreur
echo.
echo ECHEC de la compilation, voir le message ci-dessus.
if not defined NOPAUSE pause
exit /b 1
