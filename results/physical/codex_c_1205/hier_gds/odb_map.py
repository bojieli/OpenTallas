"""Verify the signed ODB itself and test the signoff reader on all seven GDSs."""
import hashlib
import json
import os
from pathlib import Path
import runpy
import subprocess

d=Path.cwd()
dbdir=d/"odb"
dbdir.mkdir(exist_ok=True)
entries=json.loads((d/"manifest.json").read_text())
signed={}
for m,e in entries.items():
    remote=Path(e["odb"])
    sha=e["odb_sha256"]
    dest=dbdir/(m+"__"+sha[:12]+".odb")
    if remote.is_file():
        dest.symlink_to(remote)
    else:
        subprocess.run(["rsync","-az","--whole-file","epyc9:"+str(remote),str(dest)],check=True)
    with dest.open("rb") as stream:
        assert hashlib.file_digest(stream,"sha256").hexdigest()==sha
    signed[m]=str(dest)

os.environ["OT_CORE_GDS_PACK"]=str(d)
gate=runpy.run_path("/srv/opentallas-scratch3/claude/CODEX-C/repo/tools/die_plan/merged_gds_drc.py")
got=gate["core_odbs"]([(m,e["gds"]) for m,e in entries.items()])
assert set(got)==set(entries)
for m,p in got.items():
    assert os.path.samefile(p,signed[m])
(d/"odb_map.json").write_text(json.dumps(signed,indent=1)+"\n")
print("SIGNED_ODB_GATE_READER_RESOLVED",len(got))
