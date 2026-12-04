"""Plan de rangement de /Game/VFXCreator (2026-12-03, demande de PB).
Lit travail/rangement/graphe.json (dependances et referenceurs releves dans Unreal) et ecrit
travail/rangement/plan.json : liste ordonnee de deplacements [ancien chemin, nouveau chemin, raison].
Rien n'est supprime : ce qui n'est pas retenu part dans A_Supprimer/<sous-dossier d'origine>/.

Convention de nom (PB, 03/12) : NS_<B|T>_<Type>[_<Variante>]_<Methode>, methode = Pack | Flux | Baked | Proc.
Dossier = role : Templates/1_Briques, Templates/2_Base, Templates/3_Complexes ; Test ; Sources_Cuisson ; A_Supprimer.
"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
G = json.load(open(R / "travail" / "rangement" / "graphe.json", encoding="utf-8"))
V = "/Game/VFXCreator/"
B, T, C = V + "Templates/1_Briques/", V + "Templates/2_Base/", V + "Templates/3_Complexes/"
TE, SC, AS = V + "Test/", V + "Sources_Cuisson/", V + "A_Supprimer/"

# --- assets retenus (ancien chemin relatif -> nouveau chemin complet, usage)
RET = {
 # briques
 "Bricks/NS_B_Flash": (B + "NS_B_Flash_Proc", "lueur breve + lumiere dynamique"),
 "Bricks/NS_B_ElectricArc": (B + "NS_B_ElectricArc_Proc", "arc electrique entre deux points (User.StartPos/EndPos)"),
 "Bricks/NS_B_Trail": (B + "NS_B_Trail_Flux", "trainee ruban a attacher a un objet qui bouge"),
 "Bricks/NS_T_Mist_v2": (B + "NS_B_Mist_Flux", "nappe de brume basse en anneau"),
 "Bricks/NS_T_Mist_v2_SansPrechauffage": (B + "NS_B_Mist_NoWarmup_Flux", "brume v2 sans prechauffage, pour les composes"),
 "Bricks/NS_T_Mist_SansPrechauffage": (B + "NS_B_Mist_Dense_NoWarmup_Flux", "brume dense (v1), gardee car utilisee par BP_VFXC_ElectricBlast"),
 "Bricks/NS_B_Debris_Mesh": (B + "NS_B_Debris_Mesh_Proc", "cailloux 3D projetes (mesh du pack sA)"),
 "Bricks/NS_B_GroundMark_v2": (B + "NS_B_GroundMark_Flux", "brulure au sol qui s'efface"),
 "Bricks/NS_B_Distortion": (B + "NS_B_Distortion_Proc", "distorsion (refraction 2D)"),
 "Bricks/NS_B_Rising": (B + "NS_B_Rising_Flux", "braises lentes qui montent"),
 "Bricks/NS_B_GroundGlow": (B + "NS_B_GroundGlow_Flux", "halo couche au sol, pulsation reglable"),
 "Bricks/NS_B_RingGrow": (B + "NS_B_RingGrow_Proc", "anneau couche qui s'ouvre + echo"),
 "Bricks/NS_B_LightColumn": (B + "NS_B_LightColumn_Proc", "colonne de lumiere verticale"),
 "Bricks/NS_B_DarkSmoke": (B + "NS_B_DarkSmoke_Pack", "fumee sombre en boucle (emetteur du pack sA)"),
 # templates de base
 "Templates/Flux/NS_T_Impact_Flux_v2": (T + "NS_T_Impact_Flux", "impact de coup"),
 "Templates/Flux/NS_T_Slash_Flux": (T + "NS_T_Slash_Flux", "trace de coup d'epee"),
 "Templates/Flux/NS_T_Projectile_Flux": (T + "NS_T_Projectile_Flux", "projectile avec trainee"),
 "Templates/Flux/NS_T_Shockwave_Flux": (T + "NS_T_Shockwave_Flux", "onde de choc au sol"),
 "Templates/Flux/NS_T_Smoke_Flux": (T + "NS_T_Smoke_Flux", "bouffee de fumee"),
 "Templates/Flux/NS_T_Explosion_Flux": (T + "NS_T_Explosion_Flux", "explosion stylisee"),
 "Templates/Flux/NS_T_Sparks_Flux_v2": (T + "NS_T_Sparks_Flux", "gerbe d'etincelles"),
 "Templates/Flux/NS_T_Aura_Flux": (T + "NS_T_Aura_Flux", "aura autour d'un personnage"),
 "Templates/Pack/NS_T_Fire": (T + "NS_T_Fire_Pack", "feu (sort, feu de camp) : flamme du pack, la V1 preferee de PB"),
 "Templates/Pack/NS_T_Fire_v5B": (T + "NS_T_Fire_Candle_Baked", "bougie / petite flamme unique (fluide cuit)"),
 "Templates/Pack/NS_T_Fire_v4B": (T + "NS_T_Fire_Multi_Baked", "3 flammes cuites ; garde car utilise par BP_VFXC_Campfire et BP_VFXC_FireExplosion"),
 "Templates/Pack/NS_T_Heal": (T + "NS_T_Heal_Pack", "sort de soin"),
 "Templates/Flux/NS_T_Shield_Flux": (T + "NS_T_Shield_Flux", "bouclier"),
 "Templates/Flux/NS_T_Lightning_v4A": (T + "NS_T_Lightning_Proc", "eclair retenu (depart et impact nets), forme pilotable"),
 "Templates/Flux/NS_T_Lightning_v4B": (T + "NS_T_Lightning_Strike_Baked", "coup de foudre cuit + impact"),
 "Templates/Flux/NS_T_Lightning_v3": (T + "NS_T_Lightning_Continuous_Flux", "eclair continu (zigzag, stroboscope)"),
 "Templates/Flux/NS_T_Beam_v2": (T + "NS_T_Beam_Flux", "rayon"),
 "Templates/Flux/NS_T_MagicCircle_v2": (T + "NS_T_MagicCircle_Flux", "cercle magique au sol"),
 "Templates/Flux/NS_T_Portal_Flux": (T + "NS_T_Portal_Flux", "portail"),
 "Templates/Flux/NS_T_Pickup_Flux": (T + "NS_T_Pickup_Flux", "objet a ramasser"),
 "Templates/Pack/NS_T_LevelUp_v3": (T + "NS_T_LevelUp_Pack", "montee de niveau"),
 "Templates/Flux/NS_T_Dust_Flux": (T + "NS_T_Dust_Flux", "poussiere de pas"),
 "Templates/Flux/NS_T_Water_v4": (T + "NS_T_Water_Flux", "eclaboussure d'eau (membrane, gouttes, rides)"),
 "Templates/Flux/NS_T_Ambient_Flux": (T + "NS_T_Ambient_Flux", "ambiance feuilles + lucioles"),
 # complexes
 "Templates/Pack/NS_T_MagicCircle": (C + "NS_T_MagicCircle_Pack", "reference complexe (cible visuelle du cercle magique)"),
}
for n in ["Campfire", "ChainLightning", "ElectricBlast", "FireExplosion", "FireSlash", "Fireball", "HealSpell",
          "MagicCircle", "Meteor", "PortalOpen", "Summon", "WaterImpact"]:
    RET["Composed/BP_VFXC_" + n] = (C + "BP_VFXC_" + n, "effet compose")
# test : resultats produits a partir des templates retenus
for n in ["Ambient", "Aura", "Dust", "Explosion", "Pickup", "Portal", "Projectile", "Shield", "Shockwave", "Slash", "Smoke", "Impact"]:
    RET["Generated/Flux/NS_%s_Flux_Ice_01" % n] = (TE + "NS_%s_Flux_Ice_01" % n, "variante glace du template %s" % n)
RET["Generated/Flux/NS_MagicCircle_Flux_Ice_02"] = (TE + "NS_MagicCircle_Flux_Ice_02", "variante glace du cercle magique")
RET["Generated/Pack/NS_Heal_Pack_Ice_01"] = (TE + "NS_Heal_Pack_Ice_01", "variante glace du soin")
RET["Generated/Water/NS_Water_A1_Petite"] = (TE + "NS_Water_A1_Petite", "reglage petite eclaboussure de NS_T_Water_Flux")
RET["Generated/Water/NS_Water_A2_Plouf"] = (TE + "NS_Water_A2_Plouf", "reglage gros plouf de NS_T_Water_Flux")
RET["Generated/Water/NS_Water_B2_Plouf"] = (TE + "NS_Water_B2_Plouf", "plouf cuit, ecarte par PB ; garde car utilise par BP_VFXC_WaterImpact")
RET["Tests/BP_Test_TrailDemo"] = (TE + "BP_Test_TrailDemo", "demonstration de la trainee")
# sources de cuisson (interdites en jeu)
for n in ["NS_Bake_Water", "NS_Bake_Water_B1", "NS_Bake_Water_B2"]:
    RET["Bake/" + n] = (SC + n, "simulation balistique lourde, sert seulement a cuire des flipbooks (geyser, fontaine)")
RET["Generated/Water/Fluids/NS_Fluid_B1_Sim"] = (SC + "NS_Fluid_B1_Sim", "essai Niagara Fluids (FLIP), source de cuisson")

SUPPORT = ("Materials/", "Textures/", "EffectTypes/", "Maps/")
moves = []
retained = set()
for old, (new, use) in RET.items():
    assert V + old in G, old
    moves.append([V + old, new, use]); retained.add(V + old)
# tout le reste (hors support) -> A_Supprimer/<chemin d'origine>
rest = [p for p in G if p not in retained and not p[len(V):].startswith(SUPPORT)]
# support : garde si utilise (directement ou non) par un asset garde ; sinon A_Supprimer
kept = set(retained) | {p for p in G if p[len(V):].startswith(("EffectTypes/", "Maps/"))}
changed = True
while changed:
    changed = False
    for p in list(kept):
        for d in G[p].get("d", []):
            if d in G and d not in kept and d[len(V):].startswith(("Materials/", "Textures/")):
                kept.add(d); changed = True
sup_out = [p for p in G if p[len(V):].startswith(("Materials/", "Textures/")) and p not in kept]
for p in rest + sup_out:
    moves.append([p, AS + p[len(V):], "non retenu"])
# controles : aucun garde ne depend d'un asset qui part en A_Supprimer
out = {m[0] for m in moves if m[1].startswith(AS)}
pb = [(p, d) for p in kept if not p[len(V):].startswith("Maps/") for d in G[p].get("d", []) if d in out]
cartes = [(p, d) for p in kept if p[len(V):].startswith("Maps/") for d in G[p].get("d", []) if d in out]
json.dump({"moves": moves, "problemes": pb, "cartes_vers_A_Supprimer": cartes}, open(R / "travail" / "rangement" / "plan.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
from collections import Counter
print("deplacements :", len(moves), Counter(m[1][len(V):].split("/")[0] + ("/" + m[1][len(V):].split("/")[1] if m[1].startswith(V + "Templates") else "") for m in moves))
print("support vers A_Supprimer :", len(sup_out))
print("problemes :", pb)
