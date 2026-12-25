"""ECO-GUARD 2026-12-06 tests: frozen-net rename bookkeeping, FIXED-wire guard + iteration cap of ECO routes, guide / edit
consistency before DRT, kept-net guide drop, mandatory short-scan gate.  Tcl parts run under plain tclsh with a mock ODB API."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

DP = Path(__file__).resolve().parent
RD = DP / "post_route_drv"
sys.path.insert(0, str(DP))
import eco_route_gate as G  # noqa: E402

pytestmark = pytest.mark.skipif(not shutil.which("tclsh"), reason="tclsh unavailable")

MOCK = r'''
# minimal object system: mk NAME {method value ...}; a value starting with "=" is evaluated
proc mk {name methods} {
  set ::M($name) $methods
  proc $name {m args} [string map [list @N $name] {
    set d $::M(@N)
    if {![dict exists $d $m]} { error "mock @N: unexpected method $m ($args)" }
    set v [dict get $d $m]
    if {[string index $v 0] eq "="} { return [eval [string range $v 1 end]] }
    return $v
  }]
}
namespace eval ord {}
proc ord::get_db_block {} { return blk }
proc rect {x0 y0 x1 y1} { set n rect_${x0}_${y0}_${x1}_${y1}; mk $n [list xMin $x0 yMin $y0 xMax $x1 yMax $y1]; return $n }
'''


def tcl(body, env=None, cwd=None):
    r = subprocess.run(["tclsh"], input=MOCK + body, text=True, capture_output=True, env=env, cwd=cwd)
    return r


# ---------------------------------------------------------------------------------------------- frozen-net rename bookkeeping
RENAME = r'''
set ::env(RESULTS_DIR) $::RD
source $::CLK
source $::ONI
array set ::nm {}
# nets by name; the BTerm net is a different net (the output delay buffer's)
set ::names(1) {fclk_out_ft0_o[0]}
set ::names(2) ot_fwb_n_fclk_out_ft0_o_0__15
foreach id {1 2} {
  mk net$id [list getName =\{\$::names($id)\} getId $id getBTerms [expr {$id == 2 ? "bt0" : ""}] rename "=set ::names($id) \[lindex \$args 0\]" getWire w$id]
}
# redefine with working rename (mk cannot see args in "="-values: use explicit procs)
foreach id {1 2} {
  proc net$id {m args} [string map [list @I $id] {
    switch $m {
      getName { return $::names(@I) } getId { return @I } getBTerms { return [expr {@I == 2 ? "bt0" : ""}] }
      rename { set ::names(@I) [lindex $args 0] } getWire { return w@I } getSigType { return CLOCK }
      default { error "net@I $m" }
    }
  }]
}
mk bt0 {getName {fclk_out_ft0_o[0]} getIoType OUTPUT getNet net2}
proc blk {m args} {
  switch $m {
    getBTerms { return bt0 }
    findNet { foreach id {1 2} { if {$::names($id) eq [lindex $args 0]} { return net$id } }; return NULL }
    getNets { return {net1 net2} }
    default { error "blk $m" }
  }
}
# frozen clock net 1 carries bookkeeping under its old name
set ::ot_clk_frozen 1
set ::ot_clk_frozen_nets [list {fclk_out_ft0_o[0]}]
set ::NM {fclk_out_ft0_o[0]}
set ::ot_clk_ops($::NM) OPS
set ::ot_clk_tok($::NM) TOK
# assert machinery stubs: the wire of net 1 is intact (types {64}, tokens TOK)
proc ot_clk_wire_types {n} { return {64} }
proc ot_clk_wire_tokens {n} { return TOK }
proc ot_clk_encode_wire {n ops tok} { error "must not need a restore" }
'''


def rename_env(tmp_path):
    return (f'set ::RD {tmp_path}\nset ::CLK {DP / "clk_freeze.tcl"}\nset ::ONI {RD / "output_net_identity.tcl"}\n' + RENAME)


def test_output_net_identity_keeps_frozen_clock_bookkeeping_following_the_rename(tmp_path):
    r = tcl(rename_env(tmp_path) + r'''
ot_output_net_identity
puts "NAMES $::names(1) | $::names(2)"
puts "FROZEN [lindex $::ot_clk_frozen_nets 0]"
puts "OPS [info exists ::ot_clk_ops($::NM)] [info exists ::ot_clk_ops($::names(1))]"
ot_clk_freeze_assert post_chain
''')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "NAMES ot_export_internal_1 | ot_fwb_n_fclk_out_ft0_o_0__15" in r.stdout
    assert "FROZEN ot_export_internal_1" in r.stdout
    assert "OPS 0 1" in r.stdout
    assert "OT_CLK_FREEZE post_chain OK: all 1 clock nets" in r.stdout
    assert (tmp_path / "clk_freeze_renames.tsv").read_text() == "fclk_out_ft0_o[0]\tot_export_internal_1\n"


def test_negative_control_without_the_rename_hook_the_assert_fails_as_in_arm2i(tmp_path):
    # the pre-fix behaviour: rename the net but leave the bookkeeping keyed by the old name
    r = tcl(rename_env(tmp_path) + r'''
rename ot_clk_frozen_rename {}
ot_output_net_identity
if {![catch {ot_clk_freeze_assert post_chain} e]} { puts "UNEXPECTED PASS"; exit 1 }
puts "ERR $e"
''')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_CLK_FREEZE FAIL post_chain" in r.stdout and "UNEXPECTED" not in r.stdout


def test_rename_of_a_non_frozen_net_is_a_noop_and_a_missing_record_fails_closed(tmp_path):
    r = tcl(rename_env(tmp_path) + r'''
puts "NOOP [ot_clk_frozen_rename other_net x]"
unset ::ot_clk_tok($::NM)
if {![catch {ot_clk_frozen_rename {fclk_out_ft0_o[0]} y} e]} { puts UNEXPECTED; exit 1 }
puts "ERR $e"
puts "STILL $::ot_clk_frozen_nets"
''')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "NOOP 0" in r.stdout and "no ot_clk_tok record" in r.stdout and "STILL {fclk_out_ft0_o[0]}" in r.stdout


def test_clock_dump_after_a_rename_is_keyed_by_the_pre_eco_name(tmp_path):
    (tmp_path / "clk_freeze_nets.txt").write_text("fclk_out_ft0_o[0]\nclkB\n")
    (tmp_path / "clk_freeze_renames.tsv").write_text("fclk_out_ft0_o[0]\tot_export_internal_1\n")
    r = tcl(f'''
source {DP / "clk_freeze.tcl"}
set ::names(1) ot_export_internal_1
set ::names(2) clkB
foreach id {{1 2}} {{
  proc net$id {{m args}} [string map [list @I $id] {{
    switch $m {{
      getName {{ return $::names(@I) }} getWire {{ return NULL }} getSigType {{ return CLOCK }}
      getITerms {{ return {{}} }} getBTerms {{ return {{}} }} default {{ error "net@I $m" }}
    }}
  }}]
}}
proc blk {{m args}} {{
  switch $m {{
    findNet {{ foreach id {{1 2}} {{ if {{$::names($id) eq [lindex $args 0]}} {{ return net$id }} }}; return NULL }}
    getName {{ return top }}
    default {{ error "blk $m" }}
  }}
}}
proc ot_clk_dbnets {{}} {{ return {{net1 net2}} }}
proc ot_clk_wire_types {{n}} {{ return {{}} }}
proc ot_clk_wire_tokens {{n}} {{ return {{}} }}
ot_clk_dump {tmp_path}/post.tsv post {tmp_path}/clk_freeze_nets.txt
''')
    assert r.returncode == 0, r.stdout + r.stderr
    nets = [l.split("\t")[1] for l in (tmp_path / "post.tsv").read_text().splitlines() if l.startswith("NET\t")]
    assert nets == ["clkB", "fclk_out_ft0_o[0]"]                      # no MISSING, no extra ot_export_internal_1
    assert "MISSING" not in (tmp_path / "post.tsv").read_text()


def test_hook_is_a_noop_without_a_clock_freeze_loaded():
    s = (RD / "output_net_identity.tcl").read_text()
    assert "info commands ot_clk_frozen_rename" in s


# ---------------------------------------------------------------------------------------------- ECO detailed_route guard
DRT = r'''
set ::env(OT_ECO_DRT_TEST) 1
source $::GUARD
namespace eval odb {}
# wire object: ops list; decoder reports its wire type
set ::W(a) {64 1 64 2 8 3}
set ::W(b) {96 1 96 2}
set ::T(a) FIXED
set ::T(b) ROUTED
foreach k {a b} {
  proc w$k {m args} [string map [list @K $k] {
    switch $m {
      length { return [expr {[llength $::W(@K)] / 2}] }
      getOpcode { return [lindex $::W(@K) [expr {2 * [lindex $args 0]}]] }
      getData { return [lindex $::W(@K) [expr {2 * [lindex $args 0] + 1}]] }
      default { error "wire @K $m" }
    }
  }]
  proc n$k {m args} [string map [list @K $k] {
    switch $m {
      getName { return net_@K } isSpecial { return 0 } getWire { return w@K } default { error "net @K $m" }
    }
  }]
}
proc odb::dbWireDecoder {} { return dec }
proc dec {m args} {
  switch $m {
    begin { set ::cur [lindex $args 0] } next { return } getWireType { return [expr {$::cur eq "wa" ? "FIXED" : "ROUTED"}] }
  }
}
proc blk {m args} {
  switch $m {
    getNets { return {na nb} }
    findNet { switch [lindex $args 0] { net_a { return na } net_b { return nb } default { return NULL } } }
  }
}
proc detailed_route {args} { set ::DRT_ARGS $args; if {[info exists ::MUTATE]} { eval $::MUTATE } }
'''


def drt(body, env=None):
    return tcl(f'set ::GUARD {RD / "eco_drt_guard.tcl"}\n' + DRT + body, env=env)


def test_late_iterations_are_capped_and_fixed_wires_snapshotted():
    r = drt('ot_eco_detailed_route -output_drc x.rpt -droute_end_iter 64 -verbose 1\nputs "ARGS $::DRT_ARGS"\n')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "ARGS -droute_end_iter 22 -output_drc x.rpt -verbose 1" in r.stdout
    assert "OT_ECO_DRT cap: detailed_route ends at iteration 22 (asked 64)" in r.stdout
    assert "1 FIXED-wired nets snapshotted" in r.stdout and "OT_ECO_DRT guard OK: 1 FIXED-wired nets" in r.stdout


def test_a_route_without_end_iteration_is_capped_too_and_the_cap_can_be_set():
    r = drt('ot_eco_detailed_route -verbose 1\nputs "ARGS $::DRT_ARGS"\n')
    assert "ARGS -droute_end_iter 22 -verbose 1" in r.stdout, r.stdout + r.stderr
    r = drt('ot_eco_detailed_route -droute_end_iter 10\nputs "ARGS $::DRT_ARGS"\n')
    assert "ARGS -droute_end_iter 10" in r.stdout and "cap:" not in r.stdout
    env = {"OT_ECO_DRT_MAX_ITER": "30", "PATH": "/usr/bin:/bin"}
    r = drt('ot_eco_detailed_route -droute_end_iter 64\nputs "ARGS $::DRT_ARGS"\n', env=env)
    assert "ARGS -droute_end_iter 30" in r.stdout
    env["OT_ECO_DRT_MAX_ITER"] = "0"
    r = drt('ot_eco_detailed_route -droute_end_iter 64\nputs "ARGS $::DRT_ARGS"\n', env=env)
    assert "ARGS -droute_end_iter 64" in r.stdout and "cap OFF" in r.stdout


def test_a_fixed_wire_changed_by_the_router_fails_closed():
    r = drt('set ::MUTATE {set ::W(a) {64 1 64 9 8 3}}\nif {![catch {ot_eco_detailed_route -droute_end_iter 64} e]} { puts UNEXPECTED; exit 1 }\nputs "ERR $e"\n')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_ECO_DRT FAIL: 1 FIXED-wired nets changed in detailed_route: net_a" in r.stdout


def test_a_routed_net_may_change_only_fixed_nets_are_guarded():
    r = drt('set ::MUTATE {set ::W(b) {96 7}}\not_dummy\n'.replace("ot_dummy", "ot_eco_detailed_route -droute_end_iter 64"))
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_ECO_DRT guard OK" in r.stdout


def test_every_direct_route_script_goes_through_the_guard():
    scripts = [RD / "capskew_eco_route.tcl", RD / "fwd_reconnect_eco.tcl", RD / "hold_eco_internal_route.tcl", DP / "serdes_arm" / "route.tcl"]
    for f in scripts:
        t = f.read_text()
        code = [l for l in t.splitlines() if not l.lstrip().startswith("#")]
        assert not any(re.match(r"\s*detailed_route\b", l) for l in code), f
        assert any(l.startswith("ot_eco_detailed_route") for l in code), f
        assert "eco_drt_guard.tcl" in t, f
    assert "eco_drt_guard.tcl" in (DP / "serdes_arm" / "run.py").read_text()


# ---------------------------------------------------------------------------------------------- guide / edit consistency
AUDIT = r'''
set ::env(OT_PRD_FROM) route
set ::env(DETAILED_ROUTE_END_ITERATION) 64
namespace eval odb {}
proc odb::dbWireDecoder {} { return dec }
set ::GUIDES(w) {g1 g2}
proc gd {name x0 y0 x1 y1} { mk $name [list getBox [rect $x0 y0 $x1 y1]] }
gd g1 0 0 100 100
gd g2 0 0 100 100
gd g3 0 0 100 100
gd g4 1000 1000 1100 1100
proc iterm {name inst x0 y0 x1 y1} {
  mk $name [list getInst i_$inst getBBox [rect $x0 y0 $x1 y1] getMTerm mt_$inst]
  mk i_$inst [list getName $inst]
  mk mt_$inst [list getName A]
}
iterm it1 u1 10 10 20 20
iterm it2 u2 50 50 60 60
iterm it3 u3 1500 1500 1510 1510
# net cases: kept (wire + guides), ok (guides cover pins), stale (pin outside guides), bare (no guides), single (1 term)
set ::NETS {nkeep nok nstale nbare nsingle}
array set ::wire {nkeep wk nok NULL nstale NULL nbare NULL nsingle NULL}
array set ::guides {nkeep {g1} nok {g3} nstale {g4} nbare {} nsingle {}}
array set ::iterms {nkeep {it1 it2} nok {it1 it2} nstale {it1 it3} nbare {it1 it2} nsingle {it1}}
foreach n $::NETS {
  proc $n {m args} [string map [list @N $n] {
    switch $m {
      getName { return @N } isSpecial { return 0 } getSigType { return SIGNAL }
      getWire { return $::wire(@N) } getGuides { return $::guides(@N) } clearGuides { set ::guides(@N) {} }
      getITerms { return $::iterms(@N) } getBTerms { return {} }
      default { error "net @N $m" }
    }
  }]
}
proc blk {m args} {
  switch $m {
    getNets { return $::NETS } getInsts { return {} } getAccessPoints { return {} }
    default { error "blk $m" }
  }
}
'''


def run_audit(extra="", env=None):
    s = f'source {RD / "eco_drt_pre.tcl"}\n'
    return tcl(AUDIT.replace("source $::X", "") + extra.replace("@SRC@", s), env=env)


def test_stale_guides_fail_closed_before_drt_and_kept_net_guides_are_dropped():
    r = tcl(AUDIT + f'if {{![catch {{source {RD / "eco_drt_pre.tcl"}}} e]}} {{ puts UNEXPECTED; exit 1 }}\nputs "ERR $e"\nputs "KEEPGUIDES [llength $::guides(nkeep)]"\n')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "OT_ECO_GUIDE_AUDIT wired_nets 1 guides_dropped_on_kept_nets 1 unwired_multiterm_nets 3 without_guides 1 pin_outside_guides 1" in r.stdout
    assert "OT_ECO_GUIDE_AUDIT FAIL: 1 unwired nets without guides (nbare)" in r.stdout and "nstale:u1/A" in r.stdout
    assert "KEEPGUIDES 0" in r.stdout


def test_audit_clean_database_passes_and_warn_mode_reports():
    fixed = AUDIT.replace("array set ::guides {nkeep {g1} nok {g3} nstale {g4} nbare {} nsingle {}}",
                          "array set ::guides {nkeep {g1} nok {g3} nstale {g3} nbare {g3} nsingle {}}").replace("nstale {it1 it3}", "nstale {it1 it2}")
    r = tcl(fixed + f'source {RD / "eco_drt_pre.tcl"}\nputs "KEEPGUIDES [llength $::guides(nkeep)] OKGUIDES [llength $::guides(nok)]"\n')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "without_guides 0 pin_outside_guides 0" in r.stdout and "KEEPGUIDES 0 OKGUIDES 1" in r.stdout
    env = {"OT_ECO_GUARD_AUDIT": "warn", "PATH": "/usr/bin:/bin"}
    r = tcl(AUDIT + f'source {RD / "eco_drt_pre.tcl"}\n', env=env)
    assert r.returncode == 0 and "OT_ECO_GUARD_AUDIT=warn: continuing" in r.stdout


def test_guides_of_wired_nets_are_kept_outside_route_keep_mode():
    r = tcl(AUDIT.replace("set ::env(OT_PRD_FROM) route", "set ::env(OT_PRD_FROM) grt") + f'source {RD / "eco_drt_pre.tcl"}\nputs "KEEPGUIDES [llength $::guides(nkeep)]"\n',
            env={"OT_ECO_GUARD_AUDIT": "warn", "PATH": "/usr/bin:/bin"})
    assert "guides_dropped_on_kept_nets 0" in r.stdout and "KEEPGUIDES 1" in r.stdout


def test_route_keep_restore_drops_the_guides_of_the_wires_it_puts_back():
    r = tcl(f'''
source {RD / "prd_route_keep.tcl"}
set ::G(k1) {{g1 g2 g3}}
set ::G(k2) {{}}
set ::WIRE(k1) NULL
set ::WIRE(k2) NULL
foreach k {{k1 k2}} {{
  proc net_$k {{m args}} [string map [list @K $k] {{
    switch $m {{
      getWire {{ return $::WIRE(@K) }} getGuides {{ return $::G(@K) }} clearGuides {{ set ::G(@K) {{}} }}
      getSigType {{ return SIGNAL }} default {{ error "net @K $m" }}
    }}
  }}]
  proc wire_$k {{m args}} [string map [list @K $k] {{ switch $m {{ attach {{ set ::WIRE(@K) wire_@K }} }} }}]
}}
proc blk {{m args}} {{
  switch $m {{
    findNet {{ return net_[lindex $args 0] }}
    getNets {{ return {{net_k1 net_k2}} }}
  }}
}}
set ::ot_prd_parked [dict create k1 wire_k1 k2 wire_k2]
ot_prd_route_keep_restore
puts "G [llength $::G(k1)] [llength $::G(k2)] W $::WIRE(k1) $::WIRE(k2)"
''')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "G 0 0 W wire_k1 wire_k2" in r.stdout
    assert "3 stale guides of kept nets dropped" in r.stdout


# ---------------------------------------------------------------------------------------------- mandatory short-scan gate
def _report(path, shorts, sites=()):
    Path(path).write_text(json.dumps({"shorts": shorts, "short_pairs": shorts, "macro_overlaps": 2, "shapes": 10, "sites": list(sites)}))


def test_gate_verdicts_clean_shorts_and_not_run(tmp_path):
    db = tmp_path / "5_2_route.odb"
    db.write_text("x")
    out = tmp_path / "gate.json"
    seen = {}

    def runner_for(shorts, write=True, sites=()):
        def run(argv, stdout=None, stderr=None):
            seen["argv"] = argv
            if write:
                _report(out, shorts, sites)
            return subprocess.CompletedProcess(argv, 0)
        return run

    v = G.gate(db, out, runner=runner_for(0), dk=["docker"])
    assert v["status"] == "CLEAN" and v["shorts"] == 0 and v["macro_overlaps"] == 2
    argv = " ".join(seen["argv"])
    assert "-v %s:/b:ro" % tmp_path in argv and "OT_SHORT_SCAN_ARGS=/b/5_2_route.odb --out /o/gate.json" in argv and "--network none" in argv
    site = {"layer": "M2", "a": "clknet_leaf_1", "b": "net7", "bbox_um": [1, 2, 3, 4]}
    v = G.gate(db, out, runner=runner_for(3, sites=[site]), dk=["docker"])
    assert v["status"] == "SHORTS" and v["shorts"] == 3 and v["first"] == ["M2 clknet_leaf_1 | net7 @ [1, 2, 3, 4]"]
    v = G.gate(db, out, runner=runner_for(0, write=False), dk=["docker"])
    assert v["status"] == "NOT_RUN" and "no readable report" in v["reason"]
    assert G.gate(tmp_path / "missing.odb", out, runner=runner_for(0), dk=["docker"])["status"] == "NOT_RUN"


def test_stale_report_never_answers_for_a_scan_that_did_not_run(tmp_path):
    db = tmp_path / "5_2_route.odb"
    db.write_text("x")
    out = tmp_path / "gate.json"
    _report(out, 0)                                              # an old CLEAN report is lying around
    v = G.gate(db, out, runner=lambda argv, stdout=None, stderr=None: subprocess.CompletedProcess(argv, 1), dk=["docker"])
    assert v["status"] == "NOT_RUN"


def test_cli_exit_codes(tmp_path, monkeypatch):
    db = tmp_path / "d.odb"
    db.write_text("x")
    for status, shorts, rc in (("CLEAN", 0, 0), ("SHORTS", 2, 3), ("NOT_RUN", None, 2)):
        monkeypatch.setattr(G, "gate", lambda *a, _s=status, _n=shorts, **k: dict(status=_s, shorts=_n))
        assert G.main([str(db)]) == rc


def test_prd_run_gates_the_route_before_the_clock_check_and_eco_loop_reads_rc9():
    s = (RD / "prd_run.sh").read_text()
    assert s.index("eco_route_gate.py") < s.index("bash $D/clk_freeze_check.sh")
    assert "|| rc=9" in s and "short_gate_rc=$sg" in s
    e = (DP / "eco_loop.py").read_text()
    assert "if rc == 9:" in e and "NOT_ROUTED_CLEAN" in e and "DRT-0218" in e


def test_gate_scan_tool_is_the_all_layer_database_scan():
    t = (DP / "odb_short_scan.py").read_text()
    assert "def load_odb" in t and "shorts" in t
    assert "/t/odb_short_scan.py" in " ".join(G.scan_argv("/x/a.odb", "/x/o.json", dk=["docker"]))


def test_have_routes_stage_check_is_answered_from_the_guide_census_after_the_kept_net_drop():
    mock = "namespace eval grt {}\nproc grt::have_routes {} { return 0 }\n"
    r = tcl(mock + AUDIT.replace("nstale {g4} nbare {}", "nstale {g3} nbare {g3}").replace("nstale {it1 it3}", "nstale {it1 it2}")
            + f'source {RD / "eco_drt_pre.tcl"}\nputs "HR [grt::have_routes]"\n')
    assert r.returncode == 0, r.stdout + r.stderr
    assert "HR 1" in r.stdout and "stage check answered from the guide census" in r.stdout
    # no guided net left -> the stage check stays false
    r = tcl(mock + AUDIT.replace("nok {g3}", "nok {}").replace("nstale {g4} nbare {}", "nstale {} nbare {}")
            + f'set ::env(OT_ECO_GUARD_AUDIT) warn\nsource {RD / "eco_drt_pre.tcl"}\nputs "HR [grt::have_routes]"\n')
    assert "HR 0" in r.stdout


def test_a_freeze_with_zero_fixed_nets_on_a_routed_database_stops_the_route():
    """HEI-FREEZE-DEFAULT 12-24: 'OT_ECO_DRT guard: 0 FIXED-wired nets snapshotted' with the freeze on means the whole block is re-routed: stop with a clear error"""
    body = 'proc dec {m args} {switch $m {begin {} next {} getWireType {return ROUTED}}}\not_eco_detailed_route -verbose 1\nputs "ARGS $::DRT_ARGS"\n'      # every wire ROUTED: nothing FIXED
    r = drt(body, env={"OT_HEI_FREEZE_UNRELATED": "1"})
    assert "OT_ECO_DRT FAIL: the freeze is on" in r.stderr and "0 FIXED-wired nets exist on a routed database" in r.stderr
    assert "ARGS -droute_end_iter" not in r.stdout                  # detailed_route was never called (tclsh on stdin goes on after an error: the output is the verdict)
    r = drt(body, env={"OT_HEI_FREEZE_UNRELATED": "1", "OT_ECO_DRT_ALLOW_EMPTY_FREEZE": "1"})
    assert "OT_ECO_DRT FAIL" not in r.stdout and "ARGS -droute_end_iter 22" in r.stdout
    r = drt(body)
    assert "OT_ECO_DRT FAIL" not in r.stdout and "ARGS -droute_end_iter 22" in r.stdout      # no freeze: nothing to snapshot is normal


def test_a_freeze_on_a_database_with_zero_routed_nets_does_not_stop_the_route():
    """PR-REVIEW-4 #1106: the guard errors only when the database holds routed nets but no FIXED one; with no wired net at all the route runs"""
    nowire = ('proc dec {m args} {switch $m {begin {} next {} getWireType {return ROUTED}}}\n'
              'proc na {m args} {switch $m {getName {return net_a} isSpecial {return 0} getWire {return NULL} default {error "net a $m"}}}\n'
              'proc nb {m args} {switch $m {getName {return net_b} isSpecial {return 0} getWire {return NULL} default {error "net b $m"}}}\n'
              'ot_eco_detailed_route -verbose 1\nputs "ARGS $::DRT_ARGS"\n')
    r = drt(nowire, env={"OT_HEI_FREEZE_UNRELATED": "1"})
    assert "OT_ECO_DRT FAIL" not in r.stderr + r.stdout and "ARGS -droute_end_iter 22" in r.stdout
    # the same database with one wired net errors (the wire test and the count are both load-bearing)
    onewire = nowire.replace("proc na {m args} {switch $m {getName {return net_a} isSpecial {return 0} getWire {return NULL}", "proc na {m args} {switch $m {getName {return net_a} isSpecial {return 0} getWire {return wa}")
    r = drt(onewire, env={"OT_HEI_FREEZE_UNRELATED": "1"})
    assert "0 FIXED-wired nets exist on a routed database" in r.stderr
    # a special net does not count as routed
    special = onewire.replace("proc na {m args} {switch $m {getName {return net_a} isSpecial {return 0}", "proc na {m args} {switch $m {getName {return net_a} isSpecial {return 1}")
    r = drt(special, env={"OT_HEI_FREEZE_UNRELATED": "1"})
    assert "OT_ECO_DRT FAIL" not in r.stderr and "ARGS -droute_end_iter 22" in r.stdout
