"""STREET-RULE-1: street-or-abut rule (pure geometry), the compactor / expander on a synthetic type, die estimate."""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import street_rule as SR  # noqa: E402

CFG = dict(SR.DEFAULTS)


def core(inst, x, y, w, h, pins=None, partners=None, has_conns=True):
    return dict(inst=inst, x=x, y=y, w=w, h=h, pins=pins or {}, partners=partners or {}, has_conns=has_conns)


def face(n, lo, hi, bus="d"):
    step = (hi - lo) / max(n, 1)
    return [(lo + step * (k + 0.5), bus) for k in range(n)]


def test_need_calibration():
    assert SR.need_um(0, CFG) == 43.2                       # minimum street
    assert SR.need_um(320, CFG) == 43.2                     # LANE-PAIR: 160 + 160 pins at 43.2
    assert SR.need_um(1620, CFG) == 43.2                    # 1,620 facing pins fill 43.2
    assert SR.need_um(3349, CFG) == 90.72                   # lepe_nh_mus_LP 3,349 pins (15 um slot) -> 90.72
    assert abs(SR.need_um(1700, CFG) / SR.G - round(SR.need_um(1700, CFG) / SR.G)) < 1e-9   # on the 4.32 lattice


def test_pair_kinds():
    a = core("a", 0, 0, 100, 100, {"E": face(500, 0, 100)})
    b = core("b", 115, 0, 100, 100, {"W": face(100, 0, 100)})
    r = SR.pair_rule(a, b, CFG)
    assert r["kind"] == "street" and r["axis"] == "x" and r["pins"] == [500, 100] and r["need"] == 43.2
    b["x"] = 100 + 43.2
    assert SR.pair_rule(a, b, CFG)["kind"] == "ok"
    b["x"] = 100.0                                           # abutted, small faces: legal
    assert SR.pair_rule(a, b, CFG)["kind"] == "abut"
    a["pins"]["E"] = face(1600, 0, 100)                     # > 1500-pin face abutting a pin face: WALL
    assert SR.pair_rule(a, b, CFG)["kind"] == "wall"
    b["pins"] = {}                                           # pinless facing face: abutment allowed
    assert SR.pair_rule(a, b, CFG)["kind"] == "abut"
    c = core("c", 300, 300, 10, 10)                          # diagonal / not facing: no rule
    assert SR.pair_rule(a, c, CFG) is None


def test_straight_across_and_sliver():
    a = core("a", 0, 0, 100, 100, {"E": face(400, 0, 100, "x")}, {"x": {"b"}})
    b = core("b", 115, 0, 100, 100, {})
    r = SR.pair_rule(a, b, CFG)
    assert r["pins"] == [0, 0] and r["kind"] == "sliver"     # pins go straight across: no street demand, WARN only
    # types without core_conns: aligned pins on both faces cross the seam (native split, t51)
    a2 = core("a", 0, 0, 100, 100, {"E": face(200, 0, 100)}, has_conns=False)
    b2 = core("b", 117.28, 0, 100, 100, {"W": face(200, 0, 100)}, has_conns=False)
    b3 = core("b", 117.28, 0, 100, 100, {"W": face(100, 0, 100)}, has_conns=False)
    assert SR.pair_rule(a2, b3, CFG)["pins"] == [100, 0]   # one-to-one: 100 of 200 pair up
    assert SR.pair_rule(a2, b2, CFG)["kind"] == "sliver"


def test_outline_rule_windows_and_margin():
    c = core("a", 8.64, 50, 100, 100, {"W": face(300, 0, 100)})
    v = SR.outline_rule(c, 1000, 1000, CFG)
    assert [x["face"] for x in v] == ["W"] and v[0]["kind"] == "street"
    # the same pins inside a type bus window on the W face go straight out
    assert SR.outline_rule(c, 1000, 1000, CFG, {"W": [(40, 160)]}) == []
    c2 = core("b", 8.64, 50, 100, 100)                      # pinless at the 8.64 edge margin: legal
    assert SR.outline_rule(c2, 1000, 1000, CFG) == []


def test_analyze_tap_street():
    # one cluster boxed in on all sides by 8.64 gaps, no outline face: tap_street WARN
    cs = [core("m", 100, 100, 50, 50), core("w", 41.36, 80, 50, 90), core("e", 158.64, 80, 50, 90),
          core("s", 90, 41.36, 70, 50), core("n", 90, 158.64, 70, 50)]
    V, cnt = SR.analyze(400, 400, cs, [[0], [1], [2], [3], [4]], CFG)
    assert any(v["kind"] == "tap_street" and v["a"] == "m" for v in V)


def test_die_growth_push():
    P = {"die": {"outline_um": [1000.0, 500.0]},
         "partition_types": {"A": {"outline_um": [400.0, 500.0]}, "B": {"outline_um": [600.0, 500.0]}},
         "partitions": [{"name": "a", "type": "A", "origin_um": [0, 0]}, {"name": "b", "type": "B", "origin_um": [400, 0]}]}
    d = SR.die_growth(P, {"A": (443.2, 500.0)})
    assert d["dW"] == 43.2 and d["dH"] == 0.0 and abs(d["area_pct"] - 4.32) < 1e-6


def test_eq_struct():
    t0 = {"outline_um": [10, 10], "hard_cores": [{"inst": "a", "origin_um": [1, 1], "outline_um": [2, 2]}],
          "buses": [{"name": "x", "face": "N"}]}
    t1 = json.loads(json.dumps(t0))
    t1["outline_um"] = [14.32, 10]
    t1["hard_cores"][0]["origin_um"] = [5.32, 1]
    assert SR.eq_struct(t0, t1) == []
    t1["hard_cores"][0]["outline_um"] = [3, 2]
    assert SR.eq_struct(t0, t1)                              # a core shape change is never allowed
    t2 = json.loads(json.dumps(t0))
    t2["buses"][0]["face"] = "S"
    assert SR.eq_struct(t0, t2)


def _toy_plan(tmp_path, gap=15.12):
    """two 100x100 cores, 400 pins facing each other across a 15.12-um slot, an ft register in the slot row."""
    pins = tmp_path / "pins"
    pins.mkdir()
    pa = [{"name": "o[%d]" % k, "x": 100.0, "y": 0.25 * k + 0.1} for k in range(400)]
    pb = [{"name": "i[%d]" % k, "x": 0.0, "y": 0.25 * k + 0.1} for k in range(400)]
    (pins / "a.json").write_text(json.dumps({"pins": pa}))
    (pins / "b.json").write_text(json.dumps({"pins": pb}))
    x_b = 60.48 + 100 + gap
    t = {"outline_um": [604.8, 302.4], "module": "toy",
         "hard_cores": [{"inst": "u_a", "module": "A", "origin_um": [60.48, 86.4], "outline_um": [100.0, 100.0],
                         "orient": "R0", "pins_file": "pins/a.json"},
                        {"inst": "u_b", "module": "B", "origin_um": [x_b, 86.4], "outline_um": [100.0, 100.0],
                         "orient": "R0", "pins_file": "pins/b.json"}],
         "ft_slots": [{"name": "ft0", "in_face": "W", "out_face": "E", "width": 4, "in_window_um": [130, 140],
                       "out_window_um": [130, 140], "regs_um": [[400.0, 135.0]]}],
         "clock": {"tap_um": [480.0, 250.0]}}
    P = {"die": {"name": "toy", "outline_um": [604.8, 302.4]}, "partition_types": {"toy": t},
         "partitions": [{"name": "p0", "type": "toy", "origin_um": [0, 0]}]}
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(P))
    # core_conns: the two faces talk to the type faces, not to each other (so their pins run along the slot)
    (tmp_path / "core_conns.json").write_text(json.dumps({"toy": {"u_a": {"o": ["face:E"]}, "u_b": {"i": ["face:W"]}}}))
    return plan, P


def test_legalize_opens_street(tmp_path):
    plan, P = _toy_plan(tmp_path)
    out = tmp_path / "new.json"
    ev = tmp_path / "ev.json"
    rc = SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
                  "--event", str(ev), "--rs-halving", "off"])
    assert rc == 0
    E = json.loads(ev.read_text())
    row = E["rows"][0]
    assert row["violations_before"].get("street") == 1
    assert row["applied"], row["reason"]
    Q = json.loads(out.read_text())
    t = Q["partition_types"]["toy"]
    a, b = t["hard_cores"]
    gap = b["origin_um"][0] - (a["origin_um"][0] + 100.0)
    assert gap >= SR.need_um(800, SR.DEFAULTS) - 1e-6       # 400 + 400 facing pins -> street
    assert a["outline_um"] == [100.0, 100.0] and b["outline_um"] == [100.0, 100.0]   # never a core shape change
    # displacements on the 4.32 lattice; relative order kept
    for h0, h1 in zip(P["partition_types"]["toy"]["hard_cores"], t["hard_cores"]):
        d = h1["origin_um"][0] - h0["origin_um"][0]
        assert abs(d / SR.G - round(d / SR.G)) < 1e-6
    assert a["origin_um"][0] < b["origin_um"][0]
    assert t["outline_um"] == P["partition_types"]["toy"]["outline_um"]   # free area absorbed it: no growth
    # the ft register in the slot row is never under a core
    assert SR.points_under_cores(t) == []
    # the rule check on the new plan is clean
    ck = tmp_path / "ck.json"
    SR.main(["check", str(out), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck)])
    assert json.loads(ck.read_text())["types_with_violations"] == 0


def test_legalize_grows_outline_when_full(tmp_path):
    plan, P = _toy_plan(tmp_path)
    t = P["partition_types"]["toy"]
    t["outline_um"] = [8.64 + 100 + 15.12 + 100 + 8.64, 302.4]   # no free width: the street needs growth
    t["hard_cores"][0]["origin_um"] = [8.64, 86.4]
    t["hard_cores"][1]["origin_um"] = [8.64 + 100 + 15.12, 86.4]
    t["ft_slots"] = []
    t["clock"] = {}
    P["die"]["outline_um"] = list(t["outline_um"])
    plan.write_text(json.dumps(P))
    out, ev = tmp_path / "new.json", tmp_path / "ev.json"
    SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
             "--event", str(ev), "--rs-halving", "off"])
    row = json.loads(ev.read_text())["rows"][0]
    assert row["applied"], row["reason"]
    W0, W1 = row["outline_before"][0], row["outline_after"][0]
    assert W1 > W0 and abs((W1 - W0) / 8.64 - round((W1 - W0) / 8.64)) < 1e-6
    assert json.loads(ev.read_text())["die_estimate"]["dW"] == round(W1 - W0, 2)


def test_g0_hook(tmp_path):
    import check as CK
    plan, P = _toy_plan(tmp_path)
    R = CK.Report()
    summ = SR.g0_check(P, R, tmp_path, "error", repo=tmp_path)
    assert summ["types_with_errors"] == 1 and summ["counts"]["street"] == 1
    errs = [i for i in R.items if i["level"] == "ERROR" and i["check"] == "street_gap"]
    assert len(errs) == 1 and "u_a|u_b" in errs[0]["msg"]
    R2 = CK.Report()
    SR.g0_check(P, R2, tmp_path, "warn", repo=tmp_path)
    assert not R2.errors() and any(i["check"] == "street_gap" for i in R2.items)


def test_hub_repack_escape_boxed_in_terminates():
    # a station end inside a core that is flush with the outline and boxed in by a neighbour: escape() used to
    # recurse forever (q_b102__physical_v1); it now returns a lattice point
    import hub_repack as HR
    R = HR.Raster(200.0, 100.0, [(0.0, 0.0, 100.0, 100.0), (104.0, 0.0, 200.0, 100.0)])
    q = HR.escape(R, (50.0, 50.0))
    assert len(q) == 2


def test_locked_axis_never_grows(tmp_path):
    # die at the reticle: grow_axes=y keeps W; the street that needs W stays residual, nothing crosses the outline
    plan, P = _toy_plan(tmp_path)
    t = P["partition_types"]["toy"]
    t["outline_um"] = [8.64 + 100 + 15.12 + 100 + 8.64, 302.4]
    t["hard_cores"][0]["origin_um"] = [8.64, 86.4]
    t["hard_cores"][1]["origin_um"] = [8.64 + 100 + 15.12, 86.4]
    t["ft_slots"] = []
    t["clock"] = {}
    plan.write_text(json.dumps(P))
    out, ev = tmp_path / "new.json", tmp_path / "ev.json"
    SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
             "--event", str(ev), "--rs-halving", "off", "--set", "grow_axes=y"])
    row = json.loads(ev.read_text())["rows"][0]
    assert abs(row["outline_after"][0] - row["outline_before"][0]) < 1e-6
    Q = json.loads(out.read_text())["partition_types"]["toy"]
    for h in Q["hard_cores"]:
        assert h["origin_um"][0] + 100.0 <= Q["outline_um"][0] + 1e-6


def test_reticle_fit_reverts_growth():
    P = {"die": {"outline_um": [32990.0, 1000.0]},
         "partition_types": {"A": {"outline_um": [400.0, 1000.0]}, "B": {"outline_um": [600.0, 1000.0]}},
         "partitions": [{"name": "a", "type": "A", "origin_um": [0, 0]}, {"name": "b", "type": "B", "origin_um": [400, 0]}]}
    import copy
    Q = copy.deepcopy(P)
    Q["partition_types"]["A"]["outline_um"] = [443.2, 1000.0]
    rows = [{"type": "A", "applied": True, "outline_before": [400.0, 1000.0], "outline_after": [443.2, 1000.0],
             "violations_before": {"street": 1}, "violations_after": {}}]
    d, rev = SR.reticle_fit(P, Q, rows, log=lambda s: None)
    assert rev == ["A"] and not rows[0]["applied"] and Q["partition_types"]["A"]["outline_um"] == [400.0, 1000.0]



def test_reticle_fit_preserves_same_outline_reseat_on_overwidth_base():
    from copy import deepcopy
    before = [1442.88, 1235.5200000000002]
    rounded = [1442.88, 1235.52]
    plan = {"die": {"outline_um": [33030.72, 25980.48]},
            "partition_types": {"A": {"outline_um": before}},
            "partitions": [{"name": "a", "type": "A", "origin_um": [0, 0]}]}
    candidate = deepcopy(plan)
    candidate["partition_types"]["A"]["outline_um"] = rounded
    rows = [{"type": "A", "applied": True, "outline_before": before, "outline_after": rounded,
             "violations_before": {"street": 5}, "violations_after": {}}]
    die, reverted = SR.reticle_fit(plan, candidate, rows, log=lambda s: None)
    assert not reverted and rows[0]["applied"]
    assert candidate["partition_types"]["A"]["outline_um"] == rounded
    assert die["reticle_fits"] is False


class _FakeM:
    def __init__(self, W, H, rects):
        import numpy as np
        self.W, self.H, self.n = W, H, len(rects)
        self._o = [(x, y) for x, y, _, _ in rects]
        self.dim = np.array([[w, h] for _, _, w, h in rects], float)

    def core_origin(self, i):
        return self._o[i]


def test_add_ft_regs_inserts_stage_on_overlong_hop():
    import copy
    f = {"name": "ft0", "in_face": "W", "out_face": "E", "in_window_um": [130, 140], "out_window_um": [130, 140],
         "stations": 1, "regs_um": [[300.0, 135.0]],
         "bit_sites_um": [[[300.0, 134.73], [300.0, 135.27]]]}
    t0 = {"outline_um": [604.8, 302.4], "ft_slots": [f]}
    t1 = copy.deepcopy(t0)
    t1["outline_um"] = [829.44, 302.4]
    t1["ft_slots"][0]["regs_um"] = [[440.64, 135.0]]          # the street push stretched hop 0 to ~440 um
    t1["ft_slots"][0]["bit_sites_um"] = [[[440.64, 134.73], [440.64, 135.27]]]
    M = _FakeM(829.44, 302.4, [(100.0, 200.0, 50.0, 50.0)])
    assert SR.ft_hop_check(t0, t1, 405.0)
    add = SR.add_ft_regs(M, t0, t1, 405.0, 1)
    assert add and add[0]["added"] == 1
    f1 = t1["ft_slots"][0]
    assert len(f1["regs_um"]) == 2 and f1["stations"] == 2 and len(f1["bit_sites_um"]) == 2
    assert not SR.ft_hop_check_added(t0, t1, 405.0)
    # the new stage's bit sites are the neighbour's pattern, translated
    (x, y), sites = f1["regs_um"][0][:2], f1["bit_sites_um"][0]
    assert sites == [[round(x, 4), round(y - 0.27, 4)], [round(x, 4), round(y + 0.27, 4)]]


def test_pass2_levers_reorder_and_xfeed():
    cfg = dict(SR.DEFAULTS, pin_reorder=1)
    a = core("a", 0, 0, 100, 100, {"E": face(20, 0, 100)}, has_conns=False)
    b = core("b", 117.28, 0, 100, 100, {"W": face(20, 2.5, 102.5)}, has_conns=False)
    assert SR.pair_rule(a, b, dict(CFG, sparse_tier=0))["kind"] == "street"   # misaligned pins: a street
    assert SR.pair_rule(a, b, CFG)["kind"] == "ok"             # (0.2 pins / um: sparse tier, 17.28 is tap-legal)
    r = SR.pair_rule(a, b, cfg)
    assert r["pins"] == [0, 0] and r["pin_reorder"] == 20 and r["kind"] == "sliver"   # (b) reordered straight across
    cfg2 = dict(SR.DEFAULTS, x_pin_factor=0.5)
    a2 = core("a", 0, 0, 100, 100, {"E": face(1800, 0, 100)})
    b2 = core("b", 140, 0, 100, 100, {"W": face(1800, 0, 100)})
    assert SR.pair_rule(a2, b2, CFG)["need"] > SR.pair_rule(a2, b2, cfg2)["need"]   # (d) 2:1 x feed halves the need
    assert SR.pair_rule(a2, b2, cfg2)["pins"] == [900, 900]


def test_legalize_moves_sinks_with_cores(tmp_path):
    """COORD 11-12 (HEAD-94 hd_lep0N): every off-core coordinate follows the moved cores -- sink sites, sink bins,
    keepouts -- the sink total is unchanged and no sink ends inside a core."""
    plan, P = _toy_plan(tmp_path)
    t0 = P["partition_types"]["toy"]
    x_b = t0["hard_cores"][1]["origin_um"][0]
    # sites: in the old slot, just E of core b (b moves E onto it), on core a (rides with a)
    t0["clock"]["sink_sites_um"] = [[60.48 + 100 + 7.0, 136.0, 2], [x_b + 104.0, 136.0, 3], [100.0, 120.0, 5]]
    t0["clock"]["keepouts_um"] = [[x_b + 102.0, 90.0, x_b + 110.0, 180.0]]
    # islands: inside core b, straddling b's W edge (centre on b), free in the slot row above the cores
    isl = [[x_b + 10.0, 100.0, x_b + 30.0, 120.0], [x_b - 4.0, 140.0, x_b + 12.0, 150.0], [300.0, 250.0, 340.0, 270.0]]
    t0["clock"]["die_islands_um"] = [list(r) for r in isl]
    bins = [[x_b + 105.3, 135.0, 7], [x_b + 106.0, 140.0, 1], [100.0, 120.0, 11], [20.0, 20.0, 4], [500.0, 280.0, 6]]
    bf = Path("physical/die_plan/toy/bins/toy.json")
    (tmp_path / bf).parent.mkdir(parents=True)
    (tmp_path / bf).write_text(json.dumps({"bin_um": 10.8, "bins": bins}))
    t0["clock"]["sink_bins_file"] = str(bf)
    plan.write_text(json.dumps(P))
    _, tot0 = SR.sink_points(t0, tmp_path)
    out, ev = tmp_path / "new.json", tmp_path / "ev.json"
    assert SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
                    "--event", str(ev), "--rs-halving", "off"]) == 0
    row = json.loads(ev.read_text())["rows"][0]
    assert row["applied"], row["reason"]
    t = json.loads(out.read_text())["partition_types"]["toy"]
    b1 = t["hard_cores"][1]["origin_um"][0]
    assert b1 > x_b + 1.0                                         # core b moved E (the street opened)
    pts, tot1 = SR.sink_points(t, tmp_path)
    assert tot1 == tot0                                           # sink total preserved (sites + merged bins)
    # nothing new inside a core: only the sinks that sat on core a in the base (and ride with it) are on a core
    assert sorted(SR.sinks_under_cores(t, tmp_path)) == sorted(SR.sinks_under_cores(t0, tmp_path)) == [[100.0, 120.0]] * 2
    assert t["clock"]["sink_bins_file"] != str(bf)                # a new bins file, the base one untouched
    assert json.loads((tmp_path / bf).read_text())["bins"] == bins
    s = t["clock"]["sink_sites_um"]
    assert s[1][0] >= b1 + 100.0 and s[1][2] == 3                 # E of b stays E of b, weight kept
    assert s[2] == [100.0, 120.0, 5]                              # on core a (not moved): unchanged
    k = t["clock"]["keepouts_um"][0]
    assert k[0] >= b1 + 100.0 - 1e-6                              # the keepout E of b followed it
    # COORD 11-12 (HEAD-94 hd_lep0N): rects move as whole boxes; islands on a moved core move with it
    dx = b1 - x_b
    i1 = t["clock"]["die_islands_um"]
    assert [round(v, 3) for v in i1[0]] == [round(v, 3) for v in (isl[0][0] + dx, 100.0, isl[0][2] + dx, 120.0)]
    assert [round(v, 3) for v in i1[1]] == [round(v, 3) for v in (isl[1][0] + dx, 140.0, isl[1][2] + dx, 150.0)]
    assert abs((i1[2][2] - i1[2][0]) - 40.0) < 1e-6 and abs((i1[2][3] - i1[2][1]) - 20.0) < 1e-6

    def rects(o, key=None):
        if isinstance(o, dict):
            for k_, v in o.items():
                yield from rects(v, k_)
        elif isinstance(o, list):
            if len(o) == 4 and all(isinstance(v, (int, float)) for v in o) and key and (
                    "rect" in key or key in ("keepouts_um", "die_islands_um")):
                yield o
            else:
                for v in o:
                    yield from rects(v, key)
    for r in rects(t):
        assert r[0] <= r[2] and r[1] <= r[3], r                   # every rect stays valid


def test_reset_resel_follows_resolved_tree(monkeypatch, tmp_path):
    """COORD 11-12 (HEAD-94 hd_lep0N): raw reset exports / landing pin sources / stage raw refs are re-selected on the
    re-solved reset tree of a legalized type (mesh_resel rule)."""
    import types as _t
    trees = {
        "base": dict(relays=[dict(name="r_a", q="qa", depth=2, role="raw", xy=[100.0, 50.0]),
                             dict(name="r_b", q="qb", depth=3, role="raw", xy=[200.0, 50.0]),
                             dict(name="s1", q="s1", d="qa", depth=3, xy=[100.0, 90.0])]),
        "new": dict(relays=[dict(name="r_a2", q="qa2", depth=2, role="raw", xy=[130.0, 50.0]),
                            dict(name="r_x", q="qx", depth=2, role="raw", xy=[400.0, 50.0]),
                            dict(name="r_b", q="qb", depth=3, role="raw", xy=[205.0, 50.0]),
                            dict(name="s1n", q="s1n", d="qa2", depth=3, xy=[130.0, 92.0]),
                            dict(name="s1x", q="s1x", d="qx", depth=3, xy=[100.0, 90.0])]),
    }
    import schema
    import reset_tree
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: trees[PP.tag])
    t = {"reset_start_raw_exports": [dict(port="rst_o", instance="r_a", net="qa", xy_um=[100.0, 50.0])],
         "clock": {"landing_contract": {"pins": [dict(name="rst_o", xy_um=[101.0, 49.0], source_instance="r_a")],
                                        "collector_tree": json.loads(json.dumps(trees["base"]))},
                   "landing_raw_branches": [dict(name="o", base="qa", stages=[dict(original="s1", xy_um=[100.0, 90.0])],
                                                 consumers=["origin"])],
                   "landing_local_resets": [dict(raw="qa", xy_um=[100.0, 50.0]), dict(raw="qb", xy_um=[200.0, 50.0])]}}
    P = {"tag": "base", "partition_types": {"x": json.loads(json.dumps(t))}}
    Q = {"tag": "new", "partition_types": {"x": t}}
    rec = SR.reset_resel(P, Q, ["x"], tmp_path / "plan.json")["x"]
    assert "error" not in rec, rec
    e = t["reset_start_raw_exports"][0]
    assert (e["instance"], e["net"], e["xy_um"]) == ("r_a2", "qa2", [130.0, 50.0])     # same role+depth, nearest
    pn = t["clock"]["landing_contract"]["pins"][0]
    assert pn["source_instance"] == "r_a2" and pn["xy_um"] == [131.0, 49.0]           # pin offset kept
    lr = t["clock"]["landing_local_resets"]
    assert lr[0]["raw"] == "qa2" and lr[1]["raw"] == "qb"     # gone -> nearest same depth; surviving Q kept
    # the published collector_tree is the re-solved one; raw branches follow it as a D-chain (not nearest-by-xy:
    # s1x sits exactly at the old stage xy but hangs off another base)
    assert t["clock"]["landing_contract"]["collector_tree"] == trees["new"] and rec["tree_republished"] == [3, 5]
    br = t["clock"]["landing_raw_branches"][0]
    assert br["base"] == "qa2" and br["stages"][0]["original"] == "s1n"


def test_reset_resel_uses_anchor_when_old_tree_reused_relay_names(monkeypatch, tmp_path):
    import copy
    import types
    import reset_anchor
    import reset_tree
    import schema

    def relay(q, depth, x):
        return dict(name=q, q=q, depth=depth, xy=[x, 0.0])

    trees = {
        "old": {"relays": [relay("rst_rl_17", 2, 10.0)]},
        "new": {"relays": [
            relay("rst_rl_17", 2, 12.0),
            relay("rst_rl_21", 7, 11.0),
            relay("rst_rl_31", 7, 14.0),
            relay("rst_rl_39", 7, 105.0),
        ]},
    }
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: types.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda plan, tn: trees[plan.tag])
    monkeypatch.setattr(reset_anchor, "ported", lambda tree: {"rst_rl_21"})
    base = {"clock": {
        "landing_local_resets": [
            {"raw": "rst_rl_17", "xy_um": [12.0, 0.0]},
            {"raw": "rst_rl_19", "xy_um": [101.0, 0.0]},
        ],
        reset_anchor.KEY: {
            "tol_um": 30,
            "relays": {
                "rst_rl_17": {"depth": 7, "xy": [10.0, 0.0]},
                "rst_rl_19": {"depth": 7, "xy": [100.0, 0.0]},
            },
        },
    }}
    old = {"tag": "old", "partition_types": {"x": base}}
    out = copy.deepcopy(base)
    new = {"tag": "new", "partition_types": {"x": out}}
    rec = SR.reset_resel(old, new, ["x"], tmp_path / "plan.json")["x"]
    assert "error" not in rec
    assert [r["raw"] for r in out["clock"]["landing_local_resets"]] == ["rst_rl_31", "rst_rl_39"]
    assert rec["anchored_paths"] == ["clock/landing_local_resets/0/raw", "clock/landing_local_resets/1/raw"]
    assert [r["raw"] for r in base["clock"]["landing_local_resets"]] == ["rst_rl_17", "rst_rl_19"]
    trees["new"]["relays"].pop()
    new["partition_types"]["x"] = copy.deepcopy(base)
    rec = SR.reset_resel(old, new, ["x"], tmp_path / "plan.json")["x"]
    assert "anchored rst_rl_19 has no plain depth 7 relay within 30 um" in rec["error"]


def test_reset_resel_keeps_role_hd_st_n3_transit_u2_i(monkeypatch, tmp_path):
    """COORD 11-12 (HEAD-94 hd_st_n3_transit.u2_i): a reader-START stage raw_reset names a REGISTERED raw relay; the
    nearest same-depth relay of the re-solved tree is the gated consumer tap rst_n_t1 (reset AND run), which fails
    gen-phys's reader-START check.  The re-select keeps the role: the nearest same-depth RAW relay (a plain rst_rl_*
    or the raw copy rr_t<i> of a gated tap), never a gated one."""
    import types as _t
    import re as _re
    R = lambda q, d, xy, dd: dict(name="u_" + q, q=q, d=dd, depth=d, kind="tap" if q.startswith("rst_n_t") else "relay",
                                  xy=xy, tap=None)  # noqa: E731
    trees = {
        "base": dict(start=True, relays=[R("rst_rl_25", 3, [300.0, 400.0], "rst_rl_20"),
                                         R("rst_n_t10", 3, [600.0, 400.0], "rst_rl_20"),
                                         R("rst_n_t1", 3, [900.0, 900.0], "rst_rl_20")]),
        # cores moved: rst_rl_25 gone, the gated tap rst_n_t1 now sits closest to the u2_i stage, rst_rl_26 farther
        "new": dict(start=True, relays=[R("rst_n_t1", 3, [305.0, 402.0], "rst_rl_20"),
                                        R("rst_rl_26", 3, [360.0, 470.0], "rst_rl_20"),
                                        R("rst_n_t11", 3, [640.0, 420.0], "rst_rl_20")]),
    }
    import schema
    import reset_tree

    def start_relays(T):     # mission type: consumer taps gated, plain relays raw (reset_tree.start_relays roles)
        return [dict(r, role="gated" if _re.match(r"rst_n_t\d+$", r["q"]) else "raw") for r in T["relays"]]
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: trees[PP.tag])
    monkeypatch.setattr(reset_tree, "start_relays", start_relays)
    st = [dict(xy_um=[300.0, 400.0], raw_reset="rst_rl_25"), dict(xy_um=[600.0, 400.0], raw_reset="rr_t10"),
          dict(xy_um=[900.0, 900.0], raw_reset="rst_n_t1")]
    t = {"clock": {"landing_reader_start": {"branches": {"u2_i": {"stages": st}}}}}
    P = {"tag": "base", "partition_types": {"hd_st_n3_transit": json.loads(json.dumps(t))}}
    Q = {"tag": "new", "partition_types": {"hd_st_n3_transit": t}}
    rec = SR.reset_resel(P, Q, ["hd_st_n3_transit"], tmp_path / "plan.json")["hd_st_n3_transit"]
    assert "error" not in rec, rec
    got = [x["raw_reset"] for x in st]
    assert got[0] == "rst_rl_26"          # not the closer gated rst_n_t1
    assert got[1] == "rr_t11"             # a raw copy stays a raw copy (of the nearest gated tap), never rst_n_t11
    assert got[2] == "rst_n_t11"          # a gated reference stays gated (nearest gated tap to its stage)
    roles = SR._q_roles(trees["new"])
    assert all(roles[q]["role"] == SR._q_roles(trees["base"])[o]["role"]
               for q, o in zip(got, ["rst_rl_25", "rr_t10", "rst_n_t1"]))


def test_add_ft_regs_keeps_site_rows_aligned():
    """the usual ft form: station 0 at the in pin has no bit-site row (bit_sites_um = stations 1..k-1). An added stage
    gets its own row, so taps.planned_sinks' bit_sites_um[j - 1][bit] for j < stations stays in range (COORD 11-12)."""
    import copy
    f = {"name": "ft0", "in_face": "W", "out_face": "E", "in_window_um": [130, 140], "out_window_um": [130, 140],
         "width": 2, "stations": 2, "regs_um": [[2.0, 135.0], [300.0, 135.0]],
         "bit_sites_um": [[[300.0, 134.73], [300.0, 135.27]]]}
    t0 = {"outline_um": [604.8, 302.4], "ft_slots": [f]}
    t1 = copy.deepcopy(t0)
    t1["outline_um"] = [829.44, 302.4]
    t1["ft_slots"][0]["regs_um"][1] = [440.64, 135.0]
    t1["ft_slots"][0]["bit_sites_um"] = [[[440.64, 134.73], [440.64, 135.27]]]
    M = _FakeM(829.44, 302.4, [(100.0, 200.0, 50.0, 50.0)])
    add = SR.add_ft_regs(M, t0, t1, 405.0, 1)
    assert add and add[0]["added"] == 1
    f1 = t1["ft_slots"][0]
    assert f1["stations"] == 3 and len(f1["regs_um"]) == 3 and len(f1["bit_sites_um"]) == 2
    for j in range(1, f1["stations"]):
        for bit in range(2):
            f1["bit_sites_um"][j - 1][bit]                                  # taps.planned_sinks indexing
    (x, y), sites = f1["regs_um"][1][:2], f1["bit_sites_um"][0]
    assert sites == [[round(x, 4), round(y - 0.27, 4)], [round(x, 4), round(y + 0.27, 4)]]


def test_sliver_rule_makes_slivers_streets(tmp_path):
    """COORD 11-12: with sliver_rule=1 a sub-street gap between facing cores is an error whatever its pin count, and
    legalize opens it to a full street (or keeps an abutment); the default keeps the WARN class."""
    a = core("a", 0, 0, 100, 100, {})
    b = core("b", 108.64, 0, 100, 100, {})                   # 8.64-um slot, no pins: the S81 leaf sliver
    assert SR.pair_rule(a, b, CFG)["kind"] == "sliver_floor"   # under the 15-um floor (WARN, legalize opens to 17.28)
    assert SR.pair_rule(a, b, dict(CFG, sliver_floor_um=0.0))["kind"] == "sliver"
    on = dict(CFG, sliver_rule=1)
    r = SR.pair_rule(a, b, on)
    assert r["kind"] == "street" and r["need"] == 43.2 and r.get("sliver")
    b["x"] = 100.0                                           # abutted: legal under the rule
    assert SR.pair_rule(a, b, on)["kind"] == "abut"
    b["x"] = 143.2                                           # a full street: legal
    assert SR.pair_rule(a, b, on)["kind"] == "ok"
    b["x"] = 108.64
    V, c = SR.analyze(400.0, 200.0, [a, b], [[0], [1]], on)
    assert c.get("street", 0) == 1 and "sliver" not in c
    V, c = SR.analyze(400.0, 200.0, [a, b], [[0], [1]], dict(CFG, sliver_floor_um=0.0))
    assert c.get("sliver", 0) == 1 and "street" not in c
    V, c = SR.analyze(400.0, 200.0, [a, b], [[0], [1]], CFG)
    assert c.get("sliver_floor", 0) == 1 and "street" not in c


def test_legalize_face_anchor_west_growth_fixed_east(tmp_path):
    """FIXED-FACE (GEN-CLASS-1, HEAD-95): the type grows WEST; its E face abuts a FIXED partition and keeps die-x of
    its N / S windows, ... here: the N face abuts a FIXED partition, the S face a moved one.  The instance origin moves
    by -dW, the N window keeps its die x (local +dW), the S window keeps its local x; legacy (no anchor) unchanged."""
    plan, P = _toy_plan(tmp_path)
    t = P["partition_types"]["toy"]
    t["outline_um"] = [8.64 + 100 + 15.12 + 100 + 8.64, 302.4]
    t["hard_cores"][0]["origin_um"] = [8.64, 86.4]
    t["hard_cores"][1]["origin_um"] = [8.64 + 100 + 15.12, 86.4]
    t["ft_slots"] = []
    t["clock"] = {"landing_contract": {"pins": [{"name": "fclk_in_n", "xy_um": [50.0, 300.0]},
                                                {"name": "fclk_in_s", "xy_um": [50.0, 2.0]}],
                                       "bands": {"n_i": {"rect_um": [40.0, 280.0, 60.0, 300.0]}}}}
    t["buses"] = [{"name": "n_i", "face": "N", "window_um": [40.0, 60.0], "width": 8},
                  {"name": "s_i", "face": "S", "window_um": [40.0, 60.0], "width": 8}]
    P["die"]["outline_um"] = [2000.0, 302.4]
    P["partitions"][0]["origin_um"] = [1000.0, 0.0]
    plan.write_text(json.dumps(P))
    fa = tmp_path / "fa.json"
    fa.write_text(json.dumps({"toy": {"grow": {"x": "W"}, "fixed_faces": ["N"]}}))
    out, ev = tmp_path / "new.json", tmp_path / "ev.json"
    SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
             "--event", str(ev), "--rs-halving", "off", "--face-anchor", str(fa)])
    row = json.loads(ev.read_text())["rows"][0]
    assert row["applied"], row["reason"]
    dW = row["outline_after"][0] - row["outline_before"][0]
    assert dW > 0
    assert row["face_anchor"]["origin_shift_um"] == [round(-dW, 4), 0.0]
    Q = json.loads(out.read_text())
    q = Q["partition_types"]["toy"]
    ox = Q["partitions"][0]["origin_um"][0]
    assert abs(ox - (1000.0 - dW)) < 1e-6
    bn = {b["name"]: b for b in q["buses"]}
    # N (fixed neighbour): die x kept
    assert abs(ox + bn["n_i"]["window_um"][0] - 1040.0) < 1e-6 and abs(ox + bn["n_i"]["window_um"][1] - 1060.0) < 1e-6
    # S (moved neighbour): local x kept
    assert bn["s_i"]["window_um"] == [40.0, 60.0]
    lc = q["clock"]["landing_contract"]
    assert abs(ox + lc["pins"][0]["xy_um"][0] - 1050.0) < 1e-6
    assert abs(ox + lc["bands"]["n_i"]["rect_um"][0] - 1040.0) < 1e-6
    # E edge keeps its die position
    assert abs(ox + q["outline_um"][0] - (1000.0 + row["outline_before"][0])) < 1e-6


def test_face_anchor_cfg_rejects_bad():
    import pytest
    assert SR.face_anchor_cfg(None, "x") is None
    assert SR.face_anchor_cfg({}, "x") == dict(grow=dict(x="E", y="N"), origin_shift_um=[0.0, 0.0], fixed_faces=[])
    for bad in ({"grow": {"x": "N"}}, {"fixed_faces": ["Q"]}, {"origin_shift_um": [1]}, {"other": 1}):
        with pytest.raises(ValueError):
            SR.face_anchor_cfg(bad, "x")


# ---------------------------------------------------------------------------------------------- R-STREET (11-13)
def box(inst, x, y, w, h, movable=True, face_pins=None):
    return dict(inst=inst, x=x, y=y, w=w, h=h, movable=movable, face_pins=face_pins or {})


def test_face_windows_and_span_pins():
    t = {"buses": [{"name": "a", "face": "S", "window_um": [0, 100], "width": 500, "kind": "data"}],
         "ft_slots": [{"name": "ft0", "in_face": "N", "out_face": "S", "width": 200,
                       "in_window_um": [10, 50], "out_window_um": [200, 300]}]}
    w = SR.type_face_windows(t)
    assert w["S"] == [(0.0, 100.0, 500, "a"), (200.0, 300.0, 200, "ft0_o")] and w["N"] == [(10.0, 50.0, 200, "ft0_i")]
    assert SR.span_pins(w["S"], 0, 50) == 250 and SR.span_pins(w["S"], 50, 250) == 350 and SR.span_pins(w["S"], 100, 200) == 0


def test_face_street_need_by_pins_and_ends():
    W, H = 1440.0, 1200.0
    wins = {"S": [(0.0, 1250.0, 6750, "s")]}                  # 5.4 pins / um (leaf t28 S face)
    # one macro 300 um wide, both ends open: 1,620 pins / (37.5 x 2) = 21.6 -> the 43.2 minimum
    v = SR.face_shadow_rule(W, H, [box("m", 400, 34.56, 300, 300)], wins, CFG)
    assert len(v) == 1 and v[0]["kind"] == "face_street" and v[0]["need"] == 43.2 and v[0]["ends"] == 2
    assert v[0]["pins"][0] == 1620 and v[0]["face"] == "S" and v[0]["free_spans"][0] == (0.0, 400.0)
    assert SR.face_shadow_rule(W, H, [box("m", 400, 43.2, 300, 300)], wins, CFG) == []
    # a 1,030-um wall of four macros (8.64 seams), W end closed by the corner: 5,562 pins one-ended -> the 129.6 cap
    row = [box("a", 30, 34.56, 250, 100), box("b", 288.64, 34.56, 250, 100), box("c", 547.28, 34.56, 250, 100),
           box("d", 805.92, 34.56, 254.08, 100)]
    v = SR.face_shadow_rule(W, H, row, wins, CFG)
    assert len(v) == 4 and {x["ends"] for x in v} == {1} and {x["need"] for x in v} == {129.6}
    # the same wall with a 43.2 street in the middle and off the corner: two walls, two-ended each
    row2 = [box("a", 43.2, 34.56, 250, 100), box("b", 301.84, 34.56, 250, 100), box("c", 595.04, 34.56, 250, 100),
            box("d", 853.68, 34.56, 250, 100)]
    v = SR.face_shadow_rule(W, H, row2, wins, CFG)
    assert {x["ends"] for x in v} == {2} and {x["need"] for x in v} == {43.2} and {x["pins"][0] for x in v} == {2747}
    # a sparse wall (< 3 pins / um): only the 17.28 tap-legal floor, so the 34.56 edge margin is legal
    sp = {"S": [(0.0, 1250.0, 2500, "s")]}                    # 2 pins / um
    assert SR.face_shadow_rule(W, H, [box("m", 400, 34.56, 300, 300)], sp, CFG) == []
    v = SR.face_shadow_rule(W, H, [box("m", 400, 8.64, 300, 300)], sp, CFG)
    assert len(v) == 1 and v[0]["need"] == 17.28 and not v[0]["dense"]
    # a notch: a 30-um macro under the dense face is no wall (pins jog <= 21.6 um to open area)
    assert SR.face_shadow_rule(W, H, [box("m", 400, 8.64, 30, 300)], wins, CFG) == []
    # deeper than face_depth_um: not a wall of this face; a face without pins: no rule
    assert SR.face_shadow_rule(W, H, [box("m", 400, 129.6, 300, 300)], wins, CFG) == []
    assert SR.face_shadow_rule(W, H, [box("m", 400, 8.64, 300, 300)], {"S": [(0.0, 100.0, 10, "s")]}, CFG) == []
    # E face: gap measured from the E outline
    v = SR.face_shadow_rule(W, H, [box("m", W - 30 - 200, 100, 200, 400)], {"E": [(0.0, 600.0, 2600, "e")]}, CFG)
    assert len(v) == 1 and v[0]["face"] == "E" and v[0]["gap"] == 30.0 and v[0]["pins"][0] == 1733


def test_face_street_abutted():
    W, H = 1000.0, 1000.0
    wins = {"S": [(0.0, 1000.0, 4000, "s")]}
    # abutted, the 800 pins of its span go straight into its own 800 S pins: legal
    assert SR.face_shadow_rule(W, H, [box("m", 400, 0, 200, 300, face_pins={"S": 800})], wins, CFG) == []
    # abutted over foreign pins: the pins move out of the span (free spans given) or the macro lifts to a street
    v = SR.face_shadow_rule(W, H, [box("m", 400, 0, 200, 300)], wins, CFG)
    assert len(v) == 1 and v[0]["abutted"] and v[0]["need"] == 43.2 and v[0]["free_spans"] == [(0.0, 400.0), (600.0, 1000.0)]
    # an abutted macro closes the end of the wall next to it (20 um opening): one-ended, 800 pins -> 43.2 > 34.56
    v = SR.face_shadow_rule(W, H, [box("m", 400, 0, 200, 300, face_pins={"S": 800}), box("n", 620, 34.56, 200, 100)],
                            wins, CFG)
    assert [x["a"] for x in v] == ["n"] and v[0]["ends"] == 1


def test_face_needs_and_fixed_content():
    cfg = dict(CFG, _fwins={"S": [(0.0, 1000.0, 4000, "s")]}, _xboxes=[box("sram", 700, 20, 100, 50, movable=False)])
    cs = [core("m", 100, 34.56, 300, 300)]
    V, cnt = SR.analyze(1000, 1000, cs, [[0]], cfg)
    assert cnt.get("face_street") == 2                       # the hard core and the fixed LEF content macro
    assert SR.face_needs(1000, 1000, cs, cfg) == {("m", "S"): 43.2}          # only the movable core is lifted
    assert "face_street" not in SR.analyze(1000, 1000, cs, [[0]], dict(cfg, face_rule=0))[1]
    assert set(SR.HARD) >= {"face_street", "station_alley"}


def test_station_alley():
    t = {"outline_um": [1000.0, 1000.0],
         "hard_cores": [{"inst": "a", "origin_um": [100.0, 100.0], "outline_um": [200.0, 200.0]},
                        {"inst": "b", "origin_um": [320.0, 100.0], "outline_um": [200.0, 200.0]},
                        {"inst": "c", "origin_um": [600.0, 25.0], "outline_um": [200.0, 200.0]}],
         "internal_stations": [{"regs_um": [[310.0, 150.0]], "bits": 640},     # in the 20-um a|b slot (200 long)
                               {"regs_um": [[310.0, 250.0]], "bits": 4},       # same slot: 652 bits = 3.3 / um, dense
                               {"regs_um": [[700.0, 12.0]], "bits": 32},       # under c, 25 um off S: sparse, legal
                               {"regs_um": [[560.0, 150.0]], "bits": 100},     # 80-um b|c street: legal
                               {"regs_um": [[150.0, 150.0]], "bits": 500},     # on core a: rides with it
                               {"regs_um": [[900.0, 900.0]], "bits": 500}],    # open area
         "ft_slots": [{"name": "f", "width": 8, "regs_um": [[310.0, 120.0]]}]}
    V = SR.station_alleys(t, CFG)
    got = {(v["a"], v["b"]): (v["pins"][0], v["gap"]) for v in V}
    assert got == {("a", "b"): (652, 20.0)} and V[0]["need"] == 43.2 and V[0]["dense"]
    # a sparse slot (>= 16 bits, < 3 bits / um) only needs the 17.28 tap-legal width: c moved to 12 um off S fails
    t["hard_cores"][2]["origin_um"] = [600.0, 16.0]
    V = SR.station_alleys(t, CFG)
    got = {(v["a"], v["b"]): (v["pins"][0], v["gap"], v["need"]) for v in V}
    assert got == {("a", "b"): (652, 20.0, 43.2), ("outline:S", "c"): (32, 16.0, 17.28)}
    pairs, faces = SR.alley_force(V)
    assert pairs == {frozenset(("a", "b")): 43.2} and faces == {("c", "S"): 43.2}
    # legalize: the forced pair is a street although no core pin faces the slot
    a = core("a", 100, 100, 200, 200)
    b = core("b", 320, 100, 200, 200)
    assert SR.pair_rule(a, b, CFG)["kind"] == "sliver"
    assert SR.pair_rule(a, b, dict(CFG, _alley=pairs))["kind"] == "street"
    # a notch: the same dense stations between two cores that face each other over only 30 um are legal
    t2 = json.loads(json.dumps(t))
    t2["hard_cores"][1]["origin_um"] = [320.0, 270.0]        # a|b overlap y 270..300
    t2["internal_stations"] = [{"regs_um": [[310.0, 285.0]], "bits": 640}]
    t2["ft_slots"] = []
    assert SR.station_alleys(t2, CFG) == []
    # fewer than pinface_min bits: a single relay in a slot is legal
    t["internal_stations"] = [{"regs_um": [[310.0, 150.0]], "bits": 8}]
    t["ft_slots"] = []
    assert SR.station_alleys(t, CFG) == []
    assert SR.station_alleys(t, dict(CFG, face_rule=0)) == []


def _face_plan(tmp_path):
    """toy plan with the two cores 21.6 um above a 2,000-pin S bus window of the type (4 pins / um)."""
    plan, P = _toy_plan(tmp_path, gap=86.4)
    t = P["partition_types"]["toy"]
    for h in t["hard_cores"]:
        h["origin_um"][1] = 21.6
    t["buses"] = [{"name": "s_i", "dir": "in", "width": 2000, "kind": "data", "face": "S", "window_um": [50.0, 550.0]}]
    t["ft_slots"] = []
    plan.write_text(json.dumps(P))
    return plan, P


def test_face_street_check_and_legalize(tmp_path):
    plan, P = _face_plan(tmp_path)
    ck = tmp_path / "ck.json"
    SR.main(["check", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck)])
    row = json.loads(ck.read_text())["rows"][0]
    assert row["counts"].get("face_street") == 2 and {v["a"] for v in row["face"]} == {"u_a", "u_b"}
    assert json.loads(ck.read_text())["types_with_violations"] == 1
    # face_rule=0 restores the STREET-RULE-1 result
    SR.main(["check", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck), "--set", "face_rule=0"])
    assert "face_street" not in json.loads(ck.read_text())["rows"][0]["counts"]
    out, ev = tmp_path / "new.json", tmp_path / "ev.json"
    rc = SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
                  "--event", str(ev), "--rs-halving", "off"])
    assert rc == 0
    row = json.loads(ev.read_text())["rows"][0]
    assert row["applied"], row["reason"]
    t = json.loads(out.read_text())["partition_types"]["toy"]
    for h0, h1 in zip(P["partition_types"]["toy"]["hard_cores"], t["hard_cores"]):
        assert h1["origin_um"][1] >= 43.2 - 1e-6                        # lifted to a street off the S pin face
        assert h1["outline_um"] == h0["outline_um"]                     # never a core shape change
        assert abs((h1["origin_um"][1] - h0["origin_um"][1]) / SR.G - round((h1["origin_um"][1] - h0["origin_um"][1]) / SR.G)) < 1e-6
    assert t["outline_um"] == P["partition_types"]["toy"]["outline_um"]
    SR.main(["check", str(out), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck)])
    assert json.loads(ck.read_text())["types_with_violations"] == 0


def test_face_street_g0_error(tmp_path):
    import check as CK
    plan, P = _face_plan(tmp_path)
    R = CK.Report()
    summ = SR.g0_check(P, R, tmp_path, "error", repo=tmp_path)
    assert summ["counts"]["face_street"] == 2 and summ["types_with_errors"] == 1
    errs = [i for i in R.items if i["level"] == "ERROR" and i["check"] == "street_gap"]
    assert len(errs) == 1 and "face_street" in errs[0]["msg"] and "face:S" in errs[0]["msg"]


def test_legalize_refuses_core_on_content_macro(tmp_path):
    plan, P = _face_plan(tmp_path)
    t = P["partition_types"]["toy"]
    # a fixed LEF content macro right above u_a: lifting u_a would land on it -> not applied, the base stays
    t["contents"] = [{"inst": "u_mem", "module": "M", "lef": "m.lef", "origin_um": [60.48, 125.0],
                      "outline_um": [100.0, 40.0], "orient": "R0"}]
    plan.write_text(json.dumps(P))
    out, ev = tmp_path / "new.json", tmp_path / "ev.json"
    SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
             "--event", str(ev), "--rs-halving", "off"])
    row = json.loads(ev.read_text())["rows"][0]
    assert not row["applied"] and "LEF content" in row["reason"]


def test_plan_face_windows_fallback(tmp_path, monkeypatch):
    # a type whose buses carry no face / window (qwen_kvsys form): the windows come from the plan's port pins
    import types as _types
    fake = _types.SimpleNamespace(DIE_PART="@die", OPP=SR.OPP)

    class Plan:
        def __init__(self, raw, path=None):
            self.parts = {"p0": {"type": "toy"}, "p1": {"type": "toy"}}
            self.ports = {"L0": {"src": {"part": "p0", "bus": "o"}, "dst": {"part": "x", "bus": "i"}, "face": "S"},
                          "L1": {"src": {"part": "x", "bus": "o"}, "dst": {"part": "p0", "bus": "j"}, "face": "W"},
                          "L2": {"src": {"part": "p1", "bus": "o"}, "dst": {"part": "x", "bus": "i"}, "face": "S"}}

        def type_face(self, part, f):
            return f

        @staticmethod
        def rect(P, part):
            return (1000.0, 2000.0, 1600.0, 2300.0)

        def port_pins(self, pid):
            if pid == "L1":
                return [(k, "M4", 2100.0 + 0.1 * k) for k in range(40)]
            return [(k, "M5", 1050.0 + 0.25 * k) for k in range(2000)] + [(2000 + k, "M5", 1580.0 + k) for k in range(3)]

        def to_type(self, part, pt):
            return pt[0] - 1000.0, pt[1] - 2000.0
    fake.Plan = Plan
    monkeypatch.setitem(sys.modules, "schema", fake)
    raw = {"partition_types": {"toy": {"hard_cores": [{"inst": "u_a"}], "buses": [{"name": "o", "width": 2003}]},
                               "soft": {"buses": []}}}
    w = SR.plan_face_windows(raw)
    assert set(w) == {"toy"} and [x[2] for x in w["toy"]["S"]] == [2000, 3]       # two runs of bus o (gap > 8.64)
    assert w["toy"]["S"][0][:2] == (50.0, 549.75)
    e = w["toy"]["E"]                                         # the dst side of a W port sits on the type's E face
    assert len(e) == 1 and e[0][0] == 100.0 and abs(e[0][1] - 103.9) < 1e-6 and e[0][2:] == (40, "j")
    cfg = SR.type_cfg(dict(CFG, _planwins=w), raw["partition_types"]["toy"], "toy")
    assert SR.span_pins(cfg["_fwins"]["S"], 50, 300) == 1001          # 2,000 pins over 499.75 um
    # a type that carries its own windows never takes the fallback
    raw["partition_types"]["toy"]["buses"] = [{"name": "o", "face": "N", "window_um": [0, 10], "width": 5}]
    assert SR.plan_face_windows(raw) == {}


def test_content_only_type_checked(tmp_path):
    # a type with no hard core: its SRAM 20 um above a dense S pin window is a face_street (check and G0)
    import check as CK
    t = {"outline_um": [600.0, 300.0], "module": "soft",
         "buses": [{"name": "s_i", "dir": "in", "width": 2000, "kind": "data", "face": "S", "window_um": [50.0, 550.0]}],
         "contents": [{"inst": "u_mem", "module": "M", "lef": "m.lef", "origin_um": [100.0, 20.0],
                       "outline_um": [200.0, 80.0], "orient": "R0"}]}
    P = {"die": {"name": "toy", "outline_um": [600.0, 300.0]}, "partition_types": {"soft": t},
         "partitions": [{"name": "p0", "type": "soft", "origin_um": [0, 0]}]}
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(P))
    ck = tmp_path / "ck.json"
    SR.main(["check", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck)])
    rec = json.loads(ck.read_text())
    assert rec["types_with_violations"] == 1 and rec["rows"][0]["cores"] == 0
    v = rec["rows"][0]["face"][0]
    assert v["kind"] == "face_street" and v["a"] == "u_mem" and not v["movable"] and v["need"] == 43.2
    R = CK.Report()
    summ = SR.g0_check(P, R, tmp_path, "error", repo=tmp_path)
    assert summ["counts"] == {"face_street": 1} and summ["types_with_errors"] == 1 and len(R.errors()) == 1
    t["contents"][0]["origin_um"] = [100.0, 43.2]
    plan.write_text(json.dumps(P))
    SR.main(["check", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck)])
    assert json.loads(ck.read_text())["types_with_violations"] == 0


def test_transit_street():
    # two macros 43.2 um above the S outline; an ft chain of 2,208 bits runs along that strip (hops along x at y = 12)
    t = {"outline_um": [1000.0, 600.0],
         "hard_cores": [{"inst": "a", "origin_um": [100.0, 43.2], "outline_um": [300.0, 200.0]},
                        {"inst": "b", "origin_um": [500.0, 43.2], "outline_um": [300.0, 200.0]}],
         "ft_slots": [{"name": "f4", "width": 1104, "regs_um": [[900.0, 0.0], [700.0, 12.0], [400.0, 12.0], [60.0, 12.0]]},
                      {"name": "f5", "width": 1104, "regs_um": [[950.0, 0.0], [720.0, 14.0], [420.0, 14.0], [80.0, 14.0]]}]}
    assert len(SR.station_hops(t)) == 6
    V = SR.transit_streets(t, CFG)
    got = {(v["a"], v["b"]): (v["pins"][0], v["gap"], v["need"]) for v in V}
    assert got == {("outline:S", "a"): (2208, 43.2, 60.48), ("outline:S", "b"): (2208, 43.2, 60.48)}
    assert all(v["kind"] == "transit_street" and v["axis"] == "y" for v in V)
    assert SR.alley_force(V) == ({}, {})                   # WARN by default: legalize leaves it
    pairs, faces = SR.alley_force(V, True)                 # --set transit_rule=1
    assert faces == {("a", "S"): 60.48, ("b", "S"): 60.48} and pairs == {}
    # the same chain in a 60.48-um strip is legal; one 1,104-bit slot alone fits 43.2 (29.4 -> 30.24)
    for h in t["hard_cores"]:
        h["origin_um"][1] = 60.48
    assert SR.transit_streets(t, CFG) == []
    for h in t["hard_cores"]:
        h["origin_um"][1] = 43.2
    t["ft_slots"] = t["ft_slots"][:1]
    assert SR.transit_streets(t, CFG) == []
    # a chain between two cores: the pair becomes a street of the transit width in legalize
    t2 = {"outline_um": [1000.0, 600.0],
          "hard_cores": [{"inst": "a", "origin_um": [100.0, 100.0], "outline_um": [200.0, 400.0]},
                         {"inst": "b", "origin_um": [343.2, 100.0], "outline_um": [200.0, 400.0]}],
          "internal_stations": [{"from_um": [320.0, 520.0], "regs_um": [[320.0, 300.0]], "to_um": [320.0, 80.0], "bits": 3000}]}
    V = SR.transit_streets(t2, CFG)
    assert [(v["a"], v["b"], v["axis"], v["pins"][0], v["need"]) for v in V] == [("a", "b", "x", 3000, 82.08)]
    pairs, _ = SR.alley_force(V, True)
    a = core("a", 100, 100, 200, 400)
    b = core("b", 343.2, 100, 200, 400)
    r = SR.pair_rule(a, b, dict(CFG, _alley=pairs))
    assert r["kind"] == "street" and r["need"] == 82.08
    assert "transit_street" not in SR.HARD                 # a WARN kind


# ------------------------------------------------------------------------------------------------ STREET-TOOL-2 (11-13)
def rom(inst, x, y, e=0, w_=0):
    """a cfg ROM (ot_rom_4096x72_m8, 38.04 x 63): 43 M4 signal pins on the W and E edges at y 0.78-4.81."""
    pins = {}
    if e:
        pins["E"] = face(e, 0.78, 4.81)
    if w_:
        pins["W"] = face(w_, 0.78, 4.81)
    return core(inst, x, y, 38.04, 63.0, pins)


def test_sparse_rom_faces_17_28_slot_frame_forms_1():
    """FRAME-FORMS-1 (R-STREET-6 / COORD ruling): a cfg ROM face with 43 M4 pins in 63 um (0.7 / um) facing a
    17.28-um slot is legal; the tool used to want 43.2 for any 4.32-43.2 gap with >= 16 facing pins."""
    a, b = rom("r0", 0, 0, e=43), rom("r1", 38.04 + 17.28, 0, w_=43)
    r = SR.pair_rule(a, b, CFG)
    assert r["kind"] == "ok" and r["need"] == 17.28 and r["pins"] == [43, 43] and r.get("sparse")
    assert SR.pair_rule(rom("r0", 0, 0, e=43), rom("r1", 38.04 + 17.28, 0), CFG)["kind"] == "ok"   # one pin face
    b["x"] = 38.04 + 12.96                                    # under the tap-legal width: still an error, need 17.28
    r = SR.pair_rule(a, b, CFG)
    assert r["kind"] == "street" and r["need"] == 17.28
    b["x"] = 38.04 + 17.28
    assert SR.pair_rule(a, b, dict(CFG, sparse_tier=0))["need"] == 43.2         # tier off: the old reading
    # a dense face (>= 3 counted pins / um of the facing span) keeps the 43.2 street
    d = core("d", 38.04 + 17.28, 0, 38.04, 63.0, {"W": face(200, 0, 63)})
    assert SR.pair_rule(a, d, CFG)["kind"] == "street" and SR.pair_rule(a, d, CFG)["need"] == 43.2
    # a column (station / relay / tap) standing in the slot: never sparse (hd_tile elemA street, 43.2 floor)
    r = SR.pair_rule(a, b, dict(CFG, _cols=[(38.04 + 8.64, 30.0)]))
    assert r["kind"] == "street" and r["need"] == 43.2 and r["columns_in_slot"] == 1
    assert SR.pair_rule(a, b, dict(CFG, _cols=[(38.04 + 8.64, 90.0)]))["kind"] == "ok"   # beside, not in, the slot
    # 7 ROMs per pair as 2 columns x 4 rows at 17.28 slots: analyze reports no street / wall error
    cs = [rom("c%d%d" % (i, j), i * (38.04 + 17.28), j * (63.0 + 17.28), e=43, w_=43) for i in range(2) for j in range(4)]
    cs = [dict(c, x=c["x"] + 17.28, y=c["y"] + 17.28) for c in cs[:7]]
    V, cnt = SR.analyze(400.0, 400.0, cs, [[k] for k in range(7)], SR.type_cfg(dict(CFG, face_rule=0), {}, "empty"))
    assert not any(k in SR.HARD for k in cnt), V


def test_sparse_outline_face_head97():
    """HEAD-97 ruling: a sparse core face toward the outline (< 3 pins / um, nothing planned in the strip) keeps
    max(8.64, pins / 37.5); hd_tile's 81-pin elemA faces at 12.96 are legal (tool used to print need 43.2)."""
    cfg = SR.type_cfg(CFG, {}, "empty")
    c = core("u_eA0", 300.0, 12.96, 270.0, 200.0, {"S": face(81, 0, 270)})
    assert SR.outline_rule(c, 1000, 1000, cfg) == []
    c["y"] = 4.32
    v = SR.outline_rule(c, 1000, 1000, cfg)
    assert len(v) == 1 and v[0]["kind"] == "street" and v[0]["need"] == 8.64 and v[0]["sparse"]
    c["y"] = 12.96
    big = dict(c, pins={"S": face(1000, 0, 270)})                # 3.7 / um of the face: dense, 43.2
    v = SR.outline_rule(big, 1000, 1000, cfg)
    assert v[0]["need"] == 43.2 and not v[0]["sparse"]
    v = SR.outline_rule(c, 1000, 1000, dict(cfg, _col_boxes=[(396.0, 2.0, 404.0, 10.0)]))          # a tap in the strip
    assert v[0]["need"] == 43.2 and v[0]["kind"] == "street" and v[0]["columns_in_slot"] == 1
    many = dict(c, w=900.0, x=50.0, pins={"S": face(2000, 0, 900)})          # sparse but many: pins / K
    v = SR.outline_rule(many, 1000, 1000, cfg)
    assert v[0]["need"] == SR.up(2000 / 37.5) == 56.16 and v[0]["sparse"]


def test_column_points_relays_and_taps():
    t = {"relay_sites": {"u_ist_a_0.q[0]": [10.0, 20.0], "u_ist_a_0.q[1]": [10.0, 21.0]},
         "reset": {"local_taps_um": [[30.0, 40.0]], "tap_um": [50.0, 60.0]},
         "clock": {"tap_um": [70.0, 80.0], "edge_clocks": [{"tap_um": [1.0, 2.0]}],
                   "taps": [{"name": "c", "kind": "core", "xy": [5.0, 5.0]}, {"name": "t1", "xy": [6.0, 6.0]}],
                   "added_taps": [{"name": "t2", "xy": [7.0, 7.0]}]},
         "internal_stations": [{"regs_um": [[90.0, 90.0]], "bits": 12}]}
    got = collections.Counter(k for *_, k in SR.column_points(t))
    assert got == {"station": 1, "relay": 3, "tap": 5}
    assert sum(b for _, _, b, _ in SR.column_points(t)) == 12 + 3
    assert [p[:2] for p in SR.column_points(t) if p[3] == "tap"][0] == (50.0, 60.0)
    assert SR.type_cfg(dict(CFG, face_rule=0), dict(t, outline_um=[100, 100]))["_cols"]


def test_station_alley_counts_relay_columns_and_taps():
    """"Where columns may go": relay columns count as station bits; a tap needs a tap-legal (>= 17.28) slot."""
    base = {"outline_um": [1000.0, 1000.0],
            "hard_cores": [{"inst": "a", "origin_um": [100.0, 100.0], "outline_um": [200.0, 200.0]},
                           {"inst": "b", "origin_um": [312.0, 100.0], "outline_um": [200.0, 200.0]}]}
    t = json.loads(json.dumps(base))                          # 12-um a|b slot, 200 long
    t["relay_sites"] = {"r%d" % k: [306.0, 110.0 + 8 * k] for k in range(20)}
    V = SR.station_alleys(t, CFG)
    assert len(V) == 1 and V[0]["kind"] == "station_alley" and V[0]["pins"][0] == 20 and V[0]["relays"] == 20
    assert V[0]["need"] == 17.28 and not V[0].get("tap_only")
    t = json.loads(json.dumps(base))
    t["clock"] = {"tap_um": [306.0, 200.0]}                   # one clock tap in the 12-um slot: tap-illegal
    V = SR.station_alleys(t, CFG)
    assert len(V) == 1 and V[0]["tap_only"] and V[0]["taps"] == 1 and V[0]["need"] == 17.28
    pairs, faces = SR.alley_force(V)
    assert pairs == {frozenset(("a", "b")): 17.28}           # legalize opens it to the tap-legal width only
    t["hard_cores"][1]["origin_um"] = [317.28, 100.0]          # a 17.28 slot is tap-legal
    t["clock"] = {"tap_um": [308.64, 200.0]}
    assert SR.station_alleys(t, CFG) == []
    t["clock"] = {"taps": [{"name": "c", "kind": "core", "xy": [308.64, 200.0]}]}   # core taps ride with the core
    t["hard_cores"][1]["origin_um"] = [312.0, 100.0]
    assert SR.station_alleys(t, CFG) == []
    t = json.loads(json.dumps(base))                          # reset local taps count as relay bits
    t["reset"] = {"local_taps_um": [[306.0, 110.0 + 8 * k] for k in range(16)]}
    assert SR.station_alleys(t, CFG)[0]["relays"] == 16


def test_reset_resel_raw_branch_keeps_original_terminal_die_kv_100(monkeypatch, tmp_path):
    """DIE-KV-100 (kv3_io_ft fs_ft1_o): the re-selected base rst_rl_16 branches; the nearest child leads to the tap-34
    chain (rst_rl_60/61 -> rst_n_t34) while the consumer keeps the rst_n_t15 equation (strict bind: 'reset
    phase/equation differs').  The stage chain must follow the path to the ORIGINAL terminal rst_n_t15."""
    import types as _t
    R = lambda q, d, depth, xy: dict(name="u_" + q, q=q, d=d, depth=depth, xy=xy)  # noqa: E731
    trees = {
        "base": dict(relays=[R("rst_rl_63", "rst_rl_1", 2, [100.0, 50.0]), R("rst_rl_64", "rst_rl_63", 3, [100.0, 90.0]),
                             R("rst_rl_65", "rst_rl_64", 4, [100.0, 130.0]),
                             R("rst_n_t15", "rst_rl_65", 5, [100.0, 170.0])]),
        "new": dict(relays=[R("rst_rl_16", "rst_rl_1", 2, [110.0, 50.0]),
                            R("rst_rl_60", "rst_rl_16", 3, [100.0, 92.0]), R("rst_rl_61", "rst_rl_60", 4, [100.0, 131.0]),
                            R("rst_n_t34", "rst_rl_61", 5, [100.0, 171.0]),
                            R("rst_rl_70", "rst_rl_16", 3, [180.0, 90.0]), R("rst_rl_71", "rst_rl_70", 4, [180.0, 130.0]),
                            R("rst_n_t15", "rst_rl_71", 5, [180.0, 170.0])]),
    }
    import schema
    import reset_tree
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: trees[PP.tag])
    st = [dict(original=q, xy_um=xy) for q, xy in (("rst_rl_64", [100.0, 90.0]), ("rst_rl_65", [100.0, 130.0]),
                                                   ("rst_n_t15", [100.0, 170.0]))]
    t = {"clock": {"landing_raw_branches": [dict(name="fs_ft1_o", base="rst_rl_63", stages=st,
                                                 consumers=["fstart:ft1_o"])]}}
    P = {"tag": "base", "partition_types": {"kv3_io_ft": json.loads(json.dumps(t))}}
    Q = {"tag": "new", "partition_types": {"kv3_io_ft": t}}
    rec = SR.reset_resel(P, Q, ["kv3_io_ft"], tmp_path / "plan.json")["kv3_io_ft"]
    assert "error" not in rec and not rec["skipped"], rec
    br = t["clock"]["landing_raw_branches"][0]
    assert br["base"] == "rst_rl_16"
    assert [s["original"] for s in br["stages"]] == ["rst_rl_70", "rst_rl_71", "rst_n_t15"]   # not ... rst_n_t34
    # the original terminal gone from the re-solved tree: the nearest-child walk stays (old behaviour)
    trees["new"]["relays"] = [r for r in trees["new"]["relays"] if r["q"] != "rst_n_t15"]
    t2 = json.loads(json.dumps(P["partition_types"]["kv3_io_ft"]))
    Q2 = {"tag": "new", "partition_types": {"kv3_io_ft": t2}}
    SR.reset_resel(P, Q2, ["kv3_io_ft"], tmp_path / "plan.json")
    assert [s["original"] for s in t2["clock"]["landing_raw_branches"][0]["stages"]] == \
        ["rst_rl_60", "rst_rl_61", "rst_n_t34"]


def _pinreg_tile():
    """an hd_tile-like elemA row (COORD ruling on HEAD-97 (c)): core eA0 12.96 off the W outline with 81 W pins, core
    eA1 43.2 E of it; the type and the analyze() core dicts of the same geometry."""
    a = core("eA0", 12.96, 8.64, 319.68, 319.68, {"W": face(81, 40.0, 200.0)})
    b = core("eA1", 12.96 + 319.68 + 43.2, 8.64, 319.68, 319.68, {})
    t = {"outline_um": [708.48, 400.0],
         "hard_cores": [{"inst": c["inst"], "origin_um": [c["x"], c["y"]], "outline_um": [c["w"], c["h"]]}
                        for c in (a, b)]}
    # one relay per pin, 1.96 um off its own face, at the pin's along-face coordinate (the E-face relays of rp20b)
    t["relay_sites"] = {"u_b.g_a[0].g_ais.u_w/q[%d]" % k: [12.96 - 1.96, 8.64 + p] for k, (p, _) in
                        enumerate(a["pins"]["W"])}
    return t, [a, b]


def test_pin_registers_do_not_block_sparse_tier_head97():
    """COORD ruling on HEAD-97 (c): a per-pin relay hugging its own pin face is a pin register, not a column: the
    81-pin elemA outline face at 12.96 stays sparse-legal and the strip carries no station_alley bits."""
    t, cs = _pinreg_tile()
    tc = SR.type_cfg(CFG, t, "hd_tile", cs)
    assert len(tc["_pinregs"]) == 81 and tc["_cols"] == []
    assert SR.outline_rule(cs[0], 708.48, 400.0, tc) == []                    # sparse: need 8.64 <= 12.96
    assert SR.station_alleys(t, tc) == []
    # the STREET-TOOL-2 reading (pin_relay=0, or no core models): 81 columns in the strip, 43.2 + station_alley
    for c0 in (SR.type_cfg(dict(CFG, pin_relay=0), t, "hd_tile", cs), SR.type_cfg(CFG, t, "hd_tile")):
        v = SR.outline_rule(cs[0], 708.48, 400.0, c0)
        assert v[0]["need"] == 43.2 and v[0]["columns_in_slot"] == 81 and not v[0]["sparse"]
        sa = SR.station_alleys(t, c0)
        assert len(sa) == 1 and sa[0]["relays"] == 81 and sa[0]["need"] == 17.28
    # any other item in the strip is still a column: a reset local tap (hd_tile (4.32, 211.68)) ...
    t2 = dict(t, reset={"local_taps_um": [[4.32, 211.68]]})
    tc = SR.type_cfg(CFG, t2, "hd_tile", cs)
    v = SR.outline_rule(cs[0], 708.48, 400.0, tc)
    assert v[0]["need"] == 43.2 and v[0]["columns_in_slot"] == 1
    # ... and a clock tap still needs the 17.28 tap-legal slot (tap legality unchanged)
    t3 = dict(t, clock={"tap_um": [6.48, 300.0]})
    sa = SR.station_alleys(t3, SR.type_cfg(CFG, t3, "hd_tile", cs))
    assert len(sa) == 1 and sa[0]["tap_only"] and sa[0]["need"] == 17.28 and sa[0]["relays"] == 0


def test_pin_registers_one_per_pin_at_the_pin():
    """only a relay AT its pin (<= 4.32 um off the face and along it), one per pin, is a pin register."""
    t, cs = _pinreg_tile()
    cs[0]["pins"]["W"] = face(8, 40.0, 200.0)                  # pins 20 um apart (> the 4.32 tolerance)
    pins = [p + 8.64 for p, _ in cs[0]["pins"]["W"]]
    # rp20b outline stacks: 81 relays at ONE point 54 um past the pin span are a column, not pin registers
    t["relay_sites"] = {"s%d" % k: [11.0, 312.678] for k in range(81)}
    assert SR.pin_registers(t, cs, CFG) == set()
    t["relay_sites"] = {"a": [11.0, pins[0]], "a2": [11.0, pins[0]],                 # 2 relays on one pin
                        "far": [12.96 - 6.0, pins[1]],                               # 6 um off the face
                        "off": [11.0, pins[2] + 1.0],                                # 1 um along: hugs its pin
                        "in": [20.0, pins[3]],                                       # inside the core
                        "e": [12.96 + 319.68 + 1.96, 100.0]}                         # E face, no pin there
    assert SR.pin_registers(t, cs, CFG) == {"a", "off"}
    tc = SR.type_cfg(CFG, t, "hd_tile", cs)
    assert sorted(tc["_cols"]) == sorted([(11.0, pins[0]), (12.96 - 6.0, pins[1]), (20.0, pins[3]),
                                          (12.96 + 319.68 + 1.96, 100.0)])
    assert SR.pin_registers(t, cs, dict(CFG, pin_relay=0)) == set()
    # list-form relay_sites: ids are indices
    t["relay_sites"] = [[11.0, pins[0]], [11.0, 312.678]]
    assert SR.pin_registers(t, cs, CFG) == {0}


def test_pin_registers_core_to_core_street():
    """a sparse core-core slot whose only items are the pin registers of its two faces keeps the sparse tier."""
    a = core("a", 0.0, 0.0, 300.0, 300.0, {"E": face(200, 0, 300)})
    b = core("b", 317.28, 0.0, 300.0, 300.0, {"W": face(200, 0, 300)})
    t = {"outline_um": [700.0, 300.0],
         "relay_sites": dict([("ra%d" % k, [302.0, p]) for k, (p, _) in enumerate(a["pins"]["E"])] +
                             [("rb%d" % k, [315.28, p]) for k, (p, _) in enumerate(b["pins"]["W"])])}
    tc = SR.type_cfg(dict(CFG, face_rule=0, sparse_pin_cap=0), t, "x", [a, b])
    assert len(tc["_pinregs"]) == 400
    r = SR.pair_rule(a, b, tc)
    assert r["kind"] == "ok" and r["need"] == 17.28 and r.get("sparse")
    # C-STREET-SPARSE-UNDERSIZE: 400 counted pins exceed sparse_pin_cap (128): the street floor 43.2 (still sparse, no columns)
    r = SR.pair_rule(a, b, SR.type_cfg(dict(CFG, face_rule=0), t, "x", [a, b]))
    assert r["kind"] == "street" and r["need"] == 43.2 and r.get("sparse")
    r = SR.pair_rule(a, b, SR.type_cfg(dict(CFG, face_rule=0, pin_relay=0), t, "x", [a, b]))
    assert r["kind"] == "street" and r["need"] == 43.2 and r["columns_in_slot"] == 400


def test_raw_branch_keeps_consumer_terminal_at_new_fork(monkeypatch, tmp_path):
    """KV sys_c: nearby same-depth base can lead to the wrong sibling reset tap."""
    import types
    import schema
    import reset_tree
    def row(q, d, depth, xy):
        return dict(name=q, q=q, d=d, depth=depth, xy=xy)
    trees = {
        "base": dict(relays=[row("old_base", "root", 2, [0, 0]),
                             row("target", "old_base", 3, [10, 0])]),
        "new": dict(relays=[row("near_base", "root", 2, [1, 0]),
                            row("wrong", "near_base", 3, [10, 0]),
                            row("correct_base", "root", 2, [100, 0]),
                            row("target", "correct_base", 3, [110, 0])])}
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: types.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda p, tn: trees[p.tag])
    branch = dict(name="fstart:ft1_o", base="old_base", stages=[dict(original="target", xy_um=[10, 0])])
    import copy
    p = dict(tag="base", partition_types={"x": dict(clock=dict(landing_raw_branches=[copy.deepcopy(branch)]))})
    q = dict(tag="new", partition_types={"x": dict(clock=dict(landing_raw_branches=[branch]))})
    rec = SR.reset_resel(p, q, ["x"], tmp_path/"plan.json")["x"]
    assert "error" not in rec, rec
    assert branch["base"] == "correct_base"
    assert branch["stages"] == [dict(original="target", xy_um=[10, 0])]
    assert any("terminal" in r[0] for r in rec["raw"])


def _hg_trees():
    """kv3_hgi_v1 d25d shape: a hard core move re-solves the tree, rst_rl_127/128/129 -> rst_rl_124/125/126 at the
    same sites; the tap rst_n_t35 hangs off the last relay."""
    R = lambda q, d, depth, xy: dict(name="u_" + q, q=q, d=d, depth=depth, xy=xy)  # noqa: E731
    return {"base": dict(relays=[R("rst_rl_127", "rst_rl_1", 2, [600.0, 557.0]), R("rst_rl_128", "rst_rl_127", 3, [555.0, 557.0]),
                                 R("rst_rl_129", "rst_rl_128", 4, [345.0, 557.0]), R("rst_n_t35", "rst_rl_129", 5, [298.0, 395.0])]),
            "new": dict(relays=[R("rst_rl_124", "rst_rl_1", 2, [600.0, 557.0]), R("rst_rl_125", "rst_rl_124", 3, [555.0, 557.0]),
                                R("rst_rl_126", "rst_rl_125", 4, [345.0, 557.0]), R("rst_n_t35", "rst_rl_126", 5, [298.0, 395.0])])}


def _hg_type():
    st = [dict(original=q, xy_um=xy) for q, xy in (("rst_rl_128", [554.752, 557.28]), ("rst_rl_129", [345.184, 557.28]),
                                                   ("cland_reset_ft0_i", [298.08, 394.816]))]
    return {"clock": {"landing_raw_branches": [dict(name="o", base="rst_rl_127", stages=st, consumers=["origin"]),
                                               dict(name="w", base="rst_n", consumers=["fstart:w"],
                                                    stages=[dict(original="cland_reset_ft1_i", xy_um=[10.0, 10.0])])],
                      "landing_reader_start": {"branches": {"b": {"stages": [
                          dict(xy_um=[345.0, 557.0], raw_reset="rst_rl_129"),
                          dict(xy_um=[298.0, 395.0], raw_reset="cland_reset_ft0_i")]}}},
                      "landing_local_resets": [dict(name="l0", raw="cland_reset_ft0_i", xy_um=[298.0, 395.0])]}}


def test_reset_resel_keeps_names_that_are_not_old_tree_relays_kv_hg(monkeypatch, tmp_path):
    """FABLE-FIX-KV-HG 11-19 (kv3_hgi_v1__cl141fc26e d25d): the last literal stage cland_reset_ft0_i is a landing-side
    relay of the bound RTL, not a reset-tree node; the nearest-child walk rewrote it to the tap rst_n_t35 and the
    strict bind failed 'raw Q rst_n_t35: exactly one same-clk plain relay required'."""
    import types as _t
    import schema
    import reset_tree
    trees = _hg_trees()
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: trees[PP.tag])
    t = _hg_type()
    P = {"tag": "base", "partition_types": {"x": json.loads(json.dumps(t))}}
    Q = {"tag": "new", "partition_types": {"x": t}}
    rec = SR.reset_resel(P, Q, ["x"], tmp_path / "plan.json")["x"]
    assert "error" not in rec and not rec["skipped"], rec
    ck = t["clock"]
    br, w = ck["landing_raw_branches"]
    assert br["base"] == "rst_rl_124"                                           # tree names still follow their sites
    assert [s["original"] for s in br["stages"]] == ["rst_rl_125", "rst_rl_126", "cland_reset_ft0_i"]
    assert (w["base"], w["stages"][0]["original"]) == ("rst_n", "cland_reset_ft1_i")   # non-tree base + stage untouched
    stg = ck["landing_reader_start"]["branches"]["b"]["stages"]
    assert [s["raw_reset"] for s in stg] == ["rst_rl_126", "cland_reset_ft0_i"]
    assert ck["landing_local_resets"][0]["raw"] == "cland_reset_ft0_i"
    assert sorted(rec["kept"]) == sorted([
        ["landing_raw_branches.0.stages.2", "cland_reset_ft0_i"], ["landing_raw_branches.1.base", "rst_n"],
        ["landing_raw_branches.1.stages.0", "cland_reset_ft1_i"], ["landing_reader_start.b.1", "cland_reset_ft0_i"],
        ["landing_local_resets.0", "cland_reset_ft0_i"]])
    assert ["landing_raw_branches.0", "rst_rl_127", "rst_rl_124"] in rec["raw"]
    # unchanged tree: nothing rewritten, the kept names are still reported
    t2 = _hg_type()
    P2 = {"tag": "base", "partition_types": {"x": json.loads(json.dumps(t2))}}
    rec2 = SR.reset_resel(P2, {"tag": "base", "partition_types": {"x": t2}}, ["x"], tmp_path / "plan.json")["x"]
    assert t2 == P2["partition_types"]["x"] and rec2["raw"] == [] and len(rec2["kept"]) == 5


def test_reset_resel_tree_relay_after_non_tree_stage_fails_closed(monkeypatch, tmp_path):
    import types as _t
    import schema
    import reset_tree
    trees = _hg_trees()
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: trees[PP.tag])
    t = _hg_type()
    t["clock"]["landing_raw_branches"][0]["stages"].append(dict(original="rst_rl_129", xy_um=[1.0, 1.0]))
    P = {"tag": "base", "partition_types": {"x": json.loads(json.dumps(t))}}
    rec = SR.reset_resel(P, {"tag": "new", "partition_types": {"x": t}}, ["x"], tmp_path / "plan.json")["x"]
    assert "tree relay after a non-tree stage" in rec.get("error", "")


def _fork_trees():
    """kv3_hgi_v1__cl42bc8b12 shape (KV-TAPSPLIT-HGPV e2fc2be7): one old chain 113 -> 114 -> 115; the re-solved tree
    forks after its first relay into two sibling subtrees 197/198 and 201/202 of the same depth."""
    R = lambda q, d, depth, xy: dict(name="u_" + q, q=q, d=d, depth=depth, xy=xy)  # noqa: E731
    return {"base": dict(relays=[R("rst_rl_113", "rst_rl_1", 2, [100.0, 100.0]), R("rst_rl_114", "rst_rl_113", 3, [200.0, 100.0]),
                                 R("rst_rl_115", "rst_rl_114", 4, [300.0, 100.0])]),
            "new": dict(relays=[R("rst_rl_196", "rst_rl_1", 2, [100.0, 100.0]),
                                R("rst_rl_197", "rst_rl_196", 3, [200.0, 150.0]), R("rst_rl_198", "rst_rl_197", 4, [300.0, 150.0]),
                                R("rst_rl_201", "rst_rl_196", 3, [200.0, 50.0]), R("rst_rl_202", "rst_rl_201", 4, [300.0, 50.0])])}


def _fork_type(second_stages=None):
    def st(rows):
        return [dict(original=q, xy_um=xy) for q, xy in rows]
    s0 = st((("rst_rl_114", [200.0, 150.0]), ("rst_rl_115", [300.0, 150.0]), ("cland_reset_ft0_i", [350.0, 100.0])))
    s1 = st(second_stages or (("rst_rl_114", [200.0, 50.0]), ("rst_rl_115", [300.0, 50.0]),
                              ("cland_reset_ft0_i", [350.0, 100.0])))
    return {"clock": {"landing_raw_branches": [dict(name="fs_ft2_o", base="rst_rl_113", stages=s0, consumers=["a"]),
                                               dict(name="fs_ft0_o", base="rst_rl_113", stages=s1, consumers=["b"])]}}


def _fork_run(monkeypatch, tmp_path, t):
    import types as _t
    import schema
    import reset_tree
    trees = _fork_trees()
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: trees[PP.tag])
    P = {"tag": "base", "partition_types": {"x": json.loads(json.dumps(t))}}
    return SR.reset_resel(P, {"tag": "new", "partition_types": {"x": t}}, ["x"], tmp_path / "plan.json")["x"]


def test_reset_resel_shared_chain_one_landing_group_stays_one_chain(monkeypatch, tmp_path):
    """two branches of ONE old chain ending on ONE landing relay: the geometric walk used to send the second down the
    sibling subtree (201/202), so cland_reset_ft0_i got two predecessors (strict bind EMIT D != literal predecessor)."""
    t = _fork_type()
    rec = _fork_run(monkeypatch, tmp_path, t)
    assert "error" not in rec, rec
    a, b = t["clock"]["landing_raw_branches"]
    assert [s["original"] for s in a["stages"]] == ["rst_rl_197", "rst_rl_198", "cland_reset_ft0_i"]
    assert (b["base"], [s["original"] for s in b["stages"]]) == (a["base"], [s["original"] for s in a["stages"]])


def test_reset_resel_branch_joins_shared_chain_at_other_depth_base(monkeypatch, tmp_path):
    """KV-ROUTE 12-04 (kv3_hgi spread probe, fs_ft2_o): a branch whose base is NOT in the landing group map but whose first
    stage is takes the re-solved tree PARENT of the mapped stage as base; the nearest same-depth relay to its old base sits
    on a sibling subtree (rst_rl_200 -> 201), which used to refuse with 'no such edge'."""
    trees = _fork_trees()
    R = lambda q, d, depth, xy: dict(name="u_" + q, q=q, d=d, depth=depth, xy=xy)  # noqa: E731
    trees["base"]["relays"].append(R("rst_rl_120", "rst_rl_1", 2, [100.0, 40.0]))
    trees["new"]["relays"].append(R("rst_rl_200", "rst_rl_1", 2, [100.0, 40.0]))
    for r in trees["new"]["relays"]:
        if r["q"] == "rst_rl_201":
            r["d"] = "rst_rl_200"
    import types as _t
    import schema
    import reset_tree
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: json.loads(json.dumps(trees[PP.tag])))
    t = _fork_type()
    t["clock"]["landing_raw_branches"][1]["base"] = "rst_rl_120"
    P = {"tag": "base", "partition_types": {"x": json.loads(json.dumps(t))}}
    rec = SR.reset_resel(P, {"tag": "new", "partition_types": {"x": t}}, ["x"], tmp_path / "plan.json")["x"]
    assert "error" not in rec, rec
    a, b = t["clock"]["landing_raw_branches"]
    assert (b["base"], [s["original"] for s in b["stages"]]) == (a["base"], [s["original"] for s in a["stages"]])


def test_reset_resel_shared_landing_group_refuses_missing_edge(monkeypatch, tmp_path):
    """the group mapping must be followed along real edges of the re-solved tree; if it cannot, refuse (no guess)."""
    t = _fork_type(second_stages=(("rst_rl_115", [300.0, 50.0]), ("cland_reset_ft0_i", [350.0, 100.0])))
    rec = _fork_run(monkeypatch, tmp_path, t)
    assert "no such edge" in rec.get("error", ""), rec


def test_reset_resel_keeps_cland_copy_chain_pctap_1124(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_STAGE", "2")      # the stock (stage >= 2) refusals; stage 1 = CX_REANCHOR advisory (test_widen_bind.py)
    """PCTAP-CX-1124 (KV pc_v1 cl23f / pc_v3 on A5t2): the republished collector_tree keeps the plan-inserted cland_copy
    chain (rst_cx_*) that collector_children name, when its base relay is unchanged; a moved base refuses the type."""
    import types as _t
    import schema
    import reset_tree
    base = [dict(name="u_t72", q="rst_n_t72", d="root", depth=10, kind="tap", xy=[447.12, 1283.04])]
    cx = [dict(name="u_rst_cx_0", q="rst_cx_0", d="rst_n_t72", depth=11, kind="cland_copy", base_node="rst_n_t72", xy=[172.32, 1215.5]),
          dict(name="u_rst_cx_1", q="rst_cx_1", d="rst_cx_0", depth=12, kind="cland_copy", base_node="rst_n_t72", xy=[172.32, 873.2])]
    new = base + [dict(name="u_t200", q="rst_n_t200", d="root", depth=3, kind="tap", xy=[10.0, 10.0])]
    trees = {"base": dict(relays=base + cx), "new": dict(relays=new)}
    monkeypatch.setattr(schema, "Plan", lambda raw, path=None: _t.SimpleNamespace(tag=raw["tag"]))
    monkeypatch.setattr(reset_tree, "for_type", lambda PP, tn: json.loads(json.dumps(trees[PP.tag])))
    def run(tr):
        trees["new"] = tr
        t = {"clock": {"landing_contract": {"collector_tree": json.loads(json.dumps(trees["base"])),
                                            "collector_children": [dict(part="pc_EN_0", node="rst_cx_1", index=1)]}}}
        P = {"tag": "base", "partition_types": {"x": json.loads(json.dumps(t))}}
        Q = {"tag": "new", "partition_types": {"x": t}}
        return t, SR.reset_resel(P, Q, ["x"], tmp_path / "plan.json")["x"]
    t, rec = run(dict(relays=new))
    assert "error" not in rec, rec
    qs = [r["q"] for r in t["clock"]["landing_contract"]["collector_tree"]["relays"]]
    assert "rst_n_t200" in qs and qs[-2:] == ["rst_cx_0", "rst_cx_1"] and rec["cland_copy_kept"] == ["rst_cx_0", "rst_cx_1"]
    # CX-REANCHOR-1125: a base that moved but keeps its depth and is within the 405 um reach of the chain head keeps the chain
    moved = [dict(base[0], xy=[500.0, 1283.04])]
    t2, rec2 = run(dict(relays=moved))
    assert "error" not in rec2 and rec2["cland_copy_kept"] == ["rst_cx_0", "rst_cx_1"] and "cland_copy_reanchored" not in rec2, rec2
    # a base whose depth changed and no same-depth relay within reach: fail closed (the type is restored)
    far = [dict(base[0], xy=[900.0, 1283.04], depth=9)]
    t3, rec3 = run(dict(relays=far))
    assert "error" in rec3 and "depth 10" in str(rec3["error"]), rec3


# ---- CX-REANCHOR-1125: cland_copy chain whose predecessor moved / was renumbered by a tap-moving row -------------------------------
import inspect as _cx_inspect


def _cx_old(pred_q="rst_n_t130", pred_xy=(1042.2, 523.8), pred_depth=10, pred_kind="tap"):
    pred = dict(name="u_" + pred_q, q=pred_q, d="root", depth=pred_depth, kind=pred_kind, xy=list(pred_xy))
    cx = [dict(name="u_rst_cx_0", q="rst_cx_0", d=pred_q, depth=pred_depth + 1, kind="cland_copy", base_node=pred_q, xy=[697.5, 531.4]),
          dict(name="u_rst_cx_1", q="rst_cx_1", d="rst_cx_0", depth=pred_depth + 2, kind="cland_copy", base_node=pred_q, xy=[352.8, 531.4])]
    return dict(relays=[pred] + cx)


def _cx_new(*relays):
    return dict(relays=[dict(name="u_" + q, q=q, d="root", depth=dep, kind=kind, xy=list(xy)) for q, xy, dep, kind in relays])


# (new tree relays, old tree kwargs) -> outcome of the real function is pinned in test_cx_scenarios; mutants must change one
_CX_SCEN = {
    "same":      (dict(), [("rst_n_t130", (1042.2, 523.8), 10, "tap")]),
    "moved_ok":  (dict(), [("rst_n_t130", (750.6, 793.8), 10, "tap")]),                      # renumbered, 315 um from the head
    "renum_far": (dict(), [("rst_n_t130", (1500.0, 1400.0), 10, "tap"), ("rst_n_t7", (600.0, 600.0), 10, "tap")]),   # name far -> re-anchor to t7
    "depth_chg": (dict(), [("rst_n_t130", (700.0, 540.0), 11, "tap"), ("rst_n_t7", (690.0, 530.0), 11, "tap")]),     # no depth-10 relay
    "too_far":   (dict(), [("rst_n_t130", (1500.0, 1400.0), 10, "tap"), ("rst_n_t7", (1200.0, 1100.0), 10, "tap")]), # nearest depth-10 is 1100 um away
    "wrong_kind": (dict(), [("rst_n_t130", (1500.0, 1400.0), 10, "tap"), ("rst_pad_9", (697.5, 531.4), 10, "pad")]),
    "gone":      (dict(pred_q="rst_n_t999"), [("rst_n_t1", (700.0, 540.0), 10, "tap")]),
    "dangling":  (dict(), None),
}


def _cx_outcome(fn, name):
    kw, new = _CX_SCEN[name]
    old = _cx_old(**kw)
    if name == "dangling":
        old["relays"][1]["d"] = "rst_n_nowhere"
        nt = _cx_new(("rst_n_t1", (700.0, 540.0), 10, "tap"))
    else:
        nt = _cx_new(*new)
    info = []
    try:
        kept = fn(old, nt, info=info)
    except ValueError as e:
        return ("err", str(e)[:220])
    cp = [(r["q"], r["d"], r.get("base_node"), tuple(r["xy"]), r["depth"]) for r in nt["relays"] if r.get("kind") == "cland_copy"]
    return ("ok", tuple(kept), tuple(cp), tuple((i["new_pred"], i["why"], i["hop_um"]) for i in info))


def test_cland_copy_reanchor_cx_reanchor_1125(monkeypatch):
    monkeypatch.setenv("OT_STAGE", "2")      # the stock (stage >= 2) refusals; stage 1 = CX_REANCHOR advisory (test_widen_bind.py)
    fn = SR._carry_cland_copies
    same = _cx_outcome(fn, "same")
    assert same[0] == "ok" and same[3] == () and same[2][0][1] == "rst_n_t130"
    ok = _cx_outcome(fn, "moved_ok")                                    # same depth, in reach: name kept, no re-anchor
    assert ok[0] == "ok" and ok[3] == () and ok[2][0][1] == "rst_n_t130" and ok[2][0][2] == "rst_n_t130"
    rn = _cx_outcome(fn, "renum_far")                                   # name's relay is far: whole chain follows rst_n_t7
    assert rn[0] == "ok" and rn[3] and rn[3][0][0] == "rst_n_t7" and rn[3][0][2] <= 405.0
    assert [c[1] for c in rn[2]] == ["rst_n_t7", "rst_cx_0"] and {c[2] for c in rn[2]} == {"rst_n_t7"}
    assert [c[3] for c in rn[2]] == [(697.5, 531.4), (352.8, 531.4)] and [c[4] for c in rn[2]] == [11, 12]      # sites + depths untouched
    gn = _cx_outcome(fn, "gone")                                        # name vanished: nearest same-depth relay takes the chain
    assert gn[0] == "ok" and gn[3][0][:2] == ("rst_n_t1", "gone from the re-solved tree")
    for k, frag in (("depth_chg", "no tap relay of depth 10"), ("too_far", "reach"),
                    ("wrong_kind", "reach"), ("dangling", "gone from the re-solved tree")):
        o = _cx_outcome(fn, k)
        assert o[0] == "err" and frag in o[1], (k, o)


def test_cland_copy_reanchor_mutants_are_killed():
    """each mutant of the re-anchor rule changes at least one scenario outcome"""
    src = _cx_inspect.getsource(SR._carry_cland_copies)
    good = {k: _cx_outcome(SR._carry_cland_copies, k) for k in _CX_SCEN}
    muts = {
        "no depth filter":  ('x.get("depth") == o.get("depth")\n', 'True\n'),
        "no reach limit":   ("if d > reach_um + 1e-9:", "if False:"),
        "no kind filter":   ('(o.get("kind") is None or x.get("kind") == o.get("kind"))', "True"),
        "keep ignores depth": ('p.get("depth") == o.get("depth") and p.get("xy")', "p.get(\"xy\")"),
        "head d not moved": ('c["d"] = newd["q"]', "pass"),
        "base_node stale":  ('c["base_node"] = rebase[c["base_node"]]', "pass"),
        "never re-anchor":  ("newd = reanchor(r, o, \"moved in the re-solved tree\")", "pass"),
        "reach cap 4x":     ("reach_um=CLAND_COPY_REACH_UM", "reach_um=4 * CLAND_COPY_REACH_UM"),
    }
    for name, (a, b) in muts.items():
        assert src.count(a) >= 1, name
        ns = dict(SR.__dict__)
        exec(src.replace(a, b, 1), ns)
        got = {k: _cx_outcome(ns["_carry_cland_copies"], k) for k in _CX_SCEN}
        assert got != good, "mutant survived: " + name


def test_dense_flags_are_plain_bools_so_residual_rows_serialise():
    # KV-STREET 11-29: legalize crashed with "bool_ is not JSON serializable" on residual rows (dense from numpy scalars)
    import re as _re
    src = (Path(__file__).resolve().parent / "street_rule.py").read_text()
    assert len(_re.findall(r"dense = bool\(", src)) >= 2


# STREET-MX-PINS (FABLE-RC-HEAD 06:47, hd_lep0N_w u_rg2.u_pair MX): face pins follow the placed orientation.
import pytest  # noqa: E402
import core_place as CP  # noqa: E402
import route_supply as RS  # noqa: E402

_FACE = {"R0": "S", "MX": "N", "MY": "S", "R180": "N", "R90": "E", "R270": "W", "MXR90": "W", "MYR90": "E"}


class _M:
    def __init__(self, o, w=40.0, h=20.0, org=(100.0, 50.0)):
        self.C = [dict(inst="u_c", origin_um=list(org), outline_um=[w, h], orient=o, pins_file="p.json")]
        self.n = 1
        self.inst = ["u_c"]
        self.ori0 = [o]
        self.org0 = [org]
        self.dim = [(w, h)]
        self.flip = "R0"

    def core_origin(self, i):
        return self.org0[i]

    def core_orient(self, i):
        return CP.comp(self.ori0[i], self.flip)


def _base_pins(monkeypatch, pts):
    monkeypatch.setattr(RS, "core_pins", lambda h, d, r: [("k_d",) + RS.orient_pt(h, x, y) for x, y in pts])


@pytest.mark.parametrize("o", sorted(_FACE))
def test_attach_pins_face_every_orientation(monkeypatch, o):
    # 30 pins on the unrotated S face at x 5..34
    _base_pins(monkeypatch, [(5.0 + k, 0.0) for k in range(30)])
    M = _M(o)
    SR.attach_pins(M, Path("."), Path("."))
    assert {f: len(v) for f, v in M._sr_pins[0].items()} == {_FACE[o]: 30}
    c = SR.core_models(M, {})[0]
    pw, ph = RS.placed_dims(o, 40.0, 20.0)
    assert (c["w"], c["h"]) == (pw, ph)
    L = pw if _FACE[o] in "NS" else ph
    assert all(0 <= p <= L for p, _ in c["pins"][_FACE[o]])


def test_mx_pair_counts_facing_pins(monkeypatch):
    """the HEAD case: an MX pair whose (base S) K pins sit on N, a bank 12.97 above them -> a street, not a pinless
    sliver."""
    _base_pins(monkeypatch, [(5.0 + k * 0.05, 0.0) for k in range(600)])
    M = _M("MX", w=40.0, h=20.0, org=(0.0, 0.0))
    SR.attach_pins(M, Path("."), Path("."))
    a = SR.core_models(M, {})[0]
    b = core("u_bank", 0.0, 20.0 + 12.97, 40.0, 10.0)
    r = SR.pair_rule(a, b, CFG)
    assert r["faces"] == ["N", "S"] and r["pins"][0] == 600 and r["kind"] == "street"
    M0 = _M("R0", w=40.0, h=20.0, org=(0.0, 0.0))          # the same pins un-mirrored face away (S): a sliver
    SR.attach_pins(M0, Path("."), Path("."))
    r0 = SR.pair_rule(SR.core_models(M0, {})[0], b, CFG)
    assert r0["pins"] == [0, 0] and r0["kind"] == "sliver_floor"   # pinless 12.97-um slot: under the 15-um floor


@pytest.mark.parametrize("rel", ["MX", "MY", "R180"])
def test_core_models_follows_cluster_flip(monkeypatch, rel):
    _base_pins(monkeypatch, [(5.0, 0.0), (0.0, 3.0)])        # one S pin at x 5, one W pin at y 3
    M = _M("R0")
    SR.attach_pins(M, Path("."), Path("."))
    M.flip = rel
    pins = SR.core_models(M, {})[0]["pins"]
    exp = {"MX": {"N": [5.0], "W": [17.0]}, "MY": {"S": [35.0], "E": [3.0]}, "R180": {"N": [35.0], "E": [17.0]}}[rel]
    assert {f: [round(p, 6) for p, _ in v] for f, v in pins.items()} == exp



def test_sparse_pin_cap_hd_lep0n_w():
    """C-STREET-SPARSE-UNDERSIZE: hd_lep0N_w u_rg2 (MX) K face, 479 pins over the 169.37-um g_tx[1] bank span (2.83 / um,
    under dense_per_um) at a 12.97 slot: the cap keeps the 43.2 street floor; at or under the cap the sparse floor stays."""
    a = core("u_pair", 0.0, 0.0, 169.37, 100.0, {"N": face(479, 0, 169.37)})
    b = core("u_bank", 0.0, 100.0 + 12.97, 169.37, 29.16)
    r = SR.pair_rule(a, b, CFG)
    assert r["kind"] == "street" and r["need"] == 43.2 and r.get("sparse")
    assert SR.pair_rule(a, b, dict(CFG, sparse_pin_cap=0))["need"] == 17.28             # cap off: the old tier
    small = core("u_rom", 0.0, 0.0, 169.37, 100.0, {"N": face(128, 0, 169.37)})          # at the cap: sparse floor
    assert SR.pair_rule(small, b, CFG)["need"] == 17.28
    big = core("u_big", 0.0, 0.0, 900.0, 100.0, {"N": face(2000, 0, 900.0)})              # pins / K above the floor
    wide = core("u_wb", 0.0, 100.0 + 12.97, 900.0, 29.16)
    assert SR.pair_rule(big, wide, CFG)["need"] == SR.up(2000 / 37.5)


def test_sparse_pin_cap_outline_face():
    cfg = SR.type_cfg(CFG, {}, "empty")
    c = core("u_k", 300.0, 12.96, 270.0, 200.0, {"S": face(479, 0, 270)})              # 1.8 / um toward the outline
    v = SR.outline_rule(c, 1000, 1000, cfg)
    assert len(v) == 1 and v[0]["need"] == 43.2 and v[0]["sparse"]
    assert SR.outline_rule(c, 1000, 1000, dict(cfg, sparse_pin_cap=0)) == []           # cap off: 12.96 >= 12.96 legal
    c81 = core("u_eA0", 300.0, 12.96, 270.0, 200.0, {"S": face(81, 0, 270)})            # HEAD-97 elemA stays legal
    assert SR.outline_rule(c81, 1000, 1000, cfg) == []

# SLIVER FLOOR + EDGE ORIENT (QC-R3-TTPLACE 11-29, PILOT-TOOLPLACE Fable review of QC tt_ctlm, findings 8 and 2)
def test_sliver_floor_pair_kinds():
    a = core("a", 0, 0, 100, 100, {})
    b = core("b", 113.392, 0, 100, 100, {})                 # the tt_ctlm u_hr SRAM-row slot (13.39 um), no pins
    r = SR.pair_rule(a, b, CFG)
    assert r["kind"] == "sliver_floor" and r["need"] == 17.28
    b["x"] = 115.12                                          # >= 15 um: the old WARN sliver
    assert SR.pair_rule(a, b, CFG)["kind"] == "sliver"
    b["x"] = 100.0                                           # abutted: legal
    assert SR.pair_rule(a, b, CFG)["kind"] == "abut"
    b["x"] = 113.392
    assert SR.pair_rule(a, b, dict(CFG, sliver_floor_um=0.0))["kind"] == "sliver"     # 0 = off (old behaviour)
    assert SR.pair_rule(a, b, dict(CFG, sliver_rule=1))["kind"] == "street"           # sliver_rule still wins
    assert "sliver_floor" not in SR.HARD and "sliver_floor" in SR.LEGALIZE           # WARN in check / G0


def _edge_plan(tmp_path, w_pins, e_pins, x0=17.28, gap_b=None):
    pins = tmp_path / "pins"
    pins.mkdir(exist_ok=True)
    pl = [{"name": "o[%d]" % k, "x": 0.0, "y": 0.3 * k + 0.2} for k in range(w_pins)]
    pl += [{"name": "q[%d]" % k, "x": 100.0, "y": 0.3 * k + 0.2} for k in range(e_pins)]
    (pins / "a.json").write_text(json.dumps({"pins": pl}))
    (pins / "b.json").write_text(json.dumps({"pins": []}))
    hc = [{"inst": "u_a", "module": "A", "origin_um": [x0, 86.4], "outline_um": [100.0, 100.0], "orient": "R0",
           "pins_file": "pins/a.json"}]
    if gap_b is not None:
        hc.append({"inst": "u_b", "module": "B", "origin_um": [x0 + 100.0 + gap_b, 86.4], "outline_um": [100.0, 100.0],
                   "orient": "R0", "pins_file": "pins/b.json"})
    t = {"outline_um": [604.8, 302.4], "module": "toy", "hard_cores": hc, "clock": {"tap_um": [480.0, 250.0]}}
    P = {"die": {"name": "toy", "outline_um": [604.8, 302.4]}, "partition_types": {"toy": t},
         "partitions": [{"name": "p0", "type": "toy", "origin_um": [0, 0]}]}
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps(P))
    (tmp_path / "core_conns.json").write_text(json.dumps({"toy": {"u_a": {"o": ["face:E"], "q": ["face:E"]}}}))
    return plan, P


def _legalize(tmp_path, plan):
    out, ev = tmp_path / "new.json", tmp_path / "ev.json"
    rc = SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(out),
                  "--event", str(ev), "--rs-halving", "off"])
    assert rc == 0
    return json.loads(ev.read_text())["rows"][0], json.loads(out.read_text())["partition_types"]["toy"]


def test_edge_orient_flips_pins_off_the_die_edge(tmp_path):
    """tt_ctlm g_m[0] / u_24525 class: a core 17.28 um off the W outline with its pin face W.  MY puts the pins toward
    the logic (E) in place: same box, no move, and the W outline street violation is gone."""
    plan, P = _edge_plan(tmp_path, w_pins=300, e_pins=0)
    ck = tmp_path / "ck.json"
    SR.main(["check", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck)])
    row = json.loads(ck.read_text())["rows"][0]
    assert row["counts"].get("edge_orient") == 1 and row["counts"].get("outline_street") == 1
    eo = [v for v in row["worst"] if v["kind"] == "edge_orient"][0]
    assert eo["flip"] == "MY" and eo["pins"] == [300, 0]
    r, t = _legalize(tmp_path, plan)
    assert r["applied"], r["reason"]
    assert r["edge_flips"] == [dict(inst="u_a", rel="MY", before=300, after=0)]
    a = t["hard_cores"][0]
    assert a["orient"] == "MY" and a["origin_um"] == [17.28, 86.4] and a["outline_um"] == [100.0, 100.0]
    assert not any(k in SR.HARD for k in r["violations_after"])


def test_edge_orient_keeps_two_sided_macro(tmp_path):
    """tt_ctlm's real SRAMs carry ~792 pins on BOTH W and E: a mirror moves none off the edge, so no flip; the street
    rule lifts the core off the outline instead (outline_street need 43.2)."""
    plan, P = _edge_plan(tmp_path, w_pins=300, e_pins=300)
    r, t = _legalize(tmp_path, plan)
    assert r["edge_flips"] == []
    a = t["hard_cores"][0]
    assert a["orient"] == "R0" and a["origin_um"][0] >= 43.2 - 1e-6


def test_edge_orient_off_is_byte_identical_reading(tmp_path):
    plan, P = _edge_plan(tmp_path, w_pins=300, e_pins=0)
    ck = tmp_path / "ck0.json"
    SR.main(["check", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out", str(ck), "--set", "edge_orient=0"])
    assert "edge_orient" not in json.loads(ck.read_text())["rows"][0]["counts"]


def test_sliver_floor_legalize_opens_slot(tmp_path):
    """pinless 12.96-um slot between two cores (tt_ctlm g_m[1] / u_24526): legalize opens it to 17.28 (repair-buffer room)."""
    plan, P = _edge_plan(tmp_path, w_pins=0, e_pins=0, x0=60.48, gap_b=12.96)
    r, t = _legalize(tmp_path, plan)
    assert r["violations_before"].get("sliver_floor") == 1
    assert r["applied"], r["reason"]
    a, b = t["hard_cores"]
    gap = b["origin_um"][0] - (a["origin_um"][0] + 100.0)
    assert gap >= 17.28 - 1e-6
    assert "sliver_floor" not in (r["violations_after"] or {})
    # off: the slot is a WARN sliver and the type is clean (nothing to legalize)
    ev0 = tmp_path / "ev0.json"
    SR.main(["legalize", str(plan), "--die", "toy", "--repo", str(tmp_path), "--out-plan", str(tmp_path / "n0.json"),
             "--event", str(ev0), "--rs-halving", "off", "--set", "sliver_floor_um=0"])
    r0 = json.loads(ev0.read_text())["rows"][0]
    assert r0["violations_before"].get("sliver") == 1 and not r0.get("applied")



def test_resite_under_cores_moves_covered_points_out():
    """QC-INT-R3 leg 2 (11-29): ft regs / ft bit sites / non-core taps a core move covers are re-sited to the nearest
    spot outside every core (+ margin) instead of refusing the type; points already outside stay byte-identical."""
    t = {"outline_um": [200.0, 200.0],
         "hard_cores": [{"inst": "c0", "origin_um": [50.0, 50.0], "outline_um": [40.0, 100.0], "orient": "R0"}],
         "ft_slots": [{"regs_um": [[52.0, 100.0], [150.0, 20.0]], "bit_sites_um": [[[85.0, 60.0]]]}],
         "clock": {"taps": [{"name": "t0", "xy": [70.0, 148.0]}, {"name": "core", "kind": "core", "xy": [70.0, 100.0]}]}}
    cfg = dict(SR.DEFAULTS)
    assert len(SR.points_under_cores(t)) == 3
    out = SR.resite_under_cores(t, cfg)
    assert len(out) == 3
    assert SR.points_under_cores(t) == []
    assert t["ft_slots"][0]["regs_um"][0] == [pytest.approx(49.49), 100.0]       # W edge - margin
    assert t["ft_slots"][0]["regs_um"][1] == [150.0, 20.0]                        # untouched
    assert t["ft_slots"][0]["bit_sites_um"][0][0] == [pytest.approx(90.51), 60.0]  # E edge + margin
    assert t["clock"]["taps"][0]["xy"] == [70.0, pytest.approx(150.51)]           # N edge + margin
    assert t["clock"]["taps"][1]["xy"] == [70.0, 100.0]                           # core taps are the core pin: never moved


def test_resite_under_cores_abutting_cores_and_off():
    t = {"outline_um": [200.0, 200.0],
         "hard_cores": [{"inst": "a", "origin_um": [50.0, 50.0], "outline_um": [40.0, 100.0]},
                        {"inst": "b", "origin_um": [90.0, 50.0], "outline_um": [40.0, 100.0]}],
         "ft_slots": [{"regs_um": [[89.0, 100.0]]}]}
    SR.resite_under_cores(t, dict(SR.DEFAULTS))
    x, y = t["ft_slots"][0]["regs_um"][0]
    assert not (49.5 < x < 130.5 and 49.5 < y < 150.5)
    assert SR.DEFAULTS["resite_under"] == 1


def test_tap_repair_density_mode_moves_a_covered_added_tap(monkeypatch, tmp_path):
    """tt_ctlm class (11-29): a density-mode type stores clock.added_taps; a legalize core move that covers one refused
    the whole type (taps.py "density added tap ... violates outline/halo/tap spacing").  tap_repair moves it off the
    macro halo and off the density taps; a legal added tap stays byte-identical and no name changes."""
    import added_tap_recentre as ATR
    import schema as SC
    import taps
    from placement_obstacles import placement_boxes
    t = {"outline_um": [300.0, 300.0],
         "hard_cores": [{"inst": "c0", "origin_um": [100.0, 100.0], "outline_um": [80.0, 80.0], "orient": "R0"}],
         "clock": {"tap_mode": "density", "added_taps": [{"name": "clk_t1", "xy": [104.0, 140.0]},
                                                        {"name": "clk_t2", "xy": [250.0, 250.0]}]}}
    Q = {"partition_types": {"toy": t}}

    class FakePlan:
        def __init__(self, q, path):
            self.types = q["partition_types"]

    def tap_grid(P, tn):
        return []

    monkeypatch.setattr(SC, "Plan", FakePlan)
    monkeypatch.setattr(SC, "core_taps", lambda P, tn: [])
    monkeypatch.setattr(SC, "tap_grid", tap_grid)
    monkeypatch.setattr(ATR, "S_reset_cache", lambda P: None)
    base = (90.0, 140.0)                                     # a density tap right where the nearest exit would be
    monkeypatch.setattr(taps, "_density_base", lambda P, tn, control=True: [("clk", base[0], base[1], 10, 1.0)])
    rec = SR.tap_repair(Q, ["toy"], tmp_path / "plan.json")["toy"]
    assert rec["after"] is None and [m[0] for m in rec["legal_moves"]] == ["clk_t1"]
    clear = SC.type_tap_clear(t)
    (x, y), keep = t["clock"]["added_taps"][0]["xy"], t["clock"]["added_taps"][1]["xy"]
    assert keep == [250.0, 250.0]
    assert not any(a < x < c and b < y < d for a, b, c, d in placement_boxes(t, halo=clear).values())
    assert abs(x - base[0]) >= clear - 1e-6 or abs(y - base[1]) >= clear - 1e-6
    assert [e["name"] for e in t["clock"]["added_taps"]] == ["clk_t1", "clk_t2"]


def test_reserved_site_stack_windows_move_with_their_rect():
    """HEAD hd_mesh 11-29: the free remap moved each stack_um window by its own centre, out of rect_um."""
    import copy
    import street_rule as SR
    base = {"reserved_sites_um": [{"rect_um": [10.0, 20.0, 14.0, 29.0],
                                   "stack_um": [[10.0, 20.0, 12.0, 21.0], [12.0, 28.0, 14.0, 29.0]]}]}
    new = copy.deepcopy(base)
    f = lambda x, y: (x * 2.0, y)          # a stretch: different displacement at every x
    SR._remap_walk(base, new, f, [], "clock")
    row = new["reserved_sites_um"][0]
    dx = row["rect_um"][0] - 10.0
    assert dx != 0
    assert row["stack_um"] == [[10.0 + dx, 20.0, 12.0 + dx, 21.0], [12.0 + dx, 28.0, 14.0 + dx, 29.0]]
    r = row["rect_um"]
    assert all(r[0] <= s[0] < s[2] <= r[2] and r[1] <= s[1] < s[3] <= r[3] for s in row["stack_um"])


def test_walk_follow_keeps_stack_windows_inside_rect():
    import core_place as CP
    row = {"rect_um": [10.0, 20.0, 14.0, 29.0], "stack_um": [[10.0, 20.0, 12.0, 21.0]]}
    fol = lambda p: [p[0] + 5.0, p[1]] if p[0] > 11.5 else None     # rect centre rides, the window centre would not
    CP.walk_follow(row, fol)
    assert row["rect_um"] == [15.0, 20.0, 19.0, 29.0]
    assert row["stack_um"] == [[15.0, 20.0, 17.0, 21.0]]


def test_moved_local_reset_tap_is_cleared_to_the_reset_check_margin():
    """kv3_hgi_v8 12-22: the free map parked a moved local tap 0.54 um off a core face, the reset check wants 4.32 + 1.08: 'local reset tap is blocked'"""
    rects = [(859.68, 17.28, 1075.68, 233.28)]
    old = [[1062.72, 120.96], [120.96, 8.64]]
    mapped = [list(SR._push_out(1062.72, 120.96, rects, 1494.72, 1520.64)), [120.96, 8.64]]
    assert abs(mapped[0][0] - 1076.22) < 1e-6                                  # the 0.54 um park
    out = SR.clear_moved_local_taps(old, mapped, rects, 1494.72, 1520.64)
    assert out[0][0] >= 1075.68 + SR.LOCAL_TAP_CLEAR_UM - 1e-6 and out[0][1] == 120.96
    assert out[1] == [120.96, 8.64]                                            # an unmoved tap is untouched (default output unchanged)


def _moved_core_types():
    """two columns; the second moves 56.16 um WEST over a tap that sat in the street (the free map then parks it on the new face)"""
    import copy
    t0 = {"outline_um": [1494.72, 1520.64],
          "hard_cores": [{"inst": "a", "outline_um": [216.0, 216.0], "origin_um": [859.68, 17.28]},
                         {"inst": "h", "outline_um": [216.0, 216.0], "origin_um": [1162.08, 17.28]}],
          "reset": {"local_taps_um": [[1160.0, 120.96], [120.96, 8.64]]}}
    tn = copy.deepcopy(t0)
    tn["hard_cores"][1]["origin_um"] = [1105.92, 17.28]
    return t0, tn


def test_local_tap_clearance_is_the_reset_check_number():
    """a fixed number, not a copy of the code: reset_tree CLEAR_UM 4.32 + one 1.08 um site"""
    assert SR.LOCAL_TAP_CLEAR_UM == 5.4
    import reset_tree as RT
    assert abs(SR.LOCAL_TAP_CLEAR_UM - (RT.CLEAR_UM + 1.08)) < 1e-9


def test_free_remap_clears_a_moved_local_tap_of_any_family(tmp_path):
    """the v8 bug: without the call in free_remap the tap sits 0.54 um off the new core face (a mutant without the call fails here).
    Not an hgi type: the clearance applies to every type that has reset.local_taps_um."""
    t0, tn = _moved_core_types()
    SR.free_remap(t0, tn, {}, (1494.72, 1520.64), (1494.72, 1520.64), {}, tmp_path)
    x, y = tn["reset"]["local_taps_um"][0]
    assert y == 120.96 and x <= 1105.92 - 5.4 + 1e-6, (x, y)
    assert tn["reset"]["local_taps_um"][1] == [120.96, 8.64]                        # an unmoved tap is untouched
