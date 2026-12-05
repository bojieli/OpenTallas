import json
import hashlib
import os
import subprocess
from pathlib import Path
root=Path.cwd()
(root/"odb").mkdir(exist_ok=True)
def digest(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for part in iter(lambda:f.read(2**20),b""):
            h.update(part)
    return h.hexdigest()
def get(path,local,sha):
    if path.exists():
        assert digest(path)==sha
        return
    if local.is_file() and digest(local)==sha:
        os.symlink(local,path)
    else:
        subprocess.run(["scp","-q",f"epyc7:{path}",str(path)],check=True)
        assert digest(path)==sha
for master,row in json.loads((root/"manifest.json").read_text()).items():
    path=root/(master+".gds")
    get(path,Path(row["source_gds"]),row["gds_sha256"])
    side=Path(str(path)+".json")
    subprocess.run(["scp","-q",f"epyc7:{side}",str(side)],check=True)
    odb=Path(json.loads((root/"odb_map.json").read_text())[master])
    get(odb,Path(row["odb"]),row["odb_sha256"])
    print(master,"GDS+ODB verified",flush=True)
