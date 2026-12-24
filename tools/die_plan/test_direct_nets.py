"""python3 -m pytest -q tools/die_plan/test_direct_nets.py

direct_nets (COORD ruling 12-24): a port listed in plan["direct_nets"] whose two ends are offset along the face by <= 165 um and whose
pin-to-pin length (offset + facing-face gap) is < 390 um does not raise 'geometry != geometry in the die frame'.  Everything else stays an error."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent / "autopilot"))
import schema  # noqa: E402
import port_geometry_precheck as PC  # noqa: E402

EX = json.loads((HERE / "examples" / "tiny_plan.json").read_text())


def plan(shift, listed=("x0",), move_mid=0.0):
    """x0 declares src.x_o geometry [400,420] on face E; the mid side is shifted by `shift`; mid moved east by `move_mid` (a larger gap)."""
    p = copy.deepcopy(EX)
    for b in p["partition_types"]["src"]["buses"]:
        if b["name"] == "x_o":
            b.update(face="E", window_um=[400.0, 420.0], layers=["M6", "M4"])
    fx = next(s for s in p["partition_types"]["mid"]["ft_slots"] if s["name"] == "fx")
    fx.update(in_window_um=[400.0 + shift, 420.0 + shift], layers=["M6", "M4"])
    next(q for q in p["partitions"] if q["name"] == "pm1")["origin_um"][0] += move_mid
    x0 = next(q for q in p["ports"] if q["id"] == "x0")
    for k in ("face", "window_um", "layers", "order"):          # as in R15b: the geometry sits on the two TYPES only
        x0.pop(k, None)
    if listed is not None:
        p["direct_nets"] = list(listed)
    return p


def geom_errs(p):
    return [e for e in schema.validate(p) if e.startswith("port x0:") and "in the die frame" in e]   # x1 / x2 share the shifted slot: not under test


def test_listed_100_passes():
    p = plan(100.0)
    assert geom_errs(p) == []
    assert "x0" not in [r["port"] for r in PC.scan(p)[0]]   # the precheck uses the same function


def test_listed_165_passes_boundary():
    assert geom_errs(plan(165.0)) == []


def test_listed_170_fails():
    assert len(geom_errs(plan(170.0))) == 1


def test_unlisted_100_fails():
    assert len(geom_errs(plan(100.0, listed=None))) == 1
    assert len(geom_errs(plan(100.0, listed=[]))) == 1


def test_listed_length_390_fails():
    P = schema.Plan(plan(0.0))
    gap = P.rect("pm1")[0] - P.rect(next(q for q in P.raw["ports"] if q["id"] == "x0")["src"]["part"])[2]
    ok_len = gap + 100.0
    assert ok_len < 390.0, ok_len                    # fixture: 100 um listed passes (above); now stretch the gap to >= 390 total
    far = 390.0 - ok_len + 1.0
    assert len(geom_errs(plan(100.0, move_mid=far))) == 1
    assert geom_errs(plan(100.0, move_mid=far - 5.0)) == []         # still under 390: passes


def test_listed_unknown_name_fails():
    p = plan(100.0, listed=["x0", "no_such_port"])
    errs = schema.validate(p)
    assert any("direct_nets: unknown port 'no_such_port'" in e for e in errs)
    assert plan(100.0, listed=["no_such_port"]) and len(geom_errs(plan(100.0, listed=["no_such_port"]))) == 1


def test_key_not_rejected_as_unknown():
    assert not [e for e in schema.validate(plan(0.0)) if "unknown key" in e]


def test_listed_face_mismatch_still_fails():
    p = plan(0.0)
    for b in p["partition_types"]["src"]["buses"]:
        if b["name"] == "x_o":
            b["layers"] = ["M6", "M5"]
    assert len(geom_errs(p)) == 1                    # layers differ: not a window offset, never a direct net


def test_channel_width_counts_as_gap():
    """a port carried by a die channel: the channel's declared width_um is the gap (R15b: s_4S_L4|s_5S_x00, channel 60.48 um)"""
    p = plan(100.0)
    P = schema.Plan(p)
    a, b = P.rect("pa"), P.rect("pm1")
    p["die"]["channels"] = [{"name": "ch_x0", "between": ["pa", "pm1"], "layers": ["M4", "M6"], "ports": ["x0"],
                             "rect_um": [a[2], a[1], b[0], a[3]], "width_um": 60.0, "reason": "test"}]
    assert geom_errs(p) == []
    p["die"]["channels"][0]["width_um"] = 291.0       # 100 + 291 >= 390
    assert len(geom_errs(p)) == 1
