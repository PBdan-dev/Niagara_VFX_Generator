LANCEURS - Niagara VFX Creator
==============================

Double-cliquez sur le fichier voulu.

Lancer_VFX_Lab.bat          Ouvre VFX_Lab dans Unreal Engine 5.8.
                            Pret a l'emploi. N'ouvre pas de deuxieme instance si
                            une fenetre VFX_Lab est deja ouverte.

Lancer_SPC_ComfyUI.bat      Demarre SPC ComfyUI.
                            A COMPLETER : ligne LANCEUR = chemin de votre lanceur
                            habituel de ComfyUI (.bat ou raccourci).

Lancer_Watcher_ComfyUI.bat  Lance le watcher Claude_ComfyUI (comfyui_watcher.py).
                            A COMPLETER : lignes PYTHON et WATCHER.
                            N'en lance pas un deuxieme si un watcher tourne deja.

Lancer_Tout.bat             Lance les trois dans l'ordre : ComfyUI, watcher, VFX_Lab.

Pourquoi deux lanceurs sont a completer
---------------------------------------
Les regles du skill ComfyUI interdisent a Claude de lire Claude_Scripts et
ComfyUI-Installs. Il ne connait donc pas les chemins de votre lanceur ComfyUI ni
du watcher. Ouvrez les .bat avec le Bloc-notes et remplacez les lignes A_REMPLIR.

Ces scripts n'ont pas ete executes par Claude. Rien n'a ete modifie dans les
dossiers de ComfyUI, du watcher ou d'Unreal.
