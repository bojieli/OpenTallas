"""a memory refusal is placed again; probes, --pick, other refusals and the opt-out stay NOT RUN"""
import importlib.machinery
import importlib.util
import pathlib

P = str(pathlib.Path(__file__).with_name("ot-run"))
loader = importlib.machinery.SourceFileLoader("ot_run_rq", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_rq", loader))
loader.exec_module(R)
MEM = "ot-heavy: NOT RUN: no memory on civil-redfish within 600 s (SIMPLE_PEAK ...) (ot-run status 75)"


def test_memory_refusals_requeue():
    assert R.requeue_pause(MEM, ["--mem", "96", "--max-wait", "600", "--", "x"], {}, 100.0) == 300
    assert R.requeue_pause("every requested host is held (epyc13: FAIRSHARE-MEM 90 GB)", ["--mem", "96", "--", "x"], {}, 100.0) == 300


def test_negative_controls_stay_refused():
    assert R.requeue_pause(MEM, ["--max-wait", "60", "--", "x"], {}, 100.0) is None
    assert R.requeue_pause(MEM, ["--pick", "--", "x"], {}, 100.0) is None
    assert R.requeue_pause(MEM, ["--", "x"], {"OT_RUN_REQUEUE": "0"}, 100.0) is None
    assert R.requeue_pause("SETUP missing input /srv/x", ["--", "x"], {}, 100.0) is None
    assert R.requeue_pause(MEM, ["--", "x"], {"OT_RUN_REQUEUE_T0": "100"}, 100.0 + 13 * 3600) is None
    assert R.requeue_pause(MEM, ["--mem", "9", "--", "tool", "--max-wait", "1"], {}, 100.0) == 300
