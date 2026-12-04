"""Apres le rangement du 2026-12-03 : remplace les anciens chemins par les nouveaux dans rapports/versions_retenues.md
(chemins complets et chemins relatifs a /Game/VFXCreator/) et ecrit travail/rangement/table_ancien_nouveau.md
(table ancien -> nouveau des assets retenus, et liste de ce qui part dans A_Supprimer, par dossier d'origine)."""
import json, pathlib, re
from collections import defaultdict
R = pathlib.Path(__file__).resolve().parent.parent
P = json.load(open(R / "travail" / "rangement" / "plan.json", encoding="utf-8"))
V = "/Game/VFXCreator/"
moves = P["moves"]
# chemins relatifs, du plus long au plus court pour eviter les remplacements partiels
rel = sorted(((o[len(V):], n[len(V):]) for o, n, _ in moves), key=lambda x: -len(x[0]))
f = R / "rapports" / "versions_retenues.md"
s = f.read_text(encoding="utf-8")
for o, n in rel:
    s = re.sub(r"(?<![\w/])(/Game/VFXCreator/)?" + re.escape(o) + r"(?![\w])", lambda m: (m.group(1) or "") + n, s)
f.write_text(s, encoding="utf-8")
# table
L = ["| Ancien nom | Nouveau nom | Usage |", "|---|---|---|"]
for o, n, u in moves:
    if "/A_Supprimer/" not in n:
        L.append("| `%s` | `%s` | %s |" % (o[len(V):], n[len(V):], u))
A = defaultdict(list)
for o, n, u in moves:
    if "/A_Supprimer/" in n:
        k = o[len(V):].rsplit("/", 1)[0]
        A[k].append(o.rsplit("/", 1)[1])
L += ["", "## Parti dans A_Supprimer (sous-dossiers d'origine gardes)", ""]
for k in sorted(A):
    L.append("- `%s/` (%d) : %s" % (k, len(A[k]), ", ".join("`%s`" % x for x in sorted(A[k]))))
(R / "travail" / "rangement" / "table_ancien_nouveau.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(len(L))
