@echo off
rem ============================================================================
rem  Lancer_Watcher_ComfyUI.bat
rem  Lance le watcher Claude_ComfyUI (comfyui_watcher.py), qui surveille
rem  Claude_ComfyUI\Input_TXT et depose les images dans Output_IMG.
rem
rem  A COMPLETER PAR PB : le script vit dans Claude_Scripts, que Claude n'a pas
rem  le droit de lire. Renseignez ci-dessous :
rem    PYTHON  : l'interpreteur Python utilise d'habitude pour le watcher
rem              (par exemple py, python, ou le chemin complet d'un python.exe)
rem    WATCHER : le chemin complet de comfyui_watcher.py
rem
rem  Securite : si un python tourne deja avec comfyui_watcher dans sa ligne de
rem  commande, le script n'en lance pas un deuxieme.
rem ============================================================================

set "PYTHON=python"
set "WATCHER=A_REMPLIR\chemin\complet\vers\comfyui_watcher.py"

if not exist "%WATCHER%" (
    echo [A COMPLETER] Le chemin du watcher n'est pas renseigne ou introuvable :
    echo   "%WATCHER%"
    echo Ouvrez ce fichier avec le Bloc-notes et remplissez la ligne WATCHER.
    pause
    exit /b 1
)

rem Un watcher tourne-t-il deja ? (lecture des lignes de commande des process)
powershell -NoProfile -Command "if (Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'comfyui_watcher' }) { exit 0 } else { exit 1 }"
if %errorlevel%==0 (
    echo Un watcher ComfyUI tourne deja : aucun deuxieme n'est lance.
    timeout /t 5 >nul
    exit /b 0
)

for %%F in ("%WATCHER%") do set "DOSSIER=%%~dpF"
echo Lancement du watcher : "%WATCHER%"
start "Watcher ComfyUI" /D "%DOSSIER%" "%PYTHON%" "%WATCHER%"
exit /b 0
