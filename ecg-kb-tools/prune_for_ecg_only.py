#!/usr/bin/env python3
"""把從舊主機搬來的 OpenClaw state 瘦身成只跑 ECG 專案助理（ecg-kb）。可重複執行。

用法：python3 -I prune_for_ecg_only.py <state 目錄，例如 /home/air-520/openclaw-new/config>
請在 Gateway 停止時執行，執行前先備份。會修改：
  - openclaw.json：移除 product-watch、pet-deviceon、DeviceON MCP 與相關外掛，關閉 cron，
    改容器路徑，vLLM 改走 host.docker.internal
  - .env：只留 ECG_TEAMS_APP_ID、ECG_TEAMS_APP_PASSWORD、MSTEAMS_TENANT_ID
  - workspace-ecg-kb、plugins-local/ecg-teams-render 內的 /home/advantech 路徑
"""
import json, re, sys
from pathlib import Path
d = Path(sys.argv[1]); p = d / "openclaw.json"
c = json.loads(p.read_text().replace("/home/advantech/.openclaw", "/home/node/.openclaw").replace("/home/advantech/", "/home/node/"))
for base in [d / "plugins-local" / "ecg-teams-render", d / "workspace-ecg-kb"]:
    for f in base.rglob("*"):
        if f.is_file() and not f.is_symlink() and f.suffix in {".ts", ".mjs", ".json", ".md"}:
            t = f.read_text()
            if "/home/advantech/" in t or "/home/advantech/.openclaw" in t:
                f.write_text(t.replace("/home/advantech/.openclaw", "/home/node/.openclaw").replace("/home/advantech/", "/home/node/"))
drop_agents = {"product-watch", "pet-deviceon"}
drop_plugins = {"product-watch-tools", "deviceon-confirm-gate"}

e = c["agents"]["entries"]
for a in drop_agents: e.pop(a, None)
for a in e.values():
    s = a.get("subagents", {})
    if isinstance(s.get("allowAgents"), list):
        s["allowAgents"] = [x for x in s["allowAgents"] if x not in drop_agents]
c["bindings"] = [b for b in c.get("bindings", []) if b.get("agentId") == "ecg-kb"]
c.get("mcp", {}).get("servers", {}).pop("deviceon", None)
pl = c["plugins"]
for k in drop_plugins: pl.get("entries", {}).pop(k, None)
pl["load"]["paths"] = [x for x in pl["load"]["paths"] if not any(k in x for k in drop_plugins)]
if isinstance(pl.get("allow"), list):
    pl["allow"] = [x for x in pl["allow"] if x not in drop_plugins]
c.setdefault("cron", {})["enabled"] = False
for prov in c["models"]["providers"].values():
    if "baseUrl" in prov:
        prov["baseUrl"] = re.sub(r"//(172\.22\.12\.186|127\.0\.0\.1|localhost):8000", "//host.docker.internal:8000", prov["baseUrl"])
p.write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")

env = d / ".env"
if env.exists():
    keep = ("ECG_TEAMS_APP_ID", "ECG_TEAMS_APP_PASSWORD", "MSTEAMS_TENANT_ID")
    lines = [l for l in env.read_text().splitlines() if l.split("=", 1)[0].removeprefix("export ").strip() in keep]
    env.write_text("\n".join(lines) + "\n"); env.chmod(0o600)
    print(".env keys:", [l.split("=", 1)[0] for l in lines])
else:
    print("WARNING: no .env")
print("agents:", list(e)); print("bindings:", [(b.get("agentId"), b.get("match")) for b in c["bindings"]])
print("plugin paths:", pl["load"]["paths"]); print("mcp:", list(c.get("mcp", {}).get("servers", {})))
print("providers:", {k: v.get("baseUrl") for k, v in c["models"]["providers"].items()})
