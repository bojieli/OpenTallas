import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import composition_check as C

H = "a" * 64; L = "b" * 64
def entry(**kw):
    e = dict(form="abutted", glue="none", tiles=[
        dict(module="ot_s81_bftile", count=1, contract=H, lef_sha256=L),
        dict(module="ot_s81_etile", count=4, variants=[dict(module="ot_s81_etile__t1", count=3, contract=H, lef_sha256=L), dict(module="ot_s81_etile__t2", count=1, contract="c" * 64, lef_sha256="d" * 64)]),
        dict(module="ot_s81_spine_h9r2", count=1, contract=H, lef_sha256=L)])
    e.update(kw); return e
ROWS = [dict(module=m, contract=c, lef_sha256=l, odb_sha256="o", export="/x", rec="r") for m, c, l in
        (("ot_s81_bftile", H, L), ("ot_s81_etile__t1", H, L), ("ot_s81_etile__t2", "c" * 64, "d" * 64), ("ot_s81_spine_h9r2", H, L))]
KINDS = [dict(kind="ot_s81_spine_h9r2", members=["t"])]

def test_complete_type_qualifies():
    assert C.check_type("t", entry(), ROWS, KINDS) == (True, [])

def test_missing_variant_record_unexported_and_wrong_contract_each_wait():
    ok, w = C.check_type("t", entry(), [r for r in ROWS if r["module"] != "ot_s81_etile__t2"], KINDS)
    assert not ok and "etile__t2: no signed record" in w[0]
    ok, w = C.check_type("t", entry(), [dict(r, export="") if r["module"] == "ot_s81_bftile" else r for r in ROWS], KINDS)
    assert not ok and "no exported record" in w[0]
    ok, w = C.check_type("t", entry(), [dict(r, contract="z") if r["module"] == "ot_s81_bftile" else r for r in ROWS], KINDS)
    assert not ok and "bftile: no signed record" in w[0]

def test_counts_and_spine_kind_are_checked():
    e = entry(); e["tiles"][1]["variants"][0]["count"] = 2
    assert "do not add up" in C.check_type("t", e, ROWS, KINDS)[1][0]
    assert "not a member" in C.check_type("other", entry(), ROWS, KINDS)[1][0]
    assert "not in spine_kinds" in C.check_type("t", entry(), ROWS, [dict(kind="x", members=["t"])])[1][0]

def test_flat_and_assume():
    assert not C.check_type("t", entry(form="flat"), ROWS, KINDS)[0]
    e = entry(); e["tiles"][2]["contract"] = None
    assert not C.check_type("t", e, ROWS, KINDS)[0] and C.check_type("t", e, ROWS, KINDS, assume=("ot_s81_spine_h9r2",))[0]
