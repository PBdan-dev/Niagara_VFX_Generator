# Genere le script execute_tool_script de l'eau procedurale (piste A) : python eau_membrane.py > sortie
# Membrane = rubans en anneaux (balistique exacte), dechirure = gouttelettes nees a User.TearTime a la position
# calculee de la membrane, rides = nees aux points d'impact calcules, flaque = plan couche. Sans evenements.
import json, pathlib, sys

N, RINGS = 24, 2          # points par anneau, anneaux superposes
NP = N + 1                # +1 point qui referme l'anneau
NS = N * RINGS            # sources de gouttes

def src(u, closing):
    """Retourne (theta, k, cle) en HLSL pour l'identifiant u."""
    if closing:
        i = f"fmod({u}, {NP}.0)"
        k = f"floor({u} / {NP}.0)"
        key = f"(fmod({i}, {N}.0) + {k} * {N}.0)"
    else:
        s = f"fmod({u}, {NS}.0)"
        i = f"fmod({s}, {N}.0)"
        k = f"floor({s} / {N}.0)"
        key = s
    th = f"(6.2832 * {i} / {N}.0)"
    return th, k, key

def h(key, a):
    return f"frac(sin(({key} + 1.0) * {a}) * 43758.5453)"

def v0(th, k, key):
    vr = f"(User.SplashVr * (1.1 - 0.2 * {k}) * (0.9 + 0.2 * {h(key, 12.9898)}))"
    vz = f"(User.SplashVz * (0.75 + 0.25 * {k}) * (0.9 + 0.2 * {h(key, 78.233)}))"
    return f"(float3(cos({th}) * {vr}, sin({th}) * {vr}, {vz}) * User.Scale)", vz

def p0(th):
    return f"(float3(cos({th}), sin({th}), 0.0) * 15.0 * User.Scale)"

G = "(980.0 * User.Scale)"
T = "User.TearTime"

def etat_dechirure(u):
    th, k, key = src(u, False)
    v, vz = v0(th, k, key)
    pT = f"({p0(th)} + {v} * {T} + float3(0.0, 0.0, -0.5 * {G} * {T} * {T}))"
    vT = f"({v} + float3(0.0, 0.0, -{G} * {T}))"
    return pT, vT

def t_sol(pT, vT):
    return f"(({vT}.z + sqrt(max({vT}.z * {vT}.z + 2.0 * {G} * max({pT}.z, 0.0), 0.0))) / {G})"

if __name__ == "__main__":
    u = "(Particles.UniqueID * 1.0)"
    th, k, key = src(u, True)
    vm, _ = v0(th, k, key)
    d = {}
    d['mem_pos'] = p0(th)
    d['mem_vel'] = vm
    d['mem_order'] = f"fmod({u}, {NP}.0)"
    d['mem_id'] = f"floor({u} / {NP}.0)"
    d['mem_facing'] = f"normalize(float3(cos({th}), sin({th}), 0.35))"
    pT, vT = etat_dechirure(u)
    d['drop_pos'] = pT
    d['drop_vel'] = f"({vT} + (float3({h('Particles.UniqueID', 3.1)}, {h('Particles.UniqueID', 5.7)}, {h('Particles.UniqueID', 9.3)}) - 0.5) * 60.0 * User.Scale)"
    tl = t_sol(pT, vT)
    d['drop_life'] = f"(max({tl}, 0.05) + 0.05)"
    land = f"({pT} + {vT} * {tl} + float3(0.0, 0.0, -0.5 * {G} * {tl} * {tl}))"
    d['ripple_pos'] = f"float3({land}.x, {land}.y, 2.0)"
    d['ripple_life'] = f"(max({tl}, 0.05) + 0.6)"
    for k2, v2 in d.items():
        print(k2, len(v2))
    pathlib.Path(sys.argv[1]).write_text(json.dumps(d), encoding="utf-8")
