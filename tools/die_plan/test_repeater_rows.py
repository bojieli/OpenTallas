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
proc repeater_rows::write_snapshot {{f}} {{puts $f different; close $f}}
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
proc repeater_rows::write_snapshot {{f}} {{puts $f snapshot; close $f; return {{wire1 1 wire2 1 wire3 1 wire4 1}}}}
proc repeater_rows::movable {{i}} {{expr {{$i ne "wire3"}}}}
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
