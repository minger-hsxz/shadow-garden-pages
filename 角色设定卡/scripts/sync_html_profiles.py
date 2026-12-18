# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def patch_script(html, marker_id, data):
    marker = '<script id="%s" type="application/json">' % marker_id
    start = html.index(marker) + len(marker)
    end = html.index("</script>", start)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return html[:start] + payload + html[end:]


html_path = ROOT / "影实角色档案.html"
html = html_path.read_text(encoding="utf-8")
main = json.loads((ROOT / "profiles.json").read_text(encoding="utf-8"))
no_art = json.loads((ROOT / "profiles_no_art.json").read_text(encoding="utf-8"))
html = patch_script(html, "profiles-data", main)
html = patch_script(html, "profiles-no-art-data", no_art)
html_path.write_text(html, encoding="utf-8")
print("synced archive", len(main["profiles"]), "+", len(no_art["profiles"]), "other")
