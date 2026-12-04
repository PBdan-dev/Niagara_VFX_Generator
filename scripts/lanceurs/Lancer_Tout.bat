@echo off
rem ============================================================================
rem  Lancer_Tout.bat
rem  Lance, dans l'ordre : SPC ComfyUI, puis le watcher Claude_ComfyUI, puis
rem  Unreal sur VFX_Lab. Chaque lanceur verifie lui-meme qu'il ne cree pas de
rem  doublon. Les deux premiers doivent avoir ete completes (voir README.txt).
rem ============================================================================

set "ICI=%~dp0"

call "%ICI%Lancer_SPC_ComfyUI.bat"
rem Laisse quelques secondes a ComfyUI pour demarrer avant le watcher.
timeout /t 10 >nul
call "%ICI%Lancer_Watcher_ComfyUI.bat"
call "%ICI%Lancer_VFX_Lab.bat"
exit /b 0
