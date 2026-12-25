"""The names in macro_ff_pre_grt.tcl follow the libraries that are in the kit, and only proven libraries get through."""
import hashlib
import json
import os
import re
import shutil
import subprocess

import pytest

import gen_phys as G
import macro_ff_refresh as M

MACROS = [(f"u_{c}", c, f"{c}.lef", f"{c}_tt.lib", 0, 0, "R0") for c in ("leaf", "leaf_b")]
DB = {"leaf": "a" * 64, "leaf_b": "b" * 64}


def lib(kd, core, corner, name, extra=""):
    p = kd / "macros" / f"{core}_{corner}.lib"
    p.write_text(f"library ({name}) {{ cell ({core}) {{ {extra} }} }}")
    return hashlib.sha256(p.read_bytes()).hexdigest()


def kit(tmp_path):
    """a generated kit, then swapped: proven libraries, whose library name ends in the corner"""
    kd = tmp_path / "kit"
    (kd / "macros").mkdir(parents=True)
    for c in DB:
        for corner in ("ff", "tt"):
            lib(kd, c, corner, c)
    G.macro_ff_repair_stage(kd, MACROS, [f"/work/macros/{c}_tt.lib" for c in DB])
    (kd / "config.mk").write_text("".join(
        f"export {v} = $(X) " + " ".join(f"/work/macros/{c}_{k}.lib" for c in DB) + "\n" for v, k in (("BC_LIB_FILES", "ff"), ("TC_LIB_FILES", "tt"))))
    with (kd / M.GUARD).open("a") as f:
        f.write("source /work/added_later.tcl\n")
    os.utime(kd / M.GUARD, (1000, 1000))
    rows = [dict(core=c, counted_db_sha256=DB[c], note="", **{f"{k}_sha256": lib(kd, c, k, f"{c}_{k}", "proven") for k in ("ff", "tt")}) for c in DB]
    return kd, rows


def table(kd, rows):
    p = kd.parent / "proof.tsv"
    cols = ["core", "counted_db_sha256", "ff_sha256", "tt_sha256", "note"]
    p.write_text("\n".join(["\t".join(cols)] + ["\t".join(r[c] for c in cols) for r in rows]) + "\n")
    return str(p)


def guard_stops(kd):
    """run the real file with tclsh against the libraries of the kit; -> the error or None"""
    if not shutil.which("tclsh"):
        pytest.skip("no tclsh")
    name = re.compile(r"library .(\w+)")
    cells = " ".join(f"{name.search(p.read_text())[1]}/{p.name[:-7]}" for p in (kd / "macros").glob("*_ff.lib"))
    t = kd / "probe.tcl"
    t.write_text(f"set all {{{cells}}}\n" + r'''
proc get_lib_cells {q pat} {global all; set r {}; foreach c $all {if {[string match $pat $c]} {lappend r $c}}; return $r}
proc get_full_name {c} {return $c}
rename source real_source
proc source {f} {}
if {[catch {real_source "$::env(GUARD)"} e]} {puts "STOP $e"}
''')
    p = subprocess.run(["tclsh", str(t)], capture_output=True, text=True, check=True,
                       env=dict(os.environ, CORNER="BC", CORNERS="bc", OT_MACRO_FF_BASE_PRE_GRT="x", GUARD=str(kd / M.GUARD)))
    m = re.search("STOP (.*)", p.stdout)
    assert m or "inventory PASS" in p.stdout
    return m and m[1]


def test_swapped_kit_stops_before_and_passes_after(tmp_path):
    kd, rows = kit(tmp_path)
    assert guard_stops(kd) == "MACRO_FF wrong or ambiguous cell leaf"
    assert M.main([str(kd), "--proof", table(kd, rows)]) == 0
    assert guard_stops(kd) is None
    rec = json.loads((kd / M.RECEIPT).read_text())
    assert rec["written"] and rec["cores"]["leaf"]["proven_db"] == DB["leaf"] and rec["cores"]["leaf"]["now"] == "leaf_ff/leaf"


def test_result_equals_a_new_generation_and_keeps_other_lines_and_time(tmp_path):
    kd, rows = kit(tmp_path)
    before = (kd / M.GUARD).read_text()
    assert M.main([str(kd), "--proof", table(kd, rows)]) == 0
    got, mtime = (kd / M.GUARD).read_text(), (kd / M.GUARD).stat().st_mtime
    assert mtime == 1000 and (kd / (M.GUARD + ".orig")).read_text() == before
    G.macro_ff_repair_stage(kd, MACROS, [f"/work/macros/{c}_tt.lib" for c in DB])
    assert got == (kd / M.GUARD).read_text() + "source /work/added_later.tcl\n"


def test_check_reports_and_writes_nothing(tmp_path):
    kd, rows = kit(tmp_path)
    before = {p.name: p.read_bytes() for p in kd.iterdir() if p.is_file()}
    assert M.main([str(kd), "--proof", table(kd, rows), "--check"]) == 3
    assert {p.name: p.read_bytes() for p in kd.iterdir() if p.is_file()} == before


@pytest.mark.parametrize("case", ["other_ff", "other_tt", "mixed_rows", "no_row", "invalid_row", "two_databases"])
def test_unproven_library_stops_and_writes_nothing(tmp_path, case, capsys):
    kd, rows = kit(tmp_path)
    if case in ("other_ff", "other_tt"):
        rows[0][f"{case[-2:]}_sha256"] = "c" * 64
    elif case == "mixed_rows":
        rows += [dict(rows[0], ff_sha256="c" * 64, counted_db_sha256="d" * 64)]
        rows[0]["tt_sha256"] = "e" * 64
    elif case == "no_row":
        rows = rows[1:]
    elif case == "invalid_row":
        rows[0]["note"] = "INVALID: other database"
    else:
        rows += [dict(rows[0], counted_db_sha256="d" * 64)]
    before = (kd / M.GUARD).read_text()
    t = table(kd, rows)
    assert M.main([str(kd), "--proof", t]) == 4
    why = dict(other_ff="ff differ(s)", other_tt="tt differ(s)", mixed_rows="different rows", no_row="no valid row", invalid_row="no valid row",
               two_databases="2 databases")[case]
    assert why in capsys.readouterr().out
    assert (kd / M.GUARD).read_text() == before and not (kd / M.RECEIPT).exists()
    assert M.main([str(kd), "--proof", t, "--accept-unproven", "leaf_b"]) == 4      # another core does not help
    assert M.main([str(kd), "--proof", t, "--accept-unproven", "leaf"]) == 0
    assert json.loads((kd / M.RECEIPT).read_text())["cores"]["leaf"]["accepted"] is True


@pytest.mark.parametrize("case", ["tt_missing", "ff_other_cell", "edited_guard", "not_a_list", "unknown_accept", "tt_other_cell"])
def test_unusable_input_is_an_error(tmp_path, case):
    kd, rows = kit(tmp_path)
    t, more = table(kd, rows), []
    if case == "tt_missing":
        (kd / "macros/leaf_tt.lib").unlink()
    elif case in ("ff_other_cell", "tt_other_cell"):
        (kd / f"macros/leaf_{case[:2]}.lib").write_text("library (x) { cell (other) {} }")
    elif case == "edited_guard":
        (kd / M.GUARD).write_text((kd / M.GUARD).read_text().replace("|| [get_full_name", "||  [get_full_name", 1))
    elif case == "not_a_list":
        (kd.parent / "proof.tsv").write_text("a\tb\n1\t2\n")
    else:
        more = ["--accept-unproven", "nobody"]
    before = (kd / M.GUARD).read_text()
    assert M.main([str(kd), "--proof", t, *more]) == 1
    assert (kd / M.GUARD).read_text() == before and not (kd / M.RECEIPT).exists()


def test_generated_text_is_unchanged():
    assert M.guard_text({"b": "B/b", "a": "A/a"}) == (
        'if {$::env(CORNER) ne "BC" || $::env(CORNERS) ne "bc"} {error "MACRO_FF wrong repair mode"}\n'
        'set cells [get_lib_cells -quiet */a]\n'
        'if {[llength $cells] != 1 || [get_full_name [lindex $cells 0]] ne "A/a"} {error "MACRO_FF wrong or ambiguous cell a"}\n'
        'set cells [get_lib_cells -quiet */b]\n'
        'if {[llength $cells] != 1 || [get_full_name [lindex $cells 0]] ne "B/b"} {error "MACRO_FF wrong or ambiguous cell b"}\n'
        'puts "MACRO_FF actual FF master inventory PASS"\n'
        'source $::env(OT_MACRO_FF_BASE_PRE_GRT)\n')
