"""Select current drawing-purpose GDS after exact hierarchy and material checks."""
import hashlib
import json
from pathlib import Path
def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()
src=Path("packed_inventory.json")
inventory=json.loads(src.read_text())
for suffix in ("e2","e1","e5"):
    master="kv3_head_eighth_"+suffix
    proof=json.loads(Path(master+".pin_metal.json").read_text())
    assert proof["master"]==master and proof["same_hierarchy"] and proof["same_after_pin_metal"]
    new=Path("e2_verify/reexport.gds" if suffix=="e2" else "head_verify/"+master+".gds").resolve()
    info=json.loads(new.with_suffix(".gds.json").read_text())
    entry=inventory[master]
    assert info["view_lef_sha256"]==entry["lef_sha256"]
    assert not info["empty_cells"] and info["pin_shapes_to_drawing"]>0
    odb=Path(info["db"])
    assert sha(odb)==info["db_sha256"]
    entry.update(packed_gds_sha256=entry["gds_sha256"],gds_sha256=sha(new),gds=str(new),odb=str(odb),odb_sha256=info["db_sha256"],pin_shapes_to_drawing=info["pin_shapes_to_drawing"])
Path("core_inventory.json").write_text(json.dumps(inventory,indent=1)+"\n")
