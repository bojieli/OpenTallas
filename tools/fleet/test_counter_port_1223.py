"""COUNTER PORT 12-23 (TOOLFIX, COUNT-AUDIT RT-PLAN-PORT-LIST-1223 items 1-3): the three rules of the hub's flat release_tree_plan.py that main lacked.
Each test is red when its rule is removed; records are built here, not copies of today's data."""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count_signoff as C  # noqa: E402
import release_tree_plan as R  # noqa: E402


def signed(**ch):
    return {"verdict": "SIGNED", "checks": ch, "reasons": []}


def test_timing_masked_gates_counts_signed_first():
    ok = signed(unconstrained={"verdict": "PASS"}, sdc_lint={"verdict": "PASS"})
    assert C.counts_signed(ok) is True                                            # a normal record counts
    assert C.counts_signed(signed(unconstrained={"verdict": "FAIL"})) is False    # unconstrained endpoints are not a timing pass
    lint = lambda e: signed(unconstrained={"verdict": "PASS"}, sdc_lint={"verdict": "FAIL", "errors": [e]})
    assert C.counts_signed(lint("units/relaxation: clock clk period 1000 x 1 ps")) is False       # rxsb so_X3 style: another period
    assert C.counts_signed(lint("units/relaxation: clock clk period 833 x 1 ps")) is True         # the 832.5..833.5 ps seam contract line is report-only
    assert C.counts_signed(lint("parse (fail-closed) line 3: set_false_path -from a")) is False   # a lint finding naming an exception command masks timing
    assert C.counts_signed(lint("parse (fail-closed) line 3: unreadable")) is True
    assert C.counts_signed(signed(sdc_lint={"verdict": "FAIL"})) is False                         # FAIL without a finding list: fail closed


def test_timing_masked_is_in_the_isolated_remote_scan_source():
    ns = {}
    exec(C.REMOTE_PY, ns)                                                         # the remote scan has no checkout: the rule must travel in REMOTE_PY
    assert "timing_masked" in ns
    assert ns["counts_signed"](signed(unconstrained={"verdict": "FAIL"})) is False


def test_strap_filter_is_report_only():
    st = {"hd_lep0N": ["a", "credit"], "hd_lep0N_w": ["credit2"], "hd_x": ["credit3"]}
    assert R.strap_filter(st, {"a"}) == {"hd_lep0N": ["credit"], "hd_lep0N_w": ["credit2"]}
    assert st == {"hd_lep0N": ["a", "credit"], "hd_lep0N_w": ["credit2"], "hd_x": ["credit3"]}    # nothing dropped


def comp(tiles, glue="none"):
    return {"types": {"big": {"form": "abutted", "glue": glue, "tiles": tiles, "obligations": [{"kind": "seam_drc", "status": "open"}]}}}


def rec(name):
    return {"name": name, "top": name, "scan_host": "epyc7", "path": "/x/%s/signoff.json" % name, "generated": "1"}


def test_abutment_credit_needs_every_tile_signed_and_reports_the_rest():
    tm = {"big": "big"}
    tiles = [{"module": "tile_a", "count": 2}, {"module": "tile_b", "count": 1}]
    st = {}
    cred, wait, seen, obl = R.abutment_credit("s81", st, tm, comp(tiles), [rec("tile_a"), rec("tile_b")], {}, [], False)
    assert list(cred) == ["big"] and cred["big"] == ["tile_a", "tile_b"] and "big" in st and not wait
    assert seen == {"tile_a", "tile_b"} and obl == {"big": ["seam_drc open"]}      # obligations are reported
    st = {}
    cred, wait, _, _ = R.abutment_credit("s81", st, tm, comp(tiles), [rec("tile_a")], {}, [], False)
    assert not cred and "big" not in st and "tile tile_b not signed off" in wait["big"][0]     # one tile missing: waiting, not credited
    cred, wait, _, _ = R.abutment_credit("s81", {}, tm, comp(tiles, glue="some"), [rec("tile_a"), rec("tile_b")], {}, [], False)
    assert not cred and "unusable" in wait["big"][0]                                 # glue other than none: not composable
    st = {"big": ["own record"]}
    cred, wait, _, _ = R.abutment_credit("s81", st, tm, comp(tiles), [], {}, [], False)
    assert not cred and not wait and st == {"big": ["own record"]}                   # a type with its own record is left alone


def test_s81_tile_without_contract_and_lef_is_not_credited():
    tm = {"big": "big"}
    cred, wait, _, _ = R.abutment_credit("s81", {}, tm, comp([{"module": "tile_a", "count": 1}]), [rec("tile_a")], {}, [], None)
    assert not cred and "no stage contract" in wait["big"][0]                        # TILE_CONTRACT_DIES: no over-crediting by tile name


def test_load_wires_the_three_rules():
    src = Path(R.__file__).read_text()
    assert "abutment_credit(ent['die']" in src and "ent['abutment_credited']" in src and "ent['strap_evidence_missing']" in src
    assert "STRAP-EVIDENCE-NOTE" in src and "retired='STRAP-EVIDENCE" not in src
