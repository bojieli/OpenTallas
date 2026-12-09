import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.machinery, importlib.util
_l = importlib.machinery.SourceFileLoader("ofs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot_fairshare.py"))
F = importlib.util.module_from_spec(importlib.util.spec_from_loader("ofs", _l))
_l.exec_module(F)


def test_expiry_entries():
    e = ["plain", {"m": "live", "until": 2000}, {"m": "dead", "until": 1000}, {"m": "", "until": 9999}, {"until": 5}]
    assert F.active_never_pause(e, now=1500) == ["plain", "live"]
    assert F.active_never_pause(None) == []
