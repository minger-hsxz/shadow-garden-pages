# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "profiles.json").read_text(encoding="utf-8"))
html_path = ROOT / "影实角色档案.html"
html = html_path.read_text(encoding="utf-8")
marker = '<script id="profiles-data" type="application/json">'
start = html.index(marker) + len(marker)
end = html.index("</script>", start)
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
html_path.write_text(html[:start] + payload + html[end:], encoding="utf-8")
print("synced", len(data["profiles"]))
