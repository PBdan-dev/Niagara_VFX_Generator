"""Petit client du serveur MCP d'Unreal (VFX_Lab, port 8001), sans dependance.

Permet de lancer une passe de controle depuis la ligne de commande, sans
passer par la conversation. Usage interne : from mcp_ue import Unreal.
"""
import json
import urllib.request

URL = "http://127.0.0.1:8001/mcp"


class Unreal:
    def __init__(self, url=URL, delai=600):
        self.url, self.delai, self.session, self.n = url, delai, None, 0
        self._rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                 "clientInfo": {"name": "controle-vfx", "version": "1"}})
        self._rpc("notifications/initialized", None, notif=True)

    def _rpc(self, methode, params, notif=False):
        corps = {"jsonrpc": "2.0", "method": methode}
        if params is not None:
            corps["params"] = params
        if not notif:
            self.n += 1
            corps["id"] = self.n
        req = urllib.request.Request(self.url, data=json.dumps(corps).encode(), method="POST")
        req.add_header("Content-Type", "application/json")
        req.add_header("Accept", "application/json, text/event-stream")
        if self.session:
            req.add_header("Mcp-Session-Id", self.session)
        with urllib.request.urlopen(req, timeout=self.delai) as rep:
            self.session = rep.headers.get("Mcp-Session-Id") or self.session
            brut = rep.read().decode("utf-8")
        if notif or not brut.strip():
            return None
        if brut.lstrip().startswith("{"):
            msg = json.loads(brut)
        else:  # flux SSE : garder la derniere ligne data:
            lignes = [l[5:].strip() for l in brut.splitlines() if l.startswith("data:")]
            msg = json.loads(lignes[-1])
        if "error" in msg:
            raise RuntimeError(msg["error"])
        return msg["result"]

    def outil(self, toolset, nom, args=None):
        r = self._rpc("tools/call", {"name": "call_tool", "arguments": {
            "toolset_name": toolset, "tool_name": nom, "arguments": args or {}}})
        texte = "".join(c.get("text", "") for c in r.get("content", []))
        if r.get("isError"):
            raise RuntimeError(texte[:2000])
        try:
            return json.loads(texte)
        except ValueError:
            return texte

    def script(self, code):
        """Execute un script execute_tool_script (doit definir run())."""
        r = self.outil("editor_toolset.toolsets.programmatic.ProgrammaticToolset",
                       "execute_tool_script", {"script": code})
        v = r.get("returnValue", r) if isinstance(r, dict) else r
        return json.loads(v) if isinstance(v, str) and v[:1] in "{[" else v


if __name__ == "__main__":
    ue = Unreal()
    print(ue.outil("editor_toolset.toolsets.scene.SceneTools", "get_current_level"))
