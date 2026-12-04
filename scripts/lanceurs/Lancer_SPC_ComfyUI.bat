@echo off
rem ============================================================================
rem  Lancer_SPC_ComfyUI.bat
rem  Demarre SPC ComfyUI en appelant le lanceur existant de PB.
rem
rem  A COMPLETER PAR PB : Claude n'a pas le droit de lire le dossier
rem  d'installation de ComfyUI (ComfyUI-Installs) ni Claude_Scripts (regle du
rem  skill local-pc-spc-comfyui-images). Il ne connait donc pas le chemin.
rem  Remplacez la ligne LANCEUR ci-dessous par le chemin complet de votre .bat
rem  (ou raccourci .lnk) qui demarre SPC ComfyUI d'habitude, puis enregistrez.
rem ============================================================================

set "LANCEUR=A_REMPLIR\chemin\complet\vers\votre_lanceur_ComfyUI.bat"

if not exist "%LANCEUR%" (
    echo [A COMPLETER] Le chemin du lanceur ComfyUI n'est pas renseigne ou introuvable :
    echo   "%LANCEUR%"
    echo Ouvrez ce fichier avec le Bloc-notes et remplissez la ligne LANCEUR.
    pause
    exit /b 1
)

rem Ouvre le lanceur dans sa propre fenetre, depuis son dossier.
for %%F in ("%LANCEUR%") do set "DOSSIER=%%~dpF"
echo Demarrage de SPC ComfyUI : "%LANCEUR%"
start "SPC ComfyUI" /D "%DOSSIER%" "%LANCEUR%"
exit /b 0
