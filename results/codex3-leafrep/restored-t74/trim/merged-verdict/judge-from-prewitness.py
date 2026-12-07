"""Use the separately verified parent ODB with the pinned net-witness scanner."""
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys

sys.path.insert(0, "/work")
import merged_gds_drc as mdrc
import merged_net_witness as witness

def scan(_args, out, core_gds):
    cores = mdrc.core_odbs(core_gds)
    if sorted(cores) != ["dsfd_su_t_rxsb", "dsfd_su_t_rxsf", "ot_s81sl_vsw"]:
        raise ValueError("Incomplete signed core-ODB map")
    env = dict(os.environ, NW_OUT=str(out), NW_PARENT_ODB="/prewitness/witness_parent.odb",
               NW_CORES=json.dumps(cores))
    with (out / "witness.log").open("w") as log:
        subprocess.run([witness.OPENROAD, "-python", "-no_init", "-exit",
                        "/work/merged_net_witness_odb.py"],
                       env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
    rows = json.loads((out / "net_ownership.json").read_text())
    meta = json.loads((out / "run_meta.json").read_text())
    witness.write_witness(out, rows, meta["parent_def_sha256"],
                          {name: mdrc.sha256_file(path) for name, path in cores.items()})

mdrc._net_witness = scan
runpy.run_path("/tools/judge.py", run_name="__main__")
