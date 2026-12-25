# TOOL-LECGUIDE 2026-11-29 (OWNER via COORD: "the synthesis-side merge emitter, our equivalent of SVF"): the synthesis
# step records the register transformations it makes -- register merges, constant registers, renames -- as LEC guidance
# records, the way Design Compiler writes an SVF (guide_reg_merging / guide_reg_constant) for Formality.
# Sourced by ot_keep_regs.tcl (SYNTH_CANONICALIZE_TCL) at its end, after every keep / fsm_encoding decision, so the
# record sees the same kept registers synth will see.
#
# Method: on a COPY of the design (design -push-copy ... design -pop: the canonical RTLIL synth reads is unchanged,
# byte for byte), mark every register output wire, flatten, run yosys's own register optimisation (opt -full: opt_merge,
# opt_dff constant folding, opt_clean), map the registers per bit and merge again (the fine-level opt_merge that folds
# replicated bits of one vector), name each surviving flop after its output wire (rename -wire, as synth.tcl does), and
# write the marked wires + flops as JSON.  ot_lec_synth_guidance.py turns that into records:
#   merge     register bits sharing one surviving flop (keep = the bit the flop is named after),
#   constant  register bits tied to 0/1,
#   rename    a flop named after a non-register wire (an output port alias) -> the register bit it implements.
# Output: $RESULTS_DIR/lec_guidance_synth.jsonl next to 1_2_yosys.v (lec.py reads it with the netlist).  lec.py treats
# step "synth" records as synthesis predictions checked against the netlist it compares: a record the netlist does not
# bear out (the flop is still there, or the name is on neither side) is not applied; every applied record is proved by
# the induction like any other guidance.
# Never fails synthesis: any error leaves no record file (logged).  OT_LEC_SYNTH_GUIDANCE=0 turns it off.
proc ot_lsg_emit {json} {
  # the canonicalize hook runs before synth_canonicalize.tcl drops unused modules: drop them here (in the copy), or
  # flatten + opt would work through every module of the sources (hd_mesh: 172 s instead of 13 s)
  if {[info exists ::env(DESIGN_NAME)] && $::env(DESIGN_NAME) ne ""} {
    yosys hierarchy -top $::env(DESIGN_NAME)
  }
  yosys select -set ot_lsg_ffc {*}{t:$*dff* t:$*ff*  %u}
  yosys select -set ot_lsg_q {*}{@ot_lsg_ffc %x:+[Q] w:* %i}
  yosys setattr -set ot_lsg_reg 1 {*}{@ot_lsg_q}
  yosys select -clear
  yosys flatten -noscopeinfo
  yosys opt_expr
  yosys opt_clean
  yosys opt -full
  yosys techmap {*}{t:$*dff* t:$*ff* %u}
  yosys opt -fast -full
  yosys opt_clean
  yosys rename -wire {*}{t:$_*FF* t:$_*DFF* %u}
  # only the flops and the wires matter: drop the logic before writing (smaller JSON, same wire bit numbering)
  yosys select -set ot_lsg_logic {*}{c:* t:$_*FF* t:$_*DFF* %u %d}
  yosys delete {*}{@ot_lsg_logic}
  yosys select -clear
  yosys write_json $json
}

# LSG-BG 2026-12-24 (kv_leaf__t2: 22,090 s of the 22,127 s canonicalize step were this emitter): the emitter no longer
# runs inside canonicalize.  ot_synth_canon.tcl starts it as a detached yosys process on the written canonical RTLIL at the
# start of synthesis and joins it after the netlist is canonicalised (ot_lec_synth_guidance_bg.tcl); synthesis itself
# is untouched, so 1_2_yosys.v is byte-identical with and without it.  Modes (this file):
#   OT_LSG_CHILD=1            the detached process: design = canonical RTLIL, write json + jsonl, then the done marker
#   OT_LSG_INLINE=1           old behaviour: run on a copy at the end of the canonicalize hook
#   OT_LSG_INLINE unset and ot_lec_synth_guidance_bg.tcl installed beside this file (gen_phys kits, whose SYNTH_SCRIPT is
#   ot_synth_canon.tcl): hook does nothing, ot_synth_canon.tcl does the work.  Kits that do not install the launcher (the
#   hbm / legacy / qc / head generators) keep the inline form.
proc ot_lsg_run {json out} {
  set py [file join [file dirname [file normalize [info script]]] ot_lec_synth_guidance.py]
  set t0 [clock milliseconds]
  set err [catch {ot_lsg_emit $json} msg]
  if {!$err} {
    set exe [expr {[info exists ::env(PYTHON_EXE)] && $::env(PYTHON_EXE) ne "" ? $::env(PYTHON_EXE) : "python3"}]
    set top [expr {[info exists ::env(DESIGN_NAME)] ? $::env(DESIGN_NAME) : ""}]
    set err [catch {exec $exe -I $py $json $out --top $top} msg]
  }
  file delete -force $json
  if {$err} {
    file delete -force $out $out.tmp
    set msg "OT_LEC_SYNTH_GUIDANCE: no records written ([string range $msg 0 400])"
  } else {
    set msg "OT_LEC_SYNTH_GUIDANCE: $msg ([expr {([clock milliseconds] - $t0) / 1000.0}] s)"
  }
  puts $msg
  return [list $err $msg]
}

if {(![info exists ::env(OT_LEC_SYNTH_GUIDANCE)] || $::env(OT_LEC_SYNTH_GUIDANCE) ne "0") &&
    [info exists ::env(RESULTS_DIR)] && [file isdirectory $::env(RESULTS_DIR)]} {
  set ot_lsg_json [file join $::env(RESULTS_DIR) ot_lec_synth_regmap.json]
  set ot_lsg_out [file join $::env(RESULTS_DIR) lec_guidance_synth.jsonl]
  if {[info exists ::env(OT_LSG_CHILD)] && $::env(OT_LSG_CHILD) eq "1"} {
    set ot_lsg_done [file join $::env(RESULTS_DIR) ot_lec_synth_guidance.done]
    file delete -force $ot_lsg_done
    set ot_lsg_r [catch {
      # the snapshot the canonicalize hook wrote (the design exactly as the inline emitter saw it, before the flow's
      # opt_clean -purge), else the canonical RTLIL
      set ot_lsg_in [file join $::env(RESULTS_DIR) ot_lsg_input.rtlil]
      if {![file isfile $ot_lsg_in]} { set ot_lsg_in [file join $::env(RESULTS_DIR) 1_1_yosys_canonicalize.rtlil] }
      yosys read_rtlil $ot_lsg_in
      ot_lsg_run $ot_lsg_json $ot_lsg_out
    } ot_lsg_res]
    if {$ot_lsg_r} { file delete -force $ot_lsg_out $ot_lsg_out.tmp; set ot_lsg_res [list 1 "OT_LEC_SYNTH_GUIDANCE: failed ([string range $ot_lsg_res 0 400])"] }
    set fh [open $ot_lsg_done w]; puts $fh [lindex $ot_lsg_res 1]; close $fh
  } elseif {([info exists ::env(OT_LSG_INLINE)] && $::env(OT_LSG_INLINE) eq "1") ||
            ![file isfile [file join [file dirname [file normalize [info script]]] ot_lec_synth_guidance_bg.tcl]]} {
    file delete -force $ot_lsg_out
    yosys design -push-copy
    ot_lsg_run $ot_lsg_json $ot_lsg_out
    yosys design -pop
  } else {
    # launcher installed: only snapshot the design here (seconds); ot_synth_canon.tcl runs the emitter beside synthesis
    file delete -force $ot_lsg_out [file join $::env(RESULTS_DIR) ot_lsg_input.rtlil]
    if {[catch {yosys write_rtlil [file join $::env(RESULTS_DIR) ot_lsg_input.rtlil]} ot_lsg_msg]} {
      puts "OT_LEC_SYNTH_GUIDANCE: snapshot not written ($ot_lsg_msg); the canonical RTLIL is used instead"
    }
  }
}
# a file left by an earlier run never survives a run that does not write one (GUIDANCE=0, missing inputs, ...)
if {![info exists ::env(OT_LSG_CHILD)] && [info exists ::env(RESULTS_DIR)] && [file isdirectory $::env(RESULTS_DIR)] &&
    [info exists ::env(OT_LEC_SYNTH_GUIDANCE)] && $::env(OT_LEC_SYNTH_GUIDANCE) eq "0"} {
  file delete -force [file join $::env(RESULTS_DIR) lec_guidance_synth.jsonl] [file join $::env(RESULTS_DIR) lec_guidance_synth.jsonl.tmp]
}
