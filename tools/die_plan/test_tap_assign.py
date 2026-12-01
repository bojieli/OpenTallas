"""tests for tap_assign.py (T3 placement-driven tap assignment, TOOL-TAPASSIGN 11-28; latency balance + acceptance gate 11-29).
pytest, or without it:  python3 -I tools/die_plan/test_tap_assign.py   (unittest runner at the end of the file)."""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tap_assign as ta


def dump(die=(0, 0, 1000, 1000), macros=(), taps=None, sinks=(), pairs=()):
    return dict(die=die, macros=list(macros), taps=dict(taps or {"clk": (500.0, 500.0)}), sinks=list(sinks), pairs=list(pairs))


def blob(n, cx, cy, r, net="clk", seed=1, prefix="f"):
    rnd = random.Random(seed)
    return [(f"{prefix}{i}", cx + rnd.uniform(-r, r), cy + rnd.uniform(-r, r), net) for i in range(n)]


def write(tmp, d, stage="hook"):
    lines = ([f"X\tstage\t{stage}"] if stage else []) + ["D\t%s\t%s\t%s\t%s" % d["die"]]
    lines += [f"M\t{n}\tROM\t{b[0]}\t{b[1]}\t{b[2]}\t{b[3]}" for n, b in d["macros"]]
    lines += [f"T\t{n}\t{x}\t{y}" for n, (x, y) in d["taps"].items()]
    lines += [f"S\t{i}\tDFFHQNx1_ASAP7_75t_R\t{x}\t{y}\t{net}" for i, x, y, net in d["sinks"]]
    lines += [f"P\t{a}\t{b}" for a, b in d["pairs"]]
    p = tmp / "d.tsv"
    p.write_text("\n".join(lines) + "\n")
    return p


def test_hot_tap_split_under_cap_and_span():
    d = dump(sinks=blob(3000, 300, 300, 100))
    rep, cands, b, _ = ta.run(d, pitch=100, target=1000, cap=1500, span=300)
    assert rep["A"]["max_load"] == 3000 and rep["A"]["over_cap"] == ["clk"]
    assert rep["B"]["max_load"] <= 1000 and not rep["B"]["over_cap"] and not rep["B"]["over_span"]
    assert rep["verdict"] == "PASS" and rep["B"]["unassigned_sinks"] == 0
    assert rep["B"]["taps_loaded"] >= 3
    assert rep["grid"]["existing_unused"] == ["clk"] or "clk" not in rep["grid"]["existing_unused"]


def test_span_splits_sparse_line_under_target():
    sinks = [(f"f{i}", 50.0 + i * 9.0, 500.0, "clk") for i in range(100)]      # 891 um long, 100 sinks
    rep, _, _, _ = ta.run(dump(sinks=sinks), pitch=100, target=1000, span=300)
    assert rep["B"]["max_box_wh"] <= 300 and rep["B"]["taps_loaded"] >= 3
    assert rep["A"]["over_span"] == ["clk"]


def test_short_pair_kept_on_one_tap():
    # two blobs touching at x = 500; pairs straddle the bisection line at < 60 um
    sinks = blob(800, 400, 500, 90, seed=2, prefix="a") + blob(800, 600, 500, 90, seed=3, prefix="b")
    pos = {s[0]: s for s in sinks}
    near = sorted((abs(pos[f"a{i}"][1] - pos[f"b{j}"][1]) + abs(pos[f"a{i}"][2] - pos[f"b{j}"][2]), f"a{i}", f"b{j}")
                  for i in range(0, 800, 7) for j in range(0, 800, 7))
    pairs = [(a, b) for dd, a, b in near if dd < 40][:40]
    assert pairs
    d = dump(sinks=sinks, pairs=pairs)
    rep, _, _, _ = ta.run(d, method="nearest", pitch=100, target=1000, pair_um=60)
    assert rep["B"]["cross_tap_short_pairs"] == 0
    off, _, _, _ = ta.run(d, method="nearest", pitch=100, target=1000, pair_um=0, pair_rounds=0)
    assert off["B"]["cross_tap_short_pairs"] > 0          # without atoms the cut does split them


def test_candidates_clear_of_macros_and_die_edge():
    mac = [("u_rom", (200.0, 200.0, 800.0, 800.0))]
    cands = ta.candidate_grid((0, 0, 1000, 1000), mac, {}, 100)
    assert cands
    c = ta.CLEAR_UM
    for n, x, y, ex in cands:
        assert not (200 - c < x < 800 + c and 200 - c < y < 800 + c), (n, x, y)        # explicit geometry, not ta.blocked
        assert c <= x <= 1000 - c and c <= y <= 1000 - c
    xy = [(x, y) for _, x, y, _ in cands]
    for i, a in enumerate(xy):
        for b in xy[i + 1:]:
            assert not (abs(a[0] - b[0]) < ta.CLEAR_UM and abs(a[1] - b[1]) < ta.CLEAR_UM)


def test_existing_tap_on_macro_reported():
    d = dump(macros=[("u_rom", (400.0, 400.0, 600.0, 600.0))], sinks=blob(50, 100, 100, 20))
    rep, _, _, _ = ta.run(d, pitch=100)
    assert rep["grid"]["existing_on_macro"] == ["clk"]


def test_hole_is_unassigned_and_fails(tmp_path):
    # the whole die is a macro except a corner of sinks; no legal candidate within reach
    d = dump(die=(0, 0, 400, 400), macros=[("u_m", (0.0, 0.0, 400.0, 400.0))], taps={}, sinks=blob(200, 200, 200, 20))
    p = write(tmp_path, d)
    assert ta.main(["report", str(p), "--pitch", "100", "--json", str(tmp_path / "r.json")]) == ta.EXIT_ACCEPT_FAIL == 3
    r = json.loads((tmp_path / "r.json").read_text())
    # the only port (default clk at 500,500) is out of reach: the fallback places them (complete assignment) but the verdict fails
    assert r["verdict"] == "FAIL" and r["B"]["fallback_sinks"] == 200 and r["B"]["unassigned_sinks"] == 0


def test_arm_a_as_built_from_split_dump(tmp_path):
    sinks = blob(100, 200, 200, 30, net="clk", prefix="a") + blob(1700, 700, 700, 30, net="clk_t1", prefix="b")
    d = dump(taps={"clk": (200.0, 200.0), "clk_t1": (700.0, 700.0)}, sinks=sinks)
    p = write(tmp_path, d)
    rc = ta.main(["report", str(p), "--pitch", "100", "--json", str(tmp_path / "r.json"), "--assign", str(tmp_path / "a.tsv"),
                  "--grid", str(tmp_path / "g.json")])
    r = json.loads((tmp_path / "r.json").read_text())
    assert r["arm_a_basis"].startswith("as-built")
    assert r["A"]["max_load"] == 1700 and r["A"]["over_cap"] == ["clk_t1"]
    assert rc == 0 and r["B"]["max_load"] <= 1000
    rows = [ln.split("\t") for ln in (tmp_path / "a.tsv").read_text().splitlines()]
    assert len(rows) == 1800
    g = json.loads((tmp_path / "g.json").read_text())
    assert {c["name"] for c in g if c["existing"]} == {"clk", "clk_t1"}


def test_arm_a_nearest_model_when_unsplit():
    sinks = [("a", 10.0, 10.0, "clk"), ("b", 990.0, 990.0, "clk")]
    d = dump(taps={"clk": (0.0, 0.0), "clk_t1": (1000.0, 1000.0)}, sinks=sinks)
    tap, basis = ta.arm_a(d)
    assert tap == ["clk", "clk_t1"] and basis.startswith("nearest")


def test_atom_cap_bounds_atoms():
    sinks = [(f"f{i}", 100.0 + i * 0.5, 100.0, "clk") for i in range(200)]
    pairs = [(f"f{i}", f"f{i + 1}") for i in range(199)]
    atoms = ta.atoms_of(sinks, pairs, 60, 64)
    assert max(len(a) for a in atoms) <= 64 and sum(len(a) for a in atoms) == 200


def test_share_used_candidate_when_no_free_one():
    # one candidate only (no grid room): two small far-apart-enough parts must share it within cap/span
    d = dump(die=(0, 0, 120, 120), taps={"clk": (60.0, 60.0)},
             sinks=blob(300, 40, 60, 10, seed=5, prefix="a") + blob(300, 80, 60, 10, seed=6, prefix="b"))
    rep, _, _, _ = ta.run(d, pitch=1000, target=400, cap=1500, span=300)
    assert rep["B"]["taps_loaded"] == 1 and rep["B"]["max_load"] == 600 and rep["verdict"] == "PASS"


def test_refuses_empty_dump(tmp_path):
    p = tmp_path / "e.tsv"
    p.write_text("T\tclk\t1\t1\n")
    assert ta.main(["report", str(p)]) == 4


def test_legalize_moves_off_taken_site_and_macro_halo():
    die, c = (0, 0, 1000, 1000), ta.CLEAR_UM
    x, y = ta.legalize(500.0, 500.0, die, [], c, [(501.0, 500.0)], 100)
    assert not (abs(x - 501.0) < c and abs(y - 500.0) < c)
    x, y = ta.legalize(305.0, 500.0, die, [(300.0, 0.0, 400.0, 1000.0)], c, [], 100)
    assert x <= 300 - c or x >= 400 + c
    assert ta.legalize(500.0, 500.0, die, [(0.0, 0.0, 1000.0, 1000.0)], c, [], 50) is None


def test_channel_cell_offers_candidate_and_holes_fill():
    # macro covers all but a 30 um channel at x 470..500 inside one 200 um cell; the cell still offers a site in the channel
    mac = [("u_a", (400.0, 0.0, 470.0, 1000.0)), ("u_b", (500.0, 0.0, 600.0, 1000.0))]
    cands = ta.candidate_grid((0, 0, 1000, 1000), mac, {}, 200)
    assert any(470 + ta.CLEAR_UM <= x <= 500 - ta.CLEAR_UM for _, x, _, _ in cands)
    # sinks far from any candidate with a tiny reach: unassigned, hole_sites proposed; --fill-holes assigns them
    d = dump(die=(0, 0, 1000, 1000), taps={}, sinks=blob(300, 900, 900, 15))
    rep, _, _, _ = ta.run(d, method="nearest", pitch=2000, reach=40)
    assert rep["verdict"] == "FAIL" and rep["grid"]["hole_sites"]
    rep2, _, _, _ = ta.run(d, method="nearest", pitch=2000, reach=40, fill_holes=True)
    assert rep2["verdict"] == "PASS" and rep2["grid"]["filled"] and rep2["B"]["unassigned_sinks"] == 0


def test_share_respects_reach():
    d = dump(die=(0, 0, 1000, 1000), taps={"clk": (50.0, 50.0)}, sinks=blob(100, 900, 900, 10))
    rep, _, _, _ = ta.run(d, pitch=5000, reach=100)
    assert rep["B"]["fallback_sinks"] == 100 and rep["verdict"] == "FAIL"   # the only tap is ~1700 um away: only the counted fallback
    rep, _, _, _ = ta.run(d, pitch=5000, reach=2000)
    assert rep["B"]["fallback_sinks"] == 0 and rep["verdict"] == "PASS"


def test_atom_box_capped():
    sinks = [(f"f{i}", 100.0 + i * 20.0, 100.0, "clk") for i in range(40)]        # a 780 um chain of 20 um pairs
    pairs = [(f"f{i}", f"f{i + 1}") for i in range(39)]
    atoms = ta.atoms_of(sinks, pairs, 60, 64, 100)
    assert all(ta.box_wh([(sinks[i][1], sinks[i][2]) for i in a]) <= 100 for a in atoms) and len(atoms) >= 7
    rep, _, _, _ = ta.run(ta_dump(sinks, pairs), pitch=100, span=300)
    assert rep["verdict"] == "PASS"


def ta_dump(sinks, pairs):
    return dump(sinks=sinks, pairs=pairs)


def test_span_bounds_admission():
    sinks = [(f"f{i}", 300.0 + i * 4.0, 500.0, "clk") for i in range(100)]          # 396 um line, one tap at its middle
    d = dump(taps={"clk": (500.0, 500.0)}, sinks=sinks)
    rep, _, _, _ = ta.run(d, pitch=5000, target=1000, span=300, reach=250, min_sinks=0)
    assert 0 < rep["B"]["fallback_sinks"] < 100 and rep["verdict"] == "FAIL"     # span refused them; only the fallback took them


def test_cell_candidate_stays_in_its_cell():
    # cell 0 (x < 200) is all macro: it offers nothing; cell 1 offers its own centre, not a point pulled from cell 0
    cands = ta.candidate_grid((0, 0, 400, 200), [("u_m", (0.0, 0.0, 200.0, 200.0))], {}, 200)
    assert [(x, y) for _, x, y, _ in cands] == [(300.0, 100.0)]


def test_groups_whole_and_fixed_group_kept():
    sinks = blob(200, 200, 200, 60, prefix="g") + blob(600, 800, 800, 60, prefix="x")
    d = dump(taps={"clk": (200.0, 200.0), "clk_t1": (800.0, 800.0), "clk_t2": (800.0, 200.0)}, sinks=sinks)
    d["groups"] = {f"g{i}": "u_st0" for i in range(200)}
    d["fixed"] = {"u_st0": "clk_t2"}                         # plan pin 600 um from the group: kept, never moved
    rep, _, b, _ = ta.run(d, pitch=0, target=1000, reach=200, atom_max=8, min_sinks=0)
    assert {b[i] for i in range(200)} == {"clk_t2"}
    assert rep["groups"] == 1 and rep["fixed_groups"] == 1
    d["fixed"] = {}
    rep, _, b, _ = ta.run(d, pitch=0, target=1000, reach=200, atom_max=8)
    assert len({b[i] for i in range(200)}) == 1               # whole although atom_max is 8


def test_pitch_zero_offers_existing_ports_only():
    cands = ta.candidate_grid((0, 0, 1000, 1000), [], {"clk": (1.0, 1.0), "clk_t1": (9.0, 9.0)}, 0)
    assert [c[0] for c in cands] == ["clk", "clk_t1"] and all(c[3] for c in cands)


APPLY = Path(__file__).with_name("tap_assign_apply.tcl")
MOCK = r'''
namespace eval ord {}
proc ord::get_db_block {} {return blk}
proc blk {m args} {switch $m {findInst {set n [lindex $args 0]; if {[info exists ::IN($n)]} {return $n}; return NULL}}}
proc netp {name m args} {switch $m {getName {return $name}}}
foreach n {n_clk n_clk_t1 n_d} {interp alias {} $n {} netp $n}
proc itp {id m args} {switch $m {isInputSignal {return 1} getNet {return $::NET($id)} disconnect {set ::NET($id) NULL} connect {set ::NET($id) [lindex $args 0]}}}
proc instp {name m args} {switch $m {getITerms {return $::ITS($name)}}}
proc mkinst {name clknet} {
  set ::IN($name) 1; interp alias {} $name {} instp $name
  set ::NET(${name}_d) n_d; interp alias {} ${name}_d {} itp ${name}_d
  set ::NET(${name}_ck) $clknet; interp alias {} ${name}_ck {} itp ${name}_ck
  set ::ITS($name) [list ${name}_d ${name}_ck]
}
mkinst a n_clk; mkinst b n_clk; mkinst c n_clk_t1
source @APPLY@
set f [open @ASSIGN@ w]; puts $f "a\tclk_t1\nb\tclk\nc\tclk\nzz\tclk_t1"; close $f
set r [::ot_tap_assign::apply @ASSIGN@ [list [list clk n_clk 0 0] [list clk_t1 n_clk_t1 0 0]]]
puts "R $r A $::NET(a_ck) B $::NET(b_ck) C $::NET(c_ck) AD $::NET(a_d)"
set f [open @ASSIGN@ w]; puts $f "a\tclk_t9"; close $f
puts "U [::ot_tap_assign::apply @ASSIGN@ [list [list clk n_clk 0 0] [list clk_t1 n_clk_t1 0 0]]]"
'''


def test_apply_moves_clock_pins_only(tmp_path):
    import shutil
    import subprocess
    import pytest
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    t = tmp_path / "m.tcl"
    t.write_text(MOCK.replace("@APPLY@", str(APPLY)).replace("@ASSIGN@", str(tmp_path / "a.tsv")))
    out = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True).stdout
    assert "R 2 1 0 A n_clk_t1 B n_clk C n_clk AD n_d" in out      # a, c moved; b unchanged; zz missing; data pin untouched
    assert "U 0 0 1" in out                                         # a tap that is not a port: counted unknown, nothing moved


def test_install_tap_assign_opt_in(tmp_path):
    import pytest
    import gen_phys
    kd = tmp_path / "kit"
    kd.mkdir()
    (kd / "config.mk").write_text("export A = 1\n")
    assert gen_phys.install_tap_assign(kd, env={}) is False
    assert (kd / "config.mk").read_text() == "export A = 1\n" and not (kd / "tap_assign.py").exists()
    assert gen_phys.install_tap_assign(kd, env={"OT_TAP_ASSIGN": "apply", "OT_TAP_ASSIGN_CAP": "1500"}) is True
    mk = (kd / "config.mk").read_text()
    assert "export OT_TAP_ASSIGN = apply" in mk and "export OT_TAP_ASSIGN_CAP = 1500" in mk
    assert (kd / "tap_assign.py").is_file() and (kd / "tap_assign_apply.tcl").is_file()
    with pytest.raises(SystemExit):
        gen_phys.install_tap_assign(kd, env={"OT_TAP_ASSIGN": "move"})
    with pytest.raises(SystemExit):
        gen_phys.install_tap_assign(kd, env={"OT_TAP_ASSIGN": "report", "OT_TAP_ASSIGN_CAP": "1500; rm"})


def test_clock_taps_hook_wired_and_staged():
    import gen_phys
    src = Path(__file__).with_name("clock_taps.tcl").read_text()
    i = src.index("::ot_tap_assign::run $ct_taps $ct_port")
    assert i < src.index("# COORD 10-23: size taps by SINK COUNT.")                 # before the cap pass
    assert src.index("lassign [ct_follow] ct_fn ct_fmoved") < i                    # after the cohort / follower pass
    assert "tap_assign_apply.tcl" in gen_phys.hook_closure(("clock_taps.tcl",))


def test_pair_majority_moves_atom_to_partners_tap():
    # x0 sits nearest clk_t1 but all its pair partners (beyond pair_um) are on clk: refinement moves it to clk
    sinks = [("x0", 160.0, 100.0, "clk")] + [(f"p{i}", 100.0 + i, 100.0, "clk") for i in range(5)]
    pairs = [("x0", f"p{i}") for i in range(5)]
    d = dump(taps={"clk": (100.0, 100.0), "clk_t1": (170.0, 100.0)}, sinks=sinks, pairs=pairs)
    on, _, b, _ = ta.run(d, method="nearest", pitch=0, pair_um=10, min_sinks=0)
    assert b[0] == "clk" and on["B"]["pair_moves"] == 1
    off, _, b, _ = ta.run(d, method="nearest", pitch=0, pair_um=10, min_sinks=0, pair_rounds=0)
    assert b[0] == "clk_t1"


def test_new_candidate_penalty_prefers_ports():
    d = dump(taps={"clk": (205.0, 100.0)}, sinks=blob(50, 150, 100, 2))        # cand_0 at (100,100): 50 um vs the port 55 um
    rep, _, b, _ = ta.run(d, pitch=200, min_sinks=0)
    assert set(b) == {"clk"}
    rep, _, b, _ = ta.run(d, pitch=200, min_sinks=0, new_penalty=0)
    assert set(b) != {"clk"}


def test_min_sinks_merge_and_rollback():
    big = blob(300, 100, 100, 20, prefix="a")
    small = blob(20, 160, 100, 3, prefix="s")
    d = dump(taps={"clk": (100.0, 100.0), "clk_t1": (160.0, 100.0)}, sinks=big + small)
    rep, _, b, _ = ta.run(d, method="nearest", pitch=0, min_sinks=100)
    assert set(b) == {"clk"} and rep["B"]["under_min"] == 0                    # merged whole
    rep, _, b, _ = ta.run(d, method="nearest", pitch=0, min_sinks=100, target=310, lat_rounds=0)
    assert b.count("clk_t1") == 20 and rep["B"]["under_min"] == 1              # cannot fit whole under target: rolled back
    rep, _, b, _ = ta.run(d, method="nearest", pitch=0, min_sinks=100, target=310, lat_ref_box=0)
    assert set(b) == {"clk"} and rep["B"]["under_min"] == 0                    # 11-29: the latency pass dissolves it inside the cap
    rep, _, b, per = ta.run(d, method="nearest", pitch=0, min_sinks=100, target=310, lat_ref_box=110)
    # merge cost (opted in): dissolving would put 320 sinks on a ~122 um box, over the reference tap; the pass fills clk_t1 to the minimum
    assert rep["B"]["under_min"] == 0 and b.count("clk_t1") >= 100 and b.count("clk") + b.count("clk_t1") == 320
    assert max(r["lat_ps"] for r in per["B"].values()) <= rep["params"]["lat_ref_ps"]


def test_agglo_keeps_pair_cluster_together_and_cuts_endpoints():
    # two dense 40-flop banks 120 um apart, every flop of bank a drives one of bank b: nearest-first splits them (two taps), the
    # pair-graph agglomeration keeps each a->b chain in one tree because the union still fits cap and span
    a = [(f"a{i}", 100.0 + (i % 8), 100.0 + i // 8, "clk") for i in range(40)]
    b = [(f"b{i}", 220.0 + (i % 8), 100.0 + i // 8, "clk") for i in range(40)]
    pairs = [(f"a{i}", f"b{i}") for i in range(40)]
    d = dump(taps={"clk": (100.0, 100.0), "clk_t1": (225.0, 100.0)}, sinks=a + b, pairs=pairs)
    ag, _, _, _ = ta.run(d, pitch=0, min_sinks=0)
    ne, _, _, _ = ta.run(d, pitch=0, min_sinks=0, method="nearest", pair_rounds=0)
    assert ag["B"]["cross_tap_endpoints"] == 0 and ne["B"]["cross_tap_endpoints"] == 40
    assert ag["verdict"] == "PASS"


def test_agglo_respects_hi_and_span():
    sinks = blob(3000, 300, 300, 100)
    pairs = [(f"f{i}", f"f{i + 1}") for i in range(2999)]
    rep, _, _, _ = ta.run(dump(sinks=sinks, pairs=pairs), pitch=100, fill_holes=True, target=1000, cap=1500)
    assert rep["B"]["max_load"] <= 1500 and not rep["B"]["over_span"] and rep["verdict"] == "PASS"
    rep, _, _, _ = ta.run(dump(sinks=sinks, pairs=pairs), pitch=100, fill_holes=True, target=1000, cap=1500, hi=600, min_keep_frac=0)
    assert rep["B"]["max_load"] <= 1500 and rep["B"]["taps_loaded"] >= 5


def test_absorb_small_dissolves_fragment_into_neighbours():
    atoms = [[0, 1, 2], [3], [4, 5]]
    pts = [(0.0, 0.0), (1.0, 0.0), (2.0, 0.0), (5.0, 0.0), (8.0, 0.0), (9.0, 0.0)]
    w0 = {(1, 2): 3}                                       # atom 1 (point 5) pairs with atom 2
    out = ta.absorb_small([[0], [1], [2]], atoms, pts, w0, cap=10, span=300, min_keep=2, reach_um=50, pinned_atoms=set())
    assert sorted(map(sorted, out)) == [[0], [1, 2]]       # the 1-sink fragment joins its pair partner's cluster
    out = ta.absorb_small([[0], [1], [2]], atoms, pts, w0, cap=2, span=300, min_keep=2, reach_um=50, pinned_atoms=set())
    assert sorted(map(sorted, out)) == [[0], [1], [2]]     # nothing has room under cap 2: kept


def test_agglo_fixed_cohort_keeps_tap():
    sinks = blob(200, 200, 200, 60, prefix="g") + blob(600, 800, 800, 60, prefix="x")
    d = dump(taps={"clk": (200.0, 200.0), "clk_t1": (800.0, 800.0), "clk_t2": (800.0, 200.0)}, sinks=sinks)
    d["groups"] = {f"g{i}": "u_st0" for i in range(200)}
    d["fixed"] = {"u_st0": "clk_t2"}
    rep, _, b, _ = ta.run(d, pitch=0, target=1000, reach=200, atom_max=8, min_sinks=0)
    assert {b[i] for i in range(200)} == {"clk_t2"}


# ---- TOOL-TAPASSIGN 11-29: latency model, latency balance, acceptance gate ----
def _main(argv):
    """ta.main with its stdout / stderr captured -> (rc, text)"""
    import contextlib
    import io
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        rc = ta.main(argv)
    return rc, out.getvalue()


def test_lat_model_grows_with_load_and_box():
    m = ta.LAT_MODEL
    assert ta.lat_ps(1, 0.0) == m["c0"]
    assert ta.lat_ps(1500, 300.0) > ta.lat_ps(100, 300.0) > ta.lat_ps(100, 100.0) > ta.lat_ps(10, 100.0)
    # the t27 calibration: a 1080-sink tap on a 400 um region sits ~330 ps, a 20-sink tap on 100 um ~110 ps
    assert 300 < ta.lat_ps(1080, 400.0) < 360 and 90 < ta.lat_ps(20, 100.0) < 130
    assert abs(ta.lat_ps(50, 200.0, dict(c0=10.0, ln_n=0.0, wh=0.5)) - 110.0) < 1e-9


def test_lat_model_file_overrides_and_refuses_bad(tmp_path):
    f = tmp_path / "m.json"
    f.write_text(json.dumps(dict(c0=5, ln_n=10.0, wh=0.25, rms_ps=12.0)))
    m = ta.load_lat_model(f)
    assert (m["c0"], m["ln_n"], m["wh"], m["rms_ps"]) == (5.0, 10.0, 0.25, 12.0) and "loo_rms_ps" not in m
    f.write_text(json.dumps(dict(c0=5, ln_n="x", wh=0.25)))
    try:
        ta.load_lat_model(f)
    except ValueError:
        pass
    else:
        raise AssertionError("a non-numeric coefficient must be refused")
    d = dump(sinks=blob(300, 300, 300, 40))
    assert _main(["report", str(write(tmp_path, d)), "--lat-model", str(f)])[0] == 4


def _two_taps():
    # tap clk: 1400 sinks over a wide box (late); tap clk_t1 beside it: 150 sinks in a small box (early).  No pairs.
    big = [(f"a{i}", 100.0 + (i % 70) * 4.0, 100.0 + (i // 70) * 1.0, "clk") for i in range(1400)]            # 276 x 19 um
    small = blob(150, 440, 110, 8, net="clk_t1", seed=4, prefix="b")
    return dump(taps={"clk": (240.0, 110.0), "clk_t1": (440.0, 110.0)}, sinks=big + small)


def _balance(d, **kw):
    """lat_balance on the dump's own taps (one atom per sink) -> (result, tap per sink, stats before, stats after)"""
    sinks = d["sinks"]
    pts = [(s[1], s[2]) for s in sinks]
    atoms = [[i] for i in range(len(sinks))]
    sidx = {s[0]: i for i, s in enumerate(sinks)}
    tap_of = {i: s[3] for i, s in enumerate(sinks)}
    arg = dict(cap=1500, span=300.0, reach=250.0, min_sinks=100)
    arg.update(kw)
    st = lambda t: ta.arm_stats([t[i] for i in range(len(sinks))], sinks, d["taps"], d["pairs"], arg["cap"], arg["span"], 60.0, arg["min_sinks"])
    before = st(tap_of)
    res = ta.lat_balance(atoms, pts, d["pairs"], sidx, tap_of, d["taps"], **arg)
    return res, [tap_of[i] for i in range(len(sinks))], before, st(tap_of)


def test_lat_balance_cuts_predicted_spread_inside_cap_span_reach():
    d = _two_taps()
    res, b, s0, s1 = _balance(d)
    assert res["moves"] > 0 and res["cost_after"] < res["cost_before"]
    assert s1["lat"]["spread_ps"] < s0["lat"]["spread_ps"] - 5 and s1["lat"]["max_ps"] < s0["lat"]["max_ps"]
    assert not s1["over_cap"] and not s1["over_span"] and s1["max_reach"] <= 250 + 1e-6 and s1["unassigned_sinks"] == 0
    assert s1["per_tap"]["clk"]["load"] < 1400 and s1["per_tap"]["clk_t1"]["load"] > 150
    assert s1["per_tap"]["clk"]["box_wh"] < s0["per_tap"]["clk"]["box_wh"]                        # the late tap shed a strip of its box
    r = s1["per_tap"]["clk"]
    assert abs(r["lat_ps"] - ta.lat_ps(r["load"], r["box_wh"])) < 0.1
    # rounds 0 = nothing moves
    res, b, s0, s1 = _balance(d, rounds=0)
    assert res["moves"] == 0 and b == [s[3] for s in d["sinks"]]


def test_run_with_lat_rounds_0_is_the_old_assignment():
    d = dump(taps={"clk": (300.0, 300.0), "clk_t1": (700.0, 700.0)},
             sinks=blob(900, 300, 300, 60, seed=2, prefix="a") + blob(120, 700, 700, 20, seed=3, prefix="b"))
    off, _, b0, _ = ta.run(d, pitch=0, lat_rounds=0)
    assert off["lat"]["balance"] is None and off["lat"]["before"] == off["lat"]["after"]
    on, _, b1, _ = ta.run(d, pitch=0)
    assert on["lat"]["balance"] is not None and on["lat"]["before"] == off["lat"]["before"]
    assert on["lat"]["after"]["excess_sink_ps"] <= on["lat"]["before"]["excess_sink_ps"]
    assert on["B"]["lat"] == on["lat"]["after"] and on["params"]["lat_rounds"] == 400


def test_lat_balance_pays_for_cross_tap_pairs():
    d = _two_taps()
    # every sink of the right part of the big tap is paired with its neighbour to the left: moving a strip cuts those pairs
    d["pairs"] = [(f"a{i}", f"a{i - 1}") for i in range(1400) if i % 70 >= 40]
    cheap, _, _, c1 = _balance(d, xpair_ps=0.0)
    dear, b, _, d1 = _balance(d, xpair_ps=1e9)
    assert cheap["moves"] > 0 and c1["cross_tap_pairs"] > 0 and cheap["xpairs_added"] == c1["cross_tap_pairs"]
    assert d1["cross_tap_pairs"] == 0 and dear["xpairs_added"] == 0       # an added cross-tap pair is never worth it at that price


def test_lat_balance_keeps_fixed_atoms_and_min_sinks():
    d = _two_taps()
    left = {i for i in range(1400) if i % 70 < 4}                         # the left columns of the big tap are plan-pinned
    res, b, _, s1 = _balance(d, fixed=left)
    assert res["moves"] > 0 and all(b[i] == "clk" for i in left)
    # a donor that holds the minimum is never taken below it
    d2 = dump(taps={"clk": (120.0, 100.0), "clk_t1": (200.0, 100.0)},
              sinks=blob(110, 120, 100, 30, seed=5, prefix="a") + blob(20, 200, 100, 5, net="clk_t1", seed=6, prefix="b"))
    res, b, _, s2 = _balance(d2, min_sinks=100)
    assert s2["per_tap"].get("clk", {"load": 0})["load"] in (0, 130) or s2["per_tap"]["clk"]["load"] >= 100
    assert s2["under_min"] == 0                                           # the 20-sink tap dissolved into its neighbour


def test_under_min_tap_dissolves_or_fills():
    # a 30-sink fragment on its own tap beside a 600-sink tap: under the minimum.  The latency pass ends it either way.
    sinks = blob(600, 300, 300, 40, net="clk", seed=7, prefix="a") + blob(30, 420, 300, 10, net="clk_t1", seed=8, prefix="b")
    d = dump(taps={"clk": (300.0, 300.0), "clk_t1": (420.0, 300.0)}, sinks=sinks)
    off, _, _, _ = ta.run(d, method="nearest", pitch=0, target=1000, min_sinks=0, lat_rounds=0)
    assert off["B"]["taps_loaded"] == 2 and off["B"]["min_load"] == 30
    on, _, _, _ = ta.run(d, method="nearest", pitch=0, target=1000, min_sinks=100, lat_rounds=400)
    assert on["B"]["under_min"] == 0 and on["accept"]["status"] == "PASS"


def test_gate_fails_on_each_check_with_exit_3(tmp_path):
    # under_min: a sparse 891 um line of 100 sinks needs >= 3 taps under span 300, each under 100 sinks
    line = [(f"f{i}", 50.0 + i * 9.0, 500.0, "clk") for i in range(100)]
    rc, out = _main(["report", str(write(tmp_path, dump(sinks=line))), "--pitch", "100", "--json", str(tmp_path / "u.json")])
    r = json.loads((tmp_path / "u.json").read_text())
    assert rc == 3 and "TAP_ASSIGN ACCEPT FAIL" in out and "under_min" in r["accept"]["open"]
    assert r["B"]["under_min_sparse"] >= 1                         # the diagnosis: boxes already at the span, nothing to merge
    # fallback: no candidate within reach (the hole test); over_span: a cohort that must stay whole is longer than the span
    hole = dump(die=(0, 0, 400, 400), macros=[("u_m", (0.0, 0.0, 400.0, 400.0))], taps={}, sinks=blob(200, 200, 200, 20))
    rc, out = _main(["report", str(write(tmp_path, hole)), "--pitch", "100"])
    assert rc == 3 and "ACCEPT FAIL: fallback 200" in out and "failed fallback" in out
    d = dump(sinks=[(f"f{i}", 100.0 + i * 2.0, 500.0, "clk") for i in range(200)])
    rep, _, _, _ = ta.run(dict(d, groups={f"f{i}": "g0" for i in range(200)}, fixed={}), pitch=0, target=1000, span=300)
    assert rep["accept"]["status"] == "FAIL" and rep["accept"]["open"] == {"over_span": 1} and rep["verdict"] == "FAIL"
    # over_cap: the same cohort is larger than the cap
    rep, _, _, _ = ta.run(dict(d, groups={f"f{i}": "g0" for i in range(200)}, fixed={}), pitch=0, target=100, cap=150, span=1000)
    assert rep["accept"]["open"] == {"over_cap": 1}
    assert "ACCEPT FAIL" in ta.accept_line(rep) and "not for launch" in ta.accept_line(rep)


def test_gate_names_the_config_it_judged(tmp_path):
    # a blob no plan port reaches: an offline candidate grid passes, the in-kit configuration (ports only) falls back and fails
    d = dump(taps={"clk": (900.0, 900.0)}, sinks=blob(300, 200, 200, 30))
    p = str(write(tmp_path, d))
    rc, out = _main(["report", p, "--pitch", "100", "--json", str(tmp_path / "o.json")])
    assert rc == 0 and "ACCEPT PASS" in out and "config OFFLINE" in out and "NOT the in-kit check" in out
    rc, out = _main(["report", p, "--pitch", "100", "--fill-holes", "--kit", "--json", str(tmp_path / "k.json")])
    k = json.loads((tmp_path / "k.json").read_text())
    assert rc == 3 and "ACCEPT FAIL: fallback 300" in out and "config in-kit" in out
    assert k["config"] == "in-kit" and k["params"]["pitch"] == 0.0 and json.loads((tmp_path / "o.json").read_text())["config"] == "offline"
    assert "report $d --kit " in APPLY.read_text()                  # the kit judges the configuration it applies


def test_gate_pass_line_and_exit_0(tmp_path):
    # 600 sinks in a 60 x 60 um field: inside the load-scaled span of a 600-sink tap (143.6 um at --target 1000, --span-heavy 120)
    rc, out = _main(["report", str(write(tmp_path, dump(sinks=blob(600, 500, 500, 30)))), "--pitch", "0", "--json", str(tmp_path / "r.json")])
    r = json.loads((tmp_path / "r.json").read_text())
    assert rc == 0 and "TAP_ASSIGN ACCEPT PASS" in out and r["accept"] == dict(status="PASS", fails={}, waived={}, open={})


def test_waiver_needs_a_reason_and_names_one_check(tmp_path):
    hole = dump(die=(0, 0, 400, 400), macros=[("u_m", (0.0, 0.0, 400.0, 400.0))], taps={}, sinks=blob(200, 200, 200, 20))
    p = str(write(tmp_path, hole))
    j = str(tmp_path / "r.json")
    rc, out = _main(["report", p, "--pitch", "100", "--waive", "fallback=die corner, no legal site; plan row 12", "--json", j])
    r = json.loads(Path(j).read_text())
    assert rc == 0 and "TAP_ASSIGN ACCEPT WAIVED" in out and "plan row 12" in out
    assert r["accept"]["status"] == "WAIVED" and r["accept"]["waived"] == {"fallback": "die corner, no legal site; plan row 12"}
    assert r["verdict"] == "FAIL" and r["accept"]["fails"] == {"fallback": 200}               # the raw verdict is never rewritten
    for bad in ("fallback", "fallback=", "fallback=   ", "fallback=ok", "everything=because I said so"):
        rc, out = _main(["report", p, "--pitch", "100", "--waive", bad])
        assert rc == 4 and "REFUSED" in out and "ACCEPT" not in out, bad
    # a waiver of another check does not cover the failed one
    rc, out = _main(["report", p, "--pitch", "100", "--waive", "under_min=sparse macro channel"])
    assert rc == 3 and "ACCEPT FAIL" in out
    try:
        ta.run(hole, pitch=100, waive={"fallback": "x"})
    except ValueError:
        pass
    else:
        raise AssertionError("run() must refuse a waiver without a reason")


def test_lat_targets_and_sdc_files(tmp_path):
    d = dump(taps={"clk": (300.0, 300.0), "clk_t1": (700.0, 700.0)},
             sinks=blob(900, 300, 300, 60, seed=2, prefix="a") + blob(120, 700, 700, 20, seed=3, prefix="b"))
    base = tmp_path / "constraint.sdc"
    base.write_text("set_clock_latency -source 450.0000 [get_clocks vclk]\n"
                    "set_clock_latency -source -early -clock clk -43.0000 [get_ports {clk clk_t1 clk_t9}]\n"
                    "set_clock_latency -source -late -clock clk 0.0000 [get_ports {clk clk_t1}]\n"
                    "set_clock_latency -source -early -clock fclk -7.0000 [get_ports {clk}]\n")
    assert ta.sdc_bases(base.read_text()) == {"clk": dict(early=-43.0, late=0.0), "clk_t1": dict(early=-43.0, late=0.0), "clk_t9": dict(early=-43.0)}
    t, s_, j = tmp_path / "t.tsv", tmp_path / "o.sdc", tmp_path / "r.json"
    rc, out = _main(["report", str(write(tmp_path, d)), "--pitch", "0", "--span-heavy", "0", "--lat-targets", str(t),
                     "--lat-sdc", str(s_), "--lat-sdc-base", str(base), "--json", str(j)])
    assert rc == 0
    r = json.loads(j.read_text())
    rows = [ln.split("\t") for ln in t.read_text().splitlines() if not ln.startswith("#")]
    assert rows[0] == ["tap", "sinks", "box_wh_um", "pred_ps", "target_ps", "delta_ps", "note"] and len(rows) == 3
    by = {x[0]: x for x in rows[1:]}
    for tap, x in by.items():
        assert abs(float(x[3]) - r["per_tap"]["B"][tap]["lat_ps"]) <= 0.11
        assert abs(float(x[4]) - float(x[3]) - float(x[5])) <= 0.11 and float(x[5]) >= 0
    assert sorted(x[6] for x in by.values()) == ["OK", "PAD"] and r["lat"]["target_ps"] == max(float(x[3]) for x in by.values())
    assert r["lat"]["late_taps"] == []
    import re
    lines = [ln for ln in s_.read_text().splitlines() if not ln.startswith("#")]
    assert len(lines) == 4 and all(re.fullmatch(r"set_clock_latency -source -(early|late) -clock clk -?[0-9]+\.[0-9]{4} \[get_ports \{clk(_t1)?\}\]", ln) for ln in lines)
    lint = json.loads(Path(str(s_) + ".lint.json").read_text())["tap_offset_ps"]
    for tap, x in by.items():
        assert abs(lint[tap][0] - (-43.0 + float(x[5]))) < 1e-6 and abs(lint[tap][1] - float(x[5])) < 1e-6
    # an explicit common target below a prediction marks that tap LATE (no pad can meet it) and lists it
    rc, _ = _main(["report", str(write(tmp_path, d)), "--pitch", "0", "--span-heavy", "0", "--lat-targets", str(t), "--lat-target-ps", "100", "--json", str(j)])
    r = json.loads(j.read_text())
    assert rc == 0 and len(r["lat"]["late_taps"]) == 2 and "LATE" in t.read_text()
    assert _main(["report", str(write(tmp_path, d)), "--pitch", "0", "--lat-sdc", str(s_)])[0] == 4       # no base file named


GATE_TCL = r"""
source @APPLY@
foreach {mode rc oc want} {report 0 0 report  report 3 0 report  report 3 2 report  apply 0 0 apply  apply 3 0 advisory  force 3 0 advisory
                           force 0 0 apply  apply 3 1 refuse  force 3 4 refuse  apply 0 1 refuse  apply 3 {} refuse  apply 2 0 error
                           apply 4 0 error  report 1 0 error  apply {} 0 error} {
  set got [::ot_tap_assign::gate $mode $rc $oc]
  if {$got ne $want} { puts "BAD $mode $rc $oc -> $got (want $want)"; exit 1 }
}
set fail "TAP_ASSIGN FAIL sinks 9 | B max 1500 over_cap 0 box 4\nTAP_ASSIGN ACCEPT FAIL: fallback 47 under_min 45 (sparse, box >= 0.67 span: 40) over_cap 0 over_span 6 unassigned 0 \[config in-kit\]; failed fallback\nchild process exited abnormally"
set capf "TAP_ASSIGN ACCEPT FAIL: fallback 0 under_min 0 (sparse, box >= 0.67 span: 0) over_cap 3 over_span 0 unassigned 0; failed over_cap"
foreach {txt want} [list $fail 0 $capf 3 "TAP_ASSIGN ACCEPT PASS: fallback 0 under_min 0 (sparse, box >= 0.67 span: 0) over_cap 0 over_span 0 unassigned 0" 0 "Traceback" {}] {
  if {[::ot_tap_assign::over_cap_of $txt] ne $want} { puts "BAD over_cap_of <$txt> -> [::ot_tap_assign::over_cap_of $txt]"; exit 1 }
}
puts GATE_OK
"""


def test_apply_tcl_gate_is_advisory_and_blocks_only_over_cap(tmp_path):
    import shutil
    import subprocess
    import unittest
    if not shutil.which("tclsh"):
        raise unittest.SkipTest("no tclsh")
    t = tmp_path / "g.tcl"
    t.write_text(GATE_TCL.replace("@APPLY@", str(APPLY)))
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    assert r.returncode == 0 and "GATE_OK" in r.stdout, r.stdout + r.stderr
    src = APPLY.read_text()
    assert 'if {$act eq "refuse"} {' in src and "OT_TAP_ASSIGN apply REFUSED" in src and "OT_TAP_ASSIGN ADVISORY" in src
    assert src.index('if {$act eq "refuse"}') < src.index("lassign [apply $a $taps] moved missing unknown")      # refusal before any move
    assert src.index('if {$act eq "advisory"}') < src.index("lassign [apply $a $taps] moved missing unknown")
    # the over-cap count the kit reads is the one the tool prints
    d = dump(sinks=[(f"f{i}", 100.0 + i * 2.0, 500.0, "clk") for i in range(200)])
    rep, _, _, _ = ta.run(dict(d, groups={f"f{i}": "g0" for i in range(200)}, fixed={}), pitch=0, target=100, cap=150, span=1000)
    import re
    assert re.search(r"^TAP_ASSIGN ACCEPT [A-Z]+: .*\bover_cap ([0-9]+)", ta.accept_line(rep), re.M).group(1) == "1"
    assert "$::env(OT_TAP_ASSIGN) in {report apply force}" in Path(__file__).with_name("clock_taps.tcl").read_text()


def test_install_tap_assign_force_and_waive(tmp_path):
    import gen_phys
    kd = tmp_path / "kit"
    kd.mkdir()
    (kd / "config.mk").write_text("export A = 1\n")
    assert gen_phys.install_tap_assign(kd, env={"OT_TAP_ASSIGN": "force", "OT_TAP_ASSIGN_LAT_ROUNDS": "0",
                                                "OT_TAP_ASSIGN_WAIVE": "under_min=sparse macro channel, row 7; fallback=die corner"}) is True
    mk = (kd / "config.mk").read_text()
    assert "export OT_TAP_ASSIGN = force" in mk and "export OT_TAP_ASSIGN_LAT_ROUNDS = 0" in mk
    assert "export OT_TAP_ASSIGN_WAIVE = under_min=sparse macro channel, row 7;fallback=die corner" in mk
    for bad in ("under_min", "under_min=no", "bogus=some reason", "under_min=$(rm -f x) reason"):
        try:
            gen_phys.install_tap_assign(kd, env={"OT_TAP_ASSIGN": "apply", "OT_TAP_ASSIGN_WAIVE": bad})
        except SystemExit:
            continue
        raise AssertionError(f"waiver {bad!r} must be refused")


GUARD_TCL = r"""
# mock odb: taps clk (0,0) and clk_t1 (1000,0); DFF instances at given um locations (dbu 1000), one clock pin each
namespace eval ord {}
proc ord::get_db_tech {} {return tech}
proc tech {m} {return 1000}
proc ord::get_db_block {} {return blk}
proc mterm_in {m} {return INPUT}
proc netp {name m args} {switch $m {getName {return $name} getITerms {set l {}; foreach it [array names ::NET] {if {$::NET($it) eq $name} {lappend l $it}}; return [lsort $l]}}}
foreach n {n_clk n_t1} {interp alias {} $n {} netp $n}
proc itp {id m args} {switch $m {getMTerm {return mterm_in} getInst {return [string range $id 0 end-3]} getNet {return $::NET($id)} disconnect {set ::NET($id) NULL} connect {set ::NET($id) [lindex $args 0]}}}
proc masterp {name m} {switch $m {isBlock {return 0} getName {return $name}}}
proc bbp {x y m} {switch $m {xMin - xMax {return [expr {int($x*1000)}]} yMin - yMax {return [expr {int($y*1000)}]}}}
proc instp {name m args} {switch $m {getMaster {return $::MASTER($name)} getBBox {return [list bbp {*}$::LOC($name)]} getName {return $name}}}
proc mk {name net x y {master DFFHQNx1_ASAP7_75t_R}} {
  interp alias {} $name {} instp $name; set ::LOC($name) [list $x $y]
  interp alias {} m_$master {} masterp $master; set ::MASTER($name) m_$master
  interp alias {} ${name}_ck {} itp ${name}_ck; set ::NET(${name}_ck) $net
}
proc bbp_call {args} {}
rename instp instp0
proc instp {name m args} {if {$m eq "getBBox"} {set c bb_$name; interp alias {} $c {} bbp {*}$::LOC($name); return $c}; return [instp0 $name $m {*}$args]}
source @APPLY@
set taps [list [list clk n_clk 0 0] [list clk_t1 n_t1 1000 0]]
# clk: a 100 x 100 um box; clk_t1: a 100 x 100 box 900 um away
foreach {n x y} {a0 0 0 a1 100 100 a2 50 50 far 40 40} {mk $n n_clk $x $y}
foreach {n x y} {b0 900 0 b1 1000 100 near 890 50 lat 950 50} {mk $n n_t1 $x $y}
set ::NET(lat_ck) n_t1; set ::MASTER(lat) m_DLLx1_ASAP7_75t_R; interp alias {} m_DLLx1_ASAP7_75t_R {} masterp DLLx1_ASAP7_75t_R
set ::env(OT_TAP_SPAN_UM) 300
# 1. no assignment applied: checkpoint is a no-op, whatever a pass did
set ::NET(far_ck) n_t1
puts "OFF [::ot_tap_assign::checkpoint p0 $taps] $::NET(far_ck)"
set ::NET(far_ck) n_clk
# 2. applied: a pass re-hangs `far` (860 um from clk_t1's box) on clk_t1 and `near` (inside clk's reach: box 100+... stays <= 300) on clk
set ::ot_tap_assign::applied 1
::ot_tap_assign::snapshot $taps
set ::NET(far_ck) n_t1; set ::NET(near_ck) n_clk; set ::NET(lat_ck) n_clk
mk fresh n_t1 0 0
puts "ON [::ot_tap_assign::checkpoint follow $taps] far=$::NET(far_ck) near=$::NET(near_ck) lat=$::NET(lat_ck) fresh=$::NET(fresh_ck)"
# 3. nothing moved since: nothing to do; then the opt-out
puts "IDLE [::ot_tap_assign::checkpoint again $taps]"
set ::NET(a2_ck) n_t1; set ::env(OT_TAP_ASSIGN_GUARD) 0
puts "OPTOUT [::ot_tap_assign::checkpoint p3 $taps] $::NET(a2_ck)"
unset ::env(OT_TAP_ASSIGN_GUARD)
# 4. a tap already over the span (waived): a move inside its box is kept, one that grows it is undone
set ::NET(a2_ck) n_clk; set ::env(OT_TAP_SPAN_UM) 50
::ot_tap_assign::snapshot $taps
set ::NET(b0_ck) n_clk; set ::NET(a2_ck) n_t1
puts "OVER [::ot_tap_assign::checkpoint p4 $taps] b0=$::NET(b0_ck) a2=$::NET(a2_ck)"
"""


def test_span_guard_reverts_moves_that_grow_a_tap_box(tmp_path):
    import shutil
    import subprocess
    import unittest
    if not shutil.which("tclsh"):
        raise unittest.SkipTest("no tclsh")
    t = tmp_path / "g.tcl"
    t.write_text(GUARD_TCL.replace("@APPLY@", str(APPLY)))
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    out = r.stdout
    assert r.returncode == 0, out + r.stderr
    assert "OFF  n_t1" in out                                                    # no assignment applied: untouched, silent
    # far (clk -> clk_t1) would make clk_t1's box 960 + 100 um: put back; near (clk_t1 -> clk at 890,50) would make clk's box 890 + 100: put back
    assert "ON 2 0 2 1 far=n_clk near=n_t1 lat=n_clk fresh=n_t1" in out, out     # the latch (not a DFF) and the new sink are not touched
    assert "OT_TAP_ASSIGN_GUARD follow: 2 register clock pins changed tap, 0 kept, 2 put back on their assigned tap" in out
    assert "IDLE 0 0 0 0" in out and "OPTOUT  n_t1" in out
    # span 50, both boxes already over it: b0 (900, 0) onto clk grows clk's box -> back; a2 (50, 50) onto clk_t1 lies inside that
    # tap's box (fresh at 0,0 .. b1 at 1000,100) -> kept
    assert "OVER 2 1 1 0 b0=n_t1 a2=n_t1" in out, out
    src = Path(__file__).with_name("clock_taps.tcl").read_text()
    labels = ["cap_pass", "pair_affinity", "reset_affinity", "reset_split_seam", "post_min", "hop_latches", "cap_recheck", "relay_cohort"]
    pos = [src.index(f"::ot_tap_assign::checkpoint {l} $ct_taps") for l in labels]
    assert pos == sorted(pos) and src.count("::ot_tap_assign::checkpoint") == 2 * len(labels)
    assert all(ln.startswith("if {[llength [info commands ::ot_tap_assign::checkpoint]]} {") for ln in src.splitlines() if "ot_tap_assign::checkpoint" in ln)
    a = APPLY.read_text()
    assert a.index("variable applied 1") < a.index("lassign [::ct_follow] fn fm") < a.index("checkpoint followers $taps")


def test_span_guard_keeps_moves_inside_the_span(tmp_path):
    import shutil
    import subprocess
    import unittest
    if not shutil.which("tclsh"):
        raise unittest.SkipTest("no tclsh")
    body = GUARD_TCL.split("# 1. no assignment applied")[0] + r"""
set ::ot_tap_assign::applied 1
mk edge n_t1 250 50               ;# onto clk: box 0..250 x 0..100 = 350 > 300: back
mk ok n_t1 180 50                 ;# onto clk: 280: kept
::ot_tap_assign::snapshot $taps
set ::NET(ok_ck) n_clk; set ::NET(edge_ck) n_clk
puts "KEEP [::ot_tap_assign::checkpoint p $taps] ok=$::NET(ok_ck) edge=$::NET(edge_ck)"
# the cap wins: clk_t1 holds 5 clock pins; with OT_TAP_MAX_SINKS 5 a pin the cap pass moved off it is not put back, whatever the span
mk c1 n_t1 950 60; mk c2 n_t1 960 60
::ot_tap_assign::snapshot $taps
set ::env(OT_TAP_MAX_SINKS) 5
set ::NET(edge_ck) n_clk
puts "CAP [::ot_tap_assign::checkpoint capfix $taps] edge=$::NET(edge_ck)"
set ::env(OT_TAP_MAX_SINKS) 9
::ot_tap_assign::snapshot $taps
set ::NET(c1_ck) n_clk
puts "ROOM [::ot_tap_assign::checkpoint capfix $taps] c1=$::NET(c1_ck)"
"""
    t = tmp_path / "k.tcl"
    t.write_text(body.replace("@APPLY@", str(APPLY)))
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "KEEP 2 1 1 0 ok=n_clk edge=n_t1" in r.stdout, r.stdout               # nearest first: ok (280 um box) kept, edge (350) put back
    # clk_t1 then carries b0 b1 near lat edge c1 c2 = 7 clock pins; edge moved off it leaves 6 > cap 5: putting it back would pass the cap
    assert "CAP 1 1 0 0 edge=n_clk" in r.stdout and "left where the pass put them (their assigned tap is at the cap 5)" in r.stdout, r.stdout
    assert "ROOM 1 0 1 0 c1=n_t1" in r.stdout, r.stdout                          # with room under the cap the span rule applies again


# ---- TOOL-TAPASSIGN 11-29: one sink set (hook dump, offline replay), rescue before fallback ----
def test_kit_check_takes_a_hook_dump_only(tmp_path):
    d = dump(sinks=blob(600, 500, 500, 30))
    rc, out = _main(["report", str(write(tmp_path, d)), "--kit", "--json", str(tmp_path / "r.json")])
    assert rc == 0 and "[dump stage hook]" in out and json.loads((tmp_path / "r.json").read_text())["dump_stage"] == "hook"
    for stage in ("final", "nosplit", None):
        rc, out = _main(["report", str(write(tmp_path, d, stage)), "--kit"])
        assert rc == 4 and "REFUSED" in out and "ACCEPT" not in out, stage
    # without --kit any dump is judged, and the line says what it was
    rc, out = _main(["report", str(write(tmp_path, d, "final")), "--pitch", "0"])
    assert rc == 0 and "[dump stage final]" in out
    # a kit dump older than the stage line: accepted by name only when the dump carries no stage at all
    rc, out = _main(["report", str(write(tmp_path, d, None)), "--kit", "--assume-hook", "kit RESULTS_DIR dump of 11-29, tool before the stage line"])
    assert rc == 0 and "dump stage hook (assumed: kit RESULTS_DIR dump" in out
    assert _main(["report", str(write(tmp_path, d, "final")), "--kit", "--assume-hook", "it is fine really"])[0] == 4
    assert _main(["report", str(write(tmp_path, d, None)), "--kit", "--assume-hook", "x"])[0] == 4


def test_rescue_places_leftover_atoms_within_cap_span_reach():
    # taps A (0,0) with 3 sinks and B (400,0) with 3; four single-sink atoms nobody took
    pts = [(0, 0), (20, 0), (0, 20), (400, 0), (420, 0), (400, 20), (100, 0), (310, 0), (200, 600), (150, 0)]
    atoms = [[i] for i in range(10)]
    sidx = {f"s{i}": i for i in range(10)}
    tap_of = {0: "A", 1: "A", 2: "A", 3: "B", 4: "B", 5: "B"}
    cxy = {"A": (0.0, 0.0), "B": (400.0, 0.0), "C": (200.0, 590.0)}          # C is in reach of atom 8 but carries no tree: never opened
    left = ta.rescue(atoms, pts, [("s9", "s3")], sidx, [6, 7, 8, 9], tap_of, cxy, cap=5, span=300, reach=260)
    assert tap_of[6] == "A" and tap_of[7] == "B"                              # nearest tap in reach
    assert tap_of[9] == "B"                                                    # pair partner s3 is on B: B although A is nearer (150 vs 250)
    assert left == [8] and 8 not in tap_of                                     # no loaded tap in reach: left for the fallback
    # cap: A is full (5), B full (5): nothing fits; span: an atom 290 um from A's far corner would make its box 310
    tap_of2 = {0: "A", 1: "A", 2: "A"}
    assert ta.rescue([[0], [1], [2], [3]], [(0, 0), (20, 0), (0, 20), (250, 60)], [], {}, [3], tap_of2, {"A": (0.0, 0.0)}, cap=5, span=300, reach=400) == [3]
    assert ta.rescue([[0], [1], [2], [3]], [(0, 0), (20, 0), (0, 20), (250, 40)], [], {}, [3], tap_of2, {"A": (0.0, 0.0)}, cap=3, span=300, reach=400) == [3]
    assert ta.rescue([[0], [1], [2], [3]], [(0, 0), (20, 0), (0, 20), (250, 40)], [], {}, [3], tap_of2, {"A": (0.0, 0.0)}, cap=5, span=300, reach=400) == []
    # in run(): nothing in reach is still a counted fallback
    far = dump(taps={"clk": (900.0, 900.0)}, sinks=blob(50, 100, 100, 10))
    rep, _, _, _ = ta.run(far, pitch=0)
    assert rep["B"]["rescued_sinks"] == 0 and rep["B"]["fallback_sinks"] == 50


ODB_MOCK = r"""
# a mock odb good enough for ::ot_tap_assign::dump and run: two tap ports, DFFs with D / CLK / QN pins chained Q -> D
namespace eval ord {}
proc ord::get_db_block {} {return blk}
proc ord::get_db_tech {} {return blk}
proc bbp {x0 y0 x1 y1 m} {switch $m {xMin {return $x0} yMin {return $y0} xMax {return $x1} yMax {return $y1}}}
proc bb {x0 y0 x1 y1} {set c bb_${x0}_${y0}_${x1}_${y1}; if {![llength [info commands $c]]} {interp alias {} $c {} bbp $x0 $y0 $x1 $y1}; return $c}
proc blk {m args} {switch $m {
  getDbUnitsPerMicron {return 1000} getDieArea {return [bb 0 0 800000 300000]} getBTerms {return {bt_clk bt_clk_t1}}
  getInsts {return [lsort [array names ::INST]]} findInst {set n [lindex $args 0]; return [expr {[info exists ::INST($n)] ? $n : "NULL"}]}}}
proc btp {name x y m} {switch $m {getName {return $name} getBBox {return [bb $x $y $x $y]} getNet {return n_$name}}}
interp alias {} bt_clk {} btp clk 100000 100000; interp alias {} bt_clk_t1 {} btp clk_t1 600000 100000
proc netp {name m} {switch $m {getName {return $name} getITerms {set l {}; foreach it [lsort [array names ::NET]] {if {$::NET($it) eq $name} {lappend l $it}}; return $l}}}
proc mtp {pin m} {switch $m {getName {return $pin} getIoType {return [expr {$pin eq "QN" ? "OUTPUT" : "INPUT"}]}}}
foreach pin {D CLK QN} {interp alias {} mt_$pin {} mtp $pin}
proc itp {inst pin m args} {switch $m {
  isInputSignal {return [expr {$pin ne "QN"}]} isOutputSignal {return [expr {$pin eq "QN"}]} getNet {return $::NET(${inst}.$pin)}
  getInst {return $inst} getMTerm {return mt_$pin} disconnect {set ::NET(${inst}.$pin) NULL} connect {set ::NET(${inst}.$pin) [lindex $args 0]}}}
proc masterp {m} {switch $m {isBlock {return 0} getName {return DFFHQNx1_ASAP7_75t_R}}}
proc instp {name m} {switch $m {getMaster {return masterp} getName {return $name} getITerms {return [list ${name}.D ${name}.CLK ${name}.QN]}
  getBBox {lassign $::INST($name) x y; return [bb $x $y $x $y]}}}
proc mkflop {name clknet x y dnet} {
  set ::INST($name) [list [expr {int($x*1000)}] [expr {int($y*1000)}]]; interp alias {} $name {} instp $name
  foreach pin {D CLK QN} {interp alias {} ${name}.$pin {} itp $name $pin}
  set ::NET(${name}.D) $dnet; set ::NET(${name}.CLK) $clknet; set ::NET(${name}.QN) q_$name
  if {![llength [info commands q_$name]]} {interp alias {} q_$name {} netp q_$name}
  if {![llength [info commands $dnet]]} {interp alias {} $dnet {} netp $dnet}
}
foreach n {n_clk n_clk_t1 d_in} {interp alias {} $n {} netp $n}
set prev d_in
for {set i 0} {$i < 120} {incr i} {
  set t [expr {$i % 2}]
  mkflop f$i n_clk [expr {($t ? 600 : 100) + ($i % 11) * 3 - 15}] [expr {100 + ($i % 7) * 4 - 12}] $prev      ;# every sink still on the root port
  set prev q_f$i
}
proc read_db {f} {}
"""
KIT_TAPS_TCL = r"""
# the kit's clock_taps.tcl, reduced to what matters here: state, the tap-assign hook (verbatim), and a LATER pass that changes the sink set
set ct_port clk
set ct_taps [list [list clk n_clk 100 100] [list clk_t1 n_clk_t1 600 100]]
set ::ct_taps $ct_taps; set ::ct_grp {}
if {[info exists ::env(OT_TAP_ASSIGN)] && $::env(OT_TAP_ASSIGN) in {report apply force} && [llength $ct_taps] >= 2} {
  source [file join [file dirname [info script]] tap_assign_apply.tcl]
  ::ot_tap_assign::run $ct_taps $ct_port
}
mkflop late_copy n_clk_t1 700 250 q_f3
set ::NET(f5.CLK) n_clk_t1
set ::LATER 1
"""


def test_offline_replay_and_in_kit_judge_the_same_sink_set(tmp_path):
    """COVERS: the dump proc, the hook call, report-mode run and tap_assign_dump.tcl's replay on a mock odb (tclsh, no OpenROAD), with the
    real tap_assign.py.  FAILS if the offline path dumps another sink set than the kit's hook (e.g. after the later passes), judges it
    with other arguments, or lets a non-hook dump through --kit.  NOT covered: real odb traversal and the real clock_taps.tcl passes."""
    import shutil
    import subprocess
    import unittest
    if not shutil.which("tclsh"):
        raise unittest.SkipTest("no tclsh")
    here = Path(__file__).parent
    kit, a, b, tools = tmp_path / "kit", tmp_path / "a", tmp_path / "b", tmp_path / "tools"
    for x in (kit, a, b, tools):
        x.mkdir()
    for f in ("tap_assign_apply.tcl", "tap_assign.py"):
        shutil.copy(here / f, kit / f)                              # the kit's staged copies
    for f in ("tap_assign_apply.tcl", "tap_assign.py", "tap_assign_dump.tcl"):
        shutil.copy(here / f, tools / f)                            # the offline tool directory
    (kit / "clock_taps.tcl").write_text(KIT_TAPS_TCL)
    (tmp_path / "mock.tcl").write_text(ODB_MOCK)
    env = {k: v for k, v in __import__("os").environ.items() if not k.startswith("OT_")}
    knobs = dict(OT_TAP_MAX_SINKS="100", OT_TAP_ASSIGN_MIN_SINKS="10", OT_TAP_SPAN_UM="300")
    # A. the kit: PRE_CTS runs clock_taps.tcl with OT_TAP_ASSIGN=report; afterwards (all passes done) a `final` dump for the contrast
    (a / "run.tcl").write_text(f"source {tmp_path / 'mock.tcl'}\nsource {kit / 'clock_taps.tcl'}\n"
                               f"::ot_tap_assign::dump {a / 'final.tsv'} clk\nputs LATER=$::LATER\n")
    ra = subprocess.run(["tclsh", str(a / "run.tcl")], capture_output=True, text=True, env=dict(env, OT_TAP_ASSIGN="report", OT_TAP_ASSIGN_DIR=str(a), **knobs))
    assert ra.returncode == 0 and "LATER=1" in ra.stdout, ra.stdout + ra.stderr
    # B. offline: tap_assign_dump.tcl on the same "ODB", the kit's clock_taps.tcl and the kit's knobs; no OT_TAP_ASSIGN in the env
    (b / "run.tcl").write_text(f"source {tmp_path / 'mock.tcl'}\nsource {tools / 'tap_assign_dump.tcl'}\nputs LATER=[info exists ::LATER]\n")
    rb = subprocess.run(["tclsh", str(b / "run.tcl")], capture_output=True, text=True,
                        env=dict(env, OT_TA_ODB="x.odb", OT_TA_OUT=str(b / "offline.tsv"), OT_TA_CLOCK_TAPS=str(kit / "clock_taps.tcl"), **knobs))
    assert rb.returncode == 0 and "LATER=0" in rb.stdout, rb.stdout + rb.stderr          # the replay stopped at the hook
    kit_dump, off_dump = (a / "tap_assign_dump.tsv").read_text(), (b / "offline.tsv").read_text()
    assert kit_dump.startswith("X\tstage\thook\n") and kit_dump.count("\nS\t") == 120
    assert off_dump == kit_dump                                                           # same ODB -> identical dump
    line = lambda t: next(ln[ln.index("TAP_ASSIGN ACCEPT"):] for ln in t.splitlines() if "TAP_ASSIGN ACCEPT" in ln)
    assert line(ra.stdout) == line(rb.stdout) and "[dump stage hook]" in line(ra.stdout)  # -> identical ACCEPT line
    assert "[config in-kit" in line(rb.stdout)
    # and the tool by hand on the offline dump, with the kit's arguments, says the same again
    rc, out = _main(["report", str(b / "offline.tsv"), "--kit", "--cap", "100", "--target", "85", "--span", "300", "--min-sinks", "10"])
    assert line(out) == line(ra.stdout)
    # the contrast: after the later pass the sink set is another one (a new sink, a moved pin), and --kit does not take that dump
    final = (a / "final.tsv").read_text()
    assert final.startswith("X\tstage\tfinal\n") and final.count("\nS\t") == 121 and final != kit_dump
    rc, out = _main(["report", str(a / "final.tsv"), "--kit", "--cap", "100", "--target", "85"])
    assert rc == 4 and "stage final" in out
    # a kit without the hook: the replay says so instead of dumping something else
    (kit / "clock_taps.tcl").write_text("set ct_taps {}\nset ::LATER 1\n")
    rn = subprocess.run(["tclsh", str(b / "run.tcl")], capture_output=True, text=True,
                        env=dict(env, OT_TA_ODB="x.odb", OT_TA_OUT=str(b / "none.tsv"), OT_TA_CLOCK_TAPS=str(kit / "clock_taps.tcl"), **knobs))
    assert rn.returncode != 0 and "without reaching the tap-assign hook" in rn.stderr and not (b / "none.tsv").exists()


# ---- plain unittest runner (no pytest on the host):  python3 -I tools/die_plan/test_tap_assign.py ----
def load_tests(loader, tests, pattern):
    import inspect
    import tempfile
    import unittest

    def case(fn):
        def run_it():
            try:
                if "tmp_path" in inspect.signature(fn).parameters:
                    with tempfile.TemporaryDirectory(prefix="ta-test-") as td:
                        fn(Path(td))
                else:
                    fn()
            except ModuleNotFoundError as e:
                if e.name != "pytest":
                    raise
                raise unittest.SkipTest("needs pytest")
        return unittest.FunctionTestCase(run_it, description=fn.__name__)
    suite = unittest.TestSuite()
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            suite.addTest(case(fn))
    return suite


# ---- TOOL-TAPASSIGN 11-29 (COORD): load-scaled span, equal predicted insertion, tightest on the heaviest tap ----
def test_load_scaled_span_equalises_predicted_insertion():
    sp = ta.Span(300, 120, 850)
    assert abs(sp.at(850) - 120) < 1e-6                                         # a tap at --target gets --span-heavy
    loads = [100, 200, 400, 600, 850]
    lims = [sp.at(n) for n in loads]
    assert lims == sorted(lims, reverse=True) and lims[0] > 200                  # tightest on the heaviest, light taps get more room
    preds = [ta.lat_ps(n, sp.at(n)) for n in loads if sp.floor < sp.at(n) < 300]
    assert preds and max(preds) - min(preds) < 1e-6                             # unclamped: the same predicted insertion everywhere
    assert sp.at(1) == 300 and sp.at(10 ** 6) == sp.floor == 90                  # clamped to [0.75 * heavy, span]
    flat = ta.Span(300)
    assert flat.at(5000) == 300 and float(flat) == 300 and ta.as_span(300).at(1) == 300   # heavy 0: the flat span
    assert ta.SPAN_HEAVY_UM == 0                                                  # opt-in: plan ports only cannot hold it yet


def test_run_load_scaled_span_shrinks_heavy_taps():
    # 1,600 sinks spread over a 260 x 260 um field, a port every 65 um: the flat 300 um span merges taps to ~280 um boxes
    taps = {f"t{i}{j}": (32.5 + 65 * i, 32.5 + 65 * j) for i in range(4) for j in range(4)}
    d = dump(die=(0, 0, 400, 400), taps=taps, sinks=blob(1600, 130, 130, 130))
    flat, _, _, per_f = ta.run(d, pitch=0, target=300, cap=600, span=300, lat_rounds=0, lat_ref_box=0)     # the flat span alone (no merge cost)
    sc, _, _, per_s = ta.run(d, pitch=0, target=300, cap=600, span=300, lat_rounds=0, span_heavy=120)
    assert sc["params"]["span_heavy"] == 120 and sc["params"]["span_at_target"] == 120 and flat["params"]["span_heavy"] == 0
    assert sc["B"]["fallback_sinks"] == 0 and not sc["B"]["over_span"]
    sp = ta.Span(300, 120, 300)
    for t, r in per_s["B"].items():                                              # every loaded tap inside its own load-scaled bound
        assert r["span_um"] == round(sp.at(r["load"]), 1)
        assert t in sc["B"]["over_span"] or r["box_wh"] <= r["span_um"] + 0.05
    widest = lambda per: max(r["box_wh"] for r in per["B"].values())
    assert widest(per_s) < 200 < 250 < widest(per_f)                            # measured: ~161 vs ~299 um


def test_cli_writes_span_limits_and_defaults_load_scaled(tmp_path):
    d = dump(taps={"clk": (500.0, 500.0), "clk_t1": (520.0, 500.0)}, sinks=blob(400, 500, 500, 40))
    dp = write(tmp_path, d)
    out = tmp_path / "span.tsv"; j = tmp_path / "r.json"
    rc = ta.main(["report", str(dp), "--kit", "--target", "300", "--span-heavy", "120", "--span-limits", str(out), "--json", str(j)])
    assert rc in (0, 3)
    rows = [ln.split("\t") for ln in out.read_text().splitlines()]
    assert rows and all(len(r) == 3 for r in rows)
    sp = ta.Span(300, 120, 300)
    assert all(abs(float(lim) - round(sp.at(int(n)), 1)) < 1e-6 for _, n, lim in rows)
    assert json.loads(j.read_text())["params"]["span_heavy"] == 120
    rc = ta.main(["report", str(dp), "--kit", "--target", "300", "--span-limits", str(out)])                # default: flat
    assert all(float(r.split("\t")[2]) == 300 for r in out.read_text().splitlines())


def test_span_guard_uses_the_per_tap_load_scaled_limit(tmp_path):
    import shutil
    import subprocess
    import unittest
    if not shutil.which("tclsh"):
        raise unittest.SkipTest("no tclsh")
    lim = tmp_path / "span.tsv"
    lim.write_text("clk\t3\t250\nclk_t1\t3\t300\n")
    body = GUARD_TCL.split("# 1. no assignment applied")[0] + r"""
set ::ot_tap_assign::applied 1
mk ok n_t1 180 50                 ;# onto clk: box 0..180 x 0..100 = 280: inside the flat 300, over clk's load-scaled 250
::ot_tap_assign::snapshot $taps
set ::NET(ok_ck) n_clk
puts "FLAT [::ot_tap_assign::checkpoint p $taps] ok=$::NET(ok_ck)"
puts "READ [::ot_tap_assign::read_span_limits @LIM@]"
set ::NET(ok_ck) n_t1
::ot_tap_assign::snapshot $taps
set ::NET(ok_ck) n_clk
puts "SCALED [::ot_tap_assign::checkpoint p $taps] ok=$::NET(ok_ck)"
"""
    t = tmp_path / "s.tcl"
    t.write_text(body.replace("@APPLY@", str(APPLY)).replace("@LIM@", str(lim)))
    r = subprocess.run(["tclsh", str(t)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "FLAT 1 1 0 0 ok=n_clk" in r.stdout, r.stdout
    assert "READ 2" in r.stdout and "SCALED 1 0 1 0 ok=n_t1" in r.stdout, r.stdout
    assert "its load-scaled span" in r.stdout
    a = APPLY.read_text()
    assert "--span-limits $dir/tap_assign.span.tsv" in a and "OT_TAP_ASSIGN_SPAN_HEAVY_UM --span-heavy" in a
    assert a.index("variable applied 1") < a.index("read_span_limits $dir/tap_assign.span.tsv") < a.index("checkpoint followers $taps")


# ---- latency-cost merge + span-keeping fallback (COORD ruling d34f1750, 11-29) ----
def test_lat_cost_excess_is_zero_under_the_reference_and_pairs_pay():
    c = ta.LatCost(110, 850, 60)
    assert c.on and abs(c.lref - ta.lat_ps(850, 110)) < 1e-9
    assert c.excess(850, 110) == 0 and c.excess(100, 150) == 0 and c.excess(0, 500) == 0      # at or under the equal-insertion curve
    assert abs(c.excess(850, 200) - 850 * (ta.lat_ps(850, 200) - ta.lat_ps(850, 110))) < 1e-6  # sink ps over it
    assert c.excess(850, 200) < c.excess(850, 260) < c.excess(1000, 260)
    assert c.pays(120, 2) and not c.pays(121, 2) and c.pays(0, 0) and c.pays(-5, 0)            # 60 ps per joined pair
    assert c.score(100, 1) == 40
    off = ta.LatCost(0, 850, 60)
    assert not off.on and off.excess(5000, 900) == 0 and off.pays(1e12, 0)
    assert not ta.as_cost(None).on and ta.as_cost(c) is c
    assert ta.LAT_REF_BOX_UM == 110                                                            # the default (d34f1750)


def _two_blobs(pairs=0, whole=False):
    """two 400-sink blobs (~60 um boxes) 150 um apart, as single-sink atoms or (whole) as two 400-sink atoms; distinct a->b pairs"""
    sinks = blob(400, 100, 100, 30, prefix="a") + blob(400, 250, 100, 30, prefix="b", seed=2)
    pts = [(s[1], s[2]) for s in sinks]
    sidx = {s[0]: i for i, s in enumerate(sinks)}
    atoms = [list(range(400)), list(range(400, 800))] if whole else [[i] for i in range(800)]
    return atoms, pts, [(f"a{i % 400}", f"b{(7 * i + 13 * (i // 400)) % 400}") for i in range(pairs)], sidx


def test_agglomerate_merge_must_be_paid_by_the_pairs_it_joins():
    """COVERS: agglomerate phase E / G under LatCost.  FAILS if a merge that takes a tap over the reference insertion happens without
    enough pairs between the two parts to pay for it, or if a paid merge is refused.  NOT covered: siting and the later passes (the
    run-level test below).  KNOWN LIMIT (asserted nowhere): the rule is per merge, so pairs spread over many small clusters do not add
    up to pay one large union."""
    size = lambda cl: sorted(len(c) for c in cl)
    cost = ta.LatCost(110, 850, 60)
    atoms, pts, pairs, sidx = _two_blobs(0)
    free, _ = ta.agglomerate(atoms, pts, pairs, sidx, 1000, 300)
    assert size(free) == [800]                                      # no cost: the two blobs fill one tree (box ~270 um)
    held, _ = ta.agglomerate(atoms, pts, pairs, sidx, 1000, 300, cost=cost)
    assert len(held) >= 2 and max(size(held)) <= 400                # the union is over the reference tap and joins no pair: kept apart
    for cl in held:                                                 # what did merge is under the curve: it cost nothing
        xs = [pts[k][0] for k in cl]; ys = [pts[k][1] for k in cl]
        assert cost.excess(len(cl), max(xs) - min(xs) + max(ys) - min(ys)) == 0
    need = cost.excess(800, 270) / cost.xpair                       # pairs that pay the union's excess (~950)
    assert 700 < need < 1200
    for n, want in ((0, [400, 400]), (int(need * 0.8), [400, 400]), (int(need * 1.2), [800])):
        atoms, pts, pairs, sidx = _two_blobs(n, whole=True)
        assert len(set(pairs)) == n
        got, _ = ta.agglomerate(atoms, pts, pairs, sidx, 1000, 300, cost=cost)
        sinks_of = lambda cl: sorted(sum(len(atoms[k]) for k in c) for c in cl)
        assert sinks_of(got) == want, (n, sinks_of(got))            # merged exactly when the pairs between the two parts pay
        assert sinks_of(ta.agglomerate(atoms, pts, pairs, sidx, 1000, 300)[0]) == [800]


def test_fallback_keeps_the_span_and_counts_what_cannot():
    # A (port at 200,0) holds a 250 x 40 box; B (port at 500,0) a small one.  The left-over atom at (270,0) is nearest to A (70 um
    # against 230) but A's box with it is 310 um; B's is 240
    pts = [(0, 0), (250, 40), (480, 0), (500, 10), (270, 0)]
    atoms = [[i] for i in range(5)]
    cxy = {"A": (200.0, 0.0), "B": (500.0, 0.0)}
    base = {0: "A", 1: "A", 2: "B", 3: "B"}
    t = dict(base)
    assert ta.fallback(atoms, pts, [4], t, cxy, cap=5, span=300) == (1, 0) and t[4] == "B"          # the nearest tap that keeps the span
    t = dict(base)
    assert ta.fallback(atoms, pts, [4], t, cxy, cap=5) == (1, 1) and t[4] == "A"                    # span None: the old cap-only rule
    t = dict(base)
    assert ta.fallback(atoms, pts, [4], t, cxy, cap=5, span=ta.Span(300, 250, 3)) == (1, 0) and t[4] == "B"   # load-scaled bound too
    t = dict(base)
    assert ta.fallback(atoms, pts, [4], t, cxy, cap=5, span=200) == (1, 1) and t[4] == "A"          # nobody can inside 200: nearest, counted
    t = dict(base)
    assert ta.fallback(atoms, pts, [4], t, {"A": (200.0, 0.0), "B": (500.0, 0.0), "C": (900.0, 0.0)}, cap=2, span=300) == (1, 0) and t[4] == "C"   # an empty port has no box to break
    t = dict(base)
    assert ta.fallback(atoms, pts, [4], t, cxy, cap=2, span=300) == (0, 0) and 4 not in t           # no room anywhere: unassigned
    far = dump(taps={"clk": (900.0, 900.0)}, sinks=blob(50, 100, 100, 10))
    rep, _, _, _ = ta.run(far, pitch=0)
    assert rep["B"]["fallback_sinks"] == 50 and rep["B"]["fallback_overspan"] == 0 and rep["accept"]["status"] == "FAIL"
    assert "fallback 50 (fallback_overspan 0)" in ta.accept_line(rep) and "fallback 50 (over span 0)" in ta.summary(rep)


def test_run_merge_cost_is_the_default_and_tightens_heavy_boxes():
    """COVERS: run() end to end on a 16-port field with the merge cost on (default), off, and beside the load-scaled span.  FAILS if the
    default stops pricing merges (boxes back at the flat span), if it costs fallback / over_span / over_cap here, or if --span-heavy
    silently stacks the cost.  NOT covered: real kits (the dry-run numbers are in the module text; CTS reruns are TOOL-TAPASSIGN's)."""
    taps = {f"t{i}{j}": (32.5 + 65 * i, 32.5 + 65 * j) for i in range(4) for j in range(4)}
    d = dump(die=(0, 0, 400, 400), taps=taps, sinks=blob(1600, 130, 130, 130))
    off, _, _, per_off = ta.run(d, pitch=0, target=300, cap=600, span=300, lat_rounds=0, lat_ref_box=0)
    on, _, _, per_on = ta.run(d, pitch=0, target=300, cap=600, span=300, lat_rounds=0, lat_ref_box=110)
    assert off["params"]["lat_ref_box"] == 0 and off["params"]["lat_ref_ps"] is None
    assert on["params"]["lat_ref_box"] == 110 and abs(on["params"]["lat_ref_ps"] - ta.lat_ps(300, 110)) < 0.06
    for r in (off, on):
        assert r["B"]["fallback_sinks"] == 0 and not r["B"]["over_span"] and not r["B"]["over_cap"] and r["B"]["unassigned_sinks"] == 0
    widest = lambda per: max(r["box_wh"] for r in per["B"].values())
    latest = lambda per: max(r["lat_ps"] for r in per["B"].values())
    assert widest(per_on) < 230 < 280 < widest(per_off)                         # measured: ~207 vs ~299 um
    assert latest(per_on) < latest(per_off) - 20                                # the latest predicted tap launches earlier
    assert on["B"]["taps_loaded"] > off["B"]["taps_loaded"]                     # by using more of the plan's ports
    sc, _, _, _ = ta.run(d, pitch=0, target=300, cap=600, span=300, lat_rounds=0, span_heavy=120)
    assert sc["params"]["lat_ref_box"] == 0 and sc["B"]["fallback_sinks"] == 0  # an opted-in load-scaled span replaces the cost
    both, _, _, _ = ta.run(d, pitch=0, target=300, cap=600, span=300, lat_rounds=0, span_heavy=120, lat_ref_box=110)
    assert both["params"]["lat_ref_box"] == 110                                 # unless asked for explicitly


def test_merge_cost_keeps_pair_chains_that_pay():
    # a 3,000-flop chain in one blob: the pairs pay for a full tree, the cost must not shred it into cross-tap endpoints
    sinks = blob(3000, 300, 300, 100)
    pairs = [(f"f{i}", f"f{i + 1}") for i in range(2999)]
    d = dump(sinks=sinks, pairs=pairs)
    off, _, _, _ = ta.run(d, pitch=100, fill_holes=True, target=1000, cap=1500, lat_ref_box=0)
    on, _, _, _ = ta.run(d, pitch=100, fill_holes=True, target=1000, cap=1500)
    assert on["B"]["max_load"] <= 1500 and not on["B"]["over_span"] and on["B"]["fallback_sinks"] == 0
    assert on["lat"]["after"]["max_ps"] <= off["lat"]["after"]["max_ps"] + 1e-6


def test_cli_and_kit_knob_for_the_merge_cost(tmp_path):
    d = dump(taps={"clk": (500.0, 500.0), "clk_t1": (520.0, 500.0)}, sinks=blob(400, 500, 500, 40))
    dp = write(tmp_path, d)
    j = tmp_path / "r.json"
    assert ta.main(["report", str(dp), "--kit", "--target", "300", "--json", str(j)]) in (0, 3)
    assert json.loads(j.read_text())["params"]["lat_ref_box"] == 0                # opt-in
    assert ta.main(["report", str(dp), "--kit", "--target", "300", "--lat-ref-box", "110", "--json", str(j)]) in (0, 3)
    assert json.loads(j.read_text())["params"]["lat_ref_box"] == 110
    assert ta.main(["report", str(dp), "--kit", "--target", "300", "--lat-ref-box", "0", "--json", str(j)]) in (0, 3)
    assert json.loads(j.read_text())["params"]["lat_ref_box"] == 0
    assert ta.main(["report", str(dp), "--kit", "--target", "300", "--span-heavy", "120", "--json", str(j)]) in (0, 3)
    assert json.loads(j.read_text())["params"]["lat_ref_box"] == 0
    assert "OT_TAP_ASSIGN_LAT_REF_BOX_UM --lat-ref-box" in APPLY.read_text()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import gen_phys
    assert "OT_TAP_ASSIGN_LAT_REF_BOX_UM" in gen_phys.TAP_ASSIGN_KNOBS
    kd = tmp_path / "kit"; kd.mkdir(); (kd / "config.mk").write_text("export X = 1\n")
    assert gen_phys.install_tap_assign(kd, {"OT_TAP_ASSIGN": "apply", "OT_TAP_ASSIGN_LAT_REF_BOX_UM": "0"})
    assert "export OT_TAP_ASSIGN_LAT_REF_BOX_UM = 0" in (kd / "config.mk").read_text()


if __name__ == "__main__":
    import unittest
    unittest.main(verbosity=1)
