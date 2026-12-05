"""Finish the incremental station route with its router record and the kit timing flow."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
eco = root / "eco"
rt = Path("/srv/opentallas-scratch2/claude/rt/5d91c6065e81")
sys.path.insert(0, str(rt/"tools/die_plan/eco2"))
import eco2 as engine

type_name = "sle_st_a_v2__pv4242de79"
wave = Path("/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk")
source = wave/"items"/type_name/"attempt_3/gen"/type_name/"eco2_20261205_064741_2212769/x1"
out = root/"finish"
result = json.loads((eco/"eco2_result.json").read_text())
assert result["routed"] and result["rerouted_nets"] > 0
assert result["drvs"] == 0 and result["antenna_nets"] == 0
assert "OT_ECO2_RC 0" in (eco/"eco2.log").read_text()
engine.stage(source,out,rt)
db = engine.base_of(out)
for f in eco.iterdir():
    if f.is_file() and f.name not in ("eco2_rcx.spef",):
        target = db/f.name
        if target.exists():
            target.rename(target.with_suffix(target.suffix+".seed"))
        os.link(f,target)
seed_log = out/"eco2.log"
if seed_log.exists():
    seed_log.rename(out/"seed_eco2.log")
os.link(eco/"eco2.log",seed_log)
receipt = engine.refresh_route_record(out)
metrics = json.loads(Path(receipt["json"]).read_text())
assert metrics["eco2__rerouted_nets"] == result["rerouted_nets"]
assert engine.read_result(out) == result
print(receipt,flush=True)
image = engine.EL.kit_image(source,engine.EL.IMAGE)
subprocess.run(engine.finish_sh(out,16,64,image,"docker"), check=True)
subprocess.run(["bash",out/"clk_freeze_check.sh",out,image],check=True)
subprocess.run(["bash","-c",engine.EL.ABSTRACT_SH,"eco_abstract",str(out),"16","64",image,"docker",
                "1" if engine.EL.hold_mm(source) else "0"],check=True)
with engine.EL.eco_signoff_budget():
    subprocess.run([sys.executable,"-I",out/"signoff.py","run","--run-dir",out/"run","--kit",out,
                    "--out",out/"signoff_codex","--image",image,"--corners","tt,ff"],check=True)
