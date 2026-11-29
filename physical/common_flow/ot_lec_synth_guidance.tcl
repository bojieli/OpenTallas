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

if {(![info exists ::env(OT_LEC_SYNTH_GUIDANCE)] || $::env(OT_LEC_SYNTH_GUIDANCE) ne "0") &&
    [info exists ::env(RESULTS_DIR)] && [file isdirectory $::env(RESULTS_DIR)]} {
  set ot_lsg_json [file join $::env(RESULTS_DIR) ot_lec_synth_regmap.json]
  set ot_lsg_out [file join $::env(RESULTS_DIR) lec_guidance_synth.jsonl]
  set ot_lsg_py [file join [file dirname [file normalize [info script]]] ot_lec_synth_guidance.py]
  file delete -force $ot_lsg_out
  set ot_lsg_t0 [clock milliseconds]
  yosys design -push-copy
  set ot_lsg_err [catch {ot_lsg_emit $ot_lsg_json} ot_lsg_msg]
  yosys design -pop
  if {!$ot_lsg_err} {
    set ot_lsg_py_exe [expr {[info exists ::env(PYTHON_EXE)] ? $::env(PYTHON_EXE) : "python3"}]
    set ot_lsg_top [expr {[info exists ::env(DESIGN_NAME)] ? $::env(DESIGN_NAME) : ""}]
    set ot_lsg_err [catch {exec $ot_lsg_py_exe -I $ot_lsg_py $ot_lsg_json $ot_lsg_out --top $ot_lsg_top} ot_lsg_msg]
  }
  file delete -force $ot_lsg_json
  if {$ot_lsg_err} {
    file delete -force $ot_lsg_out
    puts "OT_LEC_SYNTH_GUIDANCE: no records written ([string range $ot_lsg_msg 0 400])"
  } else {
    puts "OT_LEC_SYNTH_GUIDANCE: $ot_lsg_msg ([expr {([clock milliseconds] - $ot_lsg_t0) / 1000.0}] s)"
  }
}
