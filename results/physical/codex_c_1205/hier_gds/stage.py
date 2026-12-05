import hashlib
import json
from pathlib import Path
import subprocess

def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def get(src,dst):
    subprocess.run(["rsync","-a","--whole-file","--compress","epyc9:"+src,str(dst)],check=True)

def read(path):
    return json.loads(path.read_text())

base=Path.cwd()
ref=base/"core_inventory.json"
src=read(ref)
out={}
targets=("native_parent","hier_bound","hier_parent")
for m,v in src.items():
    prefix=v["gds"]
    dst=base/(m+".gds")
    get(prefix,dst)
    get(prefix+".json",base/(m+".gds.json"))
    info=read(base/(m+".gds.json"))
    checksum=sha(dst)
    assert checksum==v["gds_sha256"] and info["db_sha256"]==v["odb_sha256"]
    assert info["view_lef_sha256"]==v["lef_sha256"] and info["master"]==m
    assert info["pin_shapes_to_drawing"]>0 and info["empty_cells"]==[]
    proof=base/(m+".pin_metal.json")
    if "packed_gds_sha256" in v:
        assert read(proof)["same_hierarchy"] and read(proof)["same_after_pin_metal"]
    # The source inventory was created by hashing signed ODBs on epyc9.
    views={}
    refhash=dict(line.strip().split()[::-1] for line in (base/"epyc9.sha").read_text().splitlines())
    for ext in (".lef","_tt.lib","_ff.lib"):
        name=m+ext
        hashes={sha(base.parent/t/"macros"/name) for t in targets}
        assert hashes=={refhash[name]},(m,ext,hashes)
        views[name]=refhash[name]
    out[m]={**v,"source_host":"epyc9","source_gds":prefix,"gds":str(dst),"views_sha256":views,"bytes":dst.stat().st_size,
            "pin_shapes_to_drawing":info["pin_shapes_to_drawing"],"empty_cells":info["empty_cells"]}
    print(m,checksum,flush=True)
assert len(out)==7
(base/"manifest.json").write_text(json.dumps(out,indent=2)+"\n")
