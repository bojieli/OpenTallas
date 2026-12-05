import hashlib
import json
from pathlib import Path
import sys

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

kit=Path(sys.argv[1])
pack=Path("/srv/opentallas-scratch2/claude/COREGDS-PACK")
out={}
for lef in sorted((kit/"macros").glob("*.lef")):
    master=lef.stem
    lef_sha=sha(lef)
    if master.startswith("kv3_head_eighth_"):
        gds=pack/(master+"__"+lef_sha[:12]+".gds")
    else:
        gds,= (Path.cwd()/"cores").glob(master+"__*/"+master+".gds")
    info=json.loads(gds.with_suffix(".gds.json").read_text())
    assert info["master"] == master and gds.is_file()
    assert info["view_lef_sha256"] == lef_sha and not info.get("empty_cells")
    gds_sha=sha(gds)
    if info.get("gds_sha256"):
        assert gds_sha == info["gds_sha256"]
    db_sha=info.get("db_sha256")
    odb=None
    if db_sha:
        odb=Path(info["db"])
        if not odb.is_file():
            odb=pack/"odb"/(master+"__"+db_sha[:12]+".odb")
        assert sha(odb) == db_sha
    else:
        assert info["gds_sha256"] == gds_sha
    out[master]={"gds":str(gds),"gds_sha256":gds_sha,"odb":str(odb) if odb else None,"odb_sha256":db_sha,"lef_sha256":lef_sha}
assert len(out)==7
Path("core_inventory.json").write_text(json.dumps(out,indent=1)+"\n")
