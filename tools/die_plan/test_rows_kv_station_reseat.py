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


def _reseat_ft5_s5_reference(pin, pout):
    """the lane-private reseat_ft5_s5.py (KV-AREA-R59 12-13) this row replaces, in effect: its exact edit and byte form"""
    p = json.load(open(pin))
    s = next(x for x in p["partition_types"]["kv3_hub_Wi"]["ft_slots"] if x["name"] == "ft5")
    r = s["regs_um"]
    r[5] = [330.0, 488.0]
    lt = p["partition_types"]["kv3_hub_Wi"]["reset"]["local_taps_um"]
    hit = [i for i, q in enumerate(lt) if abs(q[0] - 138.24) < 0.01 and abs(q[1] - 630.72) < 0.01]
    lt[hit[0]] = [round(138.24 - 86.4, 4), round(630.72 - 8.64, 4)]
    json.dump(p, open(pout, "w"), separators=(",", ":"))
    open(pout, "a").write("\n")


def test_ft5_spec_reproduces_reseat_ft5_s5_byte_for_byte(tmp_path):
    p = plan()
    t = p["partition_types"]["kv3_hub_Wi"]
    t["ft_slots"][0]["regs_um"] = [[1494.72, 54.9151], [1247.766, 55.898], [1000.8129, 56.8799], [608.8028, 56.697],
                                   [499.8203, 293.25], [462.75, 598.7998], [204.911, 598.8], [0.05, 598.8]]
    pin = tmp_path / "in.json"
    pin.write_text(json.dumps(p, indent=1))                 # a different input byte form on purpose
    ref = tmp_path / "ref.json"
    _reseat_ft5_s5_reference(pin, ref)
    spec = write(tmp_path, "spec.json", dict(SPEC, ft_regs=[dict(SPEC["ft_regs"][0], index=5)]))
    pout = tmp_path / "out.json"
    assert RS.main([str(pin), str(pout), "--spec", str(spec)]) == 0
    assert pout.read_bytes() == ref.read_bytes()
    assert RS.sha256_file(pout) == RS.sha256_file(ref)


def test_refuses_a_target_inside_a_hard_core_rotation_aware():
    p = plan()
    t = p["partition_types"]["kv3_hub_Wi"]
    # 100 x 20 core at (300, 470) rotated R90: footprint 20 wide, 100 tall -> (300..320, 470..570) covers (310, 488)
    t["hard_cores"] = [{"inst": "host__qkd_rot", "origin_um": [300.0, 470.0], "outline_um": [100.0, 20.0], "orient": "R90"}]
    spec = dict(SPEC, ft_regs=[dict(SPEC["ft_regs"][0], to=[310.0, 488.0])], reset_local_taps=[])
    _, moves, refused = RS.apply(p, spec)
    assert not moves and refused == ["ft_regs[0]: target [310.0, 488.0] lies inside hard core host__qkd_rot"]
    # unrotated, the same core spans (300..400, 470..490): (350, 480) inside, (310, 500) clear
    t["hard_cores"][0]["orient"] = "R0"
    _, moves, refused = RS.apply(p, dict(spec, ft_regs=[dict(SPEC["ft_regs"][0], to=[350.0, 480.0])]))
    assert not moves and "inside hard core host__qkd_rot" in refused[0]
    _, moves, refused = RS.apply(p, dict(spec, ft_regs=[dict(SPEC["ft_regs"][0], to=[310.0, 500.0])]))
    assert refused == [] and moves[0]["to"] == [310.0, 500.0]
    # a placed contents macro (lef + origin) counts too
    t["hard_cores"] = []
    t["contents"] = [{"inst": "u_m", "lef": "m.lef", "origin_um": [300.0, 480.0], "outline_um": [20.0, 20.0]}]
    _, moves, refused = RS.apply(p, spec)
    assert not moves and "inside hard core u_m" in refused[0]
