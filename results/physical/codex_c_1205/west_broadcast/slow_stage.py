"""Stage a new 2,400 ps run from the west-fed 833 ps detailed-place database."""
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

src, dst = (Path(p).resolve() for p in sys.argv[1:])
for path in (dst.parent, Path("/var/lib/docker")):
    usage = shutil.disk_usage(path)
    if usage.used / (usage.used + usage.free) >= 0.9:
        raise SystemExit(f"disk refusal: {path}")
if dst.exists():
    raise SystemExit(f"refusing existing stage {dst}")
dst.mkdir()
# Top-level files may be rewritten by ORFS. Only genuine input directories
# (never a config, database, or mutable generated hook) share inodes.
for subdir in ("rtl", "macros", "nomcap_libs"):
    shutil.copytree(src/subdir, dst/subdir, copy_function=os.link)
for source in src.iterdir():
    if source.is_file() and source.suffix in {".sh",".py",".txt",".mk",".tcl",".v",".ys",".json",".sdc"}:
        shutil.copy2(source,dst/source.name)
base = next(src.glob("run/results/asap7/*/base"))
target = dst/base.relative_to(src)
target.mkdir(parents=True)
db = base/"3_place.odb"
try:
    os.link(db,target/db.name)
except PermissionError:
    # Production containers can leave root-owned checkpoints; the Linux
    # protected_hardlinks policy still permits an ordinary read-only copy.
    shutil.copy2(db,target/db.name)
for name in ("1_2_yosys.v","mem.json","ot_clock_taps.json","ot_face_chain.txt","ot_face_flops.txt","ot_unreg_pins.txt"):
    if (base/name).exists():
        shutil.copy2(base/name,target/name)
for source, dest in ((src/"constraint.sdc",dst/"constraint.sdc"), (base/"3_place.sdc",target/"3_place.sdc")):
    txt, count = re.subn(r"(-period\s+)833(?:\.0+)?\b",r"\g<1>2400.0000", source.read_text())
    assert count == 2, (source,count)
    dest.write_text(txt)
(target/"clock_period.txt").write_text("2400.0000\n")
def digest(f):
    v=hashlib.sha256()
    with f.open("rb") as h:
        while part:=h.read(1<<20): v.update(part)
    return v.hexdigest()
(dst/"slow_input.json").write_text(json.dumps(dict(source_odb=str(db),sha256=digest(db),source_sdc=digest(base/"3_place.sdc"),retimed_sdc=digest(target/"3_place.sdc"),period_ps=2400))+"\n")
