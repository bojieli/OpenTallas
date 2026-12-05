import hashlib, json, sys
from pathlib import Path
kit, merged, index = map(Path,sys.argv[1:])
rec=json.loads((merged/"record.json").read_text())
idx=json.loads(index.read_text())
if isinstance(idx,dict):
    idx=next(v for v in idx.values() if isinstance(v,list) and v and isinstance(v[0],dict) and "master" in v[0])
for name in rec["mgd"]["hard_cores"]:
    key=rec["static"][name]["core_odb_sha256"]
    digests={}
    for corner in ("tt","ff"):
        with (kit/"macros"/f"{name}_{corner}.lib").open("rb") as stream:
            digests[corner]=hashlib.file_digest(stream,"sha256").hexdigest()
    hits=[v for v in idx if v.get("master")==name and key in v["odb"] and v["lib_sha256"]==digests]
    assert hits, (name,key,digests)
    print(name,key,digests["tt"],digests["ff"],flush=True)
