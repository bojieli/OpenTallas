import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

def digest(lines, name):
    seen = 0
    current = False
    section = False
    rest = hashlib.sha256()
    target = hashlib.sha256()
    for line in lines:
        if re.match(rb"^NETS\s+\d+\s*;", line):
            section = True
        if section and line.lstrip().startswith(b"- "):
            current = line.split(None, 2)[1] == name
            seen += int(current)
        (target if current else rest).update(line)
        if current and line.rstrip().endswith(b";"):
            current = False
        if line.rstrip() == b"END NETS":
            section = False
    if seen != 1:
        raise ValueError(f"expected one occurrence of target in NETS, got {seen}")
    return rest.hexdigest(), target.hexdigest()

name = b"clknet_leaf_3_ck_de"
with subprocess.Popen(["zstd", "-dc", "6_final.def.zst"], stdout=subprocess.PIPE) as process:
    seed = digest(process.stdout, name)
    if process.wait():
        raise RuntimeError("seed decompression failed")
with Path(sys.argv[1]).open("rb") as data:
    repaired = digest(data, name)
print(json.dumps({"net": name.decode(), "seed_other": seed[0], "repaired_other": repaired[0],
                  "seed_net": seed[1], "repaired_net": repaired[1]}, indent=2))
if seed[0] != repaired[0] or seed[1] == repaired[1]:
    sys.exit(1)
