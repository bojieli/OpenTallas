"""PHY-BRIDGE 12-22: tools/die_plan/phy_bridge.py -- rows, contract, plan patch, the stand-alone plan and the bench
mutants, on a small synthetic plan (one hard partition, two partners above it, a strip opened between them).
Every contract rule has a test that breaks exactly that rule in good rows and must see its message."""
import copy
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

H = Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import phy_bridge as B  # noqa: E402

G = 8.64
WIN = 30 * G            # 259.2 um pin window: 192 b + epoch fit at the 1.404 um station cell


def plan():
    """phy (hard, 100 x 50 lattice units) with partners a and b abutted on its N face.  a: one port down, one up, and a
    1-bit status port up; b: one down, one up."""
    def bus(n, d, lo, w=192):
        return dict(name=n, dir=d, width=w, face="S", window_um=[lo, lo + (WIN if w > 1 else G)], layers=["M5", "M7"],
                    order="lsb_low")
    def pbus(n, d, lo, w=192):
        return dict(bus(n, d, lo, w), face="N")
    types = dict(
        phy_t=dict(module="phy_t", outline_um=[400 * G, 50 * G], hard=True, contents=[],
                   buses=[pbus("a_dn", "in", 10 * G), pbus("a_up", "out", 45 * G), pbus("a_st", "out", 80 * G, 1),
                          pbus("b_dn", "in", 200 * G), pbus("b_up", "out", 235 * G)], ft_slots=[]),
        a_t=dict(module="a_t", outline_um=[100 * G, 50 * G], contents=[],
                 buses=[bus("dn", "out", 0.0), bus("up", "in", 35 * G), bus("st", "in", 70 * G, 1)], ft_slots=[]),
        b_t=dict(module="b_t", outline_um=[100 * G, 50 * G], contents=[],
                 buses=[bus("dn", "out", 0.0), bus("up", "in", 35 * G)], ft_slots=[]))
    parts = [dict(name="phy", type="phy_t", origin_um=[0.0, 0.0], orient="R0"),
             dict(name="a", type="a_t", origin_um=[10 * G, 50 * G], orient="R0"),
             dict(name="b", type="b_t", origin_um=[200 * G, 50 * G], orient="R0")]
    def port(i, s, sb, d, db, lo, w=192):
        return dict(id=i, src=dict(part=s, bus=sb), dst=dict(part=d, bus=db), width=w, face="S" if s != "phy" else "N",
                    layers=["M5", "M7"], window_um=[lo, lo + (WIN if w > 1 else G)], order="lsb_low", kind="data")
    ports = [port("dn_a", "a", "dn", "phy", "a_dn", 10 * G), port("up_a", "phy", "a_up", "a", "up", 45 * G),
             port("st_a", "phy", "a_st", "a", "st", 80 * G, 1),
             port("dn_b", "b", "dn", "phy", "b_dn", 200 * G), port("up_b", "phy", "b_up", "b", "up", 235 * G)]
    lanes = [dict(id=p["id"], ports=[p["id"]]) for p in ports]
    return dict(die=dict(name="s81"), partition_types=types, partitions=parts, ports=ports, lanes=lanes,
                latency=dict(lanes={p["id"]: dict(cycles=2) for p in ports}))


STRIP = 50 * G          # 432 um
SH = dict(a=(70 * G, 0.0), b=(140 * G, 0.0))     # 604.8 and 1209.6 um east


def good(**kw):
    a = dict(strip_h=STRIP, shifts=SH)
    a.update(kw)
    r = B.rows(plan(), "phy", **a)
    assert B.check(r, 31, plan()["latency"]["lanes"]) == []
    return r


def test_stations_follow_the_path_and_are_equal_per_partner():
    r = good()
    st = {s["port"]: s["stations"] for b in r["bridges"] for s in b["slots"]}
    # ceil((604.8 + 432) / 380) = 3, ceil((1209.6 + 432) / 380) = 5; the 1-bit status port takes its partner's depth
    assert st == dict(dn_a=3, up_a=3, st_a=3, dn_b=5, up_b=5)
    assert r["latency_delta"] == dict(dn_a=3, up_a=3, st_a=3, dn_b=5, up_b=5)
    assert r["reset_min_cycles"] == 2 + 5 + 1
    for b in r["bridges"]:
        for s in b["slots"]:
            assert s["worst_bit_hop_um"] <= 405.0 and abs(s["path_um"] - (abs(s["along_um"]) + STRIP)) < 1e-6


def test_hop_target_changes_the_count_and_the_ceiling_is_refused():
    r = good(hop_um=300.0)
    assert {s["stations"] for b in r["bridges"] for s in b["slots"] if s["partner"] == "a"} == {4}
    with pytest.raises(B.BridgeError):
        B.rows(plan(), "phy", strip_h=STRIP, shifts=SH, hop_um=406.0)


def test_abutted_plan_has_no_bridge_and_a_shift_without_a_strip_is_refused():
    assert B.rows(plan(), "phy")["bridges"] == []
    with pytest.raises(B.BridgeError, match="no room"):
        B.rows(plan(), "phy", shifts=SH)


def test_straight_bridge_when_only_the_strip_separates():
    r = good(shifts={})
    assert {s["stations"] for b in r["bridges"] for s in b["slots"]} == {2}          # 432 / 380 -> 2
    assert all(s["along_um"] == 0 for b in r["bridges"] for s in b["slots"])
    # a's first window starts at the bridge's own west edge: the bank is moved inside, never over the outline
    for b in r["bridges"]:
        W = b["outline_um"][0]
        for s in r["partition_types"][b["type"]]["ft_slots"]:
            assert all(0 <= x <= W - B.CELL[0] + 1e-6 for st in s["bit_sites_um"] for x, _ in st)


def test_refloored_plan_gives_the_same_rows_as_the_shift_arguments():
    p = plan()
    for q in p["partitions"]:
        if q["name"] in SH:
            q["origin_um"] = [q["origin_um"][0] + SH[q["name"]][0], q["origin_um"][1] + STRIP]
    r1, r2 = B.rows(p, "phy"), good()
    assert r1["partition_types"] == r2["partition_types"] and r1["partitions"] == r2["partitions"]


def test_overlapping_spans_merge_into_one_partition_or_are_refused():
    r = good(shifts=dict(a=(70 * G, 0.0), b=(-60 * G, 0.0)))       # b moves west into a's span
    assert len(r["bridges"]) == 1 and r["bridges"][0]["partners"] == ["a", "b"]
    with pytest.raises(B.BridgeError, match="overlap"):
        B.rows(plan(), "phy", strip_h=STRIP, shifts=dict(a=(70 * G, 0.0), b=(-60 * G, 0.0)), merge=False)


def test_apply_splits_ports_and_relists_lanes():
    r = good()
    p = B.apply(plan(), r)
    ids = [q["id"] for q in p["ports"]]
    assert ids == ["dn_a", "dn_a_br", "up_a_br", "up_a", "st_a_br", "st_a", "dn_b", "dn_b_br", "up_b_br", "up_b"]
    byid = {q["id"]: q for q in p["ports"]}
    assert byid["dn_a"]["src"] == dict(part="a", bus="dn") and byid["dn_a"]["dst"]["part"].startswith("phy_br_")
    assert byid["dn_a_br"]["dst"] == dict(part="phy", bus="a_dn")
    assert byid["up_a_br"]["src"] == dict(part="phy", bus="a_up") and byid["up_a"]["dst"] == dict(part="a", bus="up")
    lanes = {ln["id"]: ln["ports"] for ln in p["lanes"]}
    assert lanes["dn_a"] == ["dn_a", "dn_a_br"] and lanes["up_a"] == ["up_a_br", "up_a"]
    with pytest.raises(B.BridgeError):
        B.apply(p, r)                                               # a second application is refused


# ------------------------------------------------------------------------------------------- contract, rule by rule
def _br(r, i=0):
    return r["partition_types"][r["bridges"][i]["type"]]


def _viol(r, depth=31):
    return B.check(r, depth, plan()["latency"]["lanes"])


def test_rule1_unequal_depth_of_one_partner_is_refused():
    r = good()
    t, b = _br(r), r["bridges"][0]
    s = next(s for s in t["ft_slots"] if s["width"] == 1)           # the status port alone, one station fewer
    s["stations"] -= 1
    s["regs_um"].pop()
    s["bit_sites_um"].pop()
    next(x for x in b["slots"] if x["slot"] == s["name"])["stations"] -= 1
    assert any("rule 1" in e for e in _viol(r))


@pytest.mark.parametrize("key", ["skid", "fifo_depth", "enable", "contents_cell"])
def test_rule2_anything_but_a_station_chain_is_refused(key):
    r = good()
    _br(r)["ft_slots"][0][key] = 1
    assert any("rule 2" in e for e in _viol(r))


def test_rule2_bridge_with_contents_is_refused():
    r = good()
    _br(r)["contents"] = [dict(cell="x", count=1)]
    assert any("rule 2" in e for e in _viol(r))


def test_rule3_a_bit_hop_over_the_reach_is_refused():
    r = good()
    s = next(s for s in _br(r, 1)["ft_slots"] if s["width"] > 1)
    x, y = s["bit_sites_um"][1][0]
    s["bit_sites_um"][1][0] = [x - 200.0, y]                        # one bit of one station moved 200 um back
    assert any("rule 3" in e for e in _viol(r))


def test_rule4_window_off_the_face_and_unequal_windows_are_refused():
    r = good()
    s = _br(r)["ft_slots"][0]
    s["out_window_um"] = [s["out_window_um"][0] + 1e5, s["out_window_um"][1] + 1e5]
    assert any("rule 4" in e for e in _viol(r))
    r = good()
    s = _br(r)["ft_slots"][0]
    s["out_window_um"] = [s["out_window_um"][0], s["out_window_um"][1] - G]
    assert any("rule 4" in e for e in _viol(r))


def test_rule5_lane_deeper_than_the_proven_depth_is_refused():
    r = good()
    assert _viol(r, 7) == [] and any("rule 5" in e and "dn_b" in e for e in _viol(r, 6))


def test_two_slots_on_one_site_and_a_missing_stage_are_refused():
    r = good()
    a, b = [s for s in _br(r, 1)["ft_slots"]][:2]
    b["bit_sites_um"][0][0] = list(a["bit_sites_um"][0][0])
    assert any("share the site" in e for e in _viol(r))
    r = good()
    _br(r)["ft_slots"][0]["bit_sites_um"].pop()
    assert any("stages" in e for e in _viol(r))


# --------------------------------------------------------------------------------------- generated module, mutants
def _gen(tmp_path):
    r = good()
    part = r["bridges"][0]["part"]
    m = tmp_path / "mini.json"
    m.write_text(json.dumps(B.mini(r, part)))
    o = tmp_path / "rtl"
    q = subprocess.run([sys.executable, str(H / "gen.py"), "rtl", str(m), "--out", str(o)], capture_output=True, text=True)
    assert q.returncode == 0, q.stdout + q.stderr
    t = next(iter(r["partition_types"]))
    return r, (o / f"{r['partition_types'][t]['module']}.sv").read_text()


def test_generated_module_is_station_chains_with_the_epoch_pin(tmp_path):
    r, text = _gen(tmp_path)
    t = _br(r)
    for s in t["ft_slots"]:
        n = len(re.findall(rf"\bu_ft_{s['name']}_s\d+ ", text))
        assert n == s["stations"], (s["name"], n)
        assert re.search(rf"\[{s['width']}:0\]\s+{s['name']}_i\b", text), "the in port is width + 1 (epoch) bits"
    assert not re.search(r"\b(always|assign\s+\w+\s*=\s*[^;]*[&|^?])", text.split("endmodule")[0].split(");", 1)[1]), \
        "the bridge module holds instances only"
    assert "genvar" not in text and "generate" not in text


def test_each_mutant_changes_one_station_and_names_must_exist(tmp_path):
    r, text = _gen(tmp_path)
    wide = [s["name"] for s in _br(r)["ft_slots"] if s["width"] > 1]
    for kind in B.MUTANTS:
        kw = dict(slot=wide[0], bit=5)
        if kind == "cross":
            kw = dict(slot=wide[0], slot2=wide[1])
        m = B.mutate(text, kind, **kw)
        changed = [(a, b) for a, b in zip(text.split(";"), m.split(B.HOLD_CELL)[0].split(";")) if a != b]
        assert len(changed) == (2 if kind == "cross" else 1), kind
        assert all("_s1 (" in a for a, _ in changed), kind
    with pytest.raises(B.BridgeError):
        B.mutate(text, "drop", slot="ft99")
    with pytest.raises(B.BridgeError):
        B.mutate(text, "nonsense", slot=wide[0])


def test_mini_plan_validates_in_the_plan_schema(tmp_path):
    r = good()
    m = tmp_path / "mini.json"
    m.write_text(json.dumps(B.mini(r, r["bridges"][1]["part"])))
    q = subprocess.run([sys.executable, str(H / "schema.py"), "validate", str(m)], capture_output=True, text=True)
    assert q.returncode == 0, (q.stdout + q.stderr)[-2000:]


# ------------------------------------------------------------------------------------------------ stagger (12-23)
def seam_plan():
    """plan() with a's `up` window moved to start where its `dn` window ends: the two ribbons (opposite flow, sheared
    604.8 um) touch along a seam; b's two windows keep their 43 um gap."""
    p = plan()
    for b in p["partition_types"]["phy_t"]["buses"]:
        if b["name"] == "a_up":
            b["window_um"] = [40 * G, 40 * G + WIN]
    for b in p["partition_types"]["a_t"]["buses"]:
        if b["name"] == "up":
            b["window_um"] = [30 * G, 30 * G + WIN]
    for q in p["ports"]:
        if q["id"] == "up_a":
            q["window_um"] = [40 * G, 40 * G + WIN]
    return p


def srows(**kw):
    p = seam_plan()
    r = B.rows(p, "phy", strip_h=STRIP, shifts=SH, **kw)
    return r, B.check(r, 31, p["latency"]["lanes"])


def _gap(r, part):
    b = [b for b in r["bridges"] if b["part"] == part][0]
    return {(x[0], x[1]): x[2] for x in B.seam_gaps(r["partition_types"][b["type"]])}


def test_stagger_zero_is_the_first_release_bit_for_bit():
    r0, _ = srows()
    r1, _ = srows(stagger=0.0, stagger_in={"phy_br_a"})
    assert json.dumps(r0, sort_keys=True) == json.dumps(r1, sort_keys=True)
    assert _gap(r0, "phy_br_a")[("ft0", "ft1")] < B.SEAM_UM            # the seam is there to begin with


def test_stagger_opens_the_seam_and_keeps_hops_depth_and_bits():
    r0, e0 = srows()
    r1, e1 = srows(stagger=40.0)
    assert e0 == [] and e1 == []
    assert 39.0 <= _gap(r1, "phy_br_a")[("ft0", "ft1")] <= 41.0       # the clear gap asked for, not the shift
    assert _gap(r1, "phy_br_b")[("ft0", "ft1")] == _gap(r0, "phy_br_b")[("ft0", "ft1")]   # no seam: untouched
    for b0, b1 in zip(r0["bridges"], r1["bridges"]):
        for s0, s1 in zip(b0["slots"], b1["slots"]):
            assert s1["stations"] == s0["stations"] and s1["hop_um"] == s0["hop_um"]
            assert s1["worst_bit_hop_um"] <= REACH_OK and abs(s1["worst_bit_hop_um"] - s0["worst_bit_hop_um"]) < 0.5
    assert r1["latency_delta"] == r0["latency_delta"] and r1["reset_min_cycles"] == r0["reset_min_cycles"]
    moved = {s["slot"]: s["stagger_um"] for s in r1["bridges"][0]["slots"] if "stagger_um" in s}
    assert set(moved) == {"ft0", "ft1"} and moved["ft0"][0] < 0 < moved["ft1"][0]      # left west, right east
    # every end hop keeps its Manhattan length: along * sign(along) + across * sign(flow) sum to zero
    for s in r1["bridges"][0]["slots"]:
        if "stagger_um" in s:
            da, dc = s["stagger_um"]
            sa = 1 if s["along_um"] > 0 else -1
            sy = 1 if s["dir"] == "up" else -1
            assert abs(sa * da + sy * dc) < 1e-6


REACH_OK = B.REACH


def test_stagger_in_names_the_bridges_and_other_rows_stay():
    r0, _ = srows()
    r1, e = srows(stagger=40.0, stagger_in={"phy_br_b"})
    assert e == []
    assert _gap(r1, "phy_br_a")[("ft0", "ft1")] == _gap(r0, "phy_br_a")[("ft0", "ft1")]   # a is not in the list
    assert r1["bridges"][0] == r0["bridges"][0]                                          # a's rows unchanged


def test_rule7_a_seam_left_open_is_refused():
    r, e = srows(stagger=40.0)
    assert e == []
    r0, _ = srows()
    bad = copy.deepcopy(r)
    bad["partition_types"] = r0["partition_types"]                    # the generator "forgot" to move the stations
    errs = B.check(bad, 31, plan()["latency"]["lanes"])
    assert any("rule 7" in x and "seam" in x for x in errs), errs
    # a moved slot that does not reach the declared gap is refused as well
    r2, _ = srows(stagger=10.0)
    r2["args"]["stagger_um"] = 40.0
    assert any("rule 7" in x for x in B.check(r2, 31, plan()["latency"]["lanes"]))


def test_stagger_cli_flags_and_recipe_fields(tmp_path):
    pf = tmp_path / "plan.json"
    pf.write_text(json.dumps(seam_plan()))
    out = tmp_path / "rows.json"
    cp = subprocess.run([sys.executable, str(H / "phy_bridge.py"), "rows", str(pf), "--hard", "phy", "--strip-h", str(STRIP),
                         "--shift", "a=604.8,b=1209.6", "--stagger", "40", "--stagger-in", "phy_br_a", "--out", str(out)],
                        capture_output=True, text=True)
    assert cp.returncode == 0, cp.stdout + cp.stderr
    r = json.loads(out.read_text())
    rc = {b["part"]: b["recipe"] for b in r["bridges"]}
    assert "dense_hop_wires_per_um" in rc["phy_br_a"] and "dense_hop_wires_per_um" not in rc["phy_br_b"]
    assert r["args"]["stagger_um"] == 40.0 and r["args"]["stagger_in"] == ["phy_br_a"]
    assert "dense-hop" in cp.stdout
