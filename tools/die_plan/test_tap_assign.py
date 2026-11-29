"""tests for tap_assign.py (T3 placement-driven tap assignment, TOOL-TAPASSIGN 11-28)."""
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


def write(tmp, d):
    lines = ["D\t%s\t%s\t%s\t%s" % d["die"]]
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
    assert ta.main(["report", str(p), "--pitch", "100", "--json", str(tmp_path / "r.json")]) == 2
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
    rep, _, b, _ = ta.run(d, method="nearest", pitch=0, min_sinks=100, target=310)
    assert b.count("clk_t1") == 20 and rep["B"]["under_min"] == 1              # cannot fit whole under target: rolled back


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
