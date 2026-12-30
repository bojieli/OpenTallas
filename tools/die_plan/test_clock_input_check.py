"""CLOCK-INPUT-CHECK 12-25: the post-CTS hard stop, run in tclsh on mock odb objects (no OpenROAD needed)."""
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
MOCK = r"""
# net: {name sigtype driver-iterm loads bterm-dirs}; objects are procs
proc master {n seq blk} { proc $n {m} [list switch -- \$m getName [list return $n] isSequential [list return $seq] isBlock [list return $blk] isFiller {return 0} isEndCap {return 0}]
  set b [info body $n]; proc $n {m} $b }
proc obj {n pairs} { set ::O($n) $pairs; proc $n {m} "dict get \$::O($n) \$m" }
proc cell {name mast pins} { set its {}
  foreach {p dir sig net} $pins { set it ${name}_$p; obj mt_$it [list getName $p getSigType $sig]
    obj $it [list getInst $name getNet [expr {$net eq "-" ? "NULL" : "n_$net"}] getMTerm mt_$it isInputSignal [expr {$dir eq "I"}]]
    lappend its $it; if {$dir eq "O" && $net ne "-"} { set ::DRV($net) $it } }
  obj $name [list getName $name getMaster $mast getITerms $its]; lappend ::INSTS $name }
proc net {n sig bdir} { set bt {}; if {$bdir ne ""} { obj b_$n [list getIoType $bdir]; lappend bt b_$n }
  obj n_$n [list getName $n getId $n getSigType $sig getBTerms $bt getFirstOutput [expr {[info exists ::DRV($n)] ? $::DRV($n) : "NULL"}]] }
namespace eval ord {}; proc ord::get_db_block {} { return blk }; proc blk {m} { return $::INSTS }
obj BUF {getName BUFx2_ASAP7_75t_R isSequential 0 isBlock 0 isFiller 0 isEndCap 0}
obj FF {getName DFFHQNx1_ASAP7_75t_R isSequential 1 isBlock 0 isFiller 0 isEndCap 0}
obj TIE {getName TIEHIx1_ASAP7_75t_R isSequential 0 isBlock 0 isFiller 0 isEndCap 0}
obj RAM {getName ram isSequential 0 isBlock 1 isFiller 0 isEndCap 0}
"""


def run(tmp_path, b1_in='a', r1_ck='g', extra='', nets=''):
    t = MOCK + f"""
cell b0 BUF {{A I SIGNAL clk Y O SIGNAL a}}
cell b1 BUF {{A I SIGNAL {b1_in} Y O SIGNAL b}}
cell b2 BUF {{A I SIGNAL b Y O SIGNAL g}}
cell r0 FF {{CLK I CLOCK a D I SIGNAL d QN O SIGNAL q0}}
cell r1 FF {{CLK I CLOCK {r1_ck} D I SIGNAL d QN O SIGNAL q1}}
{extra}
net clk CLOCK INPUT; net d SIGNAL INPUT
foreach n {{a b g q0 q1 nowhere {nets}}} {{ net $n SIGNAL "" }}
if {{[catch {{source {{{HERE / 'clock_input_check.tcl'}}}}} e]}} {{ puts "STOP $e"; exit 3 }}
"""
    f = tmp_path / 't.tcl'
    f.write_text(t)
    return subprocess.run(['tclsh', str(f)], capture_output=True, text=True)


needs_tcl = pytest.mark.skipif(shutil.which('tclsh') is None, reason='tclsh not installed')


@needs_tcl
def test_good_design_passes(tmp_path):
    r = run(tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    assert 'registers 2 open_inputs 0 undriven_inputs 0 registers_without_clock 0' in r.stdout


@needs_tcl
@pytest.mark.parametrize('kw, want', [
    (dict(b1_in='-'), 'open_inputs 1 undriven_inputs 0 registers_without_clock 1'),         # the serdes defect: buffer lost its input
    (dict(r1_ck='-'), 'open_inputs 1 undriven_inputs 0 registers_without_clock 1'),
    (dict(b1_in='nowhere'), 'open_inputs 0 undriven_inputs 1 registers_without_clock 1'),
])
def test_lost_input_stops_the_flow(tmp_path, kw, want):
    r = run(tmp_path, **kw)
    assert r.returncode == 3 and 'stop before routing' in r.stdout and want in r.stdout, r.stdout + r.stderr


@needs_tcl
def test_open_macro_pin_and_tied_clock_are_only_counted(tmp_path):
    r = run(tmp_path, r1_ck='one', nets='one',
            extra='cell t0 TIE {H O SIGNAL one}\ncell m0 RAM {CK I CLOCK clk SPARE I SIGNAL -}')
    assert r.returncode == 0 and 'clock_tied 1 macro_inputs_open 1' in r.stdout, r.stdout + r.stderr


@needs_tcl
@pytest.mark.parametrize('pins', ['CK I CLOCK -', 'CK I CLOCK nowhere', 'clk I SIGNAL -', 'io_clk I SIGNAL -', 'io_pma_rck I SIGNAL -'])
def test_macro_without_a_clock_stops(tmp_path, pins):
    r = run(tmp_path, extra=f'cell m0 RAM {{{pins}}}')
    assert r.returncode == 3 and 'macro_clocks_open 1' in r.stdout, r.stdout + r.stderr


def test_hook_is_shipped_and_runs_after_the_last_clock_edit():
    post = (HERE / 'cts_post.tcl').read_text()
    line = 'uplevel #0 [list source [file join $cp_dir clock_input_check.tcl]]'
    assert post.count(line) == 1
    at = post.index(line)
    for before in ('tap_balance.tcl]]', 'chn_ck_pad.tcl]]', 'core_ck_delay.tcl]]', 'rst_removal.tcl]]', 'ot_pg_require_bound cts_post'):
        assert post.rindex(before) < at, before
    assert '"clock_input_check.tcl"' in (HERE / 'gen_phys.py').read_text()


def _log(noclk=0, control='RED', real='PASS'):
    return (f"OT_CLOCK_INPUT real cells 9 registers 2 open_inputs 0 undriven_inputs 0 registers_without_clock {noclk} clock_tied 0 "
            f"macro_inputs_open 0 macro_clocks_open 0\nOT_CLOCK_ODB REAL {real}\nOT_CLOCK_ODB CONTROL {control}\n")


def test_signoff_verdict_of_the_database_check():
    import signoff as S
    assert S.clock_odb_result(_log(), 0)['verdict'] == 'PASS'
    assert S.clock_odb_result(_log(noclk=3, real='FAIL'), 0)['verdict'] == 'FAIL'
    assert S.clock_odb_result(_log(control='GREEN'), 0)['verdict'] == 'NOT RUN'      # a blind check does not pass
    assert S.clock_odb_result('', 0)['verdict'] == 'NOT RUN'
    assert S.clock_odb_result(_log(), 1)['verdict'] == 'NOT RUN'


def test_unclocked_blocks_the_signature():
    import signoff as S
    rec = dict(verdict='SIGNED', reasons=[], checks=dict(clock_inputs=dict(verdict='FAIL', registers_without_clock=3)))
    assert S.clock_inputs_guard(rec)['verdict'] == 'NOT SIGNED'
    assert S.clock_inputs_guard(dict(verdict='SIGNED', reasons=[], checks={}))['verdict'] == 'SIGNED'
    assert all((HERE / n).is_file() and n in S.OPTIONAL_SIGNOFF_BUNDLE for n in S.CLOCK_ODB_TOOLS)


# the standalone database form: the planted control must exist for every kind of block
ODB_MOCK = r"""
proc obj {n pairs} { set ::O($n) $pairs; proc $n {m args} [string map [list @N $n] {
  if {$m eq "disconnect"} { dict set ::O(@N) getNet NULL; return }
  if {$m eq "setDoNotTouch"} { return }
  dict get $::O(@N) $m }] }
proc read_db {f} {}
"""


@needs_tcl
@pytest.mark.parametrize('cells', [
    'cell b0 BUF {A I SIGNAL clk Y O SIGNAL a}\ncell r0 FF {CLK I CLOCK a D I SIGNAL d QN O SIGNAL q0}',   # buffered register clock
    'cell r0 FF {CLK I CLOCK clk D I SIGNAL d QN O SIGNAL q0}',                                           # register on the port
    'cell m0 RAM {clk I SIGNAL clk}',                                                                     # macros only
    'cell b0 BUF {A I SIGNAL d Y O SIGNAL a}',                                                            # no register, no macro
])
def test_database_form_always_plants_its_control(tmp_path, cells):
    mock = MOCK.replace('proc obj {n pairs} { set ::O($n) $pairs; proc $n {m} "dict get \\$::O($n) \\$m" }', ODB_MOCK)
    assert mock != MOCK
    for name in ('BUF', 'FF', 'TIE', 'RAM'):
        assert f'obj {name} ' in mock
    t = mock + cells.replace('\ncell', '\ncell') + '\nnet clk CLOCK INPUT; net d SIGNAL INPUT\nforeach n {a q0} { net $n SIGNAL "" }\n'
    t += 'foreach i $INSTS { dict set ::O($i) getLocation {0 0} }\n'
    t += f'set ::env(OT_CIC_ODB) x\nsource {{{HERE / "clock_odb_check.tcl"}}}\n'
    f = tmp_path / 't.tcl'
    f.write_text(t)
    r = subprocess.run(['tclsh', str(f)], capture_output=True, text=True)
    assert 'OT_CLOCK_ODB CONTROL RED' in r.stdout and 'OT_CLOCK_ODB VERDICT PASS' in r.stdout, r.stdout + r.stderr


LIB = """library (l) {
  cell ("ram") {
    pin ("dq[0]") {
      direction : input;
      timing() {
        related_pin : "xk";
        timing_type : setup_rising;
      }
    }
    pin ("xk") { direction : input; }
    pin ("fw") {
      clock : true;
    }
    pin ("ck_sq") {
      direction : input;
      internal_power() { related_pin : "ck_sq"; }
    }
  }
}
"""


@needs_tcl
@pytest.mark.parametrize('pin, stops', [('xk', True), ('fw', True), ('ck_sq', False)])
def test_liberty_says_which_macro_pins_are_clocks(tmp_path, monkeypatch, pin, stops):
    (tmp_path / 'm.lib').write_text(LIB)
    monkeypatch.setenv('OT_CIC_LIBS', str(tmp_path / 'm.lib'))
    r = run(tmp_path, extra=f'cell m0 RAM {{{pin} I SIGNAL -}}')
    assert (r.returncode == 3) == stops, r.stdout + r.stderr


@needs_tcl
@pytest.mark.parametrize('pin, stops', [('fclk', True), ('ft_ck_i_0', True), ('g_t_0_u_l8__clk', True), ('clk_in', True), ('ckf', True), ('hclk', True), ('ck_i', True), ('package_abort', False), ('slice_ack', False), ('i_block', False)])
def test_without_liberty_the_name_decides_and_is_listed(tmp_path, monkeypatch, pin, stops):
    monkeypatch.delenv('OT_CIC_LIBS', raising=False)
    monkeypatch.delenv('LIB_FILES', raising=False)
    r = run(tmp_path, extra=f'cell m0 RAM {{{pin} I SIGNAL -}}')
    assert (r.returncode == 3) == stops and f'OT_CLOCK_INPUT_NOLIB post_cts ram' in r.stdout.replace('RAM', 'ram') and pin in r.stdout, r.stdout + r.stderr


@needs_tcl
def test_a_liberty_without_timing_arcs_leaves_the_name_rule(tmp_path, monkeypatch):
    (tmp_path / 'm.lib').write_text('library (l) {\n  cell ("ram") {\n    pin ("clk") { direction : input; }\n  }\n}\n')
    monkeypatch.setenv('OT_CIC_LIBS', str(tmp_path / 'm.lib'))
    r = run(tmp_path, extra='cell m0 RAM {clk I SIGNAL -}')
    assert r.returncode == 3 and 'OT_CLOCK_INPUT_NOLIB post_cts ram' in r.stdout, r.stdout + r.stderr
