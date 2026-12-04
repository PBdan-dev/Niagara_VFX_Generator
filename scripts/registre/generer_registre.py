"""Génère rapports/REGISTRE_generateur.md à partir des relevés Unreal (out/dump_ns.json, out/dump_mat.json)
et des notes connues. Relancer après chaque ajout : dump_registre.py ns ; dump_registre.py mat ; generer_registre.py.
Les sections manuelles (matériaux maîtres du chantier B, scripts) sont dans REGISTRE_manuel.md, recopié tel quel."""
import json, os, re, glob, datetime
R = r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator"
OUT = os.path.join(R, "scripts", "registre", "out")
ns = json.load(open(os.path.join(OUT, "dump_ns.json"), encoding="utf-8"))
mat = json.load(open(os.path.join(OUT, "dump_mat.json"), encoding="utf-8"))

# Fonction (rapports/arborescence_VFXCreator.md)
fonc = {}
for l in open(os.path.join(R, "rapports", "arborescence_VFXCreator.md"), encoding="utf-8"):
    m = re.match(r"- `(NS_[A-Za-z0-9_]+)` : (.*)", l.strip())
    if m: fonc[m.group(1)] = m.group(2)
# Notes : barème (rapports/2026-12-03_bareme_retenus.md, versions_retenues.md, audit 04/12)
NOTES = {"NS_B_Flash_Proc": "3,0", "NS_B_ElectricArc_Proc": "3,6", "NS_B_Trail_Flux": "3,4", "NS_B_Mist_Flux": "3,6",
 "NS_B_Mist_NoWarmup_Flux": "3,6", "NS_B_Mist_Dense_NoWarmup_Flux": "2,8", "NS_B_Debris_Mesh_Proc": "3,3",
 "NS_B_GroundMark_Flux": "2,8 (sprite couché, pas un vrai décal)", "NS_B_Distortion_Proc": "2,0 (quasi invisible, à reprendre)",
 "NS_B_Rising_Flux": "3,0", "NS_B_GroundGlow_Flux": "3,0", "NS_B_RingGrow_Proc": "3,8", "NS_B_LightColumn_Proc": "3,6",
 "NS_B_DarkSmoke_Pack": "3,0", "NS_T_Impact_Flux": "4,3", "NS_T_Slash_Flux": "4,3", "NS_T_Projectile_Flux": "4,2",
 "NS_T_Shockwave_Flux": "4,0", "NS_T_Smoke_Flux": "4,2", "NS_T_Explosion_Flux": "4,0", "NS_T_Sparks_Flux": "4,0",
 "NS_T_Aura_Flux": "4,2", "NS_T_Fire_Pack": "3,5", "NS_T_Heal_Pack": "3,8", "NS_T_Shield_Flux": "3,6 (sprite face caméra)",
 "NS_T_Lightning_Proc": "4,25", "NS_T_Lightning_Strike_Baked": "4,5", "NS_T_Lightning_Continuous_Flux": "3,75",
 "NS_T_Beam_Flux": "3,6", "NS_T_MagicCircle_Flux": "—", "NS_T_Portal_Flux": "3,8", "NS_T_Pickup_Flux": "3,7",
 "NS_T_LevelUp_Pack": "4,1", "NS_T_Dust_Flux": "3,6", "NS_T_Water_Flux": "4,0", "NS_T_Water_Splash_Flux": "4,0",
 "NS_T_Ambient_Flux": "3,3", "NS_T_Fire_Candle_Baked": "3,5", "NS_T_Fire_Multi_Baked": "—", "NS_C_Explosion": "4,25",
 "NS_T_MagicCircle_Pack": "référence"}

# Aperçus existants
prev = {}
for f in glob.glob(os.path.join(R, "previews", "**", "*.*"), recursive=True):
    if f.lower().endswith((".gif", ".png")):
        prev.setdefault(os.path.splitext(os.path.basename(f))[0].lower(), []).append(os.path.relpath(f, R).replace("\\", "/"))
def apercu(nom):
    cle = nom.split("_")[2].lower() if nom.count("_") >= 2 else nom.lower()
    for k in (nom.lower(), cle):
        for kk, v in prev.items():
            if kk == k or kk.startswith(k + "_v"):
                gifs = [x for x in v if x.endswith(".gif")]
                return "`" + (gifs or v)[0] + "`"
    return "à faire"

def val(u):
    v = u["v"]
    if isinstance(v, dict):
        if "value" in v and len(v) == 1: v = v["value"]
        elif set(v) >= {"r", "g", "b"}: return "(%.2g, %.2g, %.2g)" % (v["r"], v["g"], v["b"])
        elif set(v) >= {"x", "y", "z"}: return "(%g, %g, %g)" % (v["x"], v["y"], v["z"])
    if isinstance(v, float): return ("%.3g" % v)
    return str(v)
TYP = {"NiagaraFloat": "float", "LinearColor": "couleur", "NiagaraPosition": "position", "Vector": "vecteur",
       "NiagaraBool": "bool", "NiagaraInt32": "entier", "Vector3f": "vecteur"}

def section(dossier, titre):
    L = ["", "## " + titre, "", "| Asset | Fonction | Paramètres User (défaut) | Émetteurs → rendu | Note | Aperçu |", "|---|---|---|---|---|---|"]
    for p in sorted(k for k in ns if "/" + dossier + "/" in k):
        n = p.split("/")[-1]; d = ns[p]
        us = "<br>".join("`%s` %s = %s" % (u["n"].replace("User.", ""), TYP.get(u["t"], u["t"]), val(u)) for u in d.get("user", []))
        em = "<br>".join("%s → %s" % (e["n"], "/".join(r["c"].replace("RendererProperties", "") for r in e["r"])) for e in d.get("em", []))
        L.append("| `%s` | %s | %s | %s | %s | %s |" % (n, fonc.get(n, "—"), us, em, NOTES.get(n, "—"), apercu(n)))
    return L

L = ["# Registre du générateur VFX (VFX_Lab)", "",
     "Inventaire de tous les outils du générateur. **À mettre à jour à chaque ajout** (brique, template, matériau, mesh, texture, script, fiche).",
     "Mise à jour automatique des tables Unreal : `python scripts/registre/dump_registre.py ns`, puis `... mat`, puis `python scripts/registre/generer_registre.py`. Les sections écrites à la main sont dans `rapports/REGISTRE_manuel.md`.",
     "", "Dernière génération : " + datetime.datetime.now().strftime("%d/%m/%Y %H:%M") + ". Notes : barème de PB (sous 3 rejeté, 3–3,9 test, 4+ retenu).",
     "", "Sommaire : 1 Briques · 2 Templates de base · 3 Complexes · 4 Matériaux maîtres · 5 Meshes 3D · 6 Textures · 7 Scripts · 8 Fiches méthodes"]
L += section("1_Briques", "1. Briques — `/Game/VFXCreator/Templates/1_Briques/`")
L += section("2_Base", "2. Templates de base — `/Game/VFXCreator/Templates/2_Base/`")
L += section("3_Complexes", "3. Complexes — `/Game/VFXCreator/Templates/3_Complexes/`")
L += ["", "Effets complexes en cours dans d'autres dossiers (Test/) : voir les rapports du jour ; ils entrent ici quand ils passent dans `3_Complexes/`."]

# 4. Matériaux
L += ["", "## 4. Matériaux", "", "### 4a. Matériaux maîtres du générateur — `/Game/VFXCreator/Templates/0_Materiaux/`", "",
      "Voir `rapports/REGISTRE_manuel.md` (rempli au fur et à mesure du chantier B).", "",
      "### 4b. Matériaux existants — `/Game/VFXCreator/Materials/` (relevé Unreal)", "",
      "| Matériau | Blend | Usage Niagara | Paramètres exposés |", "|---|---|---|---|"]
for p in sorted(mat):
    d = mat[p]; pr = d["props"]
    pr = json.loads(pr) if isinstance(pr, str) and pr.startswith("{") else {}
    use = "/".join(x for x, k in (("sprite", "bUsedWithNiagaraSprites"), ("mesh", "bUsedWithNiagaraMeshParticles"), ("ruban", "bUsedWithNiagaraRibbons")) if pr.get(k))
    ps = ", ".join("%s (%s)" % (x["name"], x["type"]) for x in d["params"]) if isinstance(d["params"], list) else d["params"]
    L.append("| `%s` | %s %s | %s | %s |" % (p.split("/")[-1], pr.get("BlendMode", "?").replace("BLEND_", ""), pr.get("ShadingModel", "").replace("MSM_", ""), use or "—", ps or "aucun"))
L += ["", "Instances `MI_*` : dans le même dossier (et `Materials/Nuit`, `Materials/V2`) ; chacune pointe vers un de ces maîtres ou vers un matériau de pack."]

# 5. Meshes
L += ["", "## 5. Meshes 3D", "", "- Bibliothèque `/Game/VFXCreator/Templates/0_Meshes3D/<Type>/` (73 meshes `SM_VFX_<Forme>_<Usage>_<Détail>`) : inventaire complet, triangles, taille, pivot et usage dans **`inventaire/meshes3d.md`** ; planche `previews/meshes3d/Planche_Meshes3D.png`.",
      "- Meshes générés en Python (`.obj`) : `meshes/` (" + ", ".join(sorted(os.path.splitext(f)[0] for f in os.listdir(os.path.join(R, "meshes")) if f.endswith(".obj"))) + "). Import : `StaticMeshTools.import_file` (attention miroir Y et V inversé)."]
# 6. Textures
tex = sorted(glob.glob(os.path.join(R, "textures", "bibliotheque", "atlas", "*.png")))
L += ["", "## 6. Textures", "", "- Dans Unreal : `/Game/VFXCreator/Textures/<Thème>/` (Bibliotheque, Feu, Lot34, Nuit, V2, Poison, Mist…).",
      "- Bibliothèque de flipbooks procéduraux : `textures/bibliotheque/` (%d atlas ; usage et réglages dans `README.md`, notes dans `JUGEMENT.md`, import dans `IMPORT.md`). Générateur : `textures/bibliotheque/scripts/` ou `scripts/generer_lot1.py`." % len(tex),
      "- Textures Flux et procédurales par thème : `textures/<thème>/` (aura, feu, impact, mist, poison, projectile, sable, shockwave, slash, smoke, sparks, vague, v2, lot34, nuit)."]
def resume(f):
    try:
        t = open(f, encoding="utf-8", errors="ignore").read(3000)
    except Exception:
        return ""
    m = re.search(r"^\s*(?:\"{3}|'{3})\s*(.+)", t) or re.search(r"^#\s*(.+)", t, re.M)
    return m.group(1).strip().strip('"').replace("|", "/")[:140] if m else ""
L += ["", "## 7. Scripts", "", "Résumé = première ligne du script. Les scripts `scripts/unreal/` les plus anciens gardent les anciens chemins (traces, à ne pas relancer tels quels)."]
for dossier, titre in (("scripts", "Python hors moteur (textures, meshes .obj, planches, GIF)"), ("scripts/unreal", "Construction dans Unreal (collés dans execute_tool_script)"),
                       ("scripts/controle", "Contrôle et client MCP"), ("scripts/registre", "Registre"), ("scripts/slash_feu_unique", "Slash de feu (fil slash)"),
                       ("textures/bibliotheque/scripts", "Bibliothèque de textures")):
    fs = sorted(glob.glob(os.path.join(R, dossier, "*.py")) + glob.glob(os.path.join(R, dossier, "*.hlsl")))
    if not fs: continue
    L += ["", "**%s** — `%s/`" % (titre, dossier), "", "| Script | Rôle |", "|---|---|"]
    L += ["| `%s` | %s |" % (os.path.basename(f), resume(f) or "—") for f in fs if not os.path.basename(f).startswith("_")]
L += ["", "Hors Python : Blender non utilisé (règle de PB) ; ComfyUI/Flux via le skill `local-pc-spc-comfyui-images` (dépôts : `scripts/deposer_flux_*.py`) ; lanceurs `scripts/lanceurs/*.bat`."]
L += ["", "## 8. Fiches méthodes", "", "`methodes_vfx/INDEX.md` : 18 fiches par type (feu cel, slash, explosion, fumée, eau, foudre, glace, roche, vent, magie/bouclier, projectile, impact, portail, soin, poison, décals, distorsion, dissolution) + principes communs. À lire à l'étape 2 du process."]

man = os.path.join(R, "rapports", "REGISTRE_manuel.md")
if os.path.exists(man):
    L += ["", "---", "", open(man, encoding="utf-8").read()]
open(os.path.join(R, "rapports", "REGISTRE_generateur.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
print("ok", len(L))
