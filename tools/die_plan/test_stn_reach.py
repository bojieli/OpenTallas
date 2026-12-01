"""TOOLPLACE-BOUNDED 11-29: bounded seat release (station reach projection) and the post-place hop-length check.
    python3 -m pytest -q tools/die_plan/test_stn_reach.py"""
from pathlib import Path

import gen_phys as GP
import stn_reach as SR

HERE = Path(__file__).resolve().parent


def design(core=(0, 0, 3000, 3000)):
    d = SR.Design()
    d.core = core
    return d


def reg(d, i, x, y, mov=False):
    d.add_inst(i, "S", x, y, 0.3, mov)


def wire(d, a, *b):
    d.add_net([(a, "o")] + [(j, "d") for j in b])


def hops(d, moves, pairs):
    p = lambda i: moves.get(i, d.xy(i))
    return [SR.md(p(a), p(b)) for a, b in pairs]


def chain(n, a, b, start=None, **kw):
    """anchor a -> n movable stations (all bunched at `start`, as global placement leaves them) -> anchor b"""
    d = design(**kw)
    reg(d, "a", *a)
    reg(d, "b", *b)
    names = ["s%d" % k for k in range(n)]
    mid = start or ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0)
    for s in names:
        reg(d, s, *mid, mov=True)
    seq = ["a"] + names + ["b"]
    for p, q in zip(seq, seq[1:]):
        wire(d, p, q)
    return d, list(zip(seq, seq[1:]))


def test_bunched_chain_is_spread_to_the_limit():
    d, pairs = chain(4, (10, 10), (1710, 10))               # 1700 um in 5 hops = 340 um each
    assert max(hops(d, {}, pairs)) > 800
    moves, st = SR.project(d, limit=405.0)
    assert st["solved"] and not st["infeasible"]
    assert max(hops(d, moves, pairs)) <= 405.0 * 0.92 + 1e-3


def test_diagonal_chain_uses_manhattan_reach():
    d, pairs = chain(3, (0, 0), (700, 700), start=(0, 0))   # L1 1400 um in 4 hops = 350
    moves, st = SR.project(d, limit=405.0)
    assert not st["infeasible"]
    assert max(hops(d, moves, pairs)) <= 405.0 * 0.92 + 1e-3


def test_feasible_targets_are_left_where_the_tool_put_them():
    d = design()
    reg(d, "a", 0, 0)
    reg(d, "b", 600, 0)
    reg(d, "s", 310, 40, mov=True)
    wire(d, "a", "s")
    wire(d, "s", "b")
    moves, _ = SR.project(d, limit=405.0, spread_util=0)
    assert SR.md(moves["s"], (310, 40)) < 1.0


def test_infeasible_chain_reports_extra_stages_and_spreads_the_excess():
    d, pairs = chain(2, (0, 0), (2000, 0), start=(100, 0))  # 2000 um, 3 hops present, 5 needed at 405
    moves, st = SR.project(d, limit=405.0, spread_util=0)
    assert len(st["infeasible"]) == 1
    r = st["infeasible"][0]
    assert {r["a"], r["b"]} == {"a", "b"} and r["hops"] == 3 and r["hops_needed"] == 5 and r["extra_stages"] == 2
    h = hops(d, moves, pairs)
    assert max(h) - min(h) < 2.0 and abs(sum(h) - 2000) < 2.0          # evenly, never silently piled on one hop


def test_fanout_tree_and_an_infeasible_branch_widens_only_its_path():
    d = design()
    reg(d, "root", 0, 1000)
    reg(d, "t", 5, 1000, mov=True)                          # trunk station
    reg(d, "far", 700, 1000)                                # feasible leaf through branch p
    reg(d, "up", 350, 1700)                                 # feasible leaf through branch q
    reg(d, "p", 10, 1000, mov=True)
    reg(d, "q", 10, 1000, mov=True)
    wire(d, "root", "t")
    wire(d, "t", "p", "q")
    wire(d, "p", "far")
    wire(d, "q", "up")
    pairs = [("root", "t"), ("t", "p"), ("t", "q"), ("p", "far"), ("q", "up")]
    moves, st = SR.project(d, limit=405.0, spread_util=0)
    assert not st["infeasible"], st
    assert max(hops(d, moves, pairs)) <= 405.0 * 0.92 + 1e-3
    reg(d, "z", 2900, 1000)                                 # a second load of branch p, 2900 um from the root
    d2 = design()
    for i, r in d.inst.items():
        d2.add_inst(i, "S", r["x"], r["y"], 0.3, r["mov"])
    wire(d2, "root", "t")
    wire(d2, "t", "p", "q")
    wire(d2, "p", "far", "z")
    wire(d2, "q", "up")
    moves, st = SR.project(d2, limit=405.0, spread_util=0)
    assert st["infeasible"] and any(r["b"] == "z" or r["a"] == "z" for r in st["infeasible"])
    assert max(hops(d2, moves, [("t", "q"), ("q", "up")])) <= 580.0       # the side branch stays within one cycle's reach


def test_logic_between_stations_shortens_the_wire_budget_and_is_reseated():
    d = design()
    reg(d, "a", 0, 0)
    reg(d, "b", 1000, 0)
    reg(d, "s0", 500, 0, mov=True)
    reg(d, "s1", 500, 0, mov=True)
    d.add_inst("g", "L", 500, 300, 0.2)                     # a gate between s0 and s1, left far off the line
    wire(d, "a", "s0")
    wire(d, "s0", "g")
    wire(d, "g", "s1")
    wire(d, "s1", "b")
    moves, st = SR.project(d, limit=405.0, spread_util=0, level_um=30.0)
    assert not st["infeasible"]
    assert SR.md(moves["s0"], moves["s1"]) <= 405.0 * 0.92 - 30.0 + 1e-3
    g = moves.get("g", d.xy("g"))
    assert SR.md(moves["s0"], g) + SR.md(g, moves["s1"]) <= 405.0


def test_obstacle_distance_goes_around():
    r = [(200.0, -500.0, 300.0, 100.0)]
    assert SR.od((0, 0), (500, 0), r) == 500 + 2 * 100
    assert SR.od((0, 200), (500, 200), r) == 500
    assert SR.od((0, 0), (500, 200), r) == 700              # a monotone path over the top exists


def test_station_never_left_inside_a_macro_and_every_hop_goes_around_it():
    d = design()
    d.blk = [(400.0, 0.0, 700.0, 700.0)]                    # hard core across the straight line
    reg(d, "a", 100, 600)
    reg(d, "b", 1000, 600)
    for s in ("s0", "s1", "s2"):
        reg(d, s, 550, 600, mov=True)
    seq = ["a", "s0", "s1", "s2", "b"]
    for p, q in zip(seq, seq[1:]):
        wire(d, p, q)
    moves, st = SR.project(d, limit=405.0, spread_util=0)
    for s in ("s0", "s1", "s2"):
        assert not SR.inside(moves[s], d.blk[0]), (s, moves[s])
    p = lambda i: moves.get(i, d.xy(i))
    assert max(SR.od(p(x), p(y), d.blk) for x, y in zip(seq, seq[1:])) <= 405.0
    assert st["pinned_at_obstacle"] > 0


def test_spread_moves_stations_apart_without_breaking_a_hop():
    d = design()
    reg(d, "a", 0, 100)
    reg(d, "b", 700, 100)
    n = 200
    for k in range(n):
        reg(d, "s%d" % k, 5, 100, mov=True)
        wire(d, "a", "s%d" % k)
        wire(d, "s%d" % k, "b")
    moves, st = SR.project(d, limit=405.0)
    assert st["spread_moves"] > 0
    pairs = [("a", "s%d" % k) for k in range(n)] + [("s%d" % k, "b") for k in range(n)]
    assert max(hops(d, moves, pairs)) <= 405.0


def test_check_counts_station_and_all_hops_and_round_trips_the_dump():
    dump = ["CORE\t0\t0\t3000\t3000", "I\t0\tS\t0\t0\t0.3\t0\ta", "I\t1\tS\t900\t0\t0.3\t1\ts",
            "I\t2\tR\t450\t0\t0.1\t0\tbuf", "I\t3\tS\t1000\t0\t0.3\t0\tb", "P\tp0\t2000\t0\tout",
            "N\t0:o\t2:d", "N\t2:o\t1:d", "N\t1:o\t3:d", "N\t3:o\tp0:d"]
    c = SR.check(SR.parse(dump), limit=405.0, hard=580.0)
    assert c["stations"] == 1
    assert c["station"]["hops"] == 2 and c["station"]["max_um"] == 900.0 and c["station"]["over_hard"] == 1
    assert c["all"]["over_limit"] == 2 and c["all"]["over_hard"] == 2
    assert "WARN" in SR.line("X", c)


def test_generator_wiring_is_opt_in(tmp_path):
    assert not any("BOUND" in l for l in GP.toolplace_lines({"OT_TOOLPLACE": "1"}))
    assert not any("BOUND" in l for l in GP.toolplace_lines({"OT_TOOLPLACE_BOUND_UM": "405"}))
    out = GP.toolplace_lines({"OT_TOOLPLACE": "1", "OT_TOOLPLACE_BOUND_UM": "405"})
    assert "export OT_TOOLPLACE_UNSEAT = 1" in out and "export OT_TOOLPLACE_BOUND_UM = 405" in out
    (tmp_path / "pre.tcl").write_text("# gate\n")
    (tmp_path / "config.mk").write_text("export PRE_RESIZE_TCL = /work/pre.tcl\n" + "\n".join(out) + "\n")
    assert GP.install_stn_reach(tmp_path)
    assert (tmp_path / "pre.tcl").read_text().rstrip().endswith("ot_stn_reach resize")
    mk = (tmp_path / "config.mk").read_text()
    assert "export POST_DETAIL_PLACE_TCL = /work/post_dpl_stnreach_chain.tcl" in mk
    assert "ot_stn_reach dpl" in (tmp_path / "stn_reach_dpl.tcl").read_text()
    assert (tmp_path / "stn_reach.py").is_file() and (tmp_path / "stn_reach.tcl").is_file()


def test_generator_check_only_without_the_bound_and_nothing_without_toolplace(tmp_path):
    (tmp_path / "config.mk").write_text("export X = 1\n")
    assert not GP.install_stn_reach(tmp_path)
    (tmp_path / "config.mk").write_text("export OT_TOOLPLACE = 1\n")
    assert GP.install_stn_reach(tmp_path)
    mk = (tmp_path / "config.mk").read_text()
    assert "POST_DETAIL_PLACE_TCL" in mk and "PRE_RESIZE_TCL" not in mk
    src = (HERE / "gen_phys.py").read_text()
    assert src.index("install_stage_balance(kd)   #") < src.index("install_stn_reach(kd)   #")
