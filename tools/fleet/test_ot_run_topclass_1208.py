"""the last unrouted HEAD / QC units pass a memory hold only where size + margin is free"""
import importlib.machinery
import importlib.util
import pathlib

P = str(pathlib.Path(__file__).with_name("ot-run"))
loader = importlib.machinery.SourceFileLoader("ot_run_top", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_top", loader))
loader.exec_module(R)
HELD = {"epyc13": "FAIRSHARE-MEM 100 GB", "epyc10": "FAIRSHARE-MEM 90 GB", "epyc7": "FLEET-HEADROUTE x"}
FREE = {"epyc13": 130, "epyc10": 110, "epyc7": 900}


def run(cmd, mem=96):
    return R.top_class_exempt(HELD, list(HELD), cmd, "/srv/claude/X", mem, free=FREE.get)


def test_top_class_passes_only_a_memory_hold_with_room():
    assert set(run(["bash", "run_kit.sh", "/srv/HEAD-LEP0N13/build2/gen/hd_lep0N"])) == {"epyc10", "epyc7"}


def test_others_stay_held():
    assert run(["bash", "run_kit.sh", "/srv/x/col_h9_r1"]) == HELD
    assert run(["bash", "/srv/kit/hd_lep0N"], mem=150) == HELD
