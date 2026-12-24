"""TT-MACRO-PINS: ep_tt.tsv lists the setup endpoints that are input pins of a macro, whatever their slack, after the unchanged rows.
Runs the REAL EP_TT_TCL in OpenROAD (skipped when openroad is absent); mutants of the Tcl must turn the checks red."""
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import hold_eco_internal_run as H
import signoff

OR = shutil.which("openroad")
pytestmark = pytest.mark.skipif(not OR, reason="no openroad")

LIB = """library(m) {
 time_unit : "1ps"; voltage_unit : "1V"; current_unit : "1mA"; capacitive_load_unit(1,ff); pulling_resistance_unit : "1kohm";
 nom_process : 1; nom_temperature : 25; nom_voltage : 1;
 input_threshold_pct_rise : 50; input_threshold_pct_fall : 50; output_threshold_pct_rise : 50; output_threshold_pct_fall : 50;
 slew_lower_threshold_pct_rise : 20; slew_upper_threshold_pct_rise : 80; slew_lower_threshold_pct_fall : 20; slew_upper_threshold_pct_fall : 80;
 lu_table_template(t) { variable_1 : input_net_transition; index_1("1,100"); }
 lu_table_template(c) { variable_1 : related_pin_transition; index_1("1,100"); }
 cell(DFF) { area : 1;
  pin(CK) { direction : input; clock : true; capacitance : 1; }
  pin(D) { direction : input; capacitance : 1;
   timing() { related_pin : "CK"; timing_type : setup_rising; rise_constraint(c) { index_1("1,100"); values("20,20"); } fall_constraint(c) { index_1("1,100"); values("20,20"); } } }
  pin(Q) { direction : output; function : "D"; capacitance : 0;
   timing() { related_pin : "CK"; timing_type : rising_edge; cell_rise(t) { index_1("1,100"); values("30,30"); } cell_fall(t) { index_1("1,100"); values("30,30"); }
    rise_transition(t) { index_1("1,100"); values("5,5"); } fall_transition(t) { index_1("1,100"); values("5,5"); } } } }
 cell(CORE) { area : 1;
  pin(CK) { direction : input; clock : true; capacitance : 1; }
  pin(c_i) { direction : input; capacitance : 1;
   timing() { related_pin : "CK"; timing_type : setup_rising; rise_constraint(c) { index_1("1,100"); values("20,20"); } fall_constraint(c) { index_1("1,100"); values("20,20"); } } }
  pin(nochk) { direction : input; capacitance : 1; }
  pin(q) { direction : output; function : "nochk"; capacitance : 0;
   timing() { related_pin : "CK"; timing_type : rising_edge; cell_rise(t) { index_1("1,100"); values("30,30"); } cell_fall(t) { index_1("1,100"); values("30,30"); }
    rise_transition(t) { index_1("1,100"); values("5,5"); } fall_transition(t) { index_1("1,100"); values("5,5"); } } } } }
"""
LEF = """VERSION 5.8 ;
BUSBITCHARS "[]" ;
DIVIDERCHAR "/" ;
UNITS DATABASE MICRONS 1000 ; END UNITS
MANUFACTURINGGRID 0.001 ;
LAYER M1 TYPE ROUTING ; DIRECTION HORIZONTAL ; PITCH 0.1 ; WIDTH 0.05 ; END M1
SITE s CLASS CORE ; SIZE 0.1 BY 0.1 ; END s
MACRO DFF CLASS CORE ; SIZE 0.2 BY 0.1 ; SITE s ; ORIGIN 0 0 ; SYMMETRY X Y ;
 PIN CK DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 0 0.05 0.05 ; END END CK
 PIN D DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0.05 0 0.1 0.05 ; END END D
 PIN Q DIRECTION OUTPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0.1 0 0.15 0.05 ; END END Q
END DFF
MACRO CORE CLASS BLOCK ; SIZE 10 BY 10 ; ORIGIN 0 0 ; SYMMETRY X Y ;
 PIN CK DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 0 0.1 0.1 ; END END CK
 PIN c_i DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 1 0.1 1.1 ; END END c_i
 PIN nochk DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 2 0.1 2.1 ; END END nochk
 PIN q DIRECTION OUTPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 3 0.1 3.1 ; END END q
END CORE
END LIBRARY
"""
# real cores have escaped bracket/dot names (g_rb[0].g_single.g_col[0].u_leaf); two of them have a pin above the 600 ps cut, one has a pin inside it
V = """module top(input ck, input d, input d2, output q, output q2, output q3, output q4);
 wire x;
 DFF f0 (.CK(ck), .D(d), .Q(q2));
 CORE \\core[3] (.CK(ck), .c_i(d), .nochk(d), .q(q));
 CORE \\g_r[0].u_b (.CK(ck), .c_i(d), .nochk(d), .q(q3));
 CORE \\in.cut (.CK(ck), .c_i(d2), .nochk(d), .q(q4));
endmodule
"""
# the macro pins as get_full_name writes them
PINS = ["core[3]/c_i", "g_r[0].u_b/c_i"]
PIN = PINS[0]
INCUT = "in.cut/c_i"
SDC = ("create_clock -period 1000 [get_ports ck]\nset_input_delay 100 -clock ck [get_ports d]\nset_input_delay 500 -clock ck [get_ports d2]\nset_output_delay 400 -clock ck [get_ports {q q2 q3 q4}]\n"
       "set_output_delay 100 -clock ck [get_pins {g_r\\[0\\].u_b/q}]\n")
NO_MACRO_V = "module top(input ck, input d, output q);\n wire x; assign x = d; assign q = x;\nendmodule\n"


def run(d, tcl, verilog=V):
    d = Path(d)
    (d / "out").mkdir(parents=True, exist_ok=True)
    for n, t in (("m.lib", LIB), ("t.lef", LEF), ("t.v", verilog), ("c.sdc", SDC)):
        (d / n).write_text(t)
    tcl = tcl.replace("/out/", str(d / "out") + "/")

    def go(text):
        (d / "s.tcl").write_text("read_lef %s/t.lef\nread_liberty %s/m.lib\nread_verilog %s/t.v\nlink_design top\nread_sdc %s/c.sdc\n"
                                 "proc so {args} {puts \"SO $args\"}\n%s\n" % (d, d, d, d, text))
        r = subprocess.run([OR, "-no_init", "-no_splash", "-exit", str(d / "s.tcl")], capture_output=True, text=True, cwd=d)
        return r.stdout + r.stderr
    log = go(tcl)
    if "not a known keyword" in log:                        # a local OpenROAD that spells the flag -group_count (production: -group_path_count)
        log = go(tcl.replace("-group_path_count", "-group_count"))
    tsv = d / "out" / "ep_tt.tsv"
    return log, (tsv.read_text() if tsv.is_file() else "")


def old_tcl():
    """the dump block as it was before this change: the new block with the appended macro part cut off"""
    return signoff.ep_dump_tcl("tt").split("# TT-MACRO-PINS", 1)[0]


OLD_ROWS = ["endpoint\ttt_setup_slack_ps", "in.cut/c_i\t480.00", "q\t570.00", "q2\t570.00", "q3\t570.00", "q4\t570.00"]


def verdict(tmp_path, tcl):
    """(ok, why): the old block's rows are exactly OLD_ROWS (the in-cut macro pin among them, once); the two macro pins above the cut follow with
    their slack and SO EP_DUMP tt_macro says 2; the std-cell flop D (880, above the cut), the no-arc pin and macro outputs are never listed"""
    _l, old = run(tmp_path / "old", old_tcl())
    log, new = run(tmp_path / "new", tcl)
    ol, nl = old.splitlines(), new.splitlines()
    if ol != OLD_ROWS or nl[:len(ol)] != ol:
        return False, "existing rows changed %r" % ol
    extra = nl[len(ol):]
    if sorted(r.split("\t")[0] for r in extra) != PINS or any(r.split("\t")[1] != "880.00" for r in extra):
        return False, "macro rows %r" % extra
    if "SO EP_DUMP tt_macro 2\n" not in log or "SO EP_DUMP tt 5 " not in log or log.count("SO EP_DUMP error") or len(nl) != len(set(nl)):
        return False, "count lines / duplicates"
    return True, ""


def test_macro_setup_pin_is_in_the_dump_after_unchanged_rows(tmp_path):
    ok, why = verdict(tmp_path, signoff.ep_dump_tcl("tt"))
    assert ok, why
    old = (tmp_path / "old/out/ep_tt.tsv").read_text()
    assert old.splitlines()[0] == "endpoint\ttt_setup_slack_ps" and "q\t570.00" in old and "core" not in old and "g_r" not in old   # the bug: not dumped before


def test_readers_accept_the_new_rows(tmp_path):
    run(tmp_path, signoff.ep_dump_tcl("tt"))
    tsv = tmp_path / "out" / "ep_tt.tsv"
    assert H.unknown_setup(tsv, [(p, 1) for p in PINS + [INCUT]]) == []
    assert H.supplied_room(tsv, [(PIN, 1)], 100.0, 132.8) == []                       # 880 - 132.8 >= 100: no violation, no "unknown"
    assert H.supplied_room(tsv, [(PIN, 7)], 100.0, 132.8)[0].startswith("setup_room %s -" % PIN)
    assert H.unknown_setup(tsv, [("core[3]/nochk", 1), ("f0/D", 1)]) == ["core[3]/nochk", "f0/D"]      # not endpoints / above the cut: still unknown
    assert all(len(l.split("\t")) == 2 for l in tsv.read_text().splitlines())          # the readers take 2-column rows only


def test_design_without_macros_is_byte_identical(tmp_path):
    _l, new = run(tmp_path / "a", signoff.ep_dump_tcl("tt"), verilog=NO_MACRO_V)
    _l, old = run(tmp_path / "b", old_tcl(), verilog=NO_MACRO_V)
    assert new == old and new.startswith("endpoint\t")


def test_macro_dump_failure_keeps_the_table_and_reports(tmp_path):
    tcl = signoff.ep_dump_tcl("tt").replace("[[ord::get_db_block] getInsts]", "[nosuchcmd]")
    log, new = run(tmp_path, tcl)
    assert "SO EP_DUMP error" in log and "q\t570.00" in new


def nth(t, old, new, n):
    """replace only the n-th (0-based) occurrence"""
    parts = t.split(old)
    assert len(parts) > n + 1, old
    return old.join(parts[:n + 1]) + new + old.join(parts[n + 1:])


STRMAP = "[get_cells -quiet [string map {\\\\ \\\\\\\\ [ \\\\[ ] \\\\] * \\\\* ? \\\\?} [$so_i getName]]]"
MUTANTS = {
    "macro pins omitted": lambda t: t.split("# TT-MACRO-PINS", 1)[0],
    "pin without setup arc listed": lambda t: t.replace("-unique_paths_to_endpoint -sort_by_slack] {\n      set so_en",
                                                        "-unique_paths_to_endpoint -sort_by_slack] {\n      puts $fh \"core[3]/nochk\\t1.00\"\n      set so_en"),
    "existing rows changed (cut)": lambda t: t.replace("-slack_max 600", "-slack_max 100", 1),
    "seen skip removed": lambda t: t.replace("![info exists so_ep_seen($so_en)] && ", ""),
    "seen set removed (main loop)": lambda t: t.replace("    set so_ep_seen([get_full_name [get_property $pe endpoint]]) 1\n", ""),
    "isBlock check off": lambda t: t.replace("if {![[$so_i getMaster] isBlock]} { continue }", ""),
    "isBlock inverted": lambda t: t.replace("if {![[$so_i getMaster] isBlock]}", "if {[[$so_i getMaster] isBlock]}"),
    "direction any": lambda t: t.replace('if {[get_property $so_p direction] eq "input"}', "if {1}"),
    "direction output": lambda t: t.replace('direction] eq "input"', 'direction] eq "output"'),
    "group count 1": lambda t: nth(t, "-group_path_count 1000000", "-group_path_count 1", 1),
    "incr off": lambda t: t.replace("; incr so_mp_n", ""),
    "count line off": lambda t: t.replace("so EP_DUMP tt_macro $so_mp_n", "so EP_DUMP tt_macro 0"),
    "append -> write": lambda t: t.replace("open /out/ep_tt.tsv a]", "open /out/ep_tt.tsv w]"),
    "name escaped (the 12-24 bug)": lambda t: t.replace("[get_cells -quiet [$so_i getName]]", STRMAP),
    "path_delay min": lambda t: nth(t, "-path_delay max", "-path_delay min", 1),
    "llength guard off": lambda t: t.replace("[llength $so_mp] && ", ""),
}


EQUIVALENT = {      # same file in every design this suite can build: the filter on so_mp_set / the one-path-per-endpoint default / the seen guard do the work
    "-to dropped (cost only: every endpoint is walked, then filtered by so_mp_set)": lambda t: t.replace("-to $so_mp ", ""),
    "unique off (one path per endpoint is the default; the seen guard dedups)": lambda t: nth(t, " -unique_paths_to_endpoint", "", 1),
    "macro group count 1000 (toy has 2 pins)": lambda t: nth(t, "-group_path_count 1000000", "-group_path_count 1000", 1),
}


@pytest.mark.parametrize("name", sorted(EQUIVALENT))
def test_equivalent_mutants_are_really_equivalent(tmp_path, name):
    tcl = EQUIVALENT[name](signoff.ep_dump_tcl("tt"))
    assert tcl != signoff.ep_dump_tcl("tt")
    assert verdict(tmp_path, tcl)[0]


def test_no_macro_design_has_no_error_line(tmp_path):
    log, new = run(tmp_path, signoff.ep_dump_tcl("tt"), verilog=NO_MACRO_V)
    assert "SO EP_DUMP error" not in log and "SO EP_DUMP tt_macro 0\n" in log


@pytest.mark.parametrize("name", sorted(MUTANTS))
def test_mutants_turn_red(tmp_path, name):
    tcl = MUTANTS[name](signoff.ep_dump_tcl("tt"))
    assert tcl != signoff.ep_dump_tcl("tt"), name
    ok, why = verdict(tmp_path, tcl)
    if name == "llength guard off":                       # visible only on a design without macros (-to {} is an error there)
        log, _t = run(tmp_path / "nm", tcl, verilog=NO_MACRO_V)
        ok = "SO EP_DUMP error" not in log
    assert not ok, "mutant survived: " + name


def test_the_escaped_name_bug_is_what_the_toy_catches(tmp_path):
    ok, why = verdict(tmp_path, MUTANTS["name escaped (the 12-24 bug)"](signoff.ep_dump_tcl("tt")))
    assert not ok and "macro rows" in why
