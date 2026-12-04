"""Inventaire de /Game/VFXCreator/Templates/0_Meshes3D (04/12).
- copie les captures VFX_Lab/Saved/m3d_lib/<Type>__<ancien>.txt vers m3d_lib_noms/<Type>__<nouveau>.txt (planche aux nouveaux noms)
- ecrit inventaire/meshes3d.md (type, nom, source, triangles, taille, pivot, materiau par defaut, usage)
"""
import json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from meshes3d_liste import SEL
from meshes3d_noms import RENOMMAGE

R = pathlib.Path(__file__).resolve().parent.parent
SAVED = R / 'VFX_Lab' / 'Saved'
src_dir, dst_dir = SAVED / 'm3d_lib', SAVED / 'm3d_lib_noms'
dst_dir.mkdir(exist_ok=True)
for t, old, s, u in SEL:
    a = src_dir / f'{t}__{old}.txt'
    if a.exists():
        shutil.copyfile(a, dst_dir / f'{t}__{RENOMMAGE[old]}.txt')

stats = {x['p'].split('/')[-1]: x for x in json.loads((SAVED / 'm3d_lib_stats.json').read_text(encoding='utf-8'))}
PACK = {'Hack_And_Slash_FX': 'Hack & Slash FX', 'sA_Megapack_v1': 'sA Megapack', 'FX_RPGEffects': 'FX RPG Effects',
        'BlinkAndDashVFX': 'Blink & Dash VFX', 'AdvancedMagicFX12': 'Advanced Magic FX 12', 'AdvancedMagicFX13': 'Advanced Magic FX 13',
        'AdvancedMagicFX14': 'Advanced Magic FX 14', 'SlashTrail_SoftTofu': 'SlashTrail (SoftTofu)', 'Vefects': 'Vefects Easy Shockwaves',
        'FX_VarietyPack': 'FX Variety Pack'}
L = ['# Bibliothèque de meshes 3D VFX : `/Game/VFXCreator/Templates/0_Meshes3D/`', '',
     'Créée le 4 décembre 2026. **73 static meshes copiés** depuis les packs du Content, rangés en 13 dossiers par forme.',
     'Les originaux des packs n\'ont été ni déplacés, ni modifiés, ni enregistrés (références des packs vérifiées identiques avant/après chaque copie).', '',
     '## Convention de nom', '',
     '`SM_VFX_<Forme>_<Usage>_<Détail>` (renommage demandé par PB le 04/12), sans suffixe de pack.',
     '- **Forme** : Slash, Cone, Ring, Sphere, Dome, Cylinder, Aura, Tornado, Spike, Rock, Ground, Plane, Shape (dossiers : Slash, Cone, Anneau, Sphere, Dome, Cylindre, Aura, Tornade, Pointe, Roche, Sol, Plan, Forme).',
     '- **Usage** : à quoi il sert d\'abord (Spin, Dash, Shockwave, Shield, Debris…).',
     '- **Détail** : ce qui le distingue de ses voisins (Thin, Tall, Twisted…).',
     '- La source exacte est dans la colonne Source et dans le tag de métadonnées `VFXC_Source` de chaque asset.', '',
     '## À savoir', '',
     '- Le matériau par défaut de chaque copie reste celui du pack (dépendance vers le pack, sans risque). Dans Niagara, on met toujours son propre matériau en surcharge.',
     '- Taille = boîte englobante en cm (X × Y × Z). Pivot = centre de la boîte : `0,0,0` = pivot au centre ; une valeur Z positive = pivot en bas (posé au sol).',
     '- Les meshes à plus de 1 000 triangles (rayons RayTube, tornade fine, couronne, comète, fissures, bouquet d\'épines) sont à garder pour 1 à quelques particules, pas pour des dizaines.',
     '- Aucun Nanite, LOD unique (normal pour des meshes de particules).',
     '- Planche : `previews/meshes3d/Planche_Meshes3D.png` (vue 3/4, matériau de debug UV : rose/bleu = sens des UV).', '',
     '## Inventaire', '',
     '| Dossier | Nom | Source (pack / mesh d\'origine) | Tris | Taille (cm) | Pivot | Usage |',
     '|---|---|---|---:|---|---|---|']
for t, old, s, u in SEL:
    new = RENOMMAGE[old]
    st = stats.get(old, {})
    sz = '×'.join(str(v) for v in st.get('sz', []))
    c = ','.join(str(v) for v in st.get('c', []))
    pack = PACK.get(s.split('/')[0], s.split('/')[0])
    L.append(f'| {t} | `{new}` | {pack} / `{s.split("/")[-1]}` | {st.get("t", "?")} | {sz} | {c} | {u} |')
L += ['', '## Ce qui a été vu et écarté', '',
      '178 static meshes parcourus (hors décors de démo, armes, personnages). Écartés : les doublons d\'un pack à l\'autre (les `SM_ky_*` d\'Advanced Magic FX 12/13/14 et FX Variety Pack, les sphères `SM_Fx_Sphere` répétées dans 4 sous-packs sA), les décors (salles de démo, sols), les objets (flèches, fusils, roquette, haches, épées, pièces), et les meshes trop lourds pour des particules (`Sm_Boulder_*` 3 072 à 15 360 tris, `SM_Meteor` 12 288 tris).',
      '', 'Scripts : `scripts/meshes3d_liste.py` (sélection), `scripts/meshes3d_noms.py` (renommage), `scripts/unreal/meshes3d_*.py` (statistiques, vignettes, captures), `scripts/planche_meshes3d.py` (planche).']
out = R / 'inventaire' / 'meshes3d.md'
out.write_text('\n'.join(L) + '\n', encoding='utf-8')
print(out, len(SEL))
