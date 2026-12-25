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


# ---- limits, faces, window ends, guards: stub plan so every number is exact (PR-REVIEW 12-25, 16 of 37 mutants were green) ----
LAY = ["M6", "M4"]


class _P:
    """the four things direct_net_* read from a Plan: raw["direct_nets"], parts, rect(), channel_of()"""

    def __init__(self, rects, listed=("p",), channel=None):
        self.raw = {"direct_nets": list(listed)}
        self.parts = {n: {} for n in rects}
        self._r = rects
        self._ch = channel

    def rect(self, n):
        return self._r[n]

    def channel_of(self, pid):
        return self._ch


def _pr(src="a", dst="b"):
    return {"id": "p", "src": {"part": src}, "dst": {"part": dst}}


def _conf(face="E", lo=0.0, hi=20.0, dlo=0.0, dhi=0.0, layers=LAY, order="lsb_low", order2=None):
    a = (face, [lo, hi], list(LAY), "lsb_low")
    b = (face, [lo + dlo, hi + dhi], list(layers), order2 or order)
    return [("src type", a, "dst type", b)]


def _chan(w):
    return {"width_um": w}


R2 = {"a": (0.0, 0.0, 100.0, 100.0), "b": (150.0, 0.0, 250.0, 100.0)}


def _acc(off, width, **kw):
    P = _P(R2, channel=_chan(width))
    return schema.direct_net_accepts(P, _pr(), _conf(dlo=off, dhi=off, **kw))


def test_offset_limit_exact():
    assert _acc(165.0, 100.0)
    assert _acc(165.0 + 5e-7, 100.0)                  # inside the 1e-6 tolerance
    assert _acc(165.0 + 1e-6, 100.0)                  # the tolerance bound itself is allowed (<=)
    assert not _acc(165.0 + 2e-6, 100.0)
    assert not _acc(165.01, 100.0)
    assert not _acc(166.0, 100.0)


def test_length_limit_exact_is_strictly_below_390():
    assert not _acc(100.0, 290.0)                    # 390.0 exactly
    assert _acc(100.0, 289.99)                       # 389.99
    assert not _acc(100.0, 290.01)                   # 390.01
    assert _acc(165.0, 224.99) and not _acc(165.0, 225.0)
    assert _acc(100, 289)                            # integer width_um is a number too (isinstance int)
    assert not _acc(100, 290)


def test_gap_by_face_without_channel():
    """no die channel: the gap is the distance between the facing faces; 60 um apart, offset 100 -> 160 < 390; each face once"""
    cases = {"E": ({"a": (0, 0, 100, 100), "b": (160, 0, 260, 100)}, 60),
             "W": ({"a": (160, 0, 260, 100), "b": (0, 0, 100, 100)}, 60),
             "N": ({"a": (0, 0, 100, 100), "b": (0, 160, 100, 260)}, 60),
             "S": ({"a": (0, 160, 100, 260), "b": (0, 0, 100, 100)}, 60)}
    for face, (rects, gap) in cases.items():
        P = _P(rects)
        c = _conf(face=face, dlo=100.0, dhi=100.0)
        assert schema.direct_net_length(P, _pr(), c) == (100.0, 100.0 + gap), face
        assert schema.direct_net_accepts(P, _pr(), c), face
    # explicit far cases (written out: the sign of each face matters)
    far = {"E": {"a": (0, 0, 100, 100), "b": (391.0, 0, 600, 100)},
           "W": {"a": (400, 0, 500, 100), "b": (0, 0, 100, 100)},
           "N": {"a": (0, 0, 100, 100), "b": (0, 400, 100, 500)},
           "S": {"a": (0, 400, 100, 500), "b": (0, 0, 100, 100)}}
    for face, rects in far.items():
        P = _P(rects)
        c = _conf(face=face, dlo=100.0, dhi=100.0)
        off, ln = schema.direct_net_length(P, _pr(), c)
        assert off == 100.0 and ln >= 390.0, (face, ln)
        assert not schema.direct_net_accepts(P, _pr(), c), face
    # just under: gap 289.99 -> 389.99 passes, per face
    under = {"E": {"a": (0, 0, 100, 100), "b": (389.99, 0, 500, 100)},
             "W": {"a": (389.99, 0, 500, 100), "b": (0, 0, 100, 100)},
             "N": {"a": (0, 0, 100, 100), "b": (0, 389.99, 100, 500)},
             "S": {"a": (0, 389.99, 100, 500), "b": (0, 0, 100, 100)}}
    for face, rects in under.items():
        P = _P(rects)
        off, ln = schema.direct_net_length(P, _pr(), _conf(face=face, dlo=100.0, dhi=100.0))
        assert abs(ln - 389.99) < 1e-9, (face, ln)
        assert schema.direct_net_accepts(P, _pr(), _conf(face=face, dlo=100.0, dhi=100.0)), face


def test_overlapping_partitions_gap_is_zero_not_negative():
    P = _P({"a": (0, 0, 100, 100), "b": (60, 0, 160, 100)})            # facing faces overlap by 40 um
    assert schema.direct_net_length(P, _pr(), _conf(face="E", dlo=100.0, dhi=100.0)) == (100.0, 100.0)
    P = _P({"a": (0, 0, 100, 100), "b": (-500, 0, -400, 100)})         # wrong side: negative gap clamps to 0
    assert schema.direct_net_length(P, _pr(), _conf(face="E", dlo=100.0, dhi=100.0)) == (100.0, 100.0)


def test_both_window_ends_are_compared():
    P = _P(R2, channel=_chan(10.0))
    only_hi = _conf(lo=0.0, hi=200.0, dlo=0.0, dhi=170.0)                # lower ends equal, upper ends 170 apart
    only_lo = _conf(lo=0.0, hi=200.0, dlo=170.0, dhi=0.0)                # upper ends equal, lower ends 170 apart
    assert not schema.direct_net_accepts(P, _pr(), only_hi)
    assert not schema.direct_net_accepts(P, _pr(), only_lo)
    ok = _conf(lo=0.0, hi=200.0, dlo=0.0, dhi=165.0)
    assert schema.direct_net_accepts(P, _pr(), ok)
    assert schema.direct_net_length(P, _pr(), ok)[0] == 165.0


def test_offset_is_the_largest_of_the_conflicts():
    P = _P(R2, channel=_chan(10.0))
    c = _conf(dlo=50.0, dhi=50.0) + _conf(dlo=170.0, dhi=170.0)
    assert schema.direct_net_length(P, _pr(), c)[0] == 170.0 and not schema.direct_net_accepts(P, _pr(), c)


def test_order_layers_face_mismatch_and_die_edge_never_accepted():
    P = _P(R2, channel=_chan(10.0))
    assert schema.direct_net_accepts(P, _pr(), _conf(dlo=10.0, dhi=10.0))
    assert not schema.direct_net_accepts(P, _pr(), _conf(dlo=10.0, dhi=10.0, order2="lsb_high"))     # order
    assert not schema.direct_net_accepts(P, _pr(), _conf(dlo=10.0, dhi=10.0, layers=["M6", "M5"]))   # layers
    c = _conf(dlo=10.0, dhi=10.0)
    c[0] = (c[0][0], c[0][1], c[0][2], ("W",) + c[0][3][1:])                                          # face
    assert not schema.direct_net_accepts(P, _pr(), c)
    Pd = _P({"a": (0, 0, 100, 100), schema.DIE_PART: (0, 0, 1000, 1000)}, channel=_chan(10.0))
    Pd.parts[schema.DIE_PART] = {}
    assert not schema.direct_net_accepts(Pd, _pr(dst=schema.DIE_PART), _conf(dlo=10.0, dhi=10.0))    # die edge end
    assert not schema.direct_net_accepts(Pd, _pr(src=schema.DIE_PART, dst="a"), _conf(dlo=10.0, dhi=10.0))
    Pu = _P({"a": (0, 0, 100, 100)}, channel=_chan(10.0))                                            # partition not in the plan
    assert not schema.direct_net_accepts(Pu, _pr(dst="zz"), _conf(dlo=10.0, dhi=10.0))


def test_unlisted_port_never_accepted_in_the_helper():
    P = _P(R2, listed=("other",), channel=_chan(10.0))
    assert not schema.direct_net_accepts(P, _pr(), _conf(dlo=10.0, dhi=10.0))


def test_duplicate_listed_name_is_an_error():
    p = plan(100.0, listed=["x0", "x0"])
    assert any(e == "direct_nets: duplicate names" for e in schema.validate(p))
    assert not any("duplicate" in e for e in schema.validate(plan(100.0)))


def test_direct_nets_must_be_a_list_of_strings():
    for v, msg in (("x0", "$.direct_nets: expected array, got str"), ([1], "$.direct_nets[0]: expected string, got int"),
                   ([""], "$.direct_nets[0]: empty"), ({"a": 1}, "$.direct_nets: expected array, got dict")):
        p = plan(100.0)
        p["direct_nets"] = v
        assert schema.validate(p)[0] == msg, (v, schema.validate(p)[:2])          # structure error, not a crash


def test_listed_helper_ignores_non_strings():
    P = _P(R2, listed=("p", 1, ["x"]))
    assert schema.direct_net_listed(P) == {"p"}
    P.raw["direct_nets"] = "p"
    assert schema.direct_net_listed(P) == set()


def test_unknown_face_is_never_accepted():
    P = _P({"a": (0, 0, 100, 100), "b": (150, 0, 250, 100)})
    assert schema.direct_net_length(P, _pr(), _conf(face="X", dlo=10.0, dhi=10.0)) is None
    assert not schema.direct_net_accepts(P, _pr(), _conf(face="X", dlo=10.0, dhi=10.0))


def test_source_partition_must_be_in_the_plan():
    Pu = _P({"b": (0, 0, 100, 100)}, channel=_chan(10.0))
    assert not schema.direct_net_accepts(Pu, _pr(src="zz", dst="b"), _conf(dlo=10.0, dhi=10.0))
    Pu = _P({"a": (0, 0, 100, 100)}, channel=_chan(10.0))
    assert not schema.direct_net_accepts(Pu, _pr(src="a", dst="zz"), _conf(dlo=10.0, dhi=10.0))


def test_two_conflicts_of_one_listed_port_are_both_exempt():
    """port geometry 10 um off the src type, dst type 50 um off the src type: both conflicts go when listed; both stay when not"""
    def mk(listed):
        p = plan(50.0, listed=listed)
        x0 = next(q for q in p["ports"] if q["id"] == "x0")
        x0.update(face="E", window_um=[390.0, 410.0], layers=["M6", "M4"], order="lsb_low")
        return p
    assert geom_errs(mk(["x0"])) == []
    assert len(geom_errs(mk(None))) == 2
