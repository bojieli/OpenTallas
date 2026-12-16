#!/usr/bin/env python3
"""python3 -m pytest tools/die_plan/test_rows_kv_station_reseat.py"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_station_reseat as RS  # noqa: E402
import tap_rebind as TR  # noqa: E402


def plan():
    return {"partition_types": {"kv3_hub_Wi": {
        "outline_um": [1494.72, 1676.16],
        "ft_slots": [{"name": "ft5", "regs_um": [[1494.72, 54.9151], [462.75, 598.7998], [0.05, 598.8]]},
                     {"name": "ft6", "regs_um": [[10.0, 10.0]]}],
        "reset": {"local_taps_um": [[138.24, 630.72], [500.0, 500.0]]},
        "clock": {"tap_mode": "grid+explicit", "added_taps": [{"name": "clk_t9", "xy": [122.96, 723.816]}]}}}}


SPEC = {"type": "kv3_hub_Wi", "why": "test",
        "ft_regs": [{"slot": "ft5", "index": 1, "from": [462.75, 598.7998], "to": [330.0, 488.0]}],
        "reset_local_taps": [{"from": [138.24, 630.72], "to": [51.84, 622.08]}]}


def write(tmp, name, obj):
    p = tmp / name
    p.write_text(json.dumps(obj))
    return p


def test_moves_only_the_named_points_and_writes_a_bound_receipt(tmp_path):
    pin = write(tmp_path, "in.json", plan())
    spec = write(tmp_path, "spec.json", SPEC)
    pout = tmp_path / "out.json"
    assert RS.main([str(pin), str(pout), "--spec", str(spec)]) == 0
    a, b = json.loads(pin.read_text()), json.loads(pout.read_text())
    tb = b["partition_types"]["kv3_hub_Wi"]
    assert tb["ft_slots"][0]["regs_um"][1] == [330.0, 488.0]
    assert tb["reset"]["local_taps_um"][0] == [51.84, 622.08]
    # everything else byte-equal in content, the clock record untouched
    ta = a["partition_types"]["kv3_hub_Wi"]
    ta["ft_slots"][0]["regs_um"][1] = [330.0, 488.0]
    ta["reset"]["local_taps_um"][0] = [51.84, 622.08]
    assert a == b
    rc = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert rc["schema"] == RS.SCHEMA and rc["out_sha256"] == RS.sha256_file(pout) and rc["plan_in_sha256"] == RS.sha256_file(pin)
    assert [m["kind"] for m in rc["moves"]] == ["ft_reg", "reset_local_tap"]
    # tap_rebind follows the hop back to PLAN_IN (the chain root)
    chain = TR.receipt_chain(str(pout))
    assert len(chain) == 1 and chain[0][1]["plan_in"] == str(pin.resolve())


def test_refuses_when_a_point_is_not_where_the_spec_expects_and_writes_nothing(tmp_path):
    p = plan()
    p["partition_types"]["kv3_hub_Wi"]["ft_slots"][0]["regs_um"][1] = [400.0, 598.8]
    pin = write(tmp_path, "in.json", p)
    spec = write(tmp_path, "spec.json", SPEC)
    pout = tmp_path / "out.json"
    assert RS.main([str(pin), str(pout), "--spec", str(spec)]) == 2
    assert not pout.exists() and not (tmp_path / "out.json.receipt.json").exists()


def test_refuses_target_outside_outline_and_ambiguous_reset_tap(tmp_path):
    p = plan()
    p["partition_types"]["kv3_hub_Wi"]["reset"]["local_taps_um"].append([138.24, 630.72])
    bad = dict(SPEC, ft_regs=[dict(SPEC["ft_regs"][0], to=[-1.0, 488.0])])
    _, moves, refused = RS.apply(p, bad)
    assert not moves and len(refused) == 2
    assert "outside the outline" in refused[0] and "2 local taps" in refused[1]


def test_never_clobbers_an_existing_output(tmp_path):
    pin = write(tmp_path, "in.json", plan())
    spec = write(tmp_path, "spec.json", SPEC)
    pout = write(tmp_path, "out.json", {})
    assert RS.main([str(pin), str(pout), "--spec", str(spec)]) == 2
    assert json.loads(pout.read_text()) == {}
