"""Run after changing a web.glb to refresh the offline script."""
from pathlib import Path
import base64

for model in Path(__file__).parent.glob("assets/*/web.glb"):
    data = base64.b64encode(model.read_bytes()).decode("ascii")
    model.with_suffix(".js").write_text('window.localGLB="' + data + '";', encoding="ascii")
