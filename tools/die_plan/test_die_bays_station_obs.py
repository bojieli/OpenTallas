"""OT_TAP_STATION_OBS: the reserved clock-tap stations (die_bays.tcl lattice bays 3.24 x 0.81 um and die clock spots).

Default (switch unset or "full") must write the very same obstructions as before the switch existed (golden sha256 of the
mock run's obstruction stream, taken on the pre-switch script).  "cell+stack": M1 / M2 (the cell layers) as before, M3..top only as
the die via columns of the cell pins (0.162 x 0.180 um at both cell ends) grown by the layer spacing."""
import hashlib
import os
import shutil
import subprocess

import pytest

import die_bays as B
import test_die_bays as TB

# sha256 of the sorted "OBS <layer> x0 y0 x1 y1" stream + die_bays.tsv + "OT_DIE_BAYS" stdout lines of run(...) with the switch unset,
# MAX_ROUTING_LAYER M9, the mock die of test_die_bays (800 rows, no macros) plus two die clock spots; taken on the script BEFORE the switch.
GOLDEN_DEFAULT = "e2c5a4ae3d2ec30281a4b0b40b7d0125ea5cd6edc793e63202e60fa57fabcfaf"
SPOTS = "x0\ty0\tx1\ty1\n10.000\t20.250\t11.620\t20.520\n30.000\t40.500\t31.620\t40.770\n"


def run(tmp_path, switch=None, top="M9", spots=True):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    assert B.patch(tmp_path)
    mock = TB.MOCK.replace("source_env_var_if_exists POST_DETAIL_ROUTE_TCL\n", "")
    mock = mock.replace("proc odb::dbObstruction_create {args} { incr ::obstructions }",
                        "proc odb::dbObstruction_create {args} { incr ::obstructions; puts \"OBS [lindex $args 1] [lrange $args 2 end]\" }")
    (tmp_path / "mock.tcl").write_text(mock)
    chain = tmp_path / "post_pdn_bays_chain.tcl"
    chain.write_text(chain.read_text().replace("/work/", f"{tmp_path}/"))
    env = dict(os.environ, RESULTS_DIR=str(tmp_path), MAX_ROUTING_LAYER=top, POST_PDN_TCL=str(chain))
    env.pop("DIE_BAYS_EXTRA", None)
    env.pop("OT_TAP_STATION_OBS", None)
    env.pop("DIE_BAYS_SPOTS", None)
    if spots:
        (tmp_path / "spots.tsv").write_text(SPOTS)
        env["DIE_BAYS_SPOTS"] = str(tmp_path / "spots.tsv")
    if switch is not None:
        env["OT_TAP_STATION_OBS"] = switch
    r = subprocess.run([tclsh, str(tmp_path / "mock.tcl")], env=env, capture_output=True, text=True, timeout=300)
    return r


def obs_of(r):
    return [l.split() for l in r.stdout.split("\n") if l.startswith("OBS ")]


def digest(tmp_path, r):
    lines = sorted(l for l in r.stdout.split("\n") if l.startswith("OBS ") or l.startswith("OT_DIE_BAYS"))
    h = hashlib.sha256("\n".join(lines).encode() + (tmp_path / "die_bays.tsv").read_bytes())
    return h.hexdigest()


@pytest.mark.parametrize("switch", [None, "", "full"])
def test_default_output_is_byte_identical_to_the_pre_switch_script(tmp_path, switch):
    r = run(tmp_path, switch)
    assert r.returncode == 0, r.stderr
    assert "STATION_OBS" not in r.stdout
    assert digest(tmp_path, r) == GOLDEN_DEFAULT


def test_unknown_value_is_refused(tmp_path):
    r = run(tmp_path, "cell")
    assert r.returncode != 0 and "OT_TAP_STATION_OBS" in r.stderr


# --- cell+stack numbers (nm).  Column: clock_free_bays COL_W x COL_H = 162 x 180; pin bar centre 27 nm from the cell end (BUFx24 LEF: A bar
# x 18..36, Y bar x 1584..1602 of the 1620 wide cell); halo per layer: clock_bay_openings SPACING_HALO_NM, M10 / M11 stack13 FINE_W = 62.
COL_W, COL_H, BODY_W, ROW_H, PIN_CX = 162, 180, 1620, 270, 27
HALO = {3: 36, 4: 72, 5: 72, 6: 72, 7: 72, 8: 40, 9: 40, 10: 62, 11: 62}


def merge(ivs):
    out = []
    for a, b in sorted(ivs):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def expected(layer, rect):
    """independent derivation of the windows of one reserved rect (nm): 2 columns per cell, rows centred, grown by the spacing, merged"""
    x0, y0, x1, y1 = rect
    h = HALO[layer]
    xs = [(max(x0, c - COL_W // 2 - h), min(x1, c + COL_W // 2 + h)) for bx in range(x0, x1, BODY_W) for c in (bx + PIN_CX, bx + BODY_W - PIN_CX)]
    ys = [(max(y0, by + ROW_H // 2 - COL_H // 2 - h), min(y1, by + ROW_H // 2 + COL_H // 2 + h)) for by in range(y0, y1, ROW_H)]
    return sorted((a, b, c, d) for a, c in merge(xs) for b, d in merge(ys))


def reserved(sw):
    """[(kind, rect nm)] of die_bays.tsv"""
    rows = [l.split("\t") for l in (sw / "die_bays.tsv").read_text().split("\n")[1:] if l]
    return [(r[5], tuple(round(float(v) * 1000) for v in r[:4])) for r in rows if r[5] in ("clock", "die_clock")]


def test_cell_layers_keep_the_default_and_upper_layers_shrink_to_the_via_columns(tmp_path):
    base, sw = tmp_path / "d", tmp_path / "s"
    base.mkdir(), sw.mkdir()
    a, b = run(base, None, top="M11"), run(sw, "cell+stack", top="M11")
    assert a.returncode == 0 and b.returncode == 0, (a.stderr, b.stderr)
    assert "OT_DIE_BAYS_STATION_OBS mode=cell+stack" in b.stdout
    oa, ob = obs_of(a), obs_of(b)
    low = lambda o: sorted(x for x in o if x[1] in ("M1", "M2"))
    assert low(oa) == low(ob) and low(oa)                                   # cell layers: the same rectangles
    assert (base / "die_bays.tsv").read_bytes() == (sw / "die_bays.tsv").read_bytes()    # same stations, same placement blockages
    sites = reserved(sw)
    assert {k for k, _ in sites} == {"clock", "die_clock"} and any(r[2] - r[0] == 3240 and r[3] - r[1] == 810 for k, r in sites if k == "clock")
    for L in range(3, 12):
        want = []
        for kind, r in sites:
            want += expected(L, r) if kind == "clock" or kind == "die_clock" else []
        got = sorted(tuple(int(v) for v in (x[2], x[3], x[4], x[5])) for x in ob if x[1] == f"M{L}")
        assert got == sorted(want), L
        area = lambda o: sum((int(x[4]) - int(x[2])) * (int(x[5]) - int(x[3])) for x in o if x[1] == f"M{L}")
        assert 0 < area(ob) < area(oa), L


def test_one_bay_numbers(tmp_path):
    """the report numbers: M4 window groups of one 3.24 x 0.81 bay"""
    b = run(tmp_path, "cell+stack", top="M9", spots=False)
    kind, (x0, y0, x1, y1) = next(q for q in reserved(tmp_path) if q[0] == "clock")
    assert (x1 - x0, y1 - y0) == (3240, 810)
    w = expected(4, (x0, y0, x1, y1))
    assert [(c - a, d - b_) for a, b_, c, d in w] == [(108 + 72, 810), (216 + 144, 810), (108 + 72, 810)]
    assert expected(3, (x0, y0, x1, y1))[0][3] - expected(3, (x0, y0, x1, y1))[0][1] == 252      # M3: 180 + 2 x 36, rows stay separate
    assert len(expected(3, (x0, y0, x1, y1))) == 9


def test_a_rect_that_is_not_whole_bodies_keeps_the_full_rectangle(tmp_path):
    (tmp_path / "bad.tsv").write_text("x0\ty0\tx1\ty1\n50\t20.25\t52\t20.52\n")
    sw = tmp_path / "s"
    sw.mkdir()
    import test_die_bays_station_obs as me
    me.SPOTS, saved = (tmp_path / "bad.tsv").read_text(), me.SPOTS
    try:
        r = me.run(sw, "cell+stack")
    finally:
        me.SPOTS = saved
    assert r.returncode == 0, r.stderr
    got = [x for x in obs_of(r) if x[1] == "M5" and int(x[2]) == 50000]
    assert [(int(x[2]), int(x[3]), int(x[4]), int(x[5])) for x in got] == [(50000, 20250, 52000, 20520)]


def test_halo_table_matches_the_python_tables():
    import re

    import clock_bay_openings as O
    import clock_free_bays as C
    import stack13
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "die_bays.tcl")).read()
    m = re.search(r"array set ot_halo_nm \{([^}]*)\}", src)
    tcl = {int(k): int(v) for k, v in zip(*[iter(m.group(1).split())] * 2)}
    assert tcl == HALO
    for ln, nm in O.SPACING_HALO_NM.items():
        assert tcl[int(ln[1:])] == nm, ln
    assert tcl[10] == tcl[11] == round(stack13.FINE_W * 1000)
    assert (C.PIN_COL_W, C.PIN_COL_H) == (COL_W, COL_H)
    assert re.search(r"set ot_col_w \[ot_um 0\.162\]; set ot_col_h \[ot_um 0\.18\]; set ot_body_w \[ot_um 1\.62\]; set ot_pin_cx \[ot_um 0\.027\]", src)


def test_config_line_is_written_only_on_request(tmp_path):
    (tmp_path / "config.mk").write_text("export DESIGN_NAME = x\n")
    before = (tmp_path / "config.mk").read_bytes()
    assert not B.add_station_obs(tmp_path, "full")
    assert (tmp_path / "config.mk").read_bytes() == before
    assert B.add_station_obs(tmp_path, "cell+stack")
    assert (tmp_path / "config.mk").read_text().endswith("export OT_TAP_STATION_OBS = cell+stack\n")
    with pytest.raises(ValueError):
        B.add_station_obs(tmp_path, "cell")


def test_post_route_off_script_frees_the_stack_windows_only_with_the_switch(tmp_path):
    tclsh = shutil.which("tclsh")
    if not tclsh:
        pytest.skip("no tclsh")
    (tmp_path / "die_bays.tsv").write_text("x0_um\ty0_um\tx1_um\ty1_um\ttop_layer\tkind\n0.000\t0.000\t3.240\t0.810\tM9\tclock\n")
    here = os.path.dirname(os.path.abspath(__file__))
    mock = ("namespace eval ord {}\nproc ord::get_db_block {} { return blk }\n"
            "proc blk {m args} { switch $m { getDbUnitsPerMicron { return 1000 } getObstructions { return {o1 o2 o3} } } }\n"
            "foreach {o x0 x1} {o1 0 3240 o2 1512 1728 o3 5000 5100} {\n"
            "  proc $o {m} \"return q_$o\"\n"
            "  proc q_$o {m} \"return \\[dict get {xMin $x0 yMin 0 xMax $x1 yMax 810} \\$m\\]\"\n}\n"
            "namespace eval odb {}\nproc odb::dbObstruction_destroy {o} { puts \"GONE $o\" }\n"
            "source %s/die_bays_off.tcl\n" % here)
    (tmp_path / "off.tcl").write_text(mock)
    out = {}
    for sw in (None, "cell+stack"):
        env = dict(os.environ, RESULTS_DIR=str(tmp_path))
        env.pop("OT_TAP_STATION_OBS", None)
        if sw:
            env["OT_TAP_STATION_OBS"] = sw
        r = subprocess.run([tclsh, str(tmp_path / "off.tcl")], env=env, capture_output=True, text=True, timeout=60)
        assert r.returncode == 0, r.stderr
        out[sw] = sorted({l for l in r.stdout.split("\n") if l.startswith("GONE")})
    assert out[None] == ["GONE o1"]                       # default: only the full rectangle (bay key), as before
    assert out["cell+stack"] == ["GONE o1", "GONE o2"]     # switch: the window inside the bay too, never the unrelated one


@pytest.mark.parametrize("switch", [None, "full", "cell+stack"])
def test_type_kit_config_carries_the_switch_only_when_asked(tmp_path, monkeypatch, switch):
    import json
    from pathlib import Path

    import gen_phys
    import schema
    monkeypatch.setenv("OT_GEN_DIE_BAYS", "1")
    monkeypatch.delenv("OT_TAP_STATION_OBS", raising=False)
    if switch:
        monkeypatch.setenv("OT_TAP_STATION_OBS", switch)
    plan = Path(__file__).parent / "examples" / "tiny_plan.json"
    kit = gen_phys.write_type_kit(schema.Plan(json.loads(plan.read_text())), "mid", str(tmp_path), [])
    cfg = (kit / "config.mk").read_text()
    assert ("export OT_TAP_STATION_OBS = cell+stack" in cfg) == (switch == "cell+stack")
    assert "OT_TAP_STATION_OBS" not in cfg or switch == "cell+stack"
