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
MACRO CORE CLASS BLOCK ; SIZE 10 BY 10 ; ORIGIN 0 0 ; SYMMETRY X Y ;
 PIN CK DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 0 0.1 0.1 ; END END CK
 PIN c_i DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 1 0.1 1.1 ; END END c_i
 PIN nochk DIRECTION INPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 2 0.1 2.1 ; END END nochk
 PIN q DIRECTION OUTPUT ; USE SIGNAL ; PORT LAYER M1 ; RECT 0 3 0.1 3.1 ; END END q
END CORE
END LIBRARY
"""
# instance name with a dot, as the real cores (u_bound.u_lane4) have
V = """module top(input ck, input d, output q);
 wire x;
 CORE u_b_lane4 (.CK(ck), .c_i(x), .nochk(x), .q(q));
 assign x = d;
endmodule
"""
PIN = "u_b_lane4/c_i"
# q: 400 ps output delay -> slack 570 (inside the 600 cut); c_i: slack 880 (above the cut: the pin the hold insert asked for)
SDC = "create_clock -period 1000 [get_ports ck]\nset_input_delay 100 -clock ck [get_ports d]\nset_output_delay 400 -clock ck [get_ports q]\n"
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


def verdict(tmp_path, tcl):
    """(ok, why): rows of the old block unchanged, macro pin with a setup check listed once with its slack, pin without check absent"""
    _l, old = run(tmp_path / "old", old_tcl())
    _l, new = run(tmp_path / "new", tcl)
    ol, nl = old.splitlines(), new.splitlines()
    if not ol or nl[:len(ol)] != ol:
        return False, "existing rows changed"
    extra = nl[len(ol):]
    if [r.split("\t")[0] for r in extra] != [PIN]:
        return False, "macro rows %r" % extra
    if abs(float(extra[0].split("\t")[1]) - 880.0) > 0.01:
        return False, "slack %r" % extra
    if any("nochk" in r for r in nl):
        return False, "pin without setup check listed"
    return True, ""


def test_macro_setup_pin_is_in_the_dump_after_unchanged_rows(tmp_path):
    ok, why = verdict(tmp_path, signoff.ep_dump_tcl("tt"))
    assert ok, why
    old = (tmp_path / "old/out/ep_tt.tsv").read_text()
    assert old.splitlines()[0] == "endpoint\ttt_setup_slack_ps" and "q\t570.00" in old and "c_i" not in old   # the bug: not dumped before


def test_readers_accept_the_new_rows(tmp_path):
    run(tmp_path, signoff.ep_dump_tcl("tt"))
    tsv = tmp_path / "out" / "ep_tt.tsv"
    assert H.unknown_setup(tsv, [(PIN, 1)]) == []
    assert H.supplied_room(tsv, [(PIN, 1)], 100.0, 132.8) == []                       # 880 - 132.8 >= 100: no violation, no "unknown"
    assert H.supplied_room(tsv, [(PIN, 7)], 100.0, 132.8)[0].startswith("setup_room %s -" % PIN)
    assert all(len(l.split("\t")) == 2 for l in tsv.read_text().splitlines())          # the readers take 2-column rows only


def test_design_without_macros_is_byte_identical(tmp_path):
    _l, new = run(tmp_path / "a", signoff.ep_dump_tcl("tt"), verilog=NO_MACRO_V)
    _l, old = run(tmp_path / "b", old_tcl(), verilog=NO_MACRO_V)
    assert new == old and new.startswith("endpoint\t")


def test_macro_dump_failure_keeps_the_table_and_reports(tmp_path):
    tcl = signoff.ep_dump_tcl("tt").replace("[[ord::get_db_block] getInsts]", "[nosuchcmd]")
    log, new = run(tmp_path, tcl)
    assert "SO EP_DUMP error" in log and "q\t570.00" in new


@pytest.mark.parametrize("name,mutate", [
    ("macro pins omitted", lambda t: t.split("# TT-MACRO-PINS", 1)[0]),
    ("pins without setup arc included", lambda t: t.replace("-unique_paths_to_endpoint -sort_by_slack] {\n      set so_en",
                                                          "-unique_paths_to_endpoint -sort_by_slack] {\n      puts $fh \"u_b_lane4/nochk\\t1.00\"\n      set so_en")),
    ("existing rows changed", lambda t: t.replace("-slack_max 600", "-slack_max 100", 1)),
    ("duplicate rows", lambda t: t.replace("![info exists so_ep_seen($so_en)] && ", "").replace("-slack_max 600", "-slack_max 1000")),
])
def test_mutants_turn_red(tmp_path, name, mutate):
    tcl = mutate(signoff.ep_dump_tcl("tt"))
    assert tcl != signoff.ep_dump_tcl("tt"), name
    ok, why = verdict(tmp_path, tcl)
    assert not ok, "mutant survived: " + name
