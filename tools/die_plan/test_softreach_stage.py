import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import softreach_stage as SR   # noqa: E402


def test_free_site_keeps_a_clear_point():
    assert SR.free_site(100, 100, [[40, 40, 60, 60]], [10.0, 10.0], 8.64, 4.32) == [10.0, 10.0]


def test_free_site_leaves_a_hard_core_by_the_nearest_grid_point():
    s = SR.free_site(1000, 1000, [[400, 400, 600, 600]], [500.0, 420.0], 8.64, 4.32)
    assert s is not None
    assert not (400 - 4.32 < s[0] < 600 + 4.32 and 400 - 4.32 < s[1] < 600 + 4.32)
    assert abs(s[0] - 500) + abs(s[1] - 420) < 40      # the S edge, not across the core


import pytest   # noqa: E402


@pytest.fixture(autouse=True)
def _no_stub_leak(monkeypatch):
    """main() puts the stub rt on sys.path and imports stub schema / check / wire_pipe / adv_stn_conflict: restore both after each test so the
    stubs never leak into later test files (test_hard_ring_seat needs the real schema.tap_grid)"""
    monkeypatch.setattr(sys, "path", list(sys.path))
    for m in ("schema", "check", "wire_pipe", "adv_stn_conflict"):
        if m in sys.modules:
            monkeypatch.setitem(sys.modules, m, sys.modules[m])
        else:
            monkeypatch.delitem(sys.modules, m, raising=False)
    yield
    for m in ("schema", "check", "wire_pipe", "adv_stn_conflict"):
        mod = sys.modules.get(m)
        if mod is not None and "/rt/tools/die_plan/" in str(getattr(mod, "__file__", "")):
            del sys.modules[m]      # a stub imported during the test that monkeypatch did not record


# ---- main(): RESPREAD / NEWROW / untouched-lane refusal on a synthetic type with stub schema / check / wire_pipe ----
import json   # noqa: E402

STUB_SCHEMA = '''
import json
class Plan:
    def __init__(self, raw, path=None):
        self.raw = raw
        self.ports = {p["id"]: p for p in raw["ports"]}
        self.lanes = [l["id"] for l in raw["lanes"]]
    def lane_latency(self, lid):
        l = [x for x in self.raw["lanes"] if x["id"] == lid][0]
        c = int(l.get("fixed_cycles", 0))
        if l.get("watch_rows"):                      # a lane whose latency (wrongly) follows the station rows
            c += sum(len(r.get("regs_um") or []) for t in self.raw["partition_types"].values()
                     for r in t.get("internal_stations") or [])
        return dict(cycles=c, fixed=c)
'''
STUB_CHECK = '''
def _bus_targets(P, tn):
    return {"o_f": ("E", (2000.0, 100.0)), "o_g": ("E", (2000.0, 1900.0))}
'''
STUB_WP = '''
LOGIC = -1
def load_calib(): return {"detour": 1.0}
def budget_ps(c): return 651.0
def k_ps_per_um(c): return 0.72
def chain_length(pts): return sum(abs(a[0]-b[0]) + abs(a[1]-b[1]) for a, b in zip(pts, pts[1:]))
def stages_needed(L, c): return 0
def seed_sites(pts, n):
    a, b = pts[0], pts[-1]
    return [[round(a[0] + (b[0]-a[0])*(i+1)/(n+1), 3), round(a[1] + (b[1]-a[1])*(i+1)/(n+1), 3)] for i in range(n)]
'''
RTL2 = """module t(input clk);
    wire [0:0] w_v_fault; wire [0:0] w_v_out;
    qkd_v u_v (.clk(clk), .fault(w_v_fault), .out(w_v_out));
    ot_dp_st #(.W(1)) u_ist_o_f_0 (.clk(clk), .rst_n(r), .d(w_v_fault[0]), .ea(r), .q(a), .eq(b));
    ot_dp_st #(.W(1)) u_bout_o_g (.clk(clk), .rst_n(r), .d(w_v_out[0]), .ea(r), .q(c), .eq(d));
endmodule
"""


def _setup(tmp_path, watch=False):
    rt = tmp_path / "rt" / "tools" / "die_plan"
    rt.mkdir(parents=True)
    (rt / "schema.py").write_text(STUB_SCHEMA); (rt / "check.py").write_text(STUB_CHECK); (rt / "wire_pipe.py").write_text(STUB_WP)
    for m in ("schema", "check", "wire_pipe"):
        sys.modules.pop(m, None)
    rtl = tmp_path / "rtl"; rtl.mkdir(); (rtl / "t_part.sv").write_text(RTL2)
    T = dict(outline_um=[2000.0, 2000.0], hard_cores=[], relay_sites={},
             internal_stations=[dict(conn="bus:o_f", capture="face bus o_f", launch="leaf (R8 bundle mate)",
                                     from_um=[1990.0, 100.0], regs_um=[[1990.0, 100.0]], to_um=[2000.0, 100.0])])
    plan = dict(partitions=[dict(name="p", type="t")], partition_types=dict(t=T),
                ports=[dict(id="P1", src=dict(part="p", bus="o_f")), dict(id="P2", src=dict(part="p", bus="o_g")),
                       dict(id="P3", src=dict(part="p", bus="o_x"))],
                lanes=[dict(id="L1", ports=["P1"], fixed_cycles=2), dict(id="L2", ports=["P2"]),
                       dict(id="L3", ports=["P3"], watch_rows=watch)])
    pf = tmp_path / "plan.json"; pf.write_text(json.dumps(plan))
    return pf, rtl, tmp_path / "rt"


def test_respread_and_newrow_price_stations_from_the_cell_site(tmp_path):
    pf, rtl, rt = _setup(tmp_path)
    out = tmp_path / "o"
    assert SR.main([str(pf), "--rt", str(rt), "--bound-dir", str(rtl), "--types", "^t$", "--out-dir", str(out), "--tag", "x"]) == 0
    rep = json.loads((out / "rep_x.json").read_text())
    rows = {r["bus"]: r for r in rep["types"]["t"]["rows"]}
    assert rows["o_f"]["form"] == "RESPREAD" and rows["o_g"]["form"] == "NEWROW"
    new = json.loads((out / "plan_x.json").read_text())
    st = {r["conn"]: r for r in new["partition_types"]["t"]["internal_stations"]}
    site = rows["o_f"]["site"]
    assert st["bus:o_f"]["from_um"] == site and st["bus:o_f"]["launch"].startswith("cell u_v.")
    assert len(st["bus:o_f"]["regs_um"]) == rows["o_f"]["after"] >= 1
    first = st["bus:o_f"]["regs_um"][0]
    assert abs(first[0] - site[0]) + abs(first[1] - site[1]) <= 405       # station 0 within one hop of the cell
    assert "bus:o_g" in st and st["bus:o_g"]["capture"] == "face bus o_g"
    lanes = {l["id"]: l for l in new["lanes"]}
    assert lanes["L1"]["fixed_cycles"] == 2 + rows["o_f"]["add"]
    assert lanes["L2"]["fixed_cycles"] == rows["o_g"]["add"] >= 1
    assert "fixed_cycles" not in lanes["L3"] or lanes["L3"]["fixed_cycles"] == 0


def test_untouched_lane_latency_change_is_refused(tmp_path):
    pf, rtl, rt = _setup(tmp_path, watch=True)
    out = tmp_path / "o"
    assert SR.main([str(pf), "--rt", str(rt), "--bound-dir", str(rtl), "--types", "^t$", "--out-dir", str(out), "--tag", "x"]) == 2
    rep = json.loads((out / "rep_x.json").read_text())
    assert any("untouched lanes change latency" in b for b in rep["refused"])
    assert not (out / "plan_x.json").exists()


def test_native_newrow_turns_the_receiver_pad_into_stations(tmp_path):
    """--asbuilt: a NEWROW on a native-source bus is priced as the strict bind prices it (fixed == source + destination + soft):
    the old fixed_cycles pad becomes stations (row S on ACE5B3: kv3_pc_v1 o_slg_Q_N_o_ctl fixed 4, no row -> 4 stations, fixed 4)"""
    pf, rtl, rt = _setup(tmp_path)
    (rt / "tools" / "die_plan" / "adv_stn_conflict.py").write_text("def native_scope(ab, tn):\n    return ab.get(tn)\n")
    sys.modules.pop("adv_stn_conflict", None)
    plan = json.loads(pf.read_text())
    plan["lanes"][1]["fixed_cycles"] = 9
    pf.write_text(json.dumps(plan))
    ab = tmp_path / "ab.json"; ab.write_text(json.dumps({"t": ["o_g"]}))
    out = tmp_path / "o"
    assert SR.main([str(pf), "--rt", str(rt), "--bound-dir", str(rtl), "--types", "^t$", "--out-dir", str(out), "--tag", "x",
                    "--asbuilt", str(ab)]) == 0
    rep = json.loads((out / "rep_x.json").read_text())
    rows = {r["bus"]: r for r in rep["types"]["t"]["rows"]}
    assert rows["o_g"].get("native") and rows["o_g"]["after"] == 9 and not rows["o_f"].get("native")
    new = json.loads((out / "plan_x.json").read_text())
    st = {r["conn"]: r for r in new["partition_types"]["t"]["internal_stations"]}
    lanes = {l["id"]: l for l in new["lanes"]}
    assert len(st["bus:o_g"]["regs_um"]) == 9 and lanes["L2"]["fixed_cycles"] == 9      # 0 added cycles, FIXED-SPLIT holds
    assert lanes["L1"]["fixed_cycles"] == 2 + rows["o_f"]["add"]                          # non-native RESPREAD unchanged rule


def test_equal_bus_pads_the_other_frames_of_one_schedule_term(tmp_path):
    """--equal-bus: one RTL schedule parameter over many frames (KV ECTL RESPONSE_LAT over 32 hg frames, bind/kv_regen.py): the
    lanes of the same bus name in an untouched frame take the same cycle delta as a receiver pad (row S2n bind #2 PARAM_REGEN
    'K round trips differ per frame [27, 30]': +3 on the 4 kv3_pc frames' o_slg_Q_N_krsp only)"""
    pf, rtl, rt = _setup(tmp_path)
    plan = json.loads(pf.read_text())
    plan["partitions"].append(dict(name="q", type="u"))
    plan["partition_types"]["u"] = dict(outline_um=[2000.0, 2000.0], hard_cores=[], relay_sites={}, internal_stations=[])
    plan["ports"] += [dict(id="P4", src=dict(part="q", bus="o_g")), dict(id="P5", src=dict(part="q", bus="o_f"))]
    plan["lanes"] += [dict(id="L4", ports=["P4"], fixed_cycles=6), dict(id="L5", ports=["P5"], fixed_cycles=1)]
    pf.write_text(json.dumps(plan))
    out = tmp_path / "o"
    args = [str(pf), "--rt", str(rt), "--bound-dir", str(rtl), "--types", "^t$", "--out-dir", str(out), "--tag", "x"]
    assert SR.main(args + ["--equal-bus", "o_g"]) == 0
    rep = json.loads((out / "rep_x.json").read_text())
    add = {r["bus"]: r["add"] for r in rep["types"]["t"]["rows"]}["o_g"]
    lanes = {l["id"]: l for l in json.loads((out / "plan_x.json").read_text())["lanes"]}
    assert add >= 1 and lanes["L4"]["fixed_cycles"] == 6 + add and lanes["L2"]["fixed_cycles"] == add
    assert lanes["L5"]["fixed_cycles"] == 1                       # o_f is not an equal bus: its other frame is untouched
    assert rep["equal"]["o_g"] == dict(delta=add, padded=["L4"], lanes=2)
    assert "L4" not in rep["lanes"] or rep["lanes"]["L4"]["after"] == 6 + add
    # without the flag the other frame stays as it was (the old behaviour)
    assert SR.main(args) == 0
    lanes = {l["id"]: l for l in json.loads((out / "plan_x.json").read_text())["lanes"]}
    assert lanes["L4"]["fixed_cycles"] == 6


def test_equal_bus_native_lane_takes_destination_stations_not_a_pad(tmp_path):
    """--equal-bus on a native-source lane: fixed == source + destination + soft forbids a pad, so the delta becomes stations on
    the receiver's row of that bus (KV: the hg frame types' i_slg_Q_N_krsp rows), re-seeded along the row's own path"""
    pf, rtl, rt = _setup(tmp_path)
    (rt / "tools" / "die_plan" / "adv_stn_conflict.py").write_text("def native_scope(ab, tn):\n    return ab.get(tn)\n")
    sys.modules.pop("adv_stn_conflict", None)
    plan = json.loads(pf.read_text())
    plan["partitions"] += [dict(name="q", type="u"), dict(name="r", type="h")]
    plan["partition_types"]["u"] = dict(outline_um=[2000.0, 2000.0], hard_cores=[], relay_sites={}, internal_stations=[])
    plan["partition_types"]["h"] = dict(outline_um=[2000.0, 2000.0], hard_cores=[], relay_sites={}, internal_stations=[
        dict(conn="bus:i_g", capture="face bus i_g", from_um=[0.0, 100.0], regs_um=[[100.0, 100.0], [200.0, 100.0]],
             to_um=[900.0, 100.0])])
    plan["ports"].append(dict(id="P4", src=dict(part="q", bus="o_g"), dst=dict(part="r", bus="i_g")))
    plan["lanes"].append(dict(id="L4", ports=["P4"], fixed_cycles=2))
    pf.write_text(json.dumps(plan))
    ab = tmp_path / "ab.json"; ab.write_text(json.dumps({"u": ["o_g"]}))
    out = tmp_path / "o"
    assert SR.main([str(pf), "--rt", str(rt), "--bound-dir", str(rtl), "--types", "^t$", "--out-dir", str(out), "--tag", "x",
                    "--asbuilt", str(ab), "--equal-bus", "o_g"]) == 0
    rep = json.loads((out / "rep_x.json").read_text())
    add = {r["bus"]: r["add"] for r in rep["types"]["t"]["rows"]}["o_g"]
    new = json.loads((out / "plan_x.json").read_text())
    row = new["partition_types"]["h"]["internal_stations"][0]
    lanes = {l["id"]: l for l in new["lanes"]}
    assert len(row["regs_um"]) == 2 + add and lanes["L4"]["fixed_cycles"] == 2 + add
    assert rep["equal_dst"] == [dict(bus="o_g", type="h", dst_bus="i_g", add=add, rows=1, lanes=["L4"])]
    assert not new["partition_types"]["u"]["internal_stations"]          # no source row, no pad-only change
