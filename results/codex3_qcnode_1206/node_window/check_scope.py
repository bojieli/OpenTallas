import json
from pathlib import Path
import pya

root = Path("/work")
result = {}
for v in ("old", "new"):
    db = pya.Layout()
    db.read(str(root / v / "core_ot_qwen_tile_node.gds"))
    top = db.top_cell()
    assert top.name == "ot_qwen_tile_node"
    box = top.bbox()
    result[v] = [n * db.dbu for n in (box.left, box.bottom, box.right, box.top)]
(root / "out" / "node_actual_bbox.json").write_text(json.dumps(result, indent=2) + "\n")
