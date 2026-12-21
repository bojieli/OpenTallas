"""Deterministic row search and pre-CTS guard checks."""
from pathlib import Path
import shutil
import subprocess

import pytest

from repeater_rows import load, solve


def case(count=1):
    yield "G\t50\t250\t1000"
    for y in range(0, 1210000, 10000):
        orientation = "MX" if y % 20000 else "R0"
        yield f"R\t0\t{y}\t1000000\t{y+250}\t{orientation}"
    # An unaligned hard blockage and a full-width missing section.
    yield "B\t499001\t302500\t510990\t551100"
    yield "B\t0\t598800\t1000000\t600500"
    for r in range(count):
        for j in range(7):
            x = (100000 if j % 2 else 900000) + r*1000
            yield f"B\t{x}\t{j*200000}\t{x+400}\t{j*200000+250}"
    for r in range(count):
        for j in range(7):
            x = (100000 if j % 2 else 900000) + r*1000
            yield f"W\t{x}\t{j*200000}\t{x+400}\t{j*200000+250}\tblock{r}/wire{j}"
        yield "E"
    yield "END"


def test_strict_improvement_on_disjoint_empty_spans():
    rows, orient, runs, pitch, origin, dbu = load(case(3))
    args = rows, orient, runs, pitch, origin, dbu
    moves = solve(*args)
    assert moves and moves == solve(*args)
    targets = {}
    for n, x, y, u, v in moves:
        assert not n.endswith(("wire0", "wire6"))
        assert orient[y] == orient[v]
        assert (u-origin) % pitch == 0
        assert any(a <= u-pitch and u+400+pitch <= b for a, b in rows[v])
        assert all(abs(u-other) >= 500 for other in targets.get(v, []))
        targets.setdefault(v, []).append(u)
    assert {m[0].split("/")[0] for m in moves} == {"block0", "block1", "block2"}


def test_no_crowding_or_shortcut_through_blockages():
    lines = list(case())
    lines.insert(-1, "B\t0\t0\t1000000\t1210000")
    assert not solve(*load(lines))
    assert not solve(*load(case(0)))


@pytest.mark.parametrize("edit", ["end", "mixed", "off_grid", "truncated_run"])
def test_incomplete_or_incompatible_export(edit):
    lines = list(case())
    if edit == "end":
        lines.pop()
    elif edit == "mixed":
        lines.insert(1, "R\t0\t0\t1000000\t250\tMX")
    elif edit == "off_grid":
        lines[2] = lines[2].replace("1000000", "1000001")
    else:
        lines.pop(-2)
    with pytest.raises(ValueError):
        load(lines)


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_no_edits_on_source_or_stale_snapshot(tmp_path):
    script = Path(__file__).with_name("repeater_rows.tcl")
    path = tmp_path / "moves"
    path.write_text("SOURCE\twrong\n")
    code = f"""
source {{{script}}}
namespace eval ord {{proc get_db_block {{}} {{return block}}}}
proc repeater_rows::write_snapshot {{f mode}} {{puts $f different; close $f}}
puts [catch {{repeater_rows::apply {{{path}}}}} msg]
puts $msg
"""
    r = subprocess.run(["tclsh"], input=code, capture_output=True, text=True, timeout=10)
    assert not r.stderr
    assert r.stdout.splitlines() == ["1", "repeater_rows: stale source snapshot"]


@pytest.mark.parametrize("record", [
    "B\t0\t0\t1\t1",
    "R\t0\t0\t1000\t250\tR0",
    "R\t0\t0\t1000\t250\tMY",
    "R\t0\t0\t1000\t250",
])
def test_invalid_grid_prefix(record):
    lines = list(case())
    lines.insert(1, record)
    with pytest.raises(ValueError):
        load(lines)


def test_duplicate_cell():
    lines = list(case())
    lines.insert(-2, lines[-3])
    with pytest.raises(ValueError, match="invalid cell"):
        load(lines)


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("extra,error", [
    ("", ""),
    ("wire1\t0\t0\t50\t0", "invalid cell"),
    ("wire2\t0\t0\t100\t0", "unsafe control tree"),
    ("wire3\t0\t0\t100\t0", "invalid cell"),
    ("wire4\t0\t0\tbad\t0", "invalid cell"),
    ("wire5\t0\t0\t100\t0", "invalid cell"),  # outside run interiors
])
def test_replay_preflights_entire_plan(tmp_path, extra, error):
    from hashlib import sha256
    script = Path(__file__).with_name("repeater_rows.tcl")
    path = tmp_path / "moves"
    digest = sha256(b"snapshot\n").hexdigest()
    path.write_text(f"SOURCE\t{digest}\nwire1\t0\t0\t50\t0\n{extra}")
    code = f"""
source {{{script}}}
namespace eval ord {{proc get_db_block {{}} {{return block}}}}
proc repeater_rows::write_snapshot {{f mode}} {{puts $f snapshot; close $f; return {{wire1 1 wire2 1 wire3 1 wire4 1}}}}
proc repeater_rows::movable {{i mode}} {{expr {{$i ne "wire3"}}}}
namespace eval return_branch {{
    proc output {{i}} {{return $i}}
    proc key {{n}} {{return data}}
    proc data_tree {{i}} {{expr {{$i ne "wire2"}}}}
}}
proc block {{method name}} {{return $name}}
proc inst {{method args}} {{
    if {{$method eq "getLocation"}} {{return {{0 0}}}}
    puts "$method $args"
}}
foreach n {{wire1 wire2 wire3 wire4}} {{interp alias {{}} $n {{}} inst}}
proc check_placement {{arg}} {{puts "check $arg"}}
if {{[catch {{repeater_rows::apply {{{path}}}}} msg]}} {{puts $msg}}
"""
    r = subprocess.run(["tclsh"], input=code, capture_output=True, text=True, timeout=10)
    assert not r.stderr
    if error:
        assert r.stdout.startswith("repeater_rows: " + error)
        assert "setLocation" not in r.stdout
    else:
        assert r.stdout.splitlines() == [
            "setLocation 50 0", "check -verbose", "REPEATER_ROWS moved 1 buffers"]


def test_conflicting_repeaters_can_use_distinct_sites():
    # Four spare sites for five interior buffers. A shortest placement
    # without conflict checks assigns two stages to y = 1000 um.
    rows = {y: [(499950, 500550)] for y in [200000, 400000, 600000, 1000000]}
    orient = {j*200000: "R0" for j in range(7)}
    run = [(f"wire{i}", x, 200000*i, 400)
           for i, x in enumerate([500000, 800000, 200000, 800000, 200000, 800000, 500000])]
    args = rows, orient, [run], 50, 0, 1000
    moves = solve(*args)
    assert moves == solve(*args)
    assert len(moves) == 4
    assert {(u, v) for _, _, _, u, v in moves} == {(500000, y) for y in rows}
    assert all(n not in {"wire0", "wire6"} for n, *_ in moves)


def test_short_hops_detour_only_in_opt_in_mode():
    # The longest hop is 120 um, but the path turns twice.
    grid = [x for x in case() if x.startswith(("G", "R"))]
    grid += ["B\t0\t0\t400\t250"]
    seq = [400000, 300000, 180000, 260000, 360000, 450000, 550000]
    cells = [f"W\t{x}\t0\t{x+400}\t250\twire{j}" for j, x in enumerate(seq)]
    blocks = [x.replace("W", "B").rsplit("\t", 1)[0] for x in cells]
    source = grid + blocks + cells
    assert not solve(*load(source + ["E", "END"]))
    moves = solve(*load(source + ["V4N", "END"]))
    assert moves
    assert {edit[0] for edit in moves}.isdisjoint({"wire0", "wire6"})


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
def test_v4n_data_guard(tmp_path):
    code = r"""
source loop_strip.tcl
source return_branch.tcl
source repeater_rows.tcl
proc obj {id method args} {
    return [dict get $::test $id $method {*}$args]
}
proc put {id args} {
    interp alias {} $id {} obj $id
    dict set ::test $id {*}$args
}
set stem pd3_i_vport_E_N_vo_d3_161_pvg2_p2_141
put src getName "u_bound.u_fl_${stem}_i/q\$_DLATCH_N_"
put dst getName "u_bound.u_${stem}_sg0.q\$_DFF_P_"
foreach {id name} {src DLLx3_ASAP7_75t_R dst DFFHQNx1_ASAP7_75t_R buf BUFx4_ASAP7_75t_L} {
    put $id getMaster m$id
    put m$id getName $name
}
foreach {id cell net name io} {q src ni Q OUTPUT a buf ni A INPUT y buf no Y OUTPUT d dst no D INPUT} {
    put $id getInst $cell
    put $id getNet $net
    put $id getIoType $io
    put $id isClocked 0
    put $id getMTerm m$id
    put m$id getName $name
}
foreach {id terms} {ni {q a} no {y d}} {
    put $id getITerms $terms
    put $id getSigType SIGNAL
    put $id isDoNotTouch 0
    put $id isSpecial 0
    put $id getBTerms {}
    put $id getName $id
}
put buf getName place502557
put buf getPlacementStatus PLACED
put buf isDoNotTouch 0
put buf getITerms {a y}
put buf findITerm A a
put buf findITerm Y y
proc allowed {} {
    expr {[repeater_rows::movable buf v4n_data] && [repeater_rows::anchors {buf}] eq "src dst"}
}
if {![allowed] || [repeater_rows::movable buf]} {error "opt-in failure"}
set valid $test
foreach change {
    {no getITerms {y d extra}} {ni getITerms {q a extra}} {no getBTerms port}
    {ni getSigType POWER} {no getSigType GROUND} {ni getSigType CLOCK}
    {ni getName u/rst_n} {no getName VDD} {no getName clk2}
    {ni isSpecial 1} {no isDoNotTouch 1} {buf isDoNotTouch 1}
    {buf getPlacementStatus LOCKED} {d isClocked 1} {md getName RESET}
    {md getName SE} {mq getName QN} {mdst getName ICG}
    {msrc getName INVx1_ASAP7_75t_R} {dst getName other}
    {buf getName hold1} {buf getName x/place1}
} {
    set test $valid
    put {*}$change
    if {[allowed]} {error "unsafe move: $change"}
}
set test $valid
put src getName {u_bound.u_fl_pd3_i_astk_W_u_strip_g_er_chain_u_er_g_owner_N_u_owner_response_data_p_154_pvg2_p1_71_i/q$_DLATCH_N_}
if {[allowed]} {error "accepted mismatched launch and capture"}
put dst getName {u_bound.u_pd3_i_astk_W_u_strip_g_er_chain_u_er_g_owner_N_u_owner_response_data_p_154_pvg2_p1_71_sg0.q$_DFF_P_}
if {![allowed]} {error "matching ASTK pair rejected"}
puts PASS
"""
    script = tmp_path / "guard.tcl"
    script.write_text(code)
    test = subprocess.run(["tclsh", script], cwd=Path(__file__).parent,
                          capture_output=True, text=True, timeout=10)
    assert test.returncode == 0, test.stderr
    assert test.stdout.strip() == "PASS"


@pytest.mark.skipif(not shutil.which("tclsh"), reason="no tclsh")
@pytest.mark.parametrize("top,mode", [("other", "v4n_data"), ("kv3_pv_v4n", "typo")])
def test_mismatched_profile_fails_closed(tmp_path, top, mode):
    script = Path(__file__).with_name("repeater_rows.tcl")
    code = f"""
source {{{script}}}
namespace eval ord {{proc get_db_block {{}} {{return block}}}}
proc block {{method}} {{return {top}}}
puts [catch {{repeater_rows::export {{{tmp_path / "snapshot"}}} {mode}}} msg]
puts $msg
"""
    result = subprocess.run(["tclsh"], input=code, text=True, capture_output=True, timeout=10)
    assert result.stdout.splitlines() == ["1", "repeater_rows: unsupported mode or design"]
    assert not result.stderr


def corridor():
    yield "G\t50\t250\t1000"
    for y in range(0, 1210000, 10000):
        yield f"R\t0\t{y}\t1000000\t{y+250}\t{'MX' if y % 20000 else 'R0'}"
    yield "B\t650000\t250000\t1000000\t950000"
    blocks = []
    for i in range(2):
        run = []
        for j, x in enumerate((900000, 100000, 600000, 100000, 600000, 100000, 900000)):
            x += 1000*i
            y = j*200000
            box = f"{x}\t{y}\t{x+400}\t{y+250}"
            yield "B\t" + box
            run.append(f"W\t{box}\tblock{i}/wire{j}")
        blocks.extend(run + ["E"])
    yield from blocks
    yield "END"


def test_refine_one_run_around_macro():
    from repeater_rows import refine

    args = load(corridor())
    rows, orient, runs, pitch, origin, dbu = args
    before = solve(*args)
    after = refine(*args, first="block0/wire0")
    assert after == refine(*load(corridor()), first="block0/wire0")
    fixed = [m for m in before if m[0].startswith("block1/")]
    assert fixed and after[:len(fixed)] == fixed
    occupied = set()
    for name, x, y, u, v in after:
        assert not name.endswith(("wire0", "wire6"))
        assert orient[v] == orient[y] and (u-origin) % pitch == 0
        assert any(a <= u-pitch and u+400+pitch <= b for a, b in rows[v])
        used = {(i, v) for i in range(u-pitch, u+400+pitch, pitch)}
        assert not used & occupied
        occupied.update(used)

    def metrics(moves):
        sites = {name: (u, v) for name, x, y, u, v in moves}
        pts = [sites.get(n, (x, y)) for n, x, y, w in runs[0]]
        lengths = [(abs(x-a)+abs(y-b))/dbu for (x, y), (a, b) in zip(pts, pts[1:])]
        return sum(lengths), max(lengths), sum(v*v for v in lengths)

    assert all(a < b for a, b in zip(metrics(after), metrics(before)))


def test_refine_keeps_baseline_without_strict_improvement():
    from repeater_rows import refine

    args = load(case())
    baseline = solve(*args)
    assert baseline and refine(*args, first="block0/wire0") == baseline


@pytest.mark.parametrize("kind", ["typo", "interior", "anchored", "no_base"])
def test_refine_invalid_selection_no_output(tmp_path, monkeypatch, kind):
    from repeater_rows import main

    name = "block0/wire0"
    records = list(case())
    if kind == "typo":
        name = "absent"
    elif kind == "interior":
        name = "block0/wire1"
    elif kind == "anchored":
        records[-2] = "V4N"
    else:
        records.insert(-1, "B\t0\t0\t1000000\t1210000")
    source = tmp_path / "source"
    out = tmp_path / "moves"
    source.write_text("\n".join(records) + "\n")
    monkeypatch.setattr("sys.argv", ["script", str(source), str(out), "--refine-run", name])
    with pytest.raises(ValueError):
        main()
    assert not out.exists()


def test_equal_total_length_does_not_count_as_progress():
    from repeater_rows import refine

    # A different summation order made equal lengths look strictly shorter in µm.
    lines = ["G\t54\t270\t1000"]
    lines.extend(f"R\t0\t{y}\t972000\t{y+270}\tR0" for y in range(0, 729001, 27000))
    for x, y, right in [(232578, 378000, 332578), (551286, 189000, 651286),
                        (518454, 594000, 618454), (166698, 81000, 283762),
                        (316440, 108000, 416440)]:
        lines.append(f"B\t{x}\t{y}\t{right}\t{y+120000}")
    positions = [(105300, 0), (220914, 540000), (714744, 459000), (29808, 162000),
                 (475362, 594000), (356292, 594000), (842562, 729000)]
    boxes = [f"{x}\t{y}\t{x+324}\t{y+270}" for x, y in positions]
    lines.extend(f"B\t{box}" for box in boxes)
    lines.extend(f"W\t{box}\tw{i}" for i, box in enumerate(boxes))
    args = load(lines + ["E", "END"])
    baseline = solve(*args)
    assert baseline and refine(*args, first="w0") == baseline


def test_half_dbu_centres_and_large_squared_scores():
    from repeater_rows import _metrics

    run = [("a", 0, 0, 21), ("b", 1, 1, 22), ("c", 2, 0, 21)]
    delta = 2*2_000_000_000 + 3
    assert _metrics(run, {"b": (2_000_000_000, 1)}) == (
        2*delta-4, delta, delta**2 + (delta-4)**2)
