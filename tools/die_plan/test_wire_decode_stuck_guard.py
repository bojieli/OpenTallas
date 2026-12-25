"""Regression test for the HEAD-DRC-A incident (39h hang on net5631, 1.6TB of
Docker logs): a wire-geometry decode loop of the form

    while {1} {
      set op [$dec next]
      if {$op == $END_DECODE} break
      switch $op { <known ops> ... }
    }

never terminates if the decoder returns an op the switch does not recognize
(observed: the raw opcode integer 12 instead of a real symbolic case), because
the switch silently matches nothing and the loop has no other exit. The same
shape of loop also never terminates if the decoder keeps returning a *known*
op forever without ever reaching END_DECODE (a corrupt/odd wire encoding).

This exact loop shape, decoding a net's wire via odb::dbWireDecoder, is
duplicated across several tools (code review on the initial fix flagged the
sibling copies below as still vulnerable):

  - tools/die_plan/core_clock_overpass_audit.tcl (the file closest to the
    incident's own symptom: a per-net clock/data routing-layer ceiling audit)
  - tools/die_plan/post_route_drv/prd_clock_inventory.tcl (same audit, staged
    pre-global-route)
  - tools/die_plan/clk_freeze.tcl's ot_clk_wire_ops (already had a `default`
    error case; this fix adds only the iteration cap as defense in depth)
  - tools/die_plan/seam_tip_final.tcl's ot_seam_tip_scan (post-route seam-tip
    trim, HEAD-FULL-DIE)
  - tools/physloop/actions/eco_reroute.tcl's wire_walk (marker-seeded ECO
    rip-up/re-route, called once per routed net)

This test stubs the Tcl odb API exactly like tools/ref_tile/test_signal_cap.py
does, so it needs no real OpenROAD database: the decoder double always
returns the same op and never END_DECODE, reproducing the stuck-decode shape
of the incident without ever actually spinning forever. Every tclsh
subprocess below runs under an explicit timeout as a second safety net, so
a regression here fails fast instead of hanging the test suite.
"""
import os
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUBPROCESS_TIMEOUT = 10  # seconds; timeout-guarded harness per the fix's test requirement


# -- tools/die_plan/core_clock_overpass_audit.tcl ---------------------------------------
#
# The real script is top-level code (not a proc), executed immediately when sourced, so
# the stub covers ord::get_db_block()/getNets() returning one routed net whose decoder
# is wedged, then the whole file is sourced inside a catch.

_CO_STUB = '''namespace eval ord {}
namespace eval odb {}
proc ord::get_db_block {} {return block}
proc block {m args} {
  if {$m eq "getNets"} {return net}
  return {}
}
proc net {m args} {
  switch -- $m {
    getSigType {return SIGNAL}
    getWire {return wire}
    getName {return net5631}
  }
  return {}
}
proc wire {m args} {
  if {$m eq "length"} {return 0}
  return {}
}
set odb::dbWireDecoder_END_DECODE 99
proc odb::dbWireDecoder {} {return dec}
proc dec {m args} {
  switch -- $m {
    next {return @OP}
    -delete {puts stderr "DELETE_CALLED"}
  }
  return {}
}
'''


def _co_source(op, extra_env=None):
    # core_clock_overpass_audit.tcl is top-level code, not a proc: sourcing it directly
    # from stdin would let a top-level Tcl error print to stderr without tclsh's exit
    # code reflecting it (tclsh treats piped stdin as an interactive session). Source it
    # from a real file inside an explicit catch instead, so pass/fail is deterministic.
    helper_path = HERE / "core_clock_overpass_audit.tcl"
    code = _CO_STUB.replace("@OP", str(op)) + (
        f'set rc [catch {{source {{{helper_path}}}}} msg]\n'
        'puts "RC=$rc"\n'
        'puts stderr "MSG=$msg"\n'
    )
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["tclsh"], input=code, text=True, capture_output=True, timeout=SUBPROCESS_TIMEOUT, env=env
    )


def test_core_clock_overpass_audit_unrecognized_op_raises_promptly():
    # 12 is not END_DECODE (99) and not one of the switch's known cases: before the fix
    # this op repeats forever and the loop condition never becomes true.
    proc = _co_source(12)
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stdout
    assert "unrecognized wire decode op 12" in proc.stderr
    assert "net5631" in proc.stderr


def test_core_clock_overpass_audit_known_op_without_end_decode_hits_iteration_cap():
    # 1 (JUNCTION) is a perfectly valid, explicitly-ignored op; the decoder here just
    # never reaches END_DECODE (corrupt/odd wire). The per-op switch alone can't catch
    # this, so the iteration cap (overridden small for test speed) is the only guard.
    proc = _co_source(1, extra_env={"OT_WIRE_DECODE_MAX_OPS": "5"})
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stdout
    assert "did not reach END_DECODE after 5 ops" in proc.stderr


def test_core_clock_overpass_audit_normal_decode_still_passes():
    # END_DECODE on the very first call: a normal, empty/trivial wire must not be
    # rejected by the new guards.
    proc = _co_source(99)
    assert proc.returncode == 0, proc.stderr
    assert "RC=0" in proc.stdout
    assert "OT_CLOCK_OVERPASS_AUDIT routed 1" in proc.stdout


def test_core_clock_overpass_audit_cleans_up_decoder_on_unrecognized_op():
    # Review finding: the new error paths must not skip `$decoder -delete` the way the
    # pre-existing "missing native via" error already did. The loop is now wrapped in
    # try/finally so -delete always runs, even when the default case raises.
    proc = _co_source(12)
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stdout
    assert "DELETE_CALLED" in proc.stderr


def test_core_clock_overpass_audit_cleans_up_decoder_on_iteration_cap():
    proc = _co_source(1, extra_env={"OT_WIRE_DECODE_MAX_OPS": "5"})
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stdout
    assert "DELETE_CALLED" in proc.stderr


# -- tools/die_plan/post_route_drv/prd_clock_inventory.tcl ------------------------------
#
# ot_prd_inventory_wire_top is a real proc, so it is called directly (as the task's
# "call the loop body function directly" guidance suggests) instead of exercising it
# through the full ot_prd_clock_inventory flow. The block stub reports zero nets so that
# sourcing the file's unconditional `ot_prd_clock_inventory` call at the bottom is a
# harmless no-op; the decoder double is wired up afterwards for the direct call.

_PRD_STUB = '''namespace eval ord {}
namespace eval odb {}
proc ord::get_db_block {} {return block}
proc block {m args} {
  switch -- $m {
    getNets {return {}}
    getMinRoutingLayer {return 1}
    getMaxRoutingLayer {return 6}
    getMinLayerForClock {return 0}
    getMaxLayerForClock {return 0}
  }
  return {}
}
proc mywire {m args} {
  if {$m eq "length"} {return 0}
  return {}
}
set odb::dbWireDecoder_END_DECODE 99
proc odb::dbWireDecoder {} {return dec}
proc dec {m args} {
  switch -- $m {
    next {return @OP}
  }
  return {}
}
'''


def _prd_call(op, extra_env=None):
    helper = (HERE / "post_route_drv/prd_clock_inventory.tcl").read_text()
    code = _PRD_STUB.replace("@OP", str(op)) + helper + \
        '\nset rc [catch {ot_prd_inventory_wire_top mywire} msg]\nputs stderr "RC=$rc MSG=$msg"\n'
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["tclsh"], input=code, text=True, capture_output=True, timeout=SUBPROCESS_TIMEOUT, env=env
    )


def test_prd_inventory_wire_top_unrecognized_op_raises_promptly():
    proc = _prd_call(12)
    assert proc.returncode == 0, proc.stderr  # tclsh itself exits 0; the catch rc is in stderr
    assert "RC=1" in proc.stderr
    assert "unrecognized wire decode op 12" in proc.stderr


def test_prd_inventory_wire_top_known_op_without_end_decode_hits_iteration_cap():
    proc = _prd_call(1, extra_env={"OT_WIRE_DECODE_MAX_OPS": "5"})
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stderr
    assert "did not reach END_DECODE after 5 ops" in proc.stderr


def test_prd_inventory_wire_top_normal_decode_still_passes():
    proc = _prd_call(99)
    assert proc.returncode == 0, proc.stderr
    assert "RC=0 MSG=0" in proc.stderr


# -- tools/die_plan/clk_freeze.tcl (ot_clk_wire_ops) ------------------------------------
#
# This proc already had a `default` error case before this fix; this test keeps that
# sibling check for completeness and exercises the new iteration cap, added here purely
# as defense in depth (ot_clk_wire_ops is a real proc, called directly).

_CLK_STUB = '''namespace eval odb {}
proc net {m args} {
  switch -- $m {
    getWire {return wire}
    getName {return net5631}
  }
  return {}
}
proc wire {m args} {
  if {$m eq "length"} {return 0}
  return {}
}
set odb::dbWireDecoder_END_DECODE 99
proc odb::dbWireDecoder {} {return dec}
proc dec {m args} {
  switch -- $m {
    next {return @OP}
    getPoint {return {0 0 0}}
  }
  return {}
}
'''


def _clk_call(op, extra_env=None):
    helper = (HERE / "clk_freeze.tcl").read_text()
    code = _CLK_STUB.replace("@OP", str(op)) + helper + \
        '\nset rc [catch {ot_clk_wire_ops net} msg]\nputs stderr "RC=$rc MSG=$msg"\n'
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["tclsh"], input=code, text=True, capture_output=True, timeout=SUBPROCESS_TIMEOUT, env=env
    )


def test_clk_wire_ops_unrecognized_op_raises_promptly():
    proc = _clk_call(12)
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stderr
    assert "unsupported wire op 12" in proc.stderr


def test_clk_wire_ops_known_op_without_end_decode_hits_iteration_cap():
    # POINT (4) is a normal op; the decoder here just never reaches END_DECODE.
    proc = _clk_call(4, extra_env={"OT_WIRE_DECODE_MAX_OPS": "5"})
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stderr
    assert "did not reach END_DECODE after 5 ops" in proc.stderr


def test_clk_wire_ops_normal_decode_still_passes():
    proc = _clk_call(99)
    assert proc.returncode == 0, proc.stderr
    assert "RC=0 MSG=" in proc.stderr


# -- tools/die_plan/seam_tip_final.tcl (ot_seam_tip_scan) -------------------------------
#
# seam_tip_final.tcl sources clk_freeze.tcl relative to its own real path, and
# unconditionally runs ot_seam_tip_final at the bottom unless ::ot_seam_tip_no_run is
# set -- so it is sourced from its real file (like core_clock_overpass_audit.tcl above)
# rather than textually inlined, and the auto-run is suppressed before sourcing.

_SEAM_STUB = '''namespace eval odb {}
set ::ot_seam_tip_no_run 1
proc net {m args} {
  switch -- $m {
    getWire {return wire}
    getName {return net5631}
  }
  return {}
}
proc wire {m args} {
  if {$m eq "length"} {return 0}
  return {}
}
set odb::dbWireDecoder_END_DECODE 99
proc odb::dbWireDecoder {} {return dec}
proc dec {m args} {
  switch -- $m {
    next {return @OP}
  }
  return {}
}
'''


def _seam_call(op, extra_env=None):
    helper_path = HERE / "seam_tip_final.tcl"
    code = _SEAM_STUB.replace("@OP", str(op)) + (
        f'source {{{helper_path}}}\n'
        'set rc [catch {ot_seam_tip_scan net 4} msg]\n'
        'puts stderr "RC=$rc MSG=$msg"\n'
    )
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["tclsh"], input=code, text=True, capture_output=True, timeout=SUBPROCESS_TIMEOUT, env=env
    )


def test_seam_tip_scan_unrecognized_op_raises_promptly():
    proc = _seam_call(12)
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stderr
    assert "unrecognized wire decode op 12" in proc.stderr
    assert "net5631" in proc.stderr


def test_seam_tip_scan_known_op_without_end_decode_hits_iteration_cap():
    # 0 (PATH) is a normal, explicitly-ignored-here op; the decoder just never reaches
    # END_DECODE.
    proc = _seam_call(0, extra_env={"OT_WIRE_DECODE_MAX_OPS": "5"})
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stderr
    assert "did not reach END_DECODE after 5 ops" in proc.stderr


def test_seam_tip_scan_normal_decode_still_passes():
    proc = _seam_call(99)
    assert proc.returncode == 0, proc.stderr
    assert "RC=0 MSG=" in proc.stderr


# -- tools/physloop/actions/eco_reroute.tcl (wire_walk) ---------------------------------
#
# eco_reroute.tcl is a top-level ECO driver (reads env vars, opens a real database) the
# moment it's sourced, so only the self-contained wire_walk proc is extracted and
# exercised directly, rather than sourcing the whole file.

def _wire_walk_source():
    text = (HERE.parent / "physloop/actions/eco_reroute.tcl").read_text()
    start = text.index("proc wire_walk {w script} {")
    end = text.index("\n# ER-TRACKS BEGIN", start)
    assert start != -1 and end != -1
    return text[start:end]


_ER_STUB = '''namespace eval odb {}
proc mywire {m args} {
  if {$m eq "length"} {return 0}
  return {}
}
set odb::dbWireDecoder_END_DECODE 99
set odb::dbWireDecoder_PATH 0
set odb::dbWireDecoder_JUNCTION 1
set odb::dbWireDecoder_SHORT 2
set odb::dbWireDecoder_VWIRE 3
set odb::dbWireDecoder_POINT 4
set odb::dbWireDecoder_POINT_EXT 5
set odb::dbWireDecoder_VIA 6
set odb::dbWireDecoder_TECH_VIA 7
proc odb::dbWireDecoder {} {return dec}
proc dec {m args} {
  switch -- $m {
    next {return @OP}
  }
  return {}
}
proc noop_script {args} {return 0}
'''


def _er_call(op, extra_env=None):
    code = _ER_STUB.replace("@OP", str(op)) + _wire_walk_source() + \
        '\nset rc [catch {wire_walk mywire noop_script} msg]\nputs stderr "RC=$rc MSG=$msg"\n'
    env = dict(os.environ)
    if extra_env:
        env.update(extra_env)
    return subprocess.run(
        ["tclsh"], input=code, text=True, capture_output=True, timeout=SUBPROCESS_TIMEOUT, env=env
    )


def test_wire_walk_unrecognized_op_raises_promptly():
    proc = _er_call(12)
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stderr
    assert "unrecognized wire decode op 12" in proc.stderr


def test_wire_walk_known_op_without_end_decode_hits_iteration_cap():
    # 8 (RECT) is a normal, explicitly-ignored-here op; the decoder just never reaches
    # END_DECODE.
    proc = _er_call(8, extra_env={"OT_WIRE_DECODE_MAX_OPS": "5"})
    assert proc.returncode == 0, proc.stderr
    assert "RC=1" in proc.stderr
    assert "did not reach END_DECODE after 5 ops" in proc.stderr


def test_wire_walk_normal_decode_still_passes():
    proc = _er_call(99)
    assert proc.returncode == 0, proc.stderr
    assert "RC=0 MSG=0" in proc.stderr
