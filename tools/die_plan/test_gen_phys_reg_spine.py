"""DIE-HEAD-17 REG-SPINE (opt-in partition_types.<t>.reg_spine): register clock spine + local trees + core early-tap
branches in PRE_CTS.  Default kits stay byte-identical; the planner is deterministic and honours the radius cap.
python3 -m pytest -q tools/die_plan/test_gen_phys_reg_spine.py"""
import copy
import filecmp
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402
import reg_spine  # noqa: E402
import schema  # noqa: E402
from test_g2 import PAIR  # noqa: E402

SPEC = dict(trunk=[["R", 50.0, 50.0, "-"], ["A", 50.0, 20.0, "CLK"], ["B", 50.0, 80.0, "CLK"], ["X", 90.0, 50.0, "CLK"],
                   ["H", 90.0, 90.0, "X"]],
            express=["X"], radius_um=30.0, bin_um=[40.0, 40.0], min_bin_sinks=20, min_tap_sinks=5,
            keepouts_um=[[40.0, 40.0, 60.0, 60.0]], pads={"0": 2, "3": 1},
            core_taps=[dict(inst="u_c", pin="ck", xy=[55.0, 45.0], stages=3, repeaters=[[52.0, 30.0]])],
            root_split_xy=[50.0, 50.0], cts_extra_nets=["fclk_in_i"])


def _sinks(n=400, seed=7):
    rnd = random.Random(seed)
    return sorted((f"r{i}", round(rnd.uniform(0, 100), 2), round(rnd.uniform(0, 100), 2)) for i in range(n))


def _same_tree(a, b):
    c = filecmp.dircmp(a, b)
    assert not c.left_only and not c.right_only and not c.diff_files, (c.left_only, c.right_only, c.diff_files)
    for sub in c.common_dirs:
        _same_tree(Path(a) / sub, Path(b) / sub)


def test_planner_deterministic_radius_and_express():
    s = _sinks()
    t1, taps1, a1 = reg_spine.plan(SPEC, s)
    t2, taps2, a2 = reg_spine.plan(copy.deepcopy(SPEC), list(reversed(s)))
    assert taps1 == taps2 and a1 == a2
    assert len(a1) == len(s) and set(a1.values()) == {t["id"] for t in taps1}
    assert all(t["node"] not in ("X", "R") for t in taps1)           # express / root marker carry no taps
    for t in taps1:                                                 # taps outside the keep-out
        assert not (40.0 < t["x"] < 60.0 and 40.0 < t["y"] < 60.0)
    assert [t["pad"] for t in taps1[:4]] == [2, 0, 0, 1]
    # radius cap on the cluster centroids (the snap-out may move a tap driver beyond it, reported per tap)
    cent = reg_spine.cluster(s, SPEC)
    for i, c in enumerate(cent):
        pts = [(x, y) for n, x, y in s if min(range(len(cent)), key=lambda j: (abs(cent[j][0] - x) + abs(cent[j][1] - y), j)) == i]
        assert max(abs(x - c[0]) + abs(y - c[1]) for x, y in pts) <= SPEC["radius_um"] + 1e-9


def test_planner_cli_writes_tcl():
    with tempfile.TemporaryDirectory() as d:
        sp = Path(d) / "spec.json"; sp.write_text(json.dumps(SPEC))
        sk = Path(d) / "sinks.txt"
        sk.write_text("".join(f"clk {n} DFFHQNx1_ASAP7_75t_R CLK {x} {y} PLACED\n" for n, x, y in _sinks())
                      + "clk u_c core ck 55 45 FIRM\n")              # core pin: not a register sink
        out = subprocess.run([sys.executable, str(HERE / "reg_spine.py"), str(sp), str(sk), d], capture_output=True,
                             text=True, check=True).stdout
        assert out.startswith("REG_SPINE sinks 400 taps ")
        tcl = (Path(d) / "reg_spine_plan.tcl").read_text()
        assert "set rsp_cfg {" in tcl and "root_split_xy {50.0 50.0}" in tcl and "cts_extra_nets {fclk_in_i}" in tcl
        assert "  {u_c ck 55.0 45.0 3 {{52.0 30.0}}}\n" in tcl
        assert "  {R 50.0 50.0 -}\n" in tcl and "  {H 90.0 90.0 X}\n" in tcl
        assert "u_c" not in (Path(d) / "reg_spine_assign.txt").read_text()


def test_bad_parent_fails_closed():
    bad = copy.deepcopy(SPEC); bad["trunk"].append(["Z", 1.0, 1.0, "nope"])
    try:
        reg_spine.plan(bad, _sinks())
    except ValueError as e:
        assert "unknown parent" in str(e)
    else:
        raise AssertionError("unknown trunk parent accepted")


def test_schema_accepts_spec():
    raw = copy.deepcopy(PAIR)
    raw["partition_types"]["fa"]["reg_spine"] = copy.deepcopy(SPEC)
    schema.Plan(raw)


def test_kit_byte_identical_without_spine_and_hook_with_it():
    P0 = schema.Plan(copy.deepcopy(PAIR))
    raw = copy.deepcopy(PAIR)
    raw["partition_types"]["fa"]["reg_spine"] = copy.deepcopy(SPEC)
    P1 = schema.Plan(raw)
    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
        gen_phys.write_type_kit(P0, "fa", a, [])
        gen_phys.write_type_kit(schema.Plan(copy.deepcopy(PAIR)), "fa", b, [])
        _same_tree(Path(a) / "fa", Path(b) / "fa")
        k0 = Path(a) / "fa"
        assert not (k0 / "reg_spine.json").exists() and "OT_TAP_REPORT_ONLY" not in (k0 / "config.mk").read_text()
        assert "reg_spine" not in (k0 / "pre_cts.tcl").read_text()
        gen_phys.write_type_kit(P1, "fa", c, [])
        k1 = Path(c) / "fa"
        assert json.loads((k1 / "reg_spine.json").read_text()) == json.loads(json.dumps(SPEC))
        assert (k1 / "reg_spine.py").read_text() == (HERE / "reg_spine.py").read_text()
        assert (k1 / "reg_spine.tcl").read_text() == (HERE / "reg_spine.tcl").read_text()
        pre0, pre1 = (k0 / "pre_cts.tcl").read_text(), (k1 / "pre_cts.tcl").read_text()
        assert pre1 == pre0 + "\nuplevel #0 {source /work/reg_spine.tcl}\n"
        cfg0, cfg1 = (k0 / "config.mk").read_text().splitlines(), (k1 / "config.mk").read_text().splitlines()
        assert [x for x in cfg1 if x not in cfg0] == ["export OT_TAP_REPORT_ONLY = 1"]
        # after POST_CTS_TCL; only default-on POST_CTS flag lines (e.g. OT_FWDCLK_BALANCE, default on 11-29) may sit between them
        i_post, i_tap = cfg1.index("export POST_CTS_TCL = /work/cts_post.tcl"), cfg1.index("export OT_TAP_REPORT_ONLY = 1")
        assert i_post < i_tap and all(x.startswith("export OT_") for x in cfg1[i_post + 1:i_tap]), cfg1[i_post:i_tap + 1]
        # every other kit file is unchanged
        c_ = filecmp.dircmp(k0, k1)
        assert set(c_.right_only) == {"reg_spine.json", "reg_spine.py", "reg_spine.tcl"} and not c_.left_only
        assert set(c_.diff_files) <= {"pre_cts.tcl", "config.mk"}, c_.diff_files


def test_projected_radius_closes_sparse_outliers_and_keeps_pad_ids():
    spec = copy.deepcopy(SPEC)
    spec.update(projected_radius_um=20.0, pads={"0": 2, "1": 3})
    # A keepout-projected centroid and small-cluster merging can leave sparse
    # distant sinks beyond the nominal k-means radius.
    sinks = [("left", 0.0, 50.0), ("right", 100.0, 50.0)]
    initial = [dict(id=0, x=38.0, y=50.0, node="A", pad=2)]
    taps = reg_spine.close_projected_radius(initial, sinks, spec["trunk"], spec)
    assert len(taps) == 2
    # tap 0 (pad 2) is pruned; created taps 1 (pad 3) and 2 (no pad) survive as ids 0/1 WITH their own pads
    assert [t["pad"] for t in taps] == [3, 0]
    assert all(min(abs(t["x"]-x)+abs(t["y"]-y) for t in taps) <= 20 for _, x, y in sinks)
    assert not any(40 <= t["x"] <= 60 and 40 <= t["y"] <= 60 for t in taps)


def test_projected_radius_prune_keeps_each_surviving_pad():
    # ROOT-MERGE probe: an earlier tap is pruned (no sink); the survivor must keep ITS pad, not read pads by new id
    spec = copy.deepcopy(SPEC)
    spec.update(projected_radius_um=20.0, pads={"0": 2, "1": 5, "2": 7})
    sinks = [("a", 0.0, 50.0), ("b", 5.0, 50.0)]
    initial = [dict(id=0, x=200.0, y=200.0, node="A", pad=2), dict(id=1, x=2.0, y=50.0, node="A", pad=5)]
    taps = reg_spine.close_projected_radius(initial, sinks, spec["trunk"], spec)
    assert [(t["id"], t["x"], t["pad"]) for t in taps] == [(0, 2.0, 5)]

def test_projected_radius_rejects_impossible_keepout_sink():
    import pytest
    spec = copy.deepcopy(SPEC)
    spec.update(projected_radius_um=1.0, max_projected_splits=2)
    with pytest.raises(ValueError, match="did not converge"):
        reg_spine.close_projected_radius([dict(id=0, x=38.0, y=50.0, node="A", pad=0)],
                                        [("illegal", 50.0, 50.0)], spec["trunk"], spec)


def test_tap_footprint_folds_long_chain_in_narrow_edge_channel_and_moves_off_keepout():
    spec = dict(pad_pitch_um=0.81, keepouts_um=[[20.0, 0.0, 100.0, 100.0]],
                tap_footprint=dict(core_um=[4.32, 4.32, 200.0, 200.0], keepout_halo_um=2.0, max_move_um=10.0))
    # 12 pads need 9.72+0.3+1.62 um: the 4.32..18 um edge channel holds it only when folded
    taps = [dict(id=0, x=6.0, y=50.0, node="A", pad=12), dict(id=1, x=103.0, y=50.0, node="A", pad=4),
            dict(id=2, x=150.0, y=150.0, node="A", pad=3)]
    out = reg_spine.legalize_tap_footprints([dict(t) for t in taps], spec)
    t0, t1, t2 = out
    assert len(t0["pad_xy"]) == 12 and all(4.32 <= x and x + 0.378 <= 18.0 for x, _ in t0["pad_xy"])
    assert t0["pad_xy"][-1][1] == t0["y"]                      # last pad on the driver row
    assert "pad_xy" not in t2 and "footprint_move_um" not in t2  # legal 1-row chain is untouched
    left = min(x for x, _ in t1["pad_xy"]) if "pad_xy" in t1 else t1["x"] - 4 * 0.81 - 0.3
    assert left >= 102.0 and abs(t1["x"] - 103.0) + abs(t1["y"] - 50.0) <= 10.0


def test_tap_footprint_fails_closed_without_room():
    import pytest
    spec = dict(keepouts_um=[[0.0, 0.0, 300.0, 300.0]],
                tap_footprint=dict(core_um=[0.0, 0.0, 300.0, 300.0], max_move_um=2.0))
    with pytest.raises(ValueError):
        reg_spine.legalize_tap_footprints([dict(id=0, x=150.0, y=150.0, node="A", pad=3)], spec)


def test_tap_footprint_move_budget_is_manhattan_not_square():
    import pytest
    # Only (+1,+1) clears the lower core edges. A square search accepted this
    # 2um movement despite the explicitly 1um Manhattan budget.
    spec=dict(site_um=[.01,.1], pad_pitch_um=.1,
              tap_footprint=dict(core_um=[5.6,5.6,7,7],tap_width_um=.1,
                                 margin_um=0,step_um=1,max_move_um=1))
    t=dict(id=0,x=5,y=5,node='A',pad=0)
    with pytest.raises(ValueError,match='no legal pad'):
        reg_spine.legalize_tap_footprints([dict(t)],spec)
    spec['tap_footprint']['max_move_um']=2
    out=reg_spine.legalize_tap_footprints([dict(t)],spec)
    assert (out[0]['x'],out[0]['y'])==(6,6)


def test_tap_footprint_budget_covers_written_rounding():
    import pytest
    spec=dict(tap_footprint=dict(core_um=[0,0,20,20],max_move_um=0))
    with pytest.raises(ValueError,match='no legal pad'):
        reg_spine.legalize_tap_footprints([dict(id=0,x=5.004,y=5.004,node='A',pad=0)],spec)


def test_tap_footprint_rejects_nonfinite_and_invalid_dimensions():
    import pytest
    base=dict(tap_footprint=dict(core_um=[0,0,20,20],max_move_um=1))
    for key,value in [('step_um',0),('step_um',-1),('step_um',float('nan')),
                      ('max_move_um',-1),('max_move_um',float('inf')),
                      ('tap_width_um',0),('margin_um',-1),('keepout_halo_um',float('nan'))]:
        spec=copy.deepcopy(base);spec['tap_footprint'][key]=value
        with pytest.raises(ValueError,match='invalid'):
            reg_spine.legalize_tap_footprints([],spec)
    for key,value in [('site_um',[0,.27]),('pad_pitch_um',-1)]:
        spec=copy.deepcopy(base);spec[key]=value
        with pytest.raises(ValueError,match='invalid'):
            reg_spine.legalize_tap_footprints([],spec)


def test_source_fixed_clock_homes_are_explicit_and_validated():
    import pytest
    trunk, taps, assign = reg_spine.plan(SPEC, _sinks())
    with tempfile.TemporaryDirectory() as d:
        reg_spine.write(d, trunk, taps, assign, SPEC)
        default = (Path(d) / 'reg_spine_plan.tcl').read_text()
        assert 'placement_status' not in default
        reg_spine.write(d, trunk, taps, assign, dict(SPEC, placement_status='FIRM'))
        assert (Path(d) / 'reg_spine_plan.tcl').read_text().replace('  placement_status FIRM\n', '') == default
        with pytest.raises(ValueError, match='placement_status'):
            reg_spine.write(d, trunk, taps, assign, dict(SPEC, placement_status='LOCKED'))
