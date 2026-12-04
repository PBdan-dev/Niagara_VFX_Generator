import sys, json
sys.path.insert(0, r"C:\Users\pbdan\Claude_Files\Claude_Projects\Niagara VFX Creator\scripts\controle")
from mcp_ue import Unreal
ue = Unreal()
for ts in sys.argv[1:]:
    r = ue._rpc("tools/call", {"name": "describe_toolset", "arguments": {"toolset_name": ts}})
    t = json.loads("".join(c.get("text", "") for c in r["content"]))
    for tool in t["tools"]:
        props = list(tool.get("inputSchema", {}).get("properties", {}).keys())
        print(tool["name"].split(".")[-1], props, "|", tool["description"].strip().split("\n")[0][:110])
