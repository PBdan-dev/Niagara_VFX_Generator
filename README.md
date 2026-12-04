# Niagara VFX Generator

Outils et méthodes pour qu'un agent IA (Claude, relié à Unreal Engine par le plugin MCP de l'éditeur) produise des effets **Niagara** stylisés, propres et optimisés, prêts à être utilisés dans Unreal Engine 5.

Le principe : l'agent ne dessine pas des graphes Niagara de zéro. Il part de **briques et de templates réglables**, fabrique ses propres textures (masques générés par Flux puis nettoyés en Python, ou flipbooks 100 % procéduraux) et ses propres meshes (Python ou Blender), assemble l'effet dans **un seul système Niagara** (`NS_C_<Nom>`), puis le contrôle sur un banc de capture reproductible et le note selon un barème.

> **Important : les assets de packs ne sont pas inclus.** Le projet Unreal de travail (`VFX_Lab`) contient des packs VFX tiers (Fab / Marketplace) utilisés uniquement en lecture seule, comme références. Ni ces packs, ni leurs copies, ni les fichiers Unreal (`.uasset`, `.umap`) ne sont publiés ici. Certains scripts et rapports citent des noms ou des chemins d'assets de ces packs : il faut posséder les packs pour reproduire ces parties.

## Prérequis

- **Unreal Engine 5.8** avec les plugins **Niagara**, **Unreal MCP** et ses toolsets (accès de l'agent à l'éditeur).
- **Blender 5.1** (meshes procéduraux, `scripts/blender/`).
- **ComfyUI avec Flux** (génération des masques blanc sur noir), piloté par dépôt de demandes JSON dans un dossier surveillé.
- **Python 3** avec `numpy`, `scipy` et `Pillow` (préparation des textures, flipbooks, planches de contrôle).
- Un agent capable d'appeler le serveur MCP d'Unreal (par exemple Claude Code).

## Procédure en 9 étapes

1. **Décomposition idéale** : découper l'effet demandé en éléments (anticipation, pic, dissipation ; cœur, onde, débris, fumée...).
2. **Meilleur outil par élément** : consulter `methodes_vfx/` (principes communs + fiche du type) et le registre des briques existantes (`rapports/REGISTRE_generateur.md`) ; inspecter au besoin un exemple de pack, en lecture seule.
3. **Écart entre l'idéal et le faisable** : noter ce qui manque (brique, texture, mesh, matériau) et la solution retenue.
4. **Fiche technique** : émetteurs, paramètres, timing, mouvement décrit en tableau temps → mouvement, et production des assets (origine, fabrication, résolution, matériau de chaque mesh et texture).
5. **Validation** de la fiche par la personne qui commande l'effet, avant toute construction.
6. **Production des assets** : masques Flux préparés par les scripts Python (`preparer_*.py`, `nettoyer_flamme.py`, `rendre_raccordable.py`), flipbooks procéduraux, meshes en Python (`*_obj.py`) ou Blender, matériaux maîtres (`scripts/materiaux/`).
7. **Construction dans Unreal** par MCP (`scripts/unreal/`) : un seul système `NS_C_<Nom>` multi-émetteurs, à partir des briques et templates.
8. **Contrôle** : banc de capture reproductible (`scripts/controle/`), planches et séquences, note selon le barème (`rapports/2026-12-03_bareme_retenus.md`).
9. **Itération puis rangement** : corriger jusqu'à la note visée, ranger l'asset retenu dans `Templates/` selon la convention de nom, mettre à jour le registre (`scripts/registre/`).

## Structure du dépôt

| Dossier | Contenu |
|---|---|
| `scripts/` | Scripts Python de préparation des textures, génération de meshes, planches de contrôle. |
| `scripts/unreal/` | Scripts exécutés dans Unreal par MCP (construction des briques, templates, effets composés, captures). |
| `scripts/controle/` | Banc de contrôle qualité reproductible (captures multi-angles, temps figé). |
| `scripts/materiaux/` | Matériaux maîtres (sprite cel, érosion mesh, VAT...). |
| `scripts/registre/` | Génération automatique du registre des outils du générateur. |
| `scripts/blender/` | Meshes procéduraux Blender (pics rocheux). |
| `scripts/slash_feu_unique/` | Étude complète d'un slash de feu (meshes, shaders HLSL, planches). |
| `scripts/planches/`, `scripts/lanceurs/` | Configurations de planches ; lanceurs Windows (chemins à compléter). |
| `methodes_vfx/` | 18 fiches de méthode par type d'effet + principes communs, avec sources. |
| `rapports/` | Registre du générateur, barème, bilans des exercices et des itérations. |
| `inventaire/` | Inventaire des systèmes Niagara et des meshes de référence (noms seulement). |
| `references/` | Notes de référence. |

> Les textures et les meshes produits par ces scripts ne sont pas encore publiés : ils le seront quand le projet sera terminé. Les scripts qui les fabriquent sont inclus.

## Conventions

- Effets : `NS_<B|T|C>_<Type>[_<Variante>]_<Méthode>` avec la méthode `_Pack`, `_Flux`, `_Baked` ou `_Proc`.
- Meshes VFX : `SM_VFX_<Forme>_<Usage>_<Détail>`. Textures : `T_<Type>_<Variante>`.
- Un effet complexe = un seul système Niagara multi-émetteurs.
- Pas de simulation temps réel en jeu : tout est cuit (flipbook, mesh, texture).

## Licence

Code et documentation de ce dépôt : [Apache 2.0](LICENSE).
