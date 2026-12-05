"""Verify the inserted buffer's Liberty output function in the locked PDK."""
import gzip
import json
import re
from pathlib import Path

root = Path("/OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM")
results = {}
pattern = re.compile(r'\bcell\s*\(\s*"?HB4xp67_ASAP7_75t_R"?\s*\)\s*\{')
for corner in ("TT","FF"):
    for lib in sorted(root.glob(f"*RVT_{corner}*.lib*")):
        data = gzip.open(lib,"rt").read() if lib.suffix==".gz" else lib.read_text()
        m=pattern.search(data)
        if not m:
            continue
        nxt=re.search(r'\bcell\s*\(',data[m.end():])
        section=data[m.end():m.end()+nxt.start() if nxt else None]
        outputs=re.findall(r'\bfunction\s*:\s*"([^"]+)"',section)
        assert outputs == ["A"], (lib.name,outputs)
        results[corner] = {"library":lib.name,"function":outputs[0]}
        break
assert set(results)=={"TT","FF"}, results
Path("/audit/identity_lib.json").write_text(json.dumps(results,indent=2)+"\n")
