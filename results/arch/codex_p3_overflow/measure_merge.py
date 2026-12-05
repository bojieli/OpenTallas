import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

tool = Path("/srv/opentallas-scratch2/claude/rt/current/tools/die_plan")
sys.path.insert(0,str(tool))
import merged_gds_drc as merged
d = Path("/dev/shm/CODEX-X/before-repair")
kit = d/"sign-kit"
parent, = (d/"kit/run/results/asap7").glob("*/base/6_final.def")
design = re.search(r"^export DESIGN_NAME\s*=\s*(\S+)", (kit/"config.mk").read_text(),re.M)[1]
rom = r"^ot_rom_4096x(72|274)_m8$"
args = ["run","--parent-def",str(parent),"--design",design,"--allow-empty",rom,"--out",str(d/"merged-rom-only"),"--image","openroad/orfs:asap7lock-ot5"]
recovered = json.loads((d/"recovered-cores.json").read_text())
for lef in sorted((kit/"macros").glob("*.lef")):
    args.extend(["--lef",str(lef)])
    if lef.stem in recovered:
        row = recovered[lef.stem]
        gds = Path(row["host_path"])
        with gds.open("rb") as stream:
            assert hashlib.file_digest(stream,"sha256").hexdigest() == row["layout_sha256"]
        assert hashlib.sha256(lef.read_bytes()).hexdigest() == row["lef_sha256"]
    else:
        gds = merged.core_gds_of(lef)
    if gds is None and not re.fullmatch(rom,lef.stem):
        raise RuntimeError(f"Missing non-ROM geometry for {lef.stem}")
    if gds:
        args.extend(["--core",f"{merged.macro_name(lef)}={gds}"])
sys.exit(subprocess.call([sys.executable,"-I",str(tool/"merged_gds_drc.py"),*args]))
