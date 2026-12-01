"""KV-LANDREACH 11-29: cutroute_stage.py (PVCUT-FWD-STAGE / PVCUT-RCV-STAGE / EFAULT in-leg) unit tests + a core8n replay.

Unit: route() goes round a blocked core and never through it; ST parses u_bout .d; drivers() takes only the bind's
w_<inst>_<pin> output naming (a reader of the same net is never its driver: the 11-29 shadow bug); cell_site prefers the
pin seats; rowb_measure.sinks_of credits register stages (ot_dp_dly_keep D, ot_dp_st) and stops at hard cores / u_bout.
Replay (skipped unless OT_CUTROUTE_CORE8N=<pub tree> and OT_CUTROUTE_RT=<rt>): kv3_pv L2607 2->4, L2609 2->5, no refusal,
no untouched lane moves."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cutroute_stage as CR  # noqa: E402
import rowb_measure as RB  # noqa: E402


def test_route_detours_round_core():
    core = [[40.0, 0.0, 60.0, 80.0]]
    pts = CR.route(100.0, 100.0, core, [10.0, 10.0], [90.0, 10.0], 4.0, 1.0)
    assert pts is not None
    for x, y in pts:
        assert not (40.0 - 1.0 < x < 60.0 + 1.0 and 0.0 - 1.0 < y < 80.0 + 1.0)
    L = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(pts, pts[1:]))
    assert L >= 80.0 + 2 * (81.0 - 10.0)  # up past the core top + halo (y >= 81) and back down


def test_route_none_when_walled():
    wall = [[40.0, -10.0, 60.0, 110.0]]
    assert CR.route(100.0, 100.0, wall, [10.0, 50.0], [90.0, 50.0], 4.0, 1.0) is None


BOUND = """
    ot_dp_st #(.W(8)) u_bout_o_x_p (.clk(clk), .rst_n(rst_n), .d(i_x_q[7:0]), .ea(i_x_eq), .q(o_x_p[7:0]), .eq(o_x_p[8]));
    qkd_pv16_vport_b #(.DQ(15)) u_vport_W (
        .ck(clk),
        .in0_d(i_y_q[7:0]),
        .out_v_lo(w_vport_W_out_v_lo)
    );
    ot_dp_st #(.W(8)) u_bout_o_v_p (.clk(clk), .rst_n(rst_n), .d(w_vport_W_out_v_lo[7:0]), .ea(rst_n), .q(o_v_p[7:0]), .eq(o_v_p[8]));
    ot_dp_dly_keep #(.W(1), .D(5)) u_pd5_r (.clk(clk), .d(i_r_p_q[0]), .q(pd5_r));
    kv3_core u_core0 (.clk(clk), .a(pd5_r), .b(i_r_p_q[1]));
"""


def test_core_route_tries_other_sides():
    """reader core R; a blocker core buries the point of R's box nearest the window (its W side), so the near approach has no
    route (rev 1: 'rcv no route to core'); core_route enters round the blocker from the N or S side instead"""
    R = [100.0, 40.0, 140.0, 160.0]
    blk = [60.0, 60.0, 98.0, 140.0]
    fr = [40.0, 100.0]
    assert CR.route(300.0, 200.0, [R, blk], fr, [87.04, 100.0], 8.64, 4.32) is None     # the rev 1 target
    pts, to = CR.core_route(300.0, 200.0, [R, blk], fr, R, 8.64, 4.32)
    assert pts is not None and (to[1] <= R[1] or to[1] >= R[3])
    pts2, to2 = CR.core_route(300.0, 200.0, [R], fr, R, 8.64, 4.32)                      # free near side: unchanged
    assert pts2 is not None and to2 == [87.04, 100.0]


def test_core_route_none_when_walled_in():
    R = [100.0, 40.0, 140.0, 160.0]
    box = [[20.0, 0.0, 30.0, 200.0], [50.0, 0.0, 60.0, 200.0]]                        # fr in a full-height slot
    pts, _ = CR.core_route(300.0, 200.0, [R] + box, [40.0, 100.0], R, 8.64, 4.32)
    assert pts is None


def test_st_parses_bout_d():
    got = {m.group(2): m.group(3) for m in CR.ST.finditer(BOUND)}
    assert set(got) == {"o_x_p", "o_v_p"}
    assert "i_x_q" in got["o_x_p"]


def test_drivers_bind_naming_only():
    d = CR.drivers(BOUND)
    assert d == {"w_vport_W_out_v_lo": ("u_vport_W", "out_v_lo")}      # u_bout_o_v_p reads it: never a driver


def test_cell_site_prefers_pin_seats():
    rs = {"u_vport_W.rst_q": [100.0, 100.0], "u_vport_W.out_v_lo[0]": [10.0, 20.0], "u_vport_W.out_v_lo[1]": [30.0, 40.0]}
    xy, how = CR.cell_site(rs, "u_vport_W", "out_v_lo")
    assert xy == [20.0, 30.0] and how.startswith("u_vport_W.out_v_lo")
    xy, how = CR.cell_site({"u_vport_W.rst_q": [100.0, 100.0]}, "u_vport_W", "out_v_lo")
    assert xy == [100.0, 100.0] and how == "u_vport_W.* x1"           # proxy seat, reported as such
    assert CR.cell_site({}, "u_vport_W", "out_v_lo") == (None, None)


def test_sinks_credit_registers():
    rd = RB.netlist(BOUND)
    sk = RB.sinks_of(rd, "i_r_p_q", {"u_core0"}, {})
    assert sk == {("core", "u_core0"): 0}                    # bit 1 reaches the core bare: the least-registered path wins
    rd2 = RB.netlist(BOUND.replace(".b(i_r_p_q[1])", ".b(1'b0)"))
    assert RB.sinks_of(rd2, "i_r_p_q", {"u_core0"}, {}) == {("core", "u_core0"): 5}


@pytest.mark.skipif(not (os.environ.get("OT_CUTROUTE_CORE8N") and os.environ.get("OT_CUTROUTE_RT")),
                    reason="core8n replay needs OT_CUTROUTE_CORE8N=<pub tree> OT_CUTROUTE_RT=<rt>")
def test_core8n_kv3_pv_replay(tmp_path):
    pub = Path(os.environ["OT_CUTROUTE_CORE8N"])
    plan = pub / "physical/die_plan/qwen_kvsys/plan_of_record/plan_a5t9_g6v6r3_c2100f_core8n_1127.json"
    rtl = Path(str(pub) + "_postbind_1128200824") / "_postbind/out/rtl"
    r = subprocess.run([sys.executable, str(HERE / "cutroute_stage.py"), str(plan), "--rt", os.environ["OT_CUTROUTE_RT"],
                        "--bound-dir", str(rtl), "--types", "^kv3_pv$", "--out-dir", str(tmp_path), "--tag", "t"],
                       cwd=pub, env=dict(os.environ, OT_REPO_ROOT=str(pub)), capture_output=True, text=True, timeout=3000)
    assert r.returncode == 0, r.stdout + r.stderr
    rep = json.loads((tmp_path / "rep_t.json").read_text())
    assert rep["refused"] == []
    assert rep["lanes"]["L2607"] == {"before": 2, "after": 4}
    assert rep["lanes"]["L2609"] == {"before": 2, "after": 5}


@pytest.mark.skipif(not (os.environ.get("OT_CUTROUTE_CORE8N") and os.environ.get("OT_CUTROUTE_RT")),
                    reason="core8n replay needs OT_CUTROUTE_CORE8N=<pub tree> OT_CUTROUTE_RT=<rt>")
def test_core8n_fwd_and_rcv_in_one_run_add(tmp_path):
    """LANE-SIDE-SUM 11-29 (ACE5B PRE ISTCYC/ISTPRICE on L2610 / L2659 / L2690 / L2825): a lane priced with a forward row on its
    source piece and a receiver row on its destination piece IN ONE RUN gets fixed_cycles += source + destination stations,
    whatever order the types are walked in (kv3_pv sorts before kv3_pve)"""
    pub = Path(os.environ["OT_CUTROUTE_CORE8N"])
    plan = pub / "physical/die_plan/qwen_kvsys/plan_of_record/plan_a5t9_g6v6r3_c2100f_core8n_1127.json"
    rtl = Path(str(pub) + "_postbind_1128200824") / "_postbind/out/rtl"
    r = subprocess.run([sys.executable, str(HERE / "cutroute_stage.py"), str(plan), "--rt", os.environ["OT_CUTROUTE_RT"],
                        "--bound-dir", str(rtl), "--types", "^kv3_pve?$", "--cell-launch", "--rcv-legs", "--out-dir", str(tmp_path), "--tag", "s"],
                       cwd=pub, env=dict(os.environ, OT_REPO_ROOT=str(pub)), capture_output=True, text=True, timeout=3000)
    assert r.returncode == 0, r.stdout + r.stderr
    old, new = json.loads(plan.read_text()), json.loads((tmp_path / "plan_s.json").read_text())
    parts = {p["name"]: p["type"] for p in new["partitions"]}
    ol = {l["id"]: int(l.get("fixed_cycles", 0)) for l in old["lanes"]}
    both = 0
    for l in new["lanes"]:
        d = int(l.get("fixed_cycles", 0)) - ol[l["id"]]
        if not d:
            continue
        port = next(p for p in new["ports"] if p["id"] in l["ports"])
        side = []
        for end in ("src", "dst"):
            T = new["partition_types"][parts[port[end]["part"]]]
            side.append(sum(len(e.get("regs_um") or []) for e in T.get("internal_stations") or []
                            if e.get("conn") == "bus:" + port[end]["bus"] and str(e.get("note", "")).startswith("KV-LANDREACH")))
        both += all(side)
        assert d == sum(side), (l["id"], d, side)
    assert both >= 1                          # the pair has lanes with stations on both pieces (L2610 on core8n)
