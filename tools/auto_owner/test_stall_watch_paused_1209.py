import os, sys, argparse, importlib.machinery, importlib.util
_l = importlib.machinery.SourceFileLoader("sw", os.path.join(os.path.dirname(os.path.abspath(__file__)), "stall_watch.py"))
S = importlib.util.module_from_spec(importlib.util.spec_from_loader("sw", _l))
_l.exec_module(S)


def probe(frozen, cmd="python3 run.py", paused_c=False):
    ev = {"mtime": 100.0, "log": "/srv/x/log", "orfs": None}
    cont = {"name": "c1", "start": 50.0, "image": "i", "binds": ["/srv/x"], "work": [], "ev": ev, "paused": paused_c}
    return {"host": "h", "now": 100000.0, "errors": [], "containers": [cont],
            "scopes": [{"unit": "oth-1", "start": 50.0, "cmd": cmd, "cwds": [], "containers": ["c1"], "unnamed_docker": False, "npids": 1,
                        "ev": ev, "orphan": False, "tag": "", "ot_lane": "L", "frozen": frozen}]}


A = argparse.Namespace(idle_min=90, drt_idle_min=180, stage_hours=6)


def verdict(**kw):
    rows = S.analyse({"h": probe(**kw)}, {}, A, 100000.0)
    return rows[0]["verdict"]


def test_idle_job_is_stalled_frozen_is_paused_holder_is_holder():
    assert verdict(frozen=False) == "STALLED"
    assert verdict(frozen=True) == "PAUSED"
    assert verdict(frozen=False, paused_c=True) == "PAUSED"
    assert verdict(frozen=False, cmd="bash -c sleep 172800") == "HOLDER"
