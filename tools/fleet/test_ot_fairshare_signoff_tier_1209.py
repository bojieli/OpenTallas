import os, sys
import importlib.machinery, importlib.util
_l = importlib.machinery.SourceFileLoader("ofs2", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot_fairshare.py"))
F = importlib.util.module_from_spec(importlib.util.spec_from_loader("ofs2", _l))
_l.exec_module(F)


def test_headqc_signoff_paths_match_and_s81_kv_do_not():
    r = F.HEADQC_SIGNOFF_RE
    assert r.search("bash /srv/x/SIGN-QC-HEAD/pin/sle_fw_v3/s2.sh")
    assert r.search("/srv/x/QC-SIGNFIX/cbf_q01_s2_1208/gen/s2close")
    assert not r.search("/srv/x/SIGN-S81/run/ot_s81sl_leaf__t34")
    assert not r.search("/srv/x/SIGN-KV/sys_c/eco")
