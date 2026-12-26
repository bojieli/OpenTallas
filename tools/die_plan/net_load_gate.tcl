# net_load_gate.tcl: after CTS, no data net that comes from an input port may drive more than 32 loads or 0.3 pF without a buffer tree.  Reads 4_cts.odb, changes nothing.
# Why (S81-LINT / PVSO 12-25): svc_hi pvso_entry t1_rs i_attn_i0_p[0] -> one BUFx2 -> 60 registers, 1.03 pF, 25.9 ns.  tap_reset_split.tcl gives a register that drives async
# resets one copy per clock tap during CTS and hangs every copy on the same D net, so reg_fanout_gate.py (Yosys netlist) cannot see it.
# "From an input": the port's net and what follows it through buffers / inverters.  Every other data net above the limits is a warning.
# Env: ODB, PLIBS, LAYER_PARASITICS_FILE or PLATFORM_DIR, OT_NET_LOADS (32), OT_NET_LOAD_FF (300), OUT (tsv).  Exit 0 clean or warnings, 3 input net above a limit, 1 not checked.
proc nl_over {loads ff max_loads max_ff} { return [expr {$loads > $max_loads || $ff > $max_ff}] }

# cells: dict inst -> {in-net out-net} of every buffer / inverter; starts: nets of the data input ports.  -> dict net -> 1 of the nets that carry an input's value
proc nl_from_inputs {starts next} {
  set got {}; set todo $starts
  while {[llength $todo]} {
    set n [lindex $todo end]; set todo [lrange $todo 0 end-1]
    if {[dict exists $got $n]} continue
    dict set got $n 1
    if {[dict exists $next $n]} {foreach o [dict get $next $n] {lappend todo $o}}
  }
  return $got
}

# capacitances in farad (one per corner side) -> the largest in fF; error when there is none: never a silent 0
proc nl_ff {farads} {
  set v {}
  foreach x $farads { if {![string is double -strict $x] || $x <= 0} {error "NET_LOAD: capacitance '$x'"}; lappend v $x }
  if {![llength $v]} {error "NET_LOAD: no capacitance"}
  return [expr {[lindex [lsort -real $v] end] * 1e15}]
}

proc nl_name {n} { return [string map {\\ {}} $n] }

proc nl_main {} {
  foreach v {ODB PLIBS OUT} { if {![info exists ::env($v)] || $::env($v) eq ""} {error "NET_LOAD: $v missing"} }
  set mx [expr {[info exists ::env(OT_NET_LOADS)] && $::env(OT_NET_LOADS) ne "" ? $::env(OT_NET_LOADS) : 32}]
  set mf [expr {[info exists ::env(OT_NET_LOAD_FF)] && $::env(OT_NET_LOAD_FF) ne "" ? $::env(OT_NET_LOAD_FF) : 300.0}]
  foreach l $::env(PLIBS) { read_liberty $l }
  read_db $::env(ODB)
  if {[info exists ::env(LAYER_PARASITICS_FILE)] && $::env(LAYER_PARASITICS_FILE) ne ""} { source $::env(LAYER_PARASITICS_FILE) } else { source $::env(PLATFORM_DIR)/setRC.tcl }
  estimate_parasitics -placement
  set b [ord::get_db_block]; set u [$b getDbUnitsPerMicron]
  # one step through a buffer or inverter: a standard cell with one signal input and one signal output whose name says so
  set next {}
  foreach i [$b getInsts] {
    set m [[$i getMaster] getName]
    if {![regexp {^(BUF|HB|INV|CKINV)} $m]} continue
    set in {}; set o {}
    foreach t [$i getITerms] {
      if {[$t getSigType] ni {SIGNAL CLOCK} || [$t getNet] eq "NULL"} continue
      if {[$t isOutputSignal]} {lappend o [[$t getNet] getName]} elseif {[$t isInputSignal]} {lappend in [[$t getNet] getName]}
    }
    if {[llength $in] == 1 && [llength $o] == 1} {dict lappend next [lindex $in 0] [lindex $o 0]}
  }
  set starts {}
  foreach t [$b getBTerms] {
    if {[$t getIoType] eq "INPUT" && [$t getSigType] eq "SIGNAL" && [$t getNet] ne "NULL" && [[$t getNet] getSigType] ne "CLOCK"} {lappend starts [[$t getNet] getName]}
  }
  set from [nl_from_inputs $starts $next]
  set seen 0; set cand {}
  foreach n [$b getNets] {
    if {[$n getSigType] ne "SIGNAL"} continue
    incr seen
    set loads 0; set drv ""
    foreach t [$n getITerms] { if {[$t isOutputSignal]} {set drv "[[$t getInst] getName]/[[[$t getInst] getMaster] getName]"} elseif {[$t isInputSignal]} {incr loads} }
    foreach t [$n getBTerms] { if {[$t getIoType] eq "OUTPUT"} {incr loads} else {set drv "port [$t getName]"} }
    set bb [$n getTermBBox]
    # 0.3 pF needs at least ~1 mm of wire or many pins: a smaller net cannot reach a limit and is not asked for
    if {$loads <= 8 && ([$bb dx] + [$bb dy]) / double($u) < 500} continue
    dict set cand [nl_name [$n getName]] [list $loads $drv [dict exists $from [$n getName]]]
  }
  if {!$seen || ![llength $starts]} {error "NET_LOAD: no data nets or no input ports read"}
  set f [open $::env(OUT) w]; puts $f "class\tloads\tff\tnet\tdriver"
  set nbad 0; set nwarn 0; set got 0; set scene [sta::cmd_scene]
  foreach n [get_nets *] {
    set name [nl_name [get_full_name $n]]
    if {![dict exists $cand $name]} continue
    incr got
    lassign [dict get $cand $name] loads drv in
    set ff [nl_ff [list [$n capacitance $scene max]]]
    if {![nl_over $loads $ff $mx $mf]} continue
    if {$in} {incr nbad} else {incr nwarn}
    puts $f "[expr {$in ? {INPUT} : {INNER}}]\t$loads\t[format %.1f $ff]\t$name\t$drv"
  }
  close $f
  if {$got != [dict size $cand]} {error "NET_LOAD: [expr {[dict size $cand] - $got}] of [dict size $cand] large nets not found in the timing view"}
  puts "OT_NET_LOAD [expr {$nbad ? {FAIL} : {PASS}}] input nets over $mx loads or $mf fF: $nbad; other data nets over it (warning): $nwarn; data nets $seen"
  return $nbad
}
if {![info exists ::env(OT_NET_LOAD_LIB_ONLY)]} {
  if {[catch {nl_main} r]} {puts "OT_NET_LOAD NOT_CHECKED $r"; exit 1}
  exit [expr {$r ? 3 : 0}]
}
