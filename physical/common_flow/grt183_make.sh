#!/bin/bash
# GRT183-RESUME for kit runners (FLOW-28 2026-11-04, DIE-HBM-63/FORMS hand form on fused_host_program): the runner's make
# command runs through this wrapper inside the kit's container.  Default on; OT_GRT183_RESUME=0 at the runner, or
# 'export OT_GRT183_RESUME = 0' in config.mk, opts out.
#   grt183_make.sh CMD...   CMD = make ... | bash /work/kwrs_make.sh RS make ...
# Class: full GRT reaches 0 overflow, then the incremental route inside repair_design / repair_timing dies with GRT-0183.
# In the same process neither -end_incremental nor a new full route recovers; a fresh process from the resized design does.
# grt183_resume.tcl (ROOT 10-15, unchanged, sourced before the kit's PRE_GLOBAL_ROUTE hook) saves that design and re-raises.
# Then this wrapper runs CMD exactly once more, with 4_cts.odb = the saved design; every repair runs again.  Nothing else:
#   - no saved design (GRT-0183 in the first full route, any other failure): rc as before, no re-run.  A re-run of an
#     unchanged design would repeat the same route.
#   - second GRT-0183: the hook sees the marker 5_1_grt.grt183_recovered.json and refuses; rc as before.
#   - no gate, guard, margin or repair changes.  4_cts.odb is swapped by rename only, so a stage-resume hardlink to the
#     previous attempt is never written through, and the original CTS database (mtime included) comes back afterwards.
W=${OT_GRT183_WORK:-/work}
S=${OT_GRT183_SCRIPTS:-/OpenROAD-flow-scripts/flow/scripts}/global_route.tcl
HOOK="source /work/grt183_resume.tcl"
# Explicit Gunit power edits must be recorded by kit_resume. Validate the
# exported config before make reads it. Mixed print/build goals must not
# bypass the required hooks.
bf_pg=0
for arg in "$@"; do
  case "$arg" in OT_GUNIT_BF_PG*'='*) echo "Set OT_GUNIT_BF_PG in config.mk only" >&2; exit 2;; esac
done
if [ -f "$W/config.mk" ] && grep -Eq '^[[:space:]]*[^#[:space:]][^#]*OT_GUNIT_BF_PG|^[[:space:]]*OT_GUNIT_BF_PG' "$W/config.mk"; then
  bf_pg=$(awk '
    { sub(/#.*/, "") }
    /OT_GUNIT_BF_PG/ {
      if (++count != 1 || $0 !~ /^[[:space:]]*export[[:space:]]+OT_GUNIT_BF_PG[[:space:]]*:?=[[:space:]]*[01][[:space:]]*$/) exit 2
      sub(/^.*=/, ""); print $1
    }
    END { if (count != 1) exit 2 }
  ' "$W/config.mk") || { echo "Require one literal export OT_GUNIT_BF_PG = 0 or 1" >&2; exit 2; }
fi
if [ "${OT_GUNIT_BF_PG:-$bf_pg}" != "$bf_pg" ]; then
  echo 'OT_GUNIT_BF_PG disagrees with config.mk' >&2
  exit 2
fi
if [ "$bf_pg" = 1 ]; then
  bf_install=$(python3 -I "$W/pg_macro_reach.py" patch "$(dirname "$S")" "$W" --require-gunit) || exit 2
  printf '%s\n' "$bf_install"
  grep -Fxq 'OT_GUNIT_BF_PG installed floorplan place' <<<"$bf_install" || exit 2
else
  case " $* " in *" print-"*) exec "$@";; esac
  # Ordinary PG checks remain report-only when an installation cannot run.
  if [ -f "$W/pg_macro_reach.py" ] && [ -f "$W/pg_macro_reach.tcl" ]; then
    python3 -I "$W/pg_macro_reach.py" patch "$(dirname "$S")" "$W" || echo "OT_PG_MACRO_REACH NOT_RUN (report only): hook not installed"
  fi
fi
# KW-FIX-24/LEAFREP 11-06 (COORD 20:0x (5) / 20:2x (6)): clk_leaf_repeat default-on for every kit carrying
# /work/clk_leaf_repeat_default.tcl (tools/die_plan/core_flow.stage_grt183).  Disposable container copies of the ORFS
# scripts, before any opt-out below: cts.tcl sources it right before 'source_step_tcl POST CTS' (::ot_clr_default:
# skipped when the kit hooks clk_leaf_repeat.tcl itself), global_route.tcl right after the first
# 'estimate_parasitics -global_routing' (long-branch pass on GRT RC).  Opt-outs live in the Tcl (OT_CLK_LEAF_REPEAT=0,
# OT_CLK_LEAF_GRT=0 from config.mk); without the kit file nothing is patched.
SD=$(dirname "$S")
# Keep detailed-placement checks and timing summaries while deferring the two
# clock-period reports on high-clock-count designs. Patch only the container.
if grep -Eq '^export OT_DPL_DEFER_PERIOD_REPORTS[[:space:]]*=[[:space:]]*1[[:space:]]*$' "$W/config.mk" 2>/dev/null; then
  if grep -Eq '^export OT_SKIP_PRECTS_METRICS[[:space:]]*=[[:space:]]*1[[:space:]]*$' "$W/config.mk"; then
    echo 'OT_DPL_DEFER_PERIOD_REPORTS conflicts with OT_SKIP_PRECTS_METRICS' >&2
    exit 2
  fi
  python3 - "$SD/report_metrics.tcl" <<'OT_DPL_PERIOD_PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
signature = 'proc report_metrics { stage when { include_erc true } { include_clock_skew true } } {\n'
original = '  report_clock_min_period -include_port_paths >> $filename\n  report_fmax_metric\n'
replacement = '''  if {$stage eq "3" && $when eq "detailed place" &&
      [info exists ::env(OT_DPL_DEFER_PERIOD_REPORTS)] && $::env(OT_DPL_DEFER_PERIOD_REPORTS) eq "1"} {
    report_puts "OT_DPL_PERIOD_REPORTS_DEFERRED detailed place omitted period and Fmax reports"
    puts "OT_DPL_PERIOD_REPORTS_DEFERRED detailed place"
  } else {
    report_clock_min_period -include_port_paths >> $filename
    report_fmax_metric
  }
'''
if text.count(signature) != 1:
    raise SystemExit("unsupported report_metrics signature")
rest = text.split(signature)[1]
body = rest.split("\n}", 1)[0] + "\n"
if "OT_DPL_PERIOD_REPORTS_DEFERRED" in text:
    if body.count(replacement) != 1 or text.count("OT_DPL_PERIOD_REPORTS_DEFERRED") != 2 or original in text:
        raise SystemExit("inconsistent detailed placement period patch")
elif body.count(original) == 1 and text.count(original) == 1:
    path.write_text(text.replace(original, replacement))
else:
    raise SystemExit("unsupported detailed placement period report commands")
OT_DPL_PERIOD_PY
  [ "$?" = 0 ] || exit 2
fi
# Optional pre-CTS summaries only.  Independent cell/geometry/hold/signoff gates and stages 4+ remain intact.
# Enabled in a new kit's config, never by changing a running job or the ORFS image on the host.
if [ -f "$SD/report_metrics.tcl" ] && grep -Eq '^export OT_SKIP_PRECTS_METRICS[[:space:]]*=[[:space:]]*1[[:space:]]*$' "$W/config.mk" 2>/dev/null; then
  python3 - "$SD/report_metrics.tcl" <<'OT_PRECTS_PY'
from pathlib import Path
import sys
p = Path(sys.argv[1])
s = p.read_text()
marker = '# OT_PRECTS_METRICS: summaries only, explicit gates unchanged'
if marker not in s:
    anchor = 'proc report_metrics { stage when { include_erc true } { include_clock_skew true } } {\n'
    if s.count(anchor) != 1:
        raise SystemExit('OT_PRECTS_METRICS: unsupported report_metrics signature; no patch applied')
    guard = '  # OT_PRECTS_METRICS: summaries only, explicit gates unchanged\n  if { [info exists ::env(OT_SKIP_PRECTS_METRICS)] && $::env(OT_SKIP_PRECTS_METRICS) eq "1" && $stage in {2 3} } {\n    puts "OT_PRECTS_METRICS_SKIPPED stage=$stage when=$when"\n    return\n  }\n'
    p.write_text(s.replace(anchor, anchor + guard))
OT_PRECTS_PY
  [ "$?" = 0 ] || exit 2
fi
if [ -f "$W/clk_leaf_repeat_default.tcl" ]; then
  CH="set ::ot_clr_default 1; source /work/clk_leaf_repeat_default.tcl; unset -nocomplain ::ot_clr_default ;# OT_CLK_LEAF_REPEAT default"
  if [ -f "$SD/cts.tcl" ] && ! grep -qF "OT_CLK_LEAF_REPEAT default" "$SD/cts.tcl"; then
    if grep -q '^ *source_step_tcl POST CTS' "$SD/cts.tcl"; then sed -i "s|^\( *\)source_step_tcl POST CTS|\1$CH\n&|" "$SD/cts.tcl"
    else echo "OT_CLK_LEAF_REPEAT default inactive: no POST CTS step in $SD/cts.tcl"; fi
  fi
  GH="set ::ot_clr_stage grt; source /work/clk_leaf_repeat_default.tcl; unset -nocomplain ::ot_clr_stage ;# OT_CLK_LEAF_REPEAT grt"
  # OT_GRT_CLR_GUARD begin
  # COORD 12-23 (svc_hi pvso_entry__t1, M11: 9 h of global route passed the residual gate, overflow 742 of 999, then the leaf-repeat step's incremental
  # route / detailed placement / 'estimate_parasitics -global_routing' died with GRT-0228 'Horizontal edge usage exceeds the maximum allowed (664, 2764)
  # usage=65535 limit=4400' (an unsigned 16-bit usage that went below zero) and EST-0104, global_route.tcl line 184 = this sourced step).  Default on:
  # the design with its guides is saved BEFORE the step (5_1_grt.pre_clk_repeat.odb; removed again when the step succeeds); if the step fails with
  # GRT-0228 / EST-0104 / EST-0165 the process ends with a marker (5_1_grt.clr_guard.pending.json) and the wrapper re-runs the stage ONCE in a fresh process from
  # the saved design (leaf-repeat step and global route skipped, as the GRT183 resume does); 5_1_grt.clr_guard.json ("leaf_repeat": "skipped") after it succeeded.  Any other error still stops the stage.  'export OT_GRT_CLR_GUARD = 0' (env or config.mk) = off.
  if ! grep -Eq '^export OT_GRT_CLR_GUARD[[:space:]]*=[[:space:]]*0[[:space:]]*$' "$W/config.mk" 2>/dev/null && [ "${OT_GRT_CLR_GUARD:-1}" != 0 ]; then
    [ -f "$W/clr_guard.tcl" ] || cat > "$W/clr_guard.tcl" <<'OT_CLR_GUARD_TCL'
# OT_GRT_CLR_GUARD (COORD 12-23): source the leaf-repeat step with a saved design before it and a fallback after a GRT-0228 / EST-0104 / EST-0165 failure.
proc ot_clr_guarded_source {file} {
  set dir $::env(RESULTS_DIR)
  set pre $dir/5_1_grt.pre_clk_repeat.odb
  if {[catch {write_db $pre} werr]} {
    puts "OT_GRT_CLR_GUARD WARNING: the design before the leaf-repeat step could not be saved ($werr); the step runs unprotected by a save"
    set pre ""
  } else {
    puts "OT_GRT_CLR_GUARD saved $pre (design with guides before the leaf-repeat step)"
  }
  set rc [catch {uplevel #0 [list source $file]} err opts]
  if {!$rc} {
    if {$pre ne ""} { catch {file delete $pre} }
    return
  }
  if {![regexp {GRT-0228|EST-0104|EST-0165} $err]} { return -options $opts $err }
  puts "OT_GRT_CLR_GUARD WARNING: the leaf-repeat step failed ($err) after the global route passed its gate; saved design: [expr {$pre ne "" ? $pre : "none"}]"
  # PR-REVIEW 12-23 (real container test): read_db into the live session is refused (ORD-0047) and continuing in memory ends in ANT-0008 / rc 2.  So the
  # process only leaves a marker and re-raises the step's error; grt183_make.sh then starts a FRESH process that reads the saved database and runs the
  # tail of global_route.tcl without the leaf-repeat step and without a new global route (5_1_grt.clr_guard.json is written after that process succeeded).
  if {$pre eq ""} {
    puts "OT_GRT_CLR_GUARD ERROR: no saved design before the leaf-repeat step; the stage stops with the step's error"
    return -options $opts $err
  }
  set f [open $dir/5_1_grt.clr_guard.pending.json w]
  puts $f "\{\"guard\": \"OT_GRT_CLR_GUARD\", \"error\": \"[string map [list \\ \\\\ \" \\\" \n { } \r { } \t { }] $err]\", \"saved_design\": \"$pre\"\}"
  close $f
  puts "OT_GRT_CLR_GUARD pending: the stage ends here with the step's error; the wrapper resumes in a fresh process from $pre"
  return -options $opts $err
}
OT_CLR_GUARD_TCL
    GH="set ::ot_clr_stage grt; source /work/clr_guard.tcl; ot_clr_guarded_source /work/clk_leaf_repeat_default.tcl; unset -nocomplain ::ot_clr_stage ;# OT_CLK_LEAF_REPEAT grt"
  fi
  # OT_GRT_CLR_GUARD end
  if [ -f "$S" ] && ! grep -qF "OT_CLK_LEAF_REPEAT grt" "$S"; then
    if grep -q '^ *log_cmd estimate_parasitics -global_routing' "$S"; then
      sed -i "0,\|^\( *\)log_cmd estimate_parasitics -global_routing.*|s||&\n\1$GH|" "$S"
    else echo "OT_CLK_LEAF_REPEAT grt inactive: no estimate_parasitics -global_routing in $S"; fi
  fi
fi
# CHECK-ROUTECUT (OWNER 11-29): routing supply-versus-demand check of the placed DB right before CTS loads it (routecut.tcl; report
# only unless the kit says OT_ROUTECUT = stop; OT_ROUTECUT = 0 skips).  Disposable container copy of cts.tcl; inert without the kit file.
if [ -f "$W/routecut.tcl" ] && [ -f "$SD/cts.tcl" ] && ! grep -qF "OT_ROUTECUT" "$SD/cts.tcl"; then
  if grep -q '^ *load_design 3_place\.odb' "$SD/cts.tcl"; then sed -i "s|^\( *\)load_design 3_place\.odb.*|\1source $W/routecut.tcl ;# OT_ROUTECUT\n&|" "$SD/cts.tcl"
  else echo "OT_ROUTECUT inactive: no load_design 3_place.odb in $SD/cts.tcl"; fi
fi
# S81-COL-FLOW-1118 (COORD; S81 leaf t25_ns2 pilot + wave t51 a6 DPL-0033): repair_design / repair_timing inside the GRT stage
# legalize through the negotiation legalizer, which can leave a few overlapping buffers; nothing in the stage repaired them.
# Disposable global_route.tcl copy: right before 'source_step_tcl POST GLOBAL_ROUTE', only when check_placement fails, one diamond
# legalization inside an incremental route, then the mandatory check_placement -verbose.  A legal design is untouched (no gate,
# margin or repair change).  'export OT_GRT_POST_DPL = 0' in config.mk opts out.
if [ -f "$S" ] && ! grep -qF "OT_GRT_POST_DPL" "$S" && ! grep -Eq '^export OT_GRT_POST_DPL[[:space:]]*=[[:space:]]*0[[:space:]]*$' "$W/config.mk" 2>/dev/null; then
  if grep -q '^ *source_step_tcl POST GLOBAL_ROUTE' "$S"; then
    python3 - "$S" <<'OT_GRT_POST_DPL_PY'
import re, sys
from pathlib import Path
p = Path(sys.argv[1])
line = ('if {[catch {check_placement}]} { puts "OT_DPL_RESIDUAL: GRT post-repair check failed, diamond legalization in an incremental route"; '
        'global_route -start_incremental; detailed_placement -use_diamond_legalizer; global_route -end_incremental; '
        'estimate_parasitics -global_routing; check_placement -verbose } ;# OT_GRT_POST_DPL')
s = p.read_text()
s, n = re.subn(r'(?m)^( *)(source_step_tcl POST GLOBAL_ROUTE)', lambda m: m.group(1) + line + '\n' + m.group(1) + m.group(2), s, count=1)
assert n == 1
p.write_text(s)
OT_GRT_POST_DPL_PY
    [ "$?" = 0 ] || exit 2
  else echo "OT_GRT_POST_DPL inactive: no POST GLOBAL_ROUTE step in $S"; fi
fi
# OT_GRT_EST_FALLBACK begin
# WF-1 11-14 (COORD class fix, TYPE-KVHGI3 fC): the -allow_congestion GRT forms (S81 col / slice / leaf, KV hgi) ended GRT with a small
# overflow (GRT-0115, 39) and then ORFS global_route.tcl's 'estimate_parasitics -global_routing' aborted with GRT-0232 'Routing
# congestion too high' / EST-0104, so detailed route never ran.  Disposable container copy of global_route.tcl: that call is wrapped
# in catch; on failure the stage continues with placement parasitics and detailed route (which usually clears a small overflow).
if [ -f "$S" ] && ! grep -qF "OT_GRT_EST_FALLBACK" "$S"; then
  sed -i -E 's#^( *)log_cmd estimate_parasitics -global_routing(.*)$#\1if {[catch {log_cmd estimate_parasitics -global_routing\2} ot_est_e]} { puts "OT_GRT_EST_FALLBACK: estimate_parasitics -global_routing failed ($ot_est_e); placement parasitics, detailed route follows"; log_cmd estimate_parasitics -placement } ;\# OT_GRT_EST_FALLBACK#' "$S"
fi
# OT_GRT_EST_FALLBACK end
# OT_GRT_ABORT begin
# OVERFLOW-STOP (OWNER 12-06 "global route continues despite huge overflow - this should be stopped immediately and start another iteration
# round"): rules and thresholds in failfast_rules.py (OT_GRT_ABORT*).  The watch loop below stops a running global route; these two gates in the
# disposable script copies refuse the repair after the first full route and the detailed route of a congested global route, whatever
# -allow_congestion says.  'export OT_GRT_ABORT = 0' (env or config.mk) = off.
if [ -f "$W/failfast_rules.py" ]; then
  ot_ovf_gate() {   # $1 = gate file, $2 = failfast_rules verb, $3.. = verb arguments
    local f=$1 verb=$2; shift 2
    cat > "$f" <<OT_OVF_TCL
if {[catch {exec python3 -I $W/failfast_rules.py $verb $W $*} ot_ovf_out ot_ovf_opts]} {
  puts \$ot_ovf_out
  if {[lindex [dict get \$ot_ovf_opts -errorcode] 2] == 3} { error "OT_GRT_OVERFLOW_ABORT global route overflow above the limit: repair / detailed route refused" }
}
OT_OVF_TCL
  }
  if [ -f "$S" ] && grep -q '^ *set_propagated_clock \[all_clocks\]' "$S" && ! grep -qF "OT_GRT_ABORT gate" "$S"; then
    ot_ovf_gate "$W/grt_ovf_gate.tcl" ovf-gate "$(date +%s)"
    sed -i "0,/^ *set_propagated_clock \[all_clocks\]/s|^\( *\)set_propagated_clock \[all_clocks\].*|\1source $W/grt_ovf_gate.tcl ;# OT_GRT_ABORT gate\n&|" "$S"
  fi
  DR=$SD/detail_route.tcl
  if [ -f "$DR" ] && ! grep -qF "OT_GRT_ABORT gate" "$DR"; then
    ot_ovf_gate "$W/grt_ovf_route_gate.tcl" ovf-route-gate
    sed -i "1i source $W/grt_ovf_route_gate.tcl ;# OT_GRT_ABORT gate" "$DR"
  fi
fi
# OT_GRT_ABORT end
# GRT-FLOW-FIX 12-17 (COORD: default routing is M1-M9, never M8): a global route whose first GRT-0021 layer is below the layer the kit asked for (config.mk + the make-line override) holds
# detailed route before it starts (error, no DRT hours spent).  NO-LINE / UNREADABLE / a layer above the effective one are printed and continue.  Override: OT_ALLOW_LAYER_MISMATCH=<reason>
# in the launch environment, or `ot_m12_hold.py grt-layer-accept KIT '<reason>'` (recorded in GRT_LAYER_ACCEPTED.json; a resume does not re-trip).  Sourced AFTER the abort gate (line 2 when
# the abort gate holds line 1).
if [ ! -f "$W/ot_m12_hold.py" ] && [ -f "$SD/detail_route.tcl" ]; then
  echo "OT_GRT_LAYER_GATE NOT-RUN: ot_m12_hold.py is not in this kit (generated before the gate shipped): detailed route is not held on the router layer"
fi
if [ -f "$W/ot_m12_hold.py" ] && [ -f "$SD/detail_route.tcl" ] && ! grep -qF "OT_GRT_LAYER gate" "$SD/detail_route.tcl"; then
  cat > "$W/grt_layer_gate.tcl" <<OT_LAYER_TCL
proc ot_lg_notrun {why} {
  puts "OT_GRT_LAYER_GATE NOT-RUN: \$why (the layer check did not run; detailed route continues)"
  catch { set fh [open $W/grt_layer_gate_notrun.log a]; puts \$fh "[clock format [clock seconds]] \$why"; close \$fh }
}
if {[catch {exec python3 -I $W/ot_m12_hold.py grt-layer-gate $W} ot_lg_out ot_lg_opts]} {
  puts \$ot_lg_out
  if {[lindex [dict get \$ot_lg_opts -errorcode] 2] == 3} { error "OT_GRT_LAYER_HOLD global route layer below the kit's layer: detailed route refused" }
  ot_lg_notrun "the gate command failed with a status other than 3"
} else {
  if {\$ot_lg_out ne ""} { puts \$ot_lg_out }
  if {\$ot_lg_out ne "" && ![string match "OT_GRT_LAYER*" \$ot_lg_out]} { ot_lg_notrun "this kit's ot_m12_hold.py has no grt-layer-gate verb (old copy)" }
}
OT_LAYER_TCL
  if head -n 1 "$SD/detail_route.tcl" | grep -qF "OT_GRT_ABORT gate"; then LGL=2; else LGL=1; fi
  sed -i "${LGL}i source $W/grt_layer_gate.tcl ;# OT_GRT_LAYER gate" "$SD/detail_route.tcl"
fi
# DIE-PADS 12-25 (COORD): detailed route of an S81 die block starts only when every pad the die needs over the block (power via-stack sites, clock / reset pads) is
# blocked in the routed database (die_pads_block.py; pads from the database by the sign-off rule).  Kits built before the stack13 keepout had no blockage: leaf t1,
# leaf t15 and eng t1 were routed through the pads.  Left out are only
# blocks that end below M8 and kits that name another die (freeze / budget / provenance file); never decided by the block's name: columns are col_h9_* / col_h10_*.
# Any answer but "blocked" holds, a check that could not run included.  Override:
# OT_ALLOW_DIE_PADS_UNBLOCKED=<reason> in the launch environment.  Sourced after the abort and layer gates.
if [ -f "$SD/detail_route.tcl" ] && ! grep -qF "OT_DIE_PADS gate" "$SD/detail_route.tcl"; then
  if [ ! -f "$W/die_pads_block.py" ] || [ ! -f "$W/odb_short_scan.py" ]; then
    echo "OT_DIE_PADS NOT-RUN: die_pads_block.py or odb_short_scan.py is not in this kit (generated before the gate shipped): the die pads are not checked before detailed route"
  else
    cat > "$W/die_pads_gate.tcl" <<OT_PADS_TCL
set ot_dp_rc [catch {exec python3 -I $W/die_pads_block.py gate $W \$::env(RESULTS_DIR)/5_1_grt.odb 2>@1} ot_dp_out]
puts \$ot_dp_out
if {\$ot_dp_rc} { error "OT_DIE_PADS_HOLD the die's pads over this block are not shown to be blocked: detailed route refused" }
OT_PADS_TCL
    DPL=$(( $(grep -cE "OT_GRT_ABORT gate|OT_GRT_LAYER gate" "$SD/detail_route.tcl") + 1 ))
    sed -i "${DPL}i source $W/die_pads_gate.tcl ;# OT_DIE_PADS gate" "$SD/detail_route.tcl"
  fi
fi
# CONG-MACROS-UNKNOWN 12-16: a kit with macro LEFs and no review/macros.tsv gets its macros from its placed ODB at the top of the GRT
# stage (placement final, the GRT has not loaded its design yet): failfast_rules.py cong-macros -> run/results/.../ot_cong_macros.tsv.
# The overflow judge reads that file and never starts OpenROAD itself; without it the class of an overflow stop is UNLOCATED
# "macros unknown", never a zero-macro class.  Never stops the stage.
if [ -f "$S" ] && [ -f "$W/failfast_rules.py" ] && ! grep -qF "OT_CONG_MACROS hook" "$S"; then
  # --foreground: the dump stays in the stage's process group (a stopped or cancelled stage takes it along); a failed hook says so in the log
  sed -i "1i if {[catch {exec -ignorestderr timeout --foreground 120 python3 -I $W/failfast_rules.py cong-macros $W} ot_cm]} { puts \"OT_CONG_MACROS hook failed: \$ot_cm\" } else { puts \$ot_cm } ;# OT_CONG_MACROS hook" "$S"
fi
# OT_GRT_RESID_SINGLE begin
# BLK-S81-GRTOVF 11-29 (Fable S81 GRT review): FLOW-GRT-RESID failed the first route at its round limit and routed the whole die again with
# -allow_congestion (about 5 h per col kit).  Route once with allow-congestion on, then apply the same residual rule to that result right
# after the first full route (failfast_rules.py gate); above it the stage fails with GRT-0116 as before.  Kits that ask for allow-congestion
# themselves are unchanged.  'export OT_GRT_RESID_SINGLE = 0' (env or config.mk) = the former two-pass form.
if [ -f "$S" ] && [ -f "$W/failfast_rules.py" ] && [ "${OT_GRT_RESID_SINGLE:-1}" != 0 ] && [ "${OT_GRT_RESID_MAX:-500}" != 0 ] \
  && [ "${OT_GRT_ALLOW_CONGESTION:-0}" != 1 ] && ! grep -Eq '^export OT_GRT_(RESID_SINGLE|RESID_MAX)[[:space:]]*=[[:space:]]*0[[:space:]]*$|allow_congestion|OT_GRT_ALLOW_CONGESTION' "$W/config.mk" 2>/dev/null \
  && grep -q '^ *set_propagated_clock \[all_clocks\]' "$S" && ! grep -qF "OT_GRT_RESID_SINGLE" "$S"; then
  cat > "$W/grt_resid_gate.tcl" <<OT_RS_TCL
set ot_rs_rc [catch {exec python3 -I $W/failfast_rules.py gate $W $(date +%s)} ot_rs_out]
puts \$ot_rs_out
if {\$ot_rs_rc} { error "GRT-0116 global route finished with congestion above the residual allowance" }
OT_RS_TCL
  sed -i "0,/^ *set_propagated_clock \[all_clocks\]/s|^\( *\)set_propagated_clock \[all_clocks\].*|\1source $W/grt_resid_gate.tcl ;# OT_GRT_RESID_SINGLE\n&|" "$S"
  export OT_GRT_ALLOW_CONGESTION=1
fi
# OT_GRT_RESID_SINGLE end
# OT_GRT_ALLOW_CONG_HOOK begin
# WF-1 11-14 (COORD class fix, S81-CORES-2 / a85cd525dff: -allow_congestion in GLOBAL_ROUTE_ARGS covers only the FIRST global_route; every
# later 'global_route -end_incremental' inside repair_timing / repair_design re-parses its flags and raises GRT-0232 again, exit 2 after a
# 0-overflow main route): whenever the kit asks for allow-congestion (config.mk mentions it, or OT_GRT_ALLOW_CONGESTION=1) the stage
# keeps it on for every global_route and before each repair call, via a hook sourced ahead of the PRE GLOBAL_ROUTE step of the disposable
# global_route.tcl copy.  Nothing else changes (no gate, margin or repair setting).
if [ -f "$S" ] && ! grep -qF "OT_GRT_ALLOW_CONG_HOOK" "$S" && { grep -Eq 'allow_congestion|OT_GRT_ALLOW_CONGESTION' "$W/config.mk" 2>/dev/null || [ "${OT_GRT_ALLOW_CONGESTION:-0}" = 1 ]; }; then
  if grep -q '^ *source_step_tcl PRE GLOBAL_ROUTE' "$S"; then
    [ -f "$W/grt_allow_cong.tcl" ] || cat > "$W/grt_allow_cong.tcl" <<'OT_AC_TCL'
# S81-CORES-2 11-14 (owner: remove conservative limits). bksel_q e10 run 1 and run 2: the full GRT reaches 0 overflow,
# then the incremental reroute inside repair_timing ends at 0-1 / 1 / 39-42 overflow and raises GRT-0232. The
# -allow_congestion given in GLOBAL_ROUTE_ARGS reaches only the first full route: every later 'global_route
# -end_incremental' call re-parses its flags and clears it. This hook keeps allow-congestion on for the whole stage, so
# the small residue goes to DRT. Nothing else changes (no gate, margin or repair setting).
if {[llength [info commands ::grt::set_allow_congestion]] && ![llength [info commands ::ot_ac_gr_orig]]} {
  rename ::global_route ::ot_ac_gr_orig
  proc ::global_route {args} {
    if {[lsearch -exact $args -allow_congestion] < 0} { lappend args -allow_congestion }
    set rc [catch {uplevel 1 [list ::ot_ac_gr_orig {*}$args]} res opts]
    ::grt::set_allow_congestion 1
    return -options $opts $res
  }
  # KIT-OPS-5 11-14 (FABLE-KVOVF, measured): repair_antennas without -allow_congestion clears the router's allow-congestion state, so the
  # next estimate_parasitics -global_routing fails EST-0005.  repair_antennas joins the wrapped commands and every wrapped command
  # re-arms the state AFTER it returns too (not only before).
  foreach c {repair_timing repair_design repair_antennas} {
    if {[llength [info commands ::$c]]} {
      rename ::$c ::ot_ac_${c}_orig
      proc ::$c {args} [format {::grt::set_allow_congestion 1; set rc [catch {uplevel 1 [list ::ot_ac_%s_orig {*}$args]} res opts]; ::grt::set_allow_congestion 1; return -options $opts $res} $c]
    }
  }
  ::grt::set_allow_congestion 1
  puts "OT_GRT_ALLOW_CONGESTION hook: global_route/repair_timing/repair_design keep allow-congestion on (S81-CORES-2)"
}
OT_AC_TCL
    sed -i "s|^\( *\)source_step_tcl PRE GLOBAL_ROUTE|\1source $W/grt_allow_cong.tcl ;# OT_GRT_ALLOW_CONG_HOOK\n&|" "$S"
  else echo "OT_GRT_ALLOW_CONG_HOOK inactive: no PRE GLOBAL_ROUTE step in $S"; fi
fi
# OT_GRT_ALLOW_CONG_HOOK end
# DPL-DIEWIN (TOOL-ABORT 12-05, S81 col_h9_r2 pv40e9fb5a DPL-0036/0033 in 5_1_grt): the fallback diamond pass of a kit
# without kit diamond args ran in the OpenROAD default window (+-500 sites = 27 um, +-100 rows); one max-wire repair buffer
# inside a macro-covered region had no site there.  A fallback pass without -max_displacement now searches the whole core
# (diamond is nearest-first: a cell with a site inside the default window lands on the same site).
# GRT-DPL-DIAMOND-1122 (COORD 23:0x, FAM-QC-SLWSLE-R1 DPL-0033 class: slw/sle_st_a_v2 x3, QC V4): ORFS global_route.tcl
# erases DETAIL_PLACEMENT_ARGS too, so its post-repair 'log_cmd detailed_placement' calls (after repair_design / repair_timing)
# ran the negotiation legalizer even on a diamond opt-in kit; it stalled 665-1375 s (DPL-0702 / DPL-0701 6..171 left) on repair
# buffer overlaps in ctl bus chains and check_placement failed at 22 % utilization.  The disposable global_route.tcl copy
# captures the args before the erase (::ot_grt_dpl_args); a bare detailed_placement then uses the kit args when they select
# -use_diamond_legalizer, and any non-diamond pass that leaves the placement illegal (check_placement fails) gets ONE diamond
# pass (the kit's diamond args, else -use_diamond_legalizer) before the stage's own checks.  A legal result is untouched; no gate
# or margin changes.  'export OT_GRT_DPL_ARGS = 0' in config.mk opts out.
if [ -f "$S" ] && ! grep -qF "OT_GRT_DPL_ARGS" "$S" && ! grep -Eq '^export OT_GRT_DPL_ARGS[[:space:]]*=[[:space:]]*0[[:space:]]*$' "$W/config.mk" 2>/dev/null; then
  if grep -q '^ *erase_non_stage_variables grt' "$S"; then
    python3 - "$S" <<'OT_GRT_DPL_PY'
import re, sys
from pathlib import Path
p = Path(sys.argv[1])
line = ('set ::ot_grt_dpl_args [expr {[info exists ::env(DETAIL_PLACEMENT_ARGS)] ? [string trim $::env(DETAIL_PLACEMENT_ARGS)] : ""}]; '
        'if {[info commands ::ot_grt_dpl_orig] eq "" && [info commands ::detailed_placement] ne ""} { '
        'rename ::detailed_placement ::ot_grt_dpl_orig; '
        'proc ::detailed_placement {args} { '
        'set kd [expr {[string first -use_diamond_legalizer $::ot_grt_dpl_args] >= 0}]; '
        'if {![llength $args] && $kd} { set args $::ot_grt_dpl_args }; '
        'set rc [catch {uplevel 1 [list ::ot_grt_dpl_orig {*}$args]} res opts]; '
        'if {[lsearch -exact $args -use_diamond_legalizer] < 0 && [catch {check_placement}]} { '
        'set da [expr {$kd ? $::ot_grt_dpl_args : "-use_diamond_legalizer"}]; '
        'if {[string first -max_displacement $da] < 0} { catch { set ca [[ord::get_db_block] getCoreArea]; '
        'set da "$da -max_displacement {[expr {int(ceil([ord::dbu_to_microns [$ca dx]]))}] [expr {int(ceil([ord::dbu_to_microns [$ca dy]]))}]}" } }; '
        'puts "OT_GRT_DPL_ARGS residual: GRT detailed_placement left an illegal placement (rc $rc), one diamond pass: $da"; '
        'return [uplevel 1 [list ::ot_grt_dpl_orig {*}$da]] }; '
        'return -options $opts $res }; '
        'puts "OT_GRT_DPL_ARGS: GRT detailed_placement kit args [expr {[string first -use_diamond_legalizer $::ot_grt_dpl_args] >= 0 ? $::ot_grt_dpl_args : {(negotiation; diamond pass on an illegal result)}}]" } ;# OT_GRT_DPL_ARGS')
s = p.read_text()
s, n = re.subn(r'(?m)^( *)(erase_non_stage_variables grt)', lambda m: m.group(1) + line + '\n' + m.group(1) + m.group(2), s, count=1)
assert n == 1
p.write_text(s)
OT_GRT_DPL_PY
    [ "$?" = 0 ] || exit 2
  else echo "OT_GRT_DPL_ARGS inactive: no erase_non_stage_variables grt in $S"; fi
fi
# KW-FIX-35-F2 11-08 (FLOW class F follow-up, CTS DPL-0033): CTS-stage legalization uses the kit's own 3_5 legalizer.
# ORFS erases DETAIL_PLACEMENT_ARGS outside the place stage, so stock cts.tcl (and clk_leaf_repeat) call a bare
# detailed_placement = the negotiation legalizer, which stalled with residual overlaps where 3_5's diamond pass was 100 %
# legal (QC sle_hc1__cl7d360508 a10: 1143 s, 512 left; S81 dsdv_slice_c1x_C__t3 a16: 3897 s, 306 left).  The disposable
# cts.tcl copy captures the args BEFORE the erase (::ot_kit_dpl_args, read by clk_leaf_repeat.tcl) and, only when they
# select -use_diamond_legalizer (FLOW-7 opt-in), gives a bare detailed_placement in that process the same args.  Kits
# without the opt-in: unchanged.  No gate, check or margin changes.  'export OT_CTS_DPL_ARGS = 0' in config.mk opts out.
# CTS-DPL-DIAMOND-1123 (COORD 11:0x, QC btab_s4r DPL-0033 after CTS on repair_clock_nets wire buffers, 35 cells left at 26 %
# utilization, on a tree that already had GRT-DPL-DIAMOND f60d28bf6dc): the same rule as the GRT stage.  The wrapper is now
# installed on every kit: a bare call takes the kit args when they select -use_diamond_legalizer (unchanged), and any
# non-diamond pass (both cts.tcl calls, clk_leaf_repeat) that leaves check_placement failing gets ONE diamond pass (the kit
# diamond args, else -use_diamond_legalizer).  A legal result is untouched.
CT=$SD/cts.tcl
if [ -f "$CT" ] && ! grep -qF "OT_CTS_DPL_ARGS" "$CT" && ! grep -Eq '^export OT_CTS_DPL_ARGS[[:space:]]*=[[:space:]]*0[[:space:]]*$' "$W/config.mk" 2>/dev/null; then
  if grep -q '^ *erase_non_stage_variables cts' "$CT"; then
    python3 - "$CT" <<'OT_CTS_DPL_PY'
import re, sys
from pathlib import Path
p = Path(sys.argv[1])
line = ('set ::ot_kit_dpl_args [expr {[info exists ::env(DETAIL_PLACEMENT_ARGS)] ? [string trim $::env(DETAIL_PLACEMENT_ARGS)] : ""}]; '
        'if {[info commands ::ot_cts_dpl_orig] eq "" && [info commands ::detailed_placement] ne ""} { '
        'rename ::detailed_placement ::ot_cts_dpl_orig; '
        'proc ::detailed_placement {args} { '
        'set kd [expr {[string first -use_diamond_legalizer $::ot_kit_dpl_args] >= 0}]; '
        'if {![llength $args] && $kd} { set args $::ot_kit_dpl_args }; '
        'set rc [catch {uplevel 1 [list ::ot_cts_dpl_orig {*}$args]} res opts]; '
        'if {[lsearch -exact $args -use_diamond_legalizer] < 0 && [catch {check_placement}]} { '
        'set da [expr {$kd ? $::ot_kit_dpl_args : "-use_diamond_legalizer"}]; '
        'if {[string first -max_displacement $da] < 0} { catch { set ca [[ord::get_db_block] getCoreArea]; '
        'set da "$da -max_displacement {[expr {int(ceil([ord::dbu_to_microns [$ca dx]]))}] [expr {int(ceil([ord::dbu_to_microns [$ca dy]]))}]}" } }; '
        'puts "OT_CTS_DPL_ARGS residual: CTS detailed_placement left an illegal placement (rc $rc), one diamond pass: $da"; '
        'return [uplevel 1 [list ::ot_cts_dpl_orig {*}$da]] }; '
        'return -options $opts $res }; '
        'puts "OT_CTS_DPL_ARGS: CTS detailed_placement kit args [expr {[string first -use_diamond_legalizer $::ot_kit_dpl_args] >= 0 ? $::ot_kit_dpl_args : {(negotiation; diamond pass on an illegal result)}}]" } ;# OT_CTS_DPL_ARGS')
s = p.read_text()
s, n = re.subn(r'(?m)^( *)(erase_non_stage_variables cts)', lambda m: m.group(1) + line + '\n' + m.group(1) + m.group(2), s, count=1)
assert n == 1
p.write_text(s)
OT_CTS_DPL_PY
    [ "$?" = 0 ] || exit 2
  else echo "OT_CTS_DPL_ARGS inactive: no erase_non_stage_variables cts in $CT"; fi
fi
# DPL35-RELEGAL (FRK-DPL 12-03, kv3_hub_C 3_5 DPL-0033 "Site aligned check failed (3)"): improve_placement left 3 cells of a
# fenced place region 13 nm off the site grid (diamond pass before it 100 % legal); one more detailed_placement with the
# kit args moved exactly those 3 cells by 13 nm and check_placement passed (failed DB replay).  The disposable
# detail_place.tcl copy runs that pass only when check_placement fails after improve / mirroring; the stage's own
# check_placement still follows and still fails the stage.  A legal result is untouched.  'export OT_DPL35_RELEGAL = 0' opts out.
# DPL-WINDOW-CAP 12-16 (S81-NOMOVER-SWEEP, COORD approved): gen_phys now caps the kit's diamond window at
# budgets.dpl_window_cap_um (400 um) instead of taking the whole outline, and writes the uncapped outline beside it as
# 'export OT_DPL_WINDOW_FULL = <w> <h>'.  When that line is present this retry ESCALATES to the full window, so the
# place stage gets the fallback that cts.tcl / global_route.tcl already have (OT_CTS_DPL_ARGS / OT_GRT_DPL_ARGS): the
# capped pass is the fast path and the exhaustive search is kept for the cells that actually need it.  A kit without
# that line keeps the retry byte for byte as before (same $dpl_args), so no existing kit changes behaviour.
DP=$SD/detail_place.tcl
DPLFULL=$(sed -nE 's/^export OT_DPL_WINDOW_FULL[[:space:]]*=[[:space:]]*([0-9]+[[:space:]]+[0-9]+)[[:space:]]*$/\1/p' "$W/config.mk" 2>/dev/null | tail -1)
if [ -f "$DP" ] && ! grep -qF "OT_DPL35_RELEGAL" "$DP" && ! grep -Eq '^export OT_DPL35_RELEGAL[[:space:]]*=[[:space:]]*0[[:space:]]*$' "$W/config.mk" 2>/dev/null; then
  OT_DPL_WINDOW_FULL="$DPLFULL" python3 - "$DP" <<'OT_DPL35_PY'
import os, re, sys
from pathlib import Path
p = Path(sys.argv[1])
full = (os.environ.get("OT_DPL_WINDOW_FULL") or "").strip()
if full:
    line = ('if {[catch {check_placement}]} { set da {-use_diamond_legalizer -max_displacement {%s}}; '
            'puts "OT_DPL35_RELEGAL: check_placement failed after improve_placement / mirroring, '
            'one more detailed_placement, full window: $da"; log_cmd detailed_placement {*}$da } ;# OT_DPL35_RELEGAL' % full)
else:
    line = ('if {[catch {check_placement}]} { puts "OT_DPL35_RELEGAL: check_placement failed after improve_placement / mirroring, '
            'one more detailed_placement"; log_cmd detailed_placement {*}$dpl_args } ;# OT_DPL35_RELEGAL')
s, n = re.subn(r'(?m)^( *)(utl::info FLW 12 "Placement violations)', lambda m: m.group(1) + line + '\n' + m.group(1) + m.group(2), p.read_text(), count=1)
if n == 1:
    p.write_text(s)
else:
    print("OT_DPL35_RELEGAL inactive: no check_placement report line in " + str(p))
OT_DPL35_PY
fi
# KW-FIX-25/AUTORENDER 11-06 (OWNER visual check + smell list): advisory PNGs + smells.json after place, GRT and route, when the
# kit carries layout_render_hook.sh.  flow.sh (disposable container copy) gets an EXIT trap, so the hook runs right after each
# stage process, before the next stage peaks, also after a failed stage (its -failed ODB).  The stage's exit status is kept and
# the hook always returns 0, bounded by this timeout.  The hook reads ODBs only and writes under run/layout_review.
# Opt-out inside the hook: OT_LAYOUT_RENDER=0 or 'export OT_LAYOUT_RENDER = 0' in config.mk.
FS=$SD/flow.sh
if [ -f "$W/layout_render_hook.sh" ] && [ -f "$FS" ] && ! grep -qF "OT_LAYOUT_RENDER hook" "$FS"; then
  LH="trap 'ot_lr=\$?; timeout -k 10 \${OT_LAYOUT_RENDER_TOTAL_S:-10800} bash $W/layout_render_hook.sh \"\${1:-}\" \$ot_lr </dev/null || true; exit \$ot_lr' EXIT ;# OT_LAYOUT_RENDER hook"
  if grep -q '^set -euo pipefail' "$FS"; then sed -i "0,/^set -euo pipefail/s@@&\n$LH@" "$FS"
  else echo "OT_LAYOUT_RENDER inactive: no set -euo line in $FS"; fi
fi
if [ "${OT_GRT183_RESUME:-1}" = 0 ] || grep -q '^export OT_GRT183_RESUME = 0' "$W/config.mk" 2>/dev/null || [ ! -f "$W/grt183_resume.tcl" ]; then exec "$@"; fi
# disposable container copy of the ORFS script, as orfs_hold_mm.py: hook first, then the kit's own (also an 'override' one)
if ! grep -qF "$HOOK" "$S" 2>/dev/null; then
  if ! grep -q '^ *source_step_tcl PRE GLOBAL_ROUTE' "$S" 2>/dev/null; then echo "OT_GRT183_RESUME inactive: no PRE GLOBAL_ROUTE step in $S"; exec "$@"; fi
  sed -i "s|^\( *\)source_step_tcl PRE GLOBAL_ROUTE|\1$HOOK\n&|" "$S"
fi
# DPL-LIMIT-SCOPE 12-27: mark the legalizer call in the same disposable copy, so the diamond limit below times detailed_placement alone (not the PRE DETAIL_PLACE hooks or report_metrics)
DP=$SD/detail_place.tcl
if [ -f "$DP" ] && ! grep -qF OT_DPL_LEGALIZE "$DP"; then
  sed -i 's|^\( *\)log_cmd detailed_placement .*|\1puts "OT_DPL_LEGALIZE begin"; flush stdout\n&\n\1puts "OT_DPL_LEGALIZE end"; flush stdout|' "$DP"
  # the DPL35-RELEGAL retry above calls the legalizer inside its own one-line 'if': mark that call too, so the retry stays under the limit
  sed -i 's|\(log_cmd detailed_placement {\*}\$[A-Za-z_]*\)\( } ;# OT_DPL35_RELEGAL\)|puts "OT_DPL_LEGALIZE begin"; flush stdout; \1; puts "OT_DPL_LEGALIZE end"; flush stdout\2|' "$DP"
fi
# KW-FIX-17 11-05 GRT-STALL: grt_stall_resume.tcl (when the kit carries it) goes right before the GRT-0183 hook
SHOOK="source /work/grt_stall_resume.tcl"
if [ -f "$W/grt_stall_resume.tcl" ] && ! grep -qF "$SHOOK" "$S" 2>/dev/null; then
  sed -i "s|^\( *\)source /work/grt183_resume.tcl|\1$SHOOK\n&|" "$S"
fi
# Fresh kits have no resume file or done list. Use the resume runner's key
# only when its manifest is present.
KWRS_DONE=${KWRS_DONE:-}
if [ -z "$KWRS_DONE" ] && [ -r "$W/resume.json" ]; then
  KWRS_DONE="$W/.kwrs_done.r$(cksum < "$W/resume.json" | cut -d" " -f1)"
fi
export KWRS_DONE
R=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1)
restore() { if [ -n "$R" ] && [ -f "$R/4_cts.pre_grt183.odb" ]; then mv -f "$R/4_cts.pre_grt183.odb" "$R/4_cts.odb"; fi
  [ -z "$R" ] || rm -f "$R/5_1_grt.stall_strip.shapes"; }
restore   # a re-run killed hard left the swap in place; its marker stays, so it does not get another one
# KW-FIX-17 11-05 GRT-STALL (COORD 17:2x (6) / 17:4x): ORFS global_route.tcl's 'global_route -end_incremental' after the
# post-GRT repair_design can spin single-threaded for hours (HBM dma_m6c 637 buffers, S81 dsdv_eng_rr_e_rfg2 1008, QC nk/nl
# a0c: log flat >2 h on that line), while ~560 finished runs took at most 77 min there.  grt_stall_resume.tcl saves the
# resized design when repair_design_helper returns.  This watch
# stops the stage (its own process group only) when 5_1_grt.tmp.log has been flat OT_GRT_STALL_S (default 5400 s) with
# '-end_incremental' as its last command and a save from THIS run exists; the stage then re-runs ONCE in a fresh process from
# that design, exactly as the GRT-0183 resume below (same marker: one fresh re-run per kit in total).  No gate, margin or
# repair change.  OT_GRT_STALL_RESUME=0 (env or config.mk export) opts out.
T0=$(date +%s); stall=0; gstop=""
stall_off() { [ "${OT_GRT_STALL_RESUME:-1}" = 0 ] || grep -q '^export OT_GRT_STALL_RESUME = 0' "$W/config.mk" 2>/dev/null; }
# Retired GRT stops: neither overflow nor elapsed repair time terminates GRT.
# OT_GRT_POST_MAX_S is only an optional diagnostic log threshold (default0).
# Zero, from config or environment, disables that diagnostic; it never enables
# a wall-time cap. Progressing pinned jobs keep their work and checkpoints.
# 'override export X = N' counts like 'export X = N' (a kit's override line was skipped: OT_DPL_DIAMOND_LIMIT_S = 0 lost, 3_5 killed at 3600 s)
cfg_num() { local v; v=$(sed -n "s/^\(override[[:space:]][[:space:]]*\)\{0,1\}export $1[[:space:]]*=[[:space:]]*\([0-9][0-9]*\)[[:space:]]*$/\2/p" "$W/config.mk" 2>/dev/null | tail -1)
  printf '%s' "${v:-$2}"; }
POST_MAX=${OT_GRT_POST_MAX_S:-$(cfg_num OT_GRT_POST_MAX_S 0)}
# S81-CONG REPAIR-NOPROGRESS 11-16 (FABLE-FIX-S81-CONG; COORD / FABLE-FLOW-0913: 8 jobs in 16 h silent to the 12 h line inside the
# post-GRT max-wire repair_design; A_t68 5.6 h between two table rows, perf 82 % single-thread incremental FastRoute).  While the
# log is inside 'OT_MAXWIRE repair_design' (grt_maxwire.tcl body started, its 'leaf instances' end line not yet printed):
#  - one OT_GRT_REPAIR_PASS line every OT_GRT_REPAIR_LOG_S (default 600 s) with the last table row and the flat time;
#  - log flat OT_GRT_REPAIR_STALL_S (default 1800 s): the stage is stopped and re-run ONCE in a fresh process with the marker
#    5_1_grt.repair_nostall.json; grt_maxwire.tcl then skips the post-GRT repair_design, so the stage keeps the
#    full route's result (the best design it has) and continues to 5_1_grt.odb.  Not a failure: rc is the re-run's rc.  0 (env or config.mk export) = off.
RSTALL=${OT_GRT_REPAIR_STALL_S:-$(cfg_num OT_GRT_REPAIR_STALL_S 1800)}; RLOG=${OT_GRT_REPAIR_LOG_S:-$(cfg_num OT_GRT_REPAIR_LOG_S 600)}
rstall=0; rlast=0
repair_check() {   # $1 = this run's 5_1_grt.tmp.log, $2 = stage pid; sets rstall and stops the stage
  local Tl=$1 pid=$2 now a b age row
  [ "$(stat -c %Y "$Tl")" -ge "$T0" ] || return 1
  a=$(grep -c '^OT_MAXWIRE repair_design' "$Tl"); b=$(grep -c '^OT_MAXWIRE leaf instances' "$Tl")
  [ "$a" -gt "$b" ] || return 1
  now=$(date +%s); age=$((now - $(stat -c %Y "$Tl")))
  row=$(grep -E '^ +[0-9]+ \|' "$Tl" | tail -1 | awk -F'|' '{gsub(/ /,""); print "nets_done=" $1 " buffers=" $4 " remaining=" $6}')
  if [ "$RLOG" -gt 0 ] && [ $((now - rlast)) -ge "$RLOG" ]; then
    echo "OT_GRT_REPAIR_PASS post-GRT repair_design ${row:-no table row yet} log_flat_s=$age $(date -u '+%F %T')"; rlast=$now
  fi
  [ "$RSTALL" -gt 0 ] && [ "$age" -ge "$RSTALL" ] || return 1
  [ -n "$Rw" ] && [ ! -f "$Rw/5_1_grt.repair_nostall.json" ] || return 1
  echo "OT_GRT_REPAIR_NO_PROGRESS 5_1_grt.tmp.log flat ${age} s inside the post-GRT repair_design (${row:-no table row}): stopping the stage (process group $pid) $(date -u '+%F %T')"
  rstall=1; kill -TERM -- -$pid 2>/dev/null || kill -TERM $pid; sleep "${OT_GRT_STALL_KILL_WAIT:-20}"; kill -KILL -- -$pid 2>/dev/null
  return 0
}
grt_slack() {   # last slack figures the log carries (hold guard chunks / start, repair_timing tables); never a new STA
  local h s
  h=$(grep -oE 'OT_HOLD_GUARD_GRT (chunk [0-9]+|start): hold ws -?[0-9.]+' "$1" | tail -1 | sed 's/.*hold ws //')
  s=$(grep -oE '(setup|Setup)[^|]*WNS[^0-9-]*-?[0-9.]+' "$1" | tail -1 | grep -oE -- '-?[0-9.]+$')
  printf 'hold_ws_ps=%s setup_wns=%s' "${h:-unmeasured}" "${s:-unmeasured}"; }
# GRT-EARLY (inside-route overflow stop, rule 15:10000,20:1000) and GRT-INCR-CONGESTED (stop on a congested end of the full route) REMOVED 11-14, OWNER: remove conservative limits.
# SUPERSEDED 12-06 by OWNER ("global route continues despite huge overflow - this should be stopped immediately"): see OT_GRT_ABORT above.
gstop_check() {   # $1 = this run's 5_1_grt.tmp.log, $2 = stage pid; observes post-route diagnostic time; never stops GRT
  local Tl=$1 pid=$2 now last
  [ "$(stat -c %Y "$Tl")" -ge "$T0" ] || return 1
  if [ -z "$tpost" ]; then grep -q 'GRT-0303\]' "$Tl" && tpost=$(date +%s) || return 1; fi
  now=$(date +%s); last=$(grep -v '^[[:space:]]*$' "$Tl" | tail -1 | cut -c1-160)
  # WF-1 11-14 (COORD/OWNER: delete the conservative limits; kv3_sys_c b5215b6c8bc0 was killed STRUCTURAL/grt-timecap while converging):
  # the post-route time cap no longer kills GRT.  The line is logged once past OT_GRT_POST_MAX_S (default0: disabled) and the stage goes on.
  if [ -z "${tlogged:-}" ] && [ "$POST_MAX" -gt 0 ] && [ $((now - tpost)) -ge "$POST_MAX" ]; then
    echo "OT_GRT_TIMELOG stage=grt post-route repair over $((now - tpost)) s (log threshold $POST_MAX s, NO CAP: GRT continues) $(grt_slack "$Tl") last='$last' $(date -u '+%F %T')"
    tlogged=1
  fi
  [ -n "$gstop" ] || return 1
  kill -TERM -- -$pid 2>/dev/null || kill -TERM $pid; sleep "${OT_GRT_STALL_KILL_WAIT:-20}"; kill -KILL -- -$pid 2>/dev/null
  return 0
}
# FAILFAST-1 11-11 (COORD, owner fail-fast): stop on PROGRESS, not on silence.  The 2-h hung-job watchdog never fires on a build
# that keeps writing its log: DISK-1111 found six epyc4 GRTs 23-49 h in "extra iterations to remove congestion" (3-15 rounds of
# 30, GRT-0273 Disabled NDR), DRT at pass 27, hold repair that hit the buffer cap and then routed anyway.  Every poll
# /work/failfast_rules.py (kit file, copied by core_flow.stage_grt183; rules and defaults in its docstring) judges THIS run's
# logs and prints one class line: (a) [OT_GRT_NO_PROGRESS REMOVED 11-14, OWNER], (b) OT_DRT_NO_PROGRESS (from iteration 20: > 10000 violations, < 5 % per iteration over the
# last 3), (c) OT_HOLD_STRUCTURAL (buffer cap hit twice, or OT_HOLD_STALL NEEDS_RTL).  The stage stops, rc 21, no re-run; the
# autopilot classifies the line (STRUCTURAL grt-no-progress / drt-no-progress -> wave ROUTING, hold-structural -> wave TIMING).
# Opt out: OT_FAILFAST=0 (env or 'export OT_FAILFAST = 0' in config.mk), or a single rule: OT_FF_DRT / OT_FF_HOLD = 0.
FF=$W/failfast_rules.py
ff_check() {   # sets gstop, prints the class line
  local line
  [ -f "$FF" ] || return 1
  line=$(timeout 120 python3 -I "$FF" judge "$W" "$T0" "$W/run/failfast_state.json" 2>/dev/null | head -n 1)
  [ -n "$line" ] || return 1
  echo "$line"
  case "$line" in OT_GRT_OVERFLOW_ABORT*) gstop=grt_overflow; return 0;; esac     # OVERFLOW-STOP (OWNER 12-06)
  # WF-1 11-14 (OWNER: delete the conservative limits; gunit g2 / bksel m7 were killed with exit 21 mid-repair): a hold-structural line
  # (hold repair over N h / stalled / buffer cap) is only LOGGED now; the stage is never stopped for it.  DRT no-progress still stops.
  case "$line" in OT_DRT_NO_PROGRESS*) gstop=drt_no_progress; return 0;; esac
  # MEM-RECLAIM-2200 (OWNER 11-20): 2 consecutive GRT restarts with < 20 % round-best overflow gain = measured unable to route; stop, no re-run
  case "$line" in OT_GRT_NOCONVERGE*) gstop=noconverge; return 0;; esac
  [ -n "${ff_hold_logged:-}" ] || { echo "OT_HOLD_STRUCTURAL_LOGGED: not a stop (no cap, WF-1 11-14); the stage continues"; ff_hold_logged=1; }
  return 1
}
# DPL-DIAMOND-LIMIT 12-24 (COORD, CLOSURE-SVC-LO / M11-SVC-HI: the diamond legalizer ran 1-4 h on row-less channels and still failed check_placement): a kit
# whose DETAIL_PLACEMENT_ARGS select -use_diamond_legalizer gets a wall-time limit for the whole place-stage detailed placement (3_5_place_dp.tmp.log present).
# Past OT_DPL_DIAMOND_LIMIT_S (default 3600; 0 = off, env or 'export OT_DPL_DIAMOND_LIMIT_S = N' in config.mk) the stage is stopped (process group of THIS run)
# and run ONCE more with DETAIL_PLACEMENT_ARGS = the kit's args without -use_diamond_legalizer (-max_displacement kept), i.e. the default legalizer; whatever
# placement-blockage hooks the kit chains (rowless_block) stay in force.  Marker run/dpl_diamond_timeout.json; no gate, margin or check changes.
DPL_LIM=${OT_DPL_DIAMOND_LIMIT_S:-$(cfg_num OT_DPL_DIAMOND_LIMIT_S 3600)}
dpl_kit_args() { sed -n 's/^[[:space:]]*\(override[[:space:]]\+\)\?export[[:space:]]\+DETAIL_PLACEMENT_ARGS[[:space:]]*[:?]\?=[[:space:]]*\(.*\)$/\2/p' "$W/config.mk" 2>/dev/null | tail -1; }
dpl_kit_override() { grep -Eq '^[[:space:]]*override[[:space:]]+export[[:space:]]+DETAIL_PLACEMENT_ARGS' "$W/config.mk" 2>/dev/null; }   # make: a command-line variable cannot beat 'override'
dpl_fallback_args() { local a; a=$(dpl_kit_args); a=${a//-use_diamond_legalizer/}; printf '%s' "$a" | sed 's/[[:space:]]\+/ /g;s/^ //;s/ $//'; }
dstop=""; dpl_t0=""; dpl_fb=""; gpl_fb=""; RUN_T0=$T0   # dpl_fb / gpl_fb: that guard's fallback is applied in the current run, so the guard is off in it (RESTART-LOOP 12-24)
dpl_check() {   # $1 = stage pid: past the limit inside the diamond 3_5 -> stop the stage, set dstop
  local pid=$1 Dl now
  [ "$DPL_LIM" -gt 0 ] && [ -z "$dpl_fb" ] || return 1
  Dl=$(ls "$W"/run/logs/asap7/*/base/3_5_place_dp.tmp.log 2>/dev/null | head -1)
  [ -n "$Dl" ] && [ "$(stat -c %Y "$Dl")" -ge "$RUN_T0" ] || { dpl_t0=""; return 1; }
  if grep -qF OT_DPL_LEGALIZE "$DP" 2>/dev/null; then      # marked script: count only while a detailed_placement call is open (no marker found: the whole step, as before)
    [ "$(grep -c '^OT_DPL_LEGALIZE begin' "$Dl")" -gt "$(grep -c '^OT_DPL_LEGALIZE end' "$Dl")" ] || { dpl_t0=""; return 1; }
  fi
  case " $(dpl_kit_args) " in *" -use_diamond_legalizer "*) ;; *) return 1;; esac
  if dpl_kit_override; then [ -n "${dpl_ovr_noted:-}" ] || { echo "OT_DPL_DIAMOND_LIMIT off: the kit sets DETAIL_PLACEMENT_ARGS with 'override', a make command-line fallback cannot replace it"; dpl_ovr_noted=1; }; return 1; fi
  now=$(date +%s); [ -n "$dpl_t0" ] || dpl_t0=$now
  [ $((now - dpl_t0)) -ge "$DPL_LIM" ] || return 1
  echo "OT_DPL_DIAMOND_LIMIT 3_5 detailed_placement with -use_diamond_legalizer over $((now - dpl_t0)) s (limit $DPL_LIM s): stopping the stage (process group $pid), restarting with the default legalizer $(date -u '+%F %T')"
  dstop=1; kill -TERM -- -$pid 2>/dev/null || kill -TERM $pid; sleep "${OT_GRT_STALL_KILL_WAIT:-20}"; kill -KILL -- -$pid 2>/dev/null
  return 0
}
# GPL-ROUTABILITY-GUARD 12-24 (COORD, KV-WIDE kv3_pv_v3 G2d: 24 routability resets, overflow 0.78 -> 0.31 again and again, congestion 1.28 -> 1.16, ~7 h lost): in the
# global placement log (3_3_place_gp.tmp.log) every "GPL-0087 Routability end iteration: increase inflation and revert back to snapshot" is a reset; the best weighted routing
# congestion so far is the minimum of the "GPL-0047 ... weighted routing congestion: X" values.  After OT_GPL_RB_MAX resets (default 2; 0 = off; env or 'export OT_GPL_RB_MAX = N' in
# config.mk) with that minimum still >= OT_GPL_RB_CONG (default 1.0) the stage is stopped (process group of THIS run) and run ONCE more with GPL_ROUTABILITY_DRIVEN=0 on the
# make command line; the global placement then goes on without the routability loop.  Marker run/gpl_routability_guard.json.  No gate, margin or check changes.
GPL_RB_MAX=${OT_GPL_RB_MAX:-$(cfg_num OT_GPL_RB_MAX 2)}
GPL_RB_CONG=${OT_GPL_RB_CONG:-1.0}
gstop2=""
gpl_check() {   # $1 = stage pid
  local pid=$1 Gl n minc
  [ "$GPL_RB_MAX" -gt 0 ] && [ -z "$gpl_fb" ] || return 1
  grep -Eq '^export GPL_ROUTABILITY_DRIVEN[[:space:]]*=[[:space:]]*0[[:space:]]*$' "$W/config.mk" 2>/dev/null && return 1
  Gl=$(ls "$W"/run/logs/asap7/*/base/3_3_place_gp.tmp.log 2>/dev/null | head -1)
  [ -n "$Gl" ] && [ "$(stat -c %Y "$Gl")" -ge "$RUN_T0" ] || return 1
  n=$(grep -c 'GPL-0087' "$Gl"); [ "$n" -ge "$GPL_RB_MAX" ] || return 1
  minc=$(sed -n 's/.*GPL-0047.*weighted routing congestion: \([0-9.][0-9.]*\).*/\1/p' "$Gl" | sort -g | head -1)
  [ -n "$minc" ] || return 1
  awk -v m="$minc" -v c="$GPL_RB_CONG" 'BEGIN{exit !(m >= c)}' || return 1
  echo "OT_GPL_RB_GUARD $n routability resets, best weighted routing congestion $minc >= $GPL_RB_CONG: stopping the stage (process group $pid), restarting with GPL_ROUTABILITY_DRIVEN=0 $(date -u '+%F %T')"
  printf '{"resets": %s, "best_congestion": %s, "limit_resets": %s, "limit_congestion": %s, "utc": "%s"}\n' "$n" "$minc" "$GPL_RB_MAX" "$GPL_RB_CONG" "$(date -u +%FT%TZ)" > "$W/run/gpl_routability_guard.json" 2>/dev/null
  gstop2=1; kill -TERM -- -$pid 2>/dev/null || kill -TERM $pid; sleep "${OT_GRT_STALL_KILL_WAIT:-20}"; kill -KILL -- -$pid 2>/dev/null
  return 0
}
watch_run() {
  stall=0; gstop=""; tpost=""; dstop=""; gstop2=""; dpl_t0=""; RUN_T0=$(date +%s)   # per-run T0: a log left by an earlier (stopped) run is stale, not a trigger
  rm -f "$W/run/failfast_state.json" 2>/dev/null
  if stall_off && [ "$POST_MAX" -le 0 ] && [ ! -f "$FF" ] && [ "$RSTALL" -le 0 ] && [ "$RLOG" -le 0 ] && { [ "$DPL_LIM" -le 0 ] || [ -n "$dpl_fb" ]; } && { [ "$GPL_RB_MAX" -le 0 ] || [ -n "$gpl_fb" ]; }; then "$@"; return $?; fi
  if command -v setsid >/dev/null; then setsid "$@" & else "$@" & fi
  local pid=$! Rw Tl age last
  trap 'kill -TERM -- -$pid 2>/dev/null' TERM INT
  while kill -0 $pid 2>/dev/null; do
    local i=0; while [ $i -lt "${OT_GRT_STALL_POLL:-60}" ] && kill -0 $pid 2>/dev/null; do sleep 1; i=$((i + 1)); done   # no added latency
    kill -0 $pid 2>/dev/null || break
    Rw=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1); Tl=$(ls "$W"/run/logs/asap7/*/base/5_1_grt.tmp.log 2>/dev/null | head -1)
    if dpl_check $pid; then break; fi
    if gpl_check $pid; then break; fi
    if ff_check; then kill -TERM -- -$pid 2>/dev/null || kill -TERM $pid; sleep "${OT_GRT_STALL_KILL_WAIT:-20}"; kill -KILL -- -$pid 2>/dev/null; break; fi
    if [ -n "$Tl" ] && gstop_check "$Tl" $pid; then break; fi
    if [ -n "$Tl" ] && repair_check "$Tl" $pid; then break; fi
    stall_off && continue
    [ -n "$Rw" ] && [ -n "$Tl" ] && [ -f "$Rw/5_1_grt.stall_resume.odb" ] && [ ! -f "$Rw/5_1_grt.grt183_recovered.json" ] || continue
    [ "$(stat -c %Y "$Rw/5_1_grt.stall_resume.odb")" -ge "$T0" ] || continue      # a save from this run only
    age=$(( $(date +%s) - $(stat -c %Y "$Tl") )); [ "$age" -ge "${OT_GRT_STALL_S:-5400}" ] || continue
    last=$(grep -v '^[[:space:]]*$' "$Tl" | tail -1)
    case "$last" in "global_route -end_incremental"*) ;; *) continue;; esac
    echo "OT_GRT_STALL 5_1_grt.tmp.log flat ${age} s on '$last': stopping the stage (process group $pid) $(date -u '+%F %T')"
    stall=1; kill -TERM -- -$pid 2>/dev/null || kill -TERM $pid; sleep "${OT_GRT_STALL_KILL_WAIT:-20}"; kill -KILL -- -$pid 2>/dev/null
  done
  wait $pid; local r=$?; trap - TERM INT; return $r
}
pre_clean() { local Rc; Rc=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1); [ -z "$Rc" ] || rm -f "$Rc/5_1_grt.prerepair.odb" "$Rc/5_1_grt.prerepair.shapes"; }
stall_clean() { local Rc; Rc=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1); [ -z "$Rc" ] || rm -f "$Rc/5_1_grt.stall_resume.odb" "$Rc/5_1_grt.stall_resume.shapes"; }
# M9-RECEIPT 12-19 (P9, COORD; review round 2): the make chain's own wrapper records WHICH macro placement the run consumed, so an M10 / M11 exception row that
# cites this run (tools/die_plan/m11_exception.py) is bound to it and not to a file mtime (touch defeated the mtime rule).  Rules, each from a review finding:
#   - written only when a make chain really starts (here, right before the first stage run; a `true` or a print- target writes nothing), never by the cite writer;
#   - FIRST WRITER WINS: an existing receipt is never replaced.  A later invocation that sees a different placement file appends it to `later` (the writer refuses);
#   - `floorplan_present` says whether a floorplan database already existed when the receipt was taken: true = a resume, the placement was consumed by an earlier
#     run that left no receipt, so the receipt proves nothing about consumption (the writer refuses it);
#   - prints one `OT_GRT_RECEIPT written ...` line (run_grt.log shows a receipt was taken for this run).  Report-only: a failure never stops the stage.
case "$*" in *make*)
python3 -I - "$W" "$*" <<'OT_GRT_RECEIPT_PY' || echo "OT_GRT_RECEIPT NOT_WRITTEN (report only)"
import glob, hashlib, json, os, re, sys, time
w, cmd = sys.argv[1], sys.argv[2]
try:
    cfg = open(os.path.join(w, "config.mk"), errors="replace").read()
except OSError:
    sys.exit(0)
mp = re.findall(r"(?m)^\s*(?:override\s+)?(?:export\s+)?MACRO_PLACEMENT_TCL\s*[:?]?=\s*(\S+)\s*$", cfg)
ml = re.findall(r"(?m)^\s*(?:override\s+)?(?:export\s+)?MAX_ROUTING_LAYER\s*[:?]?=\s*(M\d+)\b", cfg)
f = mp[-1] if mp and "$" not in mp[-1] else None
if f and f.startswith("/work/"):
    f = os.path.join(w, f[len("/work/"):])
elif f and not f.startswith("/"):
    f = os.path.join(w, f)
try:
    sha = hashlib.sha256(open(f, "rb").read()).hexdigest() if f else None
except OSError:
    sha = None
now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
path = os.path.join(w, "grt_run_receipt.json")
try:
    rec = json.load(open(path))
    assert rec["schema"] == "opentallas.grt_run_receipt.v2"
except (OSError, ValueError, KeyError, AssertionError):
    rec = None
if rec is None:
    fp = bool(glob.glob(os.path.join(w, "run", "results", "asap7", "*", "base", "2_*.odb")))
    rec = {"schema": "opentallas.grt_run_receipt.v2", "by": "grt183_make.sh", "macro_place_file": os.path.basename(f) if f else None, "macro_place_sha256": sha,
           "max_routing_layer": ml[-1] if ml else None, "written_utc": now, "cmd": cmd[:200], "floorplan_present": fp, "later": []}
    note = "written sha256=%s floorplan_present=%s" % (sha, str(fp).lower())
elif sha != rec.get("macro_place_sha256"):
    rec.setdefault("later", []).append({"written_utc": now, "macro_place_sha256": sha, "cmd": cmd[:200]})
    note = "kept first sha256=%s; placement CHANGED since (now %s)" % (rec.get("macro_place_sha256"), sha)
else:
    sys.exit(0)
tmp = os.path.join(w, ".grt_run_receipt.json.tmp")
open(tmp, "w").write(json.dumps(rec, indent=1) + "\n")
os.replace(tmp, path)
print("OT_GRT_RECEIPT " + note)
OT_GRT_RECEIPT_PY
;; esac
watch_run "$@"; rc=$?
# RESTART-LOOP 12-24 (COORD: #1136 diamond limit + #1138 routability guard merged into ONE loop).  After ANY guard stop the stage is run again with the fallback of every
# guard that has fired so far (no -use_diamond_legalizer; GPL_ROUTABILITY_DRIVEN=0) and the guards that have not fired still watching, at most OT_GUARD_MAX_RESTARTS
# (default 3, env or 'export OT_GUARD_MAX_RESTARTS = N' in config.mk; 0 = no restart) restarts.  The final run's rc is returned; a stop beyond the cap ends the wrapper
# with rc 22 and one OT_GUARD_RESTART_LIMIT line.  A restart first removes the partial 3_5 outputs of the stopped run (dpl_partial_clean: ORFS names 3_5_place_dp.odb, 3_place.odb, 3_place.sdc, read from kit results dirs on epyc7; 3_5_place_dp-failed.odb is the kept failure evidence): 3_3 / 3_4 results stay.
GUARD_MAX=${OT_GUARD_MAX_RESTARTS:-$(cfg_num OT_GUARD_MAX_RESTARTS 3)}
dpl_partial_clean() { local Rc f; Rc=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1); [ -n "$Rc" ] || return 0
  for f in 3_5_place_dp.odb 3_place.odb 3_place.sdc; do rm -f "$Rc/$f"; done; }
nrst=0; DFB=""
while [ -n "$dstop" ] || [ -n "$gstop2" ]; do
  if [ "$nrst" -ge "$GUARD_MAX" ]; then
    echo "OT_GUARD_RESTART_LIMIT a guard stopped the stage again after $nrst restart(s) (OT_GUARD_MAX_RESTARTS $GUARD_MAX): no further re-run, wrapper rc 22 (was $rc) $(date -u '+%F %T')"
    exit 22
  fi
  nrst=$((nrst + 1)); rxa=()
  if [ -n "$dstop" ]; then
    dpl_fb=1; DFB=$(dpl_fallback_args); dpl_partial_clean
    printf '{"limit_s": %s, "fallback_args": "%s", "utc": "%s"}\n' "$DPL_LIM" "$DFB" "$(date -u +%FT%TZ)" > "$W/run/dpl_diamond_timeout.json" 2>/dev/null
    echo "OT_DPL_DIAMOND_FALLBACK restart $nrst/$GUARD_MAX with DETAIL_PLACEMENT_ARGS='$DFB' $(date -u '+%F %T')"
  fi
  if [ -n "$gstop2" ]; then gpl_fb=1; echo "OT_GPL_RB_GUARD restart $nrst/$GUARD_MAX with GPL_ROUTABILITY_DRIVEN=0 $(date -u '+%F %T')"; fi
  [ -z "$dpl_fb" ] || rxa+=("DETAIL_PLACEMENT_ARGS=$DFB")
  [ -z "$gpl_fb" ] || rxa+=("GPL_ROUTABILITY_DRIVEN=0")
  # DPL-LIMIT-SCOPE 12-27: after a diamond-limit stop only detailed placement is repeated (3_1-3_4 of the stopped run stand); a routability stop repeats the place stage
  rcmd=()
  for a in "$@"; do
    if [ -n "$dstop" ] && [ -z "$gstop2" ] && [ "$a" = do-place ] && ls "$W"/run/results/asap7/*/base/3_4_place_resized.odb >/dev/null 2>&1; then rcmd+=(do-3_5_place_dp do-3_place); else rcmd+=("$a"); fi
  done
  watch_run "${rcmd[@]}" "${rxa[@]}"; rc=$?
  echo "OT_GUARD_RESTART $nrst rc $rc $(date -u '+%F %T')"
done
if [ -n "$gstop" ]; then stall_clean; pre_clean; echo "OT_GRT_STOP $gstop: stage rc $rc -> 21 (no re-run)"; exit 21; fi
[ "$rc" != 0 ] || { stall_clean; pre_clean; if [ -f "$W/ot_m12_hold.py" ]; then LT=60; for lf in "$W"/run/results/asap7/*/base/6_final.odb; do [ -f "$lf" ] || continue; LS=$(stat -c %s "$lf" 2>/dev/null) && [ "$LS" -ge 0 ] 2>/dev/null && LT=$((60 + LS / 20000000)); done; [ "$LT" -le 1800 ] || LT=1800; ERRF=$(mktemp "$W/grt_layer_check.err.XXXXXX" 2>/dev/null) || ERRF=/dev/null; timeout "$LT" python3 -I "$W/ot_m12_hold.py" grt-layer "$W" 2>"$ERRF"; lrc=$?; [ "$lrc" = 0 ] || echo "OT_GRT_LAYER_CHECK NOT-RUN: the check ended with rc $lrc$([ "$lrc" = 124 ] && echo " (timeout after ${LT}s: 60 s plus 6_final.odb size at 20 MB/s, capped at 1800 s)") (stderr in $ERRF): the router layer was not compared, no record is written"; else echo "OT_GRT_LAYER_CHECK NOT-RUN: ot_m12_hold.py is not in this kit (generated before the check shipped): the router layer was not compared"; fi; exit 0; }   # GRT-FLOW-FIX 12-17: GRT-0021 vs the effective layer, a flag
# OT_GRT_CLR_GUARD resume (PR-REVIEW 12-23): the leaf-repeat step died with GRT-0228 / EST-0104 / EST-0165 (marker written by clr_guard.tcl) after the global route had
# passed its gate.  ONE fresh process: the disposable global_route.tcl copy loads 5_1_grt.pre_clk_repeat.odb (design + guides saved before the step) instead of
# 4_cts.odb, does not run the global route again (do_global_route skipped; the incremental routes rebuild from the guides in the database) and skips the leaf-repeat
# step.  Success -> 5_1_grt.clr_guard.json {"leaf_repeat": "skipped", original error}, the saved copy is removed; a failure keeps the rc of the fresh process and the marker.
CR=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1)
if [ "$rc" != 0 ] && [ -n "$CR" ] && [ -f "$CR/5_1_grt.clr_guard.pending.json" ] && [ -f "$CR/5_1_grt.pre_clk_repeat.odb" ] && [ ! -f "$CR/5_1_grt.clr_guard.json" ] \
  && [ "${OT_GRT_CLR_GUARD:-1}" != 0 ] && ! grep -Eq '^export OT_GRT_CLR_GUARD[[:space:]]*=[[:space:]]*0[[:space:]]*$' "$W/config.mk" 2>/dev/null; then
  if [ -f "$S" ] && grep -q '^load_design 4_cts\.odb 4_cts\.sdc' "$S" && grep -qF 'if { ![do_global_route $res_aware $use_cugr] } {' "$S" && grep -q 'OT_CLK_LEAF_REPEAT grt' "$S"; then
    CL=$(ls -d "$W"/run/logs/asap7/*/base 2>/dev/null | head -1)
    [ -z "$CL" ] || [ ! -f "$CL/5_1_grt.log" ] || cp -p "$CL/5_1_grt.log" "$CL/5_1_grt.log.clr_attempt1"
    sed -i -e 's|^load_design 4_cts\.odb 4_cts\.sdc|load_design 5_1_grt.pre_clk_repeat.odb 4_cts.sdc|' \
      -e 's|if { !\[do_global_route \$res_aware \$use_cugr\] } {|if { 0 } {   ;# OT_GRT_CLR_GUARD: global route not repeated|' \
      -e 's|^\( *\).*OT_CLK_LEAF_REPEAT grt.*$|\1puts "OT_GRT_CLR_GUARD leaf-repeat step SKIPPED: resumed from 5_1_grt.pre_clk_repeat.odb, no new global route"|' "$S"
    [ ! -f "$KWRS_DONE" ] || sed -i '/^do-grt$/d;/^do-5_1/d' "$KWRS_DONE"
    echo "OT_GRT_CLR_GUARD attempt 1 rc $rc: re-running once in a fresh process from the saved design (leaf-repeat step and global route skipped) $(date -u '+%F %T')"
    "$@"; rc=$?
    echo "OT_GRT_CLR_GUARD attempt 2 rc $rc $(date -u '+%F %T')"
    if [ "$rc" = 0 ] && [ -f "$CR/5_1_grt.odb" ] && [ -f "$CR/route.guide" ]; then
      python3 -I - "$CR" > "$CR/5_1_grt.clr_guard.json" <<'PY'
import hashlib, json, sys
R = sys.argv[1]
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()
pend = json.load(open(R + "/5_1_grt.clr_guard.pending.json"))
print(json.dumps({"schema": "opentallas.grt_clr_guard.v2", "guard": "OT_GRT_CLR_GUARD", "leaf_repeat": "skipped", "error": pend.get("error"),
                  "resumed_from": "5_1_grt.pre_clk_repeat.odb", "resumed_from_sha256": sha(R + "/5_1_grt.pre_clk_repeat.odb"),
                  "global_route_repeated": False, "result_odb_sha256": sha(R + "/5_1_grt.odb"), "continued": True}, indent=1))
PY
      if [ -s "$CR/5_1_grt.clr_guard.json" ]; then
        rm -f "$CR/5_1_grt.clr_guard.pending.json" "$CR/5_1_grt.pre_clk_repeat.odb"
        echo "OT_GRT_CLR_GUARD LEAF REPEAT SKIPPED: stage finished from the saved design (5_1_grt.clr_guard.json)"
      else rm -f "$CR/5_1_grt.clr_guard.json"; fi
    fi
    exit "$rc"
  fi
  echo "OT_GRT_CLR_GUARD resume not possible: global_route.tcl copy does not have the expected load_design / do_global_route / leaf-repeat lines; stage rc $rc"
fi
# OVERFLOW-STOP: the stage ended by itself (a Tcl gate, or GRT-0116) before the watch loop saw it: same class and record, never a re-run
if [ -f "$FF" ]; then
  oline=""
  [ -f "$W/NEXT_ITERATION.json" ] && [ "$(stat -c %Y "$W/NEXT_ITERATION.json")" -ge "$T0" ] && oline=record
  [ -n "$oline" ] || oline=$(timeout 120 python3 -I "$FF" ovf-gate "$W" "$T0" 2>/dev/null | head -n 1)
  if [ -n "$oline" ]; then
    [ "$oline" = record ] || echo "$oline"
    stall_clean; pre_clean; echo "OT_GRT_STOP grt_overflow: stage rc $rc -> 21 (no re-run)"; exit 21
  fi
fi
R=$(ls -d "$W"/run/results/asap7/*/base 2>/dev/null | head -1)
[ -n "$R" ] || exit "$rc"
L=$(ls -d "$W"/run/logs/asap7/*/base 2>/dev/null | head -1)
G=$L/5_1_grt.log
# FLOW-GRT-RESID 11-21 (FABLE-CLOSURE-STRATEGY: 13 scanned kits sat past iteration 10 with <= 500 overflow in small spots, and detailed route usually takes such a
# residual).  The round limit (10 iterations, FLOW-FIX-0100) ended the stage with GRT-0116.  When the last congestion report is <= OT_GRT_RESID_MAX (default 500; 0 or
# 'export OT_GRT_RESID_MAX = 0' = off) and concentrated (failfast_rules.py resid: <= 3 bins or top-3 share >= 60 %), print the OT_GRT_RESID class line and run the stage once
# more in a fresh wrapper with OT_GRT_ALLOW_CONGESTION=1 (the allow-congestion hook above: every global_route and repair keeps it on), so repair and DRT go on.  Marker
# 5_1_grt.resid_allow.json = one such continue per kit; failfast_rules.py then judges a flat DRT of this kit on a short window (DRT_STALL, resid).  A larger or spread
# overflow, or a kit already allowing congestion, keeps the stop it had (no change).
RESID_MAX=${OT_GRT_RESID_MAX:-$(cfg_num OT_GRT_RESID_MAX 500)}
if [ "$RESID_MAX" -gt 0 ] 2>/dev/null && [ -f "$FF" ] && [ ! -f "$R/5_1_grt.resid_allow.json" ] && [ "${OT_GRT_ALLOW_CONGESTION:-0}" != 1 ] \
  && ! grep -Eq 'allow_congestion|OT_GRT_ALLOW_CONGESTION' "$W/config.mk" 2>/dev/null \
  && grep -qs 'GRT-0116' "$G" "$L/5_1_grt.tmp.log" && [ -f "$R/4_cts.odb" ]; then
  rline=$(OT_GRT_RESID_MAX=$RESID_MAX timeout 120 python3 -I "$FF" resid "$W" "$T0" 2>/dev/null | head -n 1)
  if [ -n "$rline" ]; then
    echo "$rline"
    [ ! -f "$G" ] || cp -p "$G" "$G.resid_attempt1"
    printf '{"schema": "opentallas.grt_resid.v1", "by": "grt183_make.sh", "rc_attempt1": %d, "resid_max": %d, "line": "%s"}\n' "$rc" "$RESID_MAX" "$(printf '%s' "$rline" | cut -c1-200 | tr -d '"\\')" > "$R/5_1_grt.resid_allow.json"
    [ ! -f "$KWRS_DONE" ] || sed -i '/^do-grt$/d;/^do-5_1/d' "$KWRS_DONE"
    echo "OT_GRT_RESID attempt 1 rc $rc: re-running once with -allow_congestion $(date -u '+%F %T')"
    exec env OT_GRT_ALLOW_CONGESTION=1 bash "$0" "$@"
  fi
fi
if [ "$rstall" = 1 ] && [ -f "$R/4_cts.odb" ] && [ ! -f "$R/5_1_grt.repair_nostall.json" ]; then
  stall_clean
  [ ! -f "$L/5_1_grt.tmp.log" ] || mv -f "$L/5_1_grt.tmp.log" "$L/5_1_grt.log.repair_attempt1"
  printf '{"schema": "opentallas.grt_repair_nostall.v1", "by": "grt183_make.sh", "rc_attempt1": %d, "flat_s": %d, "attempt1_log": "5_1_grt.log.repair_attempt1"}\n' "$rc" "$RSTALL" > "$R/5_1_grt.repair_nostall.json"
  [ ! -f "$KWRS_DONE" ] || sed -i '/^do-grt$/d;/^do-5_1/d' "$KWRS_DONE"
  # FLOW-GRT-RESID 11-21: resume from the full-route design saved just before the stuck repair (5_1_grt.prerepair.odb of THIS run), not from the CTS result:
  # the same swap as the GRT-STALL resume below (its hook-shape list renamed to stall_strip.shapes); only the stuck step is skipped (marker above).
  if [ -f "$R/5_1_grt.prerepair.odb" ] && [ "$(stat -c %Y "$R/5_1_grt.prerepair.odb")" -ge "$T0" ] && [ ! -f "$R/5_1_grt.grt183_recovered.json" ]; then
    if mv "$R/4_cts.odb" "$R/4_cts.pre_grt183.odb" && mv "$R/5_1_grt.prerepair.odb" "$R/4_cts.odb"; then
      [ ! -f "$R/5_1_grt.prerepair.shapes" ] || mv -f "$R/5_1_grt.prerepair.shapes" "$R/5_1_grt.stall_strip.shapes"
      trap restore EXIT
      echo "OT_GRT_REPAIR_RESUME from the pre-repair full-route design (5_1_grt.prerepair.odb), skipping only the stuck repair_design"
    else restore; fi
  fi
  echo "OT_GRT_REPAIR_NO_PROGRESS attempt 1 rc $rc: re-running once in a fresh process with the post-GRT max-wire repair skipped (continue, not a failure) $(date -u '+%F %T')"
  "$@"; rc=$?
  echo "OT_GRT_REPAIR_NO_PROGRESS attempt 2 rc $rc $(date -u '+%F %T')"
  exit "$rc"
fi
if [ "$stall" = 1 ] && [ -f "$R/5_1_grt.stall_resume.odb" ] && [ -f "$R/4_cts.odb" ] && [ ! -f "$R/5_1_grt.grt183_recovered.json" ]; then
  [ ! -f "$L/5_1_grt.tmp.log" ] || mv -f "$L/5_1_grt.tmp.log" "$L/5_1_grt.log.stall_attempt1"
  python3 -I - "$R" "$L/5_1_grt.log.stall_attempt1" "$rc" > "$R/5_1_grt.grt183_recovered.json" <<'PY'
import hashlib, json, os, sys
R, G, rc = sys.argv[1:]
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()
last = [l.rstrip() for l in open(G, errors="replace") if l.strip()][-1:] if os.path.exists(G) else []
print(json.dumps({"schema": "opentallas.grt183_resume.v1", "kind": "grt_stall", "by": "grt183_make.sh", "rc_attempt1": int(rc),
                  "attempt1_log": "5_1_grt.log.stall_attempt1", "attempt1_lines": last,
                  "cts_odb_sha256": sha(R + "/4_cts.odb"), "resume_odb_sha256": sha(R + "/5_1_grt.stall_resume.odb")}, indent=1))
PY
  mv "$R/4_cts.odb" "$R/4_cts.pre_grt183.odb" && mv "$R/5_1_grt.stall_resume.odb" "$R/4_cts.odb" || { restore; exit "$rc"; }
  [ ! -f "$R/5_1_grt.stall_resume.shapes" ] || mv -f "$R/5_1_grt.stall_resume.shapes" "$R/5_1_grt.stall_strip.shapes"
  trap restore EXIT
  [ ! -f "$KWRS_DONE" ] || sed -i '/^do-grt$/d;/^do-5_1/d' "$KWRS_DONE"
  echo "OT_GRT_STALL_RESUME attempt 1 rc $rc: re-running once in a fresh process from the resized design $(date -u '+%F %T')"
  "$@"; rc=$?
  echo "OT_GRT_STALL_RESUME attempt 2 rc $rc $(date -u '+%F %T')"
  exit "$rc"
fi
stall_clean
if [ -f "$R/5_1_grt.grt183_recovered.json" ] || [ ! -f "$R/5_1_grt.grt183_resume.odb" ] || [ ! -f "$R/4_cts.odb" ] \
  || ! grep -q OT_GRT183_RESUME_SAVED "$G" 2>/dev/null || ! grep -q GRT-0183 "$G"; then exit "$rc"; fi
cp -p "$G" "$G.grt183_attempt1"
python3 -I - "$R" "$G" "$rc" > "$R/5_1_grt.grt183_recovered.json" <<'PY'
import hashlib, json, sys
R, G, rc = sys.argv[1:]
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()
lines = [l.rstrip() for l in open(G, errors="replace") if "GRT-0183" in l or "OT_GRT183_RESUME_SAVED" in l][:6]
print(json.dumps({"schema": "opentallas.grt183_resume.v1", "by": "grt183_make.sh", "rc_attempt1": int(rc),
                  "attempt1_log": "5_1_grt.log.grt183_attempt1", "attempt1_lines": lines,
                  "cts_odb_sha256": sha(R + "/4_cts.odb"), "resume_odb_sha256": sha(R + "/5_1_grt.grt183_resume.odb")}, indent=1))
PY
mv "$R/4_cts.odb" "$R/4_cts.pre_grt183.odb" && mv "$R/5_1_grt.grt183_resume.odb" "$R/4_cts.odb" || { restore; exit "$rc"; }
trap restore EXIT
[ ! -f "$KWRS_DONE" ] || sed -i '/^do-grt$/d;/^do-5_1/d' "$KWRS_DONE"
echo "OT_GRT183_RESUME attempt 1 rc $rc: re-running once in a fresh process from the resized design $(date -u '+%F %T')"
"$@"; rc=$?
echo "OT_GRT183_RESUME attempt 2 rc $rc $(date -u '+%F %T')"
exit "$rc"
