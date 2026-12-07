"""Apply the pinned net-witness judge to remote ownership of identical inputs."""
from collections import Counter
import json
from pathlib import Path
import runpy
import sys

sys.path.insert(0, "/work")
import merged_gds_drc as mdrc
import merged_net_witness as witness

receipt = Path("/out/receipt")
root = Path("/out/merged")
old = Path("/original/merged")
pack = Path("/pack")

def multiset(path):
    return Counter(json.dumps(json.loads(line), sort_keys=True) for line in path.read_text().splitlines())

def adopt(_args, out, core_gds):
    assert out == root
    before = old / "new_markers.jsonl"
    after = root / "new_markers.jsonl"
    if multiset(before) != multiset(after):
        raise ValueError("The resumed judge produced different geometric markers")
    meta = json.loads((root / "run_meta.json").read_text())
    cores = mdrc.core_odbs(core_gds)
    if sorted(cores) != ["dsfd_su_t_rxsb", "dsfd_su_t_rxsf", "ot_s81sl_vsw"]:
        raise ValueError("The signed core map is incomplete")
    data = json.loads((receipt / "net_ownership.json").read_text())
    witness.write_witness(root, data, meta["parent_def_sha256"],
                          {name: mdrc.sha256_file(path) for name, path in cores.items()})

mdrc._net_witness = adopt
runpy.run_path("/tools/judge.py", run_name="__main__")
