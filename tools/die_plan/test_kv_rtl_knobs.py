"""Every KV_* word kv_stage_plan.py writes must be a parameter of the RTL it is bound to (REVIEW-KVLEAF-GUNIT, #1994 review).

The planner's stage words go to ot_s81sl_kv_leaf (and the bench tb_s81sl_kv_leaf_sukv).  A word that is no parameter there
is either an elaboration error or, worse, silently ignored by a tool that drops unknown overrides.  The knob list is read
from kv_stage_plan.py itself, so a new word without RTL turns this test red.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SLICE = ROOT / "rtl/dsrom_sys/s81_dv/slice"
LEAF = SLICE / "ot_s81sl_kv_leaf.sv"
BANK = SLICE / "ot_s81sl_kv_bank.sv"
TB = SLICE / "test/tb_s81sl_kv_leaf_sukv.sv"


def _src(p):
    return re.sub(r"//[^\n]*", "", p.read_text())


def _header(p, mod):
    s = _src(p)
    i = s.index("module " + mod)
    return s[i:s.index(";", i)]


def _params(p, mod):
    """name -> declared width ('' for integer / untyped) of the module's header parameters"""
    out = {}
    for m in re.finditer(r"parameter\s+(integer\s+|\[(\d+):0\]\s*)?([^;]*?)(?=\bparameter\b|\)\s*\(|$)", _header(p, mod), re.S):
        w = m.group(2)
        for n in re.findall(r"\b([A-Za-z_]\w*)\s*=", m.group(3)):
            out[n] = int(w) + 1 if w else 0
    return out


def _knobs():
    s = (HERE / "kv_stage_plan.py").read_text()
    k = set(re.findall(r"\b(KV_[A-Z0-9]+)=", s)) | set(re.findall(r"\[\"(KV_[A-Z0-9]+)\"\]\s*=", s))
    assert {"KV_XD2", "KV_CPQ", "KV_SEAM"} <= k, k
    return k


def test_planner_words_are_leaf_and_bench_parameters():
    leaf = _params(LEAF, "ot_s81sl_kv_leaf")
    tb = _params(TB, "tb_s81sl_kv_leaf_sukv")
    for k in sorted(_knobs()):
        assert k in leaf, "%s is written by kv_stage_plan.py but is no parameter of ot_s81sl_kv_leaf" % k
        assert k in tb, "%s is written by kv_stage_plan.py but is no parameter of tb_s81sl_kv_leaf_sukv" % k


def test_xd2_reaches_the_bank_with_12_bits():
    # the planner writes KV_XD2 as 12'h..: XRF [3:0], XIK [7:4], XHI [11:8]
    assert _params(LEAF, "ot_s81sl_kv_leaf")["KV_XD2"] == 12
    assert _params(TB, "tb_s81sl_kv_leaf_sukv")["KV_XD2"] == 12
    assert _params(BANK, "ot_s81sl_kv_bank")["XD2"] == 12
    leaf = _src(LEAF)
    assert re.search(r"ot_s81sl_kv_bank\s*#\([^;]*\.XD2\(\s*KV_XD2\s*\)", leaf), "ot_s81sl_kv_leaf does not pass KV_XD2 to u_bank"
    assert re.search(r"ot_s81sl_kv_leaf\s*#\([^;]*\.KV_XD2\(\s*KV_XD2\s*\)", _src(TB)), "the bench does not pass KV_XD2 to the leaf"
    bank = _src(BANK)
    for f in ("XRF", "XIK", "XHI"):
        assert re.search(r"\b%s\s*=\s*XD2\[" % f, bank), f
