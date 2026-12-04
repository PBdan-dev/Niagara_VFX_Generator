@echo off
rem ============================================================================
rem  Lancer_VFX_Lab.bat
rem  Ouvre le projet Unreal VFX_Lab (laboratoire Niagara pilote par Claude).
rem
rem  Moteur  : C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe
rem  Projet  : C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\VFX_Lab\VFX_Lab.uproject
rem
rem  Securite : si une fenetre "VFX_Lab" d'Unreal est deja ouverte, le script
rem  n'ouvre pas une deuxieme instance. Les autres projets Unreal (Deeper...)
rem  ne sont ni detectes comme VFX_Lab, ni touches.
rem  Le serveur MCP de VFX_Lab ecoute ensuite sur http://127.0.0.1:8001/mcp
rem  (comptez une a plusieurs minutes si les shaders compilent).
rem ============================================================================

set "MOTEUR=C:\Program Files\Epic Games\UE_5.8\Engine\Binaries\Win64\UnrealEditor.exe"
set "PROJET=C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\VFX_Lab\VFX_Lab.uproject"

if not exist "%MOTEUR%" (
    echo [ERREUR] Unreal Engine 5.8 introuvable : "%MOTEUR%"
    pause
    exit /b 1
)
if not exist "%PROJET%" (
    echo [ERREUR] Projet introuvable : "%PROJET%"
    pause
    exit /b 1
)

rem Cherche une fenetre UnrealEditor dont le titre contient VFX_Lab.
tasklist /V /FI "IMAGENAME eq UnrealEditor.exe" /FO LIST 2>nul | findstr /I "VFX_Lab" >nul
if %errorlevel%==0 (
    echo VFX_Lab est deja ouvert dans Unreal : aucune deuxieme instance n'est lancee.
    timeout /t 5 >nul
    exit /b 0
)

echo Ouverture de VFX_Lab dans Unreal Engine 5.8...
start "" "%MOTEUR%" "%PROJET%"
exit /b 0
