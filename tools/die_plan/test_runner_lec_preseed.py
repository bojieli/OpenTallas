"""The existing untrusted-hints opt-in must reach the real generated runner's container argv."""
import json
import os
import subprocess
import sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import gen_phys as GP


@pytest.mark.parametrize("value,early,superset,configured", [
    (None,None,None,False),("0","0","0",False),("1",None,None,False),(None,"1",None,False),(None,None,"1",False),
    (None,None,None,True),(None,None,"0",True)])
def test_generated_runner_forwards_preseed_without_changing_default(tmp_path,value,early,superset,configured):
    kit=tmp_path/"kit";kit.mkdir()
    GP.write_lec_options(kit, {"lec": {"superset_vec": True}} if configured else {})
    (kit/"kit_preflight.py").write_text("raise SystemExit(0)\n")
    (kit/"lec.py").write_text(Path(GP.__file__).with_name("lec.py").read_text())
    runner=kit/"run_kit.sh";runner.write_text(GP.RUN_KIT)
    bin=tmp_path/"bin";bin.mkdir()
    docker=bin/"docker"
    docker.write_text("#!/usr/bin/env python3\nimport json,os,sys\nwith open(os.environ['TRACE'],'a') as f:f.write(json.dumps(sys.argv[1:])+'\\n')\n")
    docker.chmod(0o755)
    trace=tmp_path/"args.jsonl"
    env=dict(os.environ,PATH=str(bin)+os.pathsep+os.environ["PATH"],TRACE=str(trace))
    env.pop("OT_LEC_HINTS_PRESEED",None)
    env.pop("OT_LEC_EARLY_COMPARE",None)
    env.pop("OT_LEC_SUPERSET_VEC",None)
    env["OT_RT_TOOLS"]=str(tmp_path/"no-rt")  # hand-built test kit: no rt ENV-PROVENANCE refusal (FLOW-OPS-0900, exit 14)
    env["OT_LEC_ASYNC"]="0"   # KIT-OPS-1 11-13: this kit has no lec_async.sh; the inline LEC is asked for explicitly (else exit 13)
    if value is not None:env["OT_LEC_HINTS_PRESEED"]=value
    if early is not None:env["OT_LEC_EARLY_COMPARE"]=early
    if superset is not None:env["OT_LEC_SUPERSET_VEC"]=superset
    subprocess.run(["bash",str(runner),str(kit),"place","1","1"],env=env,check=True,capture_output=True,text=True)
    args=json.loads(trace.read_text().splitlines()[0])
    i=args.index("OT_LEC_HINTS_PRESEED="+(value or "0"))
    assert args[i-1]=="-e"
    assert args[args.index("OT_LEC_EARLY_COMPARE="+(early or "0"))-1]=="-e"
    assert args[args.index("OT_LEC_SUPERSET_VEC="+(superset if superset is not None else "1" if configured else "0"))-1]=="-e"
    # The container still runs the ordinary generated pre-floorplan LEC command.
    assert any("/work/lec.py" in arg for arg in args)


def test_persisted_optin_removed_on_regeneration_and_bad_options_reject(tmp_path):
    GP.write_lec_options(tmp_path, {})
    assert not (tmp_path / "lec_options.json").exists()
    GP.write_lec_options(tmp_path, {"lec": {"superset_vec": True}})
    assert json.loads((tmp_path / "lec_options.json").read_text()) == {"superset_vec": True}
    GP.write_lec_options(tmp_path, {"lec": {"superset_vec": False}})
    assert not (tmp_path / "lec_options.json").exists()
    for options in ({"superset_vec": "1"}, {"unknown": True}, True):
        with pytest.raises(ValueError):
            GP.write_lec_options(tmp_path, {"lec": options})


@pytest.mark.parametrize("option",["OT_LEC_HINTS_PRESEED","OT_LEC_SUPERSET_VEC","OT_LEC_EARLY_COMPARE"])
def test_explicit_method_rejects_old_driver_before_container_or_proof(tmp_path,option):
    kit=tmp_path/"kit";kit.mkdir()
    (kit/"kit_preflight.py").write_text("raise SystemExit(0)\n")
    # Old ordinary driver: unknown flags fail argument parsing, never prove.
    (kit/"lec.py").write_text("import argparse\np=argparse.ArgumentParser();p.add_argument('kit');p.parse_args()\nraise AssertionError('proof must not start')\n")
    runner=kit/"run_kit.sh";runner.write_text(GP.RUN_KIT)
    env=dict(os.environ)
    for key in ("OT_LEC_HINTS_PRESEED","OT_LEC_SUPERSET_VEC","OT_LEC_EARLY_COMPARE"):env.pop(key,None)
    env["OT_RT_TOOLS"]=str(tmp_path/"no-rt")  # hand-built test kit: no rt ENV-PROVENANCE refusal (FLOW-OPS-0900, exit 14)
    env[option]="1"
    run=subprocess.run(["bash",str(runner),str(kit),"place","1","1"],env=env,text=True,capture_output=True)
    assert run.returncode==10
    assert "copied driver does not support requested options: "+option in run.stderr
    assert "proof must not start" not in run.stderr
    assert (kit/"FAIL_PREFLOOR").read_text().strip()=="FAIL_PREFLOOR lec_options_unsupported"


def test_driver_capability_api_does_not_enter_proof():
    driver=Path(GP.__file__).with_name("lec.py")
    run=subprocess.run([sys.executable,"-I",str(driver),"--capabilities"],capture_output=True,text=True,check=True)
    options=json.loads(run.stdout)["proof_options"]
    assert set(options) == {
        "OT_LEC_HINTS_PRESEED",
        "OT_LEC_SUPERSET_VEC",
        "OT_LEC_EARLY_COMPARE",
        "OT_LEC_ENABLE_FILL_GUARD",
        "OT_LEC_REPLICA_MATCH",
        "OT_LEC_MEM_LANES",
        "OT_LEC_PARITY_TERMS",
        "OT_LEC_PART_RE",
        "OT_LEC_RELAY_HINTS",
        "OT_LEC_GUIDANCE",
        "OT_LEC_GUIDANCE_STRICT",
        "OT_LEC_GUIDANCE_FILES",
    }
    run=subprocess.run([sys.executable,"-I",str(driver),"--require-options","UNKNOWN"],capture_output=True,text=True)
    assert run.returncode==2 and "LEC CONFIG ERROR" in run.stderr
