"""DIE-QC2 12-22: START provider rows compared with the loaded landing pins by exact equality; view-centre rounding broke 64 rows."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import start_rows_follow_pins as SR  # noqa: E402


def _edges():
    return [dict(part="p", pin="cland_tstart_in", dst_rect_um=[10.0, 20.0, 10.0, 20.0], src_rect_um=[1, 1, 1, 1], src_stage="s"),
            dict(part="q", pin="cland_tstart_out", src_rect_um=[30.0, 40.0, 30.0, 40.0], dst_rect_um=[2, 2, 2, 2], dst_stage="s"),
            dict(src_stage="a", dst_stage="b", src_rect_um=[5, 5, 5, 5], dst_rect_um=[6, 6, 6, 6])]


PIN = {("p", "cland_tstart_in"): [10.0000, 20.0002, 10.0000, 20.0002], ("q", "cland_tstart_out"): [30.0, 40.0, 30.0, 40.0]}


def test_rounding_sized_difference_is_followed_on_the_pin_side_only():
    e = _edges()
    ch, ref = SR.follow(e, lambda p, n: PIN[(p, n)])
    assert [c[:2] for c in ch] == [("p", "cland_tstart_in")] and ref == []
    assert e[0]["dst_rect_um"] == [10.0, 20.0002, 10.0, 20.0002] and e[0]["src_rect_um"] == [1, 1, 1, 1]      # stage side untouched
    assert e[1]["src_rect_um"] == [30.0, 40.0, 30.0, 40.0] and e[2]["src_rect_um"] == [5, 5, 5, 5]


def test_a_real_move_is_refused_not_rewritten():
    e = _edges()
    pin = dict(PIN)
    pin[("q", "cland_tstart_out")] = [30.0, 41.5, 30.0, 41.5]
    ch, ref = SR.follow(e, lambda p, n: pin[(p, n)])
    assert [r[:2] for r in ref] == [("q", "cland_tstart_out")] and ref[0][2] > 1.0
    assert e[1]["src_rect_um"] == [30.0, 40.0, 30.0, 40.0]                     # the row keeps its value


def test_tolerance_is_the_named_one():
    e = _edges()
    ch, ref = SR.follow(e, lambda p, n: PIN[(p, n)], tol_um=0.0001)             # 0.2 nm shift > 0.1 nm tolerance
    assert ref and ref[0][:2] == ("p", "cland_tstart_in") and not ch
    assert SR.TOL_UM == 0.001


# ---- main(): tiny plan from the START fixtures of test_start_provider_plan, schema stubbed (the real Plan load is not the unit) ----
import copy  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import types  # noqa: E402
import pytest  # noqa: E402
import start_provider_plan as SP  # noqa: E402
from test_start_provider_plan import fixture  # noqa: E402


def _run(tmp_path, monkeypatch, shift_um, existing_out=False, same_out=False):
    P, contract = fixture()
    contract["edges"][-1]["dst_rect_um"] = [100 + shift_um, 0, 100 + shift_um, 0]      # pin is at [100, 0]
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(dict(clock=dict(landing_network=dict(start_tree=dict(provider=contract))))))
    monkeypatch.setitem(sys.modules, "schema", types.SimpleNamespace(load=lambda path: {}, Plan=lambda raw, path: P))
    monkeypatch.setitem(sys.modules, "plan_inputs", types.SimpleNamespace(set_roots=lambda r: None))
    out = plan if same_out else tmp_path / "out.json"
    if existing_out and not same_out:
        out.write_text("KEEP")
    before = plan.read_bytes()
    rec_path = tmp_path / "rec.json"
    rc = SR.main([str(plan), str(out), "--receipt", str(rec_path)])
    return rc, P, plan, before, out, rec_path


def test_main_followed_rows_write_out_with_receipt_and_the_out_plan_passes_check(tmp_path, monkeypatch):
    P, c0 = fixture()
    c0["edges"][-1]["dst_rect_um"] = [100.0004, 0, 100.0004, 0]
    assert SP.check(P, c0)["errors"]                                  # the exact comparison fails before (the reason for the tool)
    rc, P, plan, before, out, rec_path = _run(tmp_path, monkeypatch, 0.0004)
    assert rc == 0 and plan.read_bytes() == before                    # input untouched
    rec = json.loads(rec_path.read_text())
    assert rec["changed"] == 1 and rec["refused"] == [] and rec["rows_without_part"] == 1 and rec["edges"] == 2
    assert rec["out_sha256"] == hashlib.sha256(out.read_bytes()).hexdigest() and rec["plan_sha256"] == hashlib.sha256(before).hexdigest()
    prov = json.loads(out.read_text())["clock"]["landing_network"]["start_tree"]["provider"]
    assert not SP.check(P, prov)["errors"]                             # check() passes on OUT


def test_main_a_pin_moved_by_2nm_is_rc1_and_no_out_file(tmp_path, monkeypatch):
    rc, P, plan, before, out, rec_path = _run(tmp_path, monkeypatch, 0.002)
    assert rc == 1 and not out.exists() and plan.read_bytes() == before
    rec = json.loads(rec_path.read_text())
    assert rec["changed"] == 0 and [r[:2] for r in rec["refused"]] == [["real", "cland_tstart_in"]] and "out_sha256" not in rec


def test_main_out_that_exists_or_is_the_input_is_rc2_and_untouched(tmp_path, monkeypatch):
    rc, P, plan, before, out, rec_path = _run(tmp_path, monkeypatch, 0.0004, existing_out=True)
    assert rc == 2 and out.read_text() == "KEEP" and not rec_path.exists()
    rc, P, plan, before, out, rec_path = _run(tmp_path, monkeypatch, 0.0004, same_out=True)
    assert rc == 2 and plan.read_bytes() == before and not rec_path.exists()
