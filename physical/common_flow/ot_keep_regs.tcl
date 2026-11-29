# FLOW-FIX-0410 2026-10-09: replicated registers survive synthesis.  ORFS SYNTH_CANONICALIZE_TCL hook (sourced by
# scripts/synth_canonicalize.tcl right after `hierarchy -check -top`, before the canonical RTLIL is written).
#
# A register declared (* keep *) / (* keep = 1 *) / (* keep = "true" *) puts the attribute on the WIRE only.  The flip-flop
# cell that drives it carries no keep, so the opt_merge inside `synth` folds identical copies into one flop and the kept
# wires all hang off it: the "replicated fanout" a block was designed with is a single high-fanout flop again.
# Measured with the ORFS yosys 0.68 (`make synth`): ot_sc_pfifo with plain keep copies 22 -> 9 control flops (16 copies
# -> 4); a kept array reg [3:0] cp[0:3] + c2[0:1][0:1] 32 -> 6 flops; ot_gpu_router_topk_f v_r/vf_r/f_r (16 identical bits
# each) 1 flop each.  With this hook: 16/16 copies, 32/32, 16/16 per vector (+45 flops).
#
# Fix: elaborate processes (`proc`; synth runs it again as a no-op) and set keep on every flip-flop / latch cell that
# drives a keep wire.  opt_merge / opt_dff leave keep cells alone, so every declared copy stays a flop.  Function is
# unchanged (identical copies of the same register); only the folding is undone.  keep_hierarchy leaf modules
# (ot_sc_rep_ff, ot_qwen_lrst_ff, ...) were the RTL-side workaround and remain valid.  Opt out: OT_KEEP_REGS=0 in the
# route environment (run_abi3_physical.py / hbm_accel_smh_physical.py then omit SYNTH_CANONICALIZE_TCL).
if {([info exists ::env(OT_PIN_REGS)] && $::env(OT_PIN_REGS) eq "1") || ([info exists ::env(OT_RST_LAND)] && $::env(OT_RST_LAND) eq "1")} {
  source [file join [file dirname [file normalize [info script]]] ot_pin_regs.tcl]
}
# OT_FSM_NONE_WIRES (ROOT-FSMCDC 2026-10-18, tools/ref_tile/cdc_fsm_guard.py): wire base names of the registers a reviewed
# CDC lint tagged; fsm_encoding "none" keeps yosys fsm from re-encoding them into auto-named flops (u_wb.req_lane ->
# 80 _NNN_ flops, lanes/HBM-WBK.md), so the CDC SDC finds them by their RTL names.  Plain, mem2reg element
# (B[i]) and generate-scoped (blk.B) wires in every module; function unchanged.
if {[info exists ::env(OT_FSM_NONE_WIRES)] && [string trim $::env(OT_FSM_NONE_WIRES)] ne ""} {
  set ot_fn_pats {}
  foreach b $::env(OT_FSM_NONE_WIRES) {
    if {![regexp {^[A-Za-z_][A-Za-z0-9_]*$} $b]} { error "OT_FSM_NONE_WIRES: not a wire base name: $b" }
    lappend ot_fn_pats "w:$b" "w:$b\[\[\]*" "w:*.$b" "w:*.$b\[\[\]*"
  }
  yosys select -set ot_fn {*}$ot_fn_pats
  yosys setattr -set fsm_encoding {"none"} @ot_fn
  puts "OT_FSM_NONE: fsm_encoding none on wires named [join $::env(OT_FSM_NONE_WIRES) {, }]"
}
# OT_KEEP_WIRES (HBM-CORES-R9 2026-10-27): wire base names whose driving registers are kept like a (* keep *) register, set
# from the kit (no RTL edit).  Trigger: ctlx k2 LEC NOT EQUIVALENT 48/27696 -- u_ctl.lane_en[4g..4g+3] share D and enable
# (lane_en[l] <= (l/8 < c_p) && (l%8 < fmt width) on start_bd), opt_merge folded 64 flops into 16, and merged copies of a
# never-reset register are not provable from the free power-up state.  Plain, element and generate-scoped wires in every
# module (paramod-renamed modules included: the selection is by wire name, not module name); function unchanged.
if {[info exists ::env(OT_KEEP_WIRES)] && [string trim $::env(OT_KEEP_WIRES)] ne ""} {
  set ot_kwn_pats {}
  foreach b $::env(OT_KEEP_WIRES) {
    # MERGE-CENSUS 11-15: `Module:wire` scopes the keep to that module and its $paramod-renamed variants (generator
    # replica_keep.py: a register named q / r / wdata elsewhere is untouched); a bare name keeps its old meaning.
    if {[regexp {^([A-Za-z_][A-Za-z0-9_]*):([A-Za-z_][A-Za-z0-9_]*)$} $b -> ot_kwn_m ot_kwn_w]} {
      foreach ot_kwn_mp [list $ot_kwn_m "\$paramod*?${ot_kwn_m}" "\$paramod*?${ot_kwn_m}?*"] {
        # generate-scoped registers (ot_hdc_w11_cut g_r.r) carry the block prefix in the wire name: `*.wire` too
        lappend ot_kwn_pats "$ot_kwn_mp/w:$ot_kwn_w" "$ot_kwn_mp/w:$ot_kwn_w\[\[\]*" "$ot_kwn_mp/w:*.$ot_kwn_w" "$ot_kwn_mp/w:*.$ot_kwn_w\[\[\]*"
      }
      continue
    }
    if {![regexp {^[A-Za-z_][A-Za-z0-9_]*$} $b]} { error "OT_KEEP_WIRES: not a wire base name: $b" }
    lappend ot_kwn_pats "w:$b" "w:$b\[\[\]*" "w:*.$b" "w:*.$b\[\[\]*"
  }
  yosys select -set ot_kwn {*}$ot_kwn_pats
  yosys setattr -set keep 1 @ot_kwn
  puts "OT_KEEP_WIRES: keep on wires named [join $::env(OT_KEEP_WIRES) {, }]"
}
# FLOW-OPS-1300 item 6 (COORD 11-21: QC coll_core async_reg reset_pipe merged into 1 flop on 719 pins): a register
# declared (* async_reg *) is a synchroniser stage and is never merged -- keep on its wires (driving FFs follow below).
# Function unchanged; OT_ASYNC_REG_KEEP=0 turns it off.
if {![info exists ::env(OT_ASYNC_REG_KEEP)] || $::env(OT_ASYNC_REG_KEEP) ne "0"} {
  yosys select -set ot_ark {*}{w:* a:async_reg %i}
  set ot_ark_s [string trim [yosys tee -q -s result.string select -list {*}{@ot_ark}]]
  if {$ot_ark_s ne ""} {
    yosys setattr -set keep 1 {*}{@ot_ark}
    puts "OT_ASYNC_REG_KEEP: keep on [llength [split $ot_ark_s "\n"]] async_reg wires"
  }
}
# HBM-OWN/SVG 2026-10-21: OpenROAD 26Q3 link_design reads the Verilog dont_touch attribute as an integer (std::stoi)
# and aborts on a string value: RTL (* dont_touch = "true" *) (1195 sites in rtl/) -> mapped `(* dont_touch = "true" *)`
# -> "Error: synth_odb.tcl, 4 stoi" before floorplan (hdie_svg_rel8e/f 4a581f01c, packet 91e933ca3; stripping only
# that attribute links, as 32'd1 it links with 5718 dont_touch insts).  Normalise the boolean spellings to the
# integer form the other 37k RTL sites already use (dont_touch = 1); the declared intent is unchanged.
foreach {ot_dt_v ot_dt_i} {true 1 TRUE 1 yes 1 false 0 FALSE 0 no 0} {
  yosys setattr -set dont_touch $ot_dt_i a:dont_touch=$ot_dt_v
  yosys setattr -mod -set dont_touch $ot_dt_i A:dont_touch=$ot_dt_v
}
yosys proc
# OT_KEEP_MODULES (TOOL-REGDUP Y1, FABLE-TOOLING-R2 3.3): DECLARED duplicate modules, from the plan (gen_phys: plan
# keep_duplicate_modules, die level and per type) plus the env.  Every register of such a module (and of its $paramod
# variants) keeps its own flip-flops: keep goes on each register output wire, so the ot_kw / ot_kc pass below maps the
# cells per bit and marks them, and opt_merge never folds one copy into another (KV hg banks, qkh_head_tstage ti_b).
# Unlike OT_KEEP_WIRES it needs no register names: a bank added to the module later is kept too.  Function unchanged.
if {[info exists ::env(OT_KEEP_MODULES)] && [string trim $::env(OT_KEEP_MODULES)] ne ""} {
  set ot_km_pats {}
  foreach m $::env(OT_KEEP_MODULES) {
    if {![regexp {^[A-Za-z_][A-Za-z0-9_]*$} $m]} { error "OT_KEEP_MODULES: not a module name: $m" }
    foreach mp [list $m "\$paramod*?${m}" "\$paramod*?${m}?*"] { lappend ot_km_pats "$mp/t:\$*dff*" "$mp/t:\$*dlatch*" }
  }
  yosys select -set ot_kmc {*}$ot_km_pats
  yosys select -set ot_kmw {*}{@ot_kmc %x:+[Q] w:* %i}
  set ot_km_s [string trim [yosys tee -q -s result.string select -list {*}{@ot_kmw}]]
  if {$ot_km_s ne ""} { yosys setattr -set keep 1 {*}{@ot_kmw} }
  puts "OT_KEEP_MODULES: keep on [expr {$ot_km_s eq "" ? 0 : [llength [split $ot_km_s "\n"]]}] register wires of [join $::env(OT_KEEP_MODULES) {, }]"
  yosys select -clear
}
# KIT-TRIAGE-1/LEC d247e85de53 hook, opt-in here (DIE-KV-67/HR 11-04): OT_FSM_KEEP=1 keeps FSM state registers in their RTL
# encoding.  Yosys `fsm` (inside synth) re-encodes every detected state register (qkd_hr_core_prompt: 23 registers, among
# them st_h_arvalid.state 2 -> 3 bits; lec.py NOT EQUIVALENT, 74 differ) so the netlist has no name or bit correspondence.
# fsm_encoding "none" on every register output wire without its own fsm_encoding, so fsm_detect skips it; function
# unchanged, an RTL fsm_encoding still wins.  Unset = this hook does nothing, other kits unchanged.
if {[info exists ::env(OT_FSM_KEEP)] && $::env(OT_FSM_KEEP) eq "1"} {
  yosys select -set ot_fsmk {*}{t:$*dff* t:$*dlatch* %u %x:+[Q] w:* %i a:fsm_encoding %d}
  set ot_fsmk_s [string trim [yosys tee -q -s result.string select -list {*}{@ot_fsmk}]]
  yosys setattr -set fsm_encoding {"none"} {*}{@ot_fsmk}
  puts "OT_FSM_KEEP: fsm_encoding none on [expr {$ot_fsmk_s eq "" ? 0 : [llength [split $ot_fsmk_s "\n"]]}] register wires"
}
yosys select -set ot_kw {*}{w:* a:keep %i}
yosys select -set ot_kc {*}{@ot_kw %ci1 t:$*dff* t:$*dlatch* %u %i}
# a vector register is ONE multi-bit cell; techmap later splits it into per-bit cells WITHOUT the keep attribute and the
# fine opt_merge folds identical bits (ot_gpu_router_topk_f: v_r <= {P{in_valid}} 16 bits -> 1 flop even with keep on
# the vector cell).  Map the kept cells to per-bit gate-level flip-flops first (techmap of the selection only; splitcells
# is not enough: it splits by output use, and a vector used whole stays one cell), then mark every bit cell.
# OT_KEEP_PIN_REGS=1 (el1014-root-recipe2, ref_tile kit recipe 2): also keep every register of the TOP module that drives a
# top output port directly or through inverters / buffers.  Distinct RTL pin registers with equal D (Qwen cache R2: f_addr
# bits equal across lane groups) were folded by opt_merge into one flop driving up to 7 pins, which cannot sit at any
# one of them (123 TT launches > 220 ps).  Kept, each stays its own flop and io_flop_at_pins.tcl anchors it at its pin.
# Registers inside submodules and RTL-shared registers (one reg on two ports) are split after synthesis by
# physical/common_flow/pin_reg_split.tcl (PRE_GLOBAL_PLACE).  Unset / 0 = the hook above, unchanged.
set ot_kr_pin [expr {[info exists ::env(OT_KEEP_PIN_REGS)] && $::env(OT_KEEP_PIN_REGS) eq "1" && [info exists ::env(DESIGN_NAME)]}]
if {$ot_kr_pin} {
  yosys opt_clean
  yosys select -set ot_kpo [format {%s/o:*} $::env(DESIGN_NAME)]
  yosys select -set ot_kpc {*}{@ot_kpo %ci5:+$not,$pos,$buf,$_NOT_,$_BUF_[A,Y] %ci1 t:$*dff* t:$_*DFF* %u %i}
  yosys select -set ot_kc {*}{@ot_kc @ot_kpc %u}
}
yosys techmap {*}{@ot_kc}
yosys select -set ot_kc {*}{@ot_kw %ci1 t:$*dff* t:$*dlatch* t:$_*DFF* t:$_*LATCH* %u %u %u %i}
if {$ot_kr_pin} {
  # re-derive after the techmap (the vector cells above are now per-bit $_DFF_* cells)
  yosys select -set ot_kpc {*}{@ot_kpo %ci5:+$not,$pos,$buf,$_NOT_,$_BUF_[A,Y] %ci1 t:$*dff* t:$_*DFF* %u %i}
  set ot_kp_s [string trim [yosys tee -q -s result.string select -list {*}{@ot_kpc}]]
  set ot_kp_n [expr {$ot_kp_s eq "" ? 0 : [llength [split $ot_kp_s "\n"]]}]
  yosys select -set ot_kc {*}{@ot_kc @ot_kpc %u}
  puts "OT_KEEP_PIN_REGS: $ot_kp_n top-level pin register cells kept"
}
yosys setattr -set keep 1 {*}{@ot_kc}
set ot_kr_n [llength [split [string trim [yosys tee -q -s result.string select -list {*}{@ot_kc}]] "\n"]]
puts "OT_KEEP_REGS: keep set on $ot_kr_n register cells driving keep wires"
yosys select -clear
# KV-RELAYGEN 2026-10-19: regional reset relay copies (<= OT_RST_COPIES_MAX loads each; physical/common_flow/ot_rst_copies.tcl).
# Unset / empty / 0 = nothing below runs (every other kit unchanged).
if {[info exists ::env(OT_RST_COPIES_MAX)] && [string is integer -strict $::env(OT_RST_COPIES_MAX)] && $::env(OT_RST_COPIES_MAX) > 0} {
  source [file join [file dirname [file normalize [info script]]] ot_rst_copies.tcl]
}
# DIE-S81-26 2026-10-29 (COORD 10:41 ruling (a) + 11:0x follow-up): declared clock-landing rings are flip-flops by design.
# ot_dp_clk_landing (keep_hierarchy) holds an ot_meso_ring whose DEPTH x W data slots Yosys infers as one memory; S81
# stations carry 4 x 1105-bit rings, which the ORFS SYNTH_MEMORY_MAX_BITS check (4096) stopped.  OT_LANDING_FF=1 (gen
# phys sets it only when the kit RTL defines ot_dp_clk_landing) inlines the ring into each landing module and maps ONLY
# those memories to flip-flops here, before synth's memory check.  The limit itself is unchanged, so any other inferred
# memory above it in the same kit still FAILs.  Function unchanged (memory_map is what synth does to every small memory).
if {[info exists ::env(OT_LANDING_FF)] && $::env(OT_LANDING_FF) eq "1"} {
  yosys select -set ot_lf {*}{*ot_dp_clk_landing*}
  set ot_lf_s [string trim [yosys tee -q -s result.string select -list {*}{@ot_lf}]]
  yosys flatten {*}{@ot_lf}
  yosys memory -nomap {*}{@ot_lf}
  yosys memory_map {*}{@ot_lf}
  yosys select -clear
  set ot_lf_n 0
  foreach l [split $ot_lf_s "\n"] { if {[string trim $l] ne "" && [string first "/" $l] < 0} { incr ot_lf_n } }
  puts "OT_LANDING_FF: landing-ring memories mapped to flip-flops in $ot_lf_n landing module(s)"
}
# TOOL-LECGUIDE 2026-11-29 (OWNER via COORD): the synthesis-side LEC guidance emitter (the SVF equivalent: register merges,
# constant registers, renames -> $RESULTS_DIR/lec_guidance_synth.jsonl for lec.py).  It works on a copy of the design, so
# the canonical RTLIL is unchanged except the yosys autoidx counter line.  Runs only where the kit installed it beside
# this hook (gen_phys KEEP_REGS_HOOK); OT_LEC_SYNTH_GUIDANCE=0 turns it off.
set ot_lsg_tcl [file join [file dirname [file normalize [info script]]] ot_lec_synth_guidance.tcl]
if {[file isfile $ot_lsg_tcl]} {
  source $ot_lsg_tcl
}
