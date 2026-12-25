# fclk_out_measure.tcl (FCLK-OUT-GUARD 12-25): data minus forwarded clock at every fclk_out_* output, one library corner per process (two corners in one
# session mix a bc launch with a tc generated clock, see sender_margin_probe.tcl).  Measures only; fclk_out_guard.py compares, the same way for the
# clock-step database (FOG_RC=placement) and a routed one (FOG_RC=extract: OpenRCX on the database's own wires; FOG_RC=spef with FOG_SPEF).
# Arrivals are raw, in ps from the clk source edge, rising clock edge only; no uncertainty, no CPPR.
#   data and clock from the SAME tap port share one arrival:  TT latest data - latest clock,   FF earliest data - earliest clock
#   from DIFFERENT taps both arrival windows count:            TT latest data - earliest clock, FF earliest data - latest clock
# env: ODB SDC LIBS FOG_CORNER (tt|ff) FOG_OUT [FOG_CORE_TAPS_FF] [FOG_RC] [FOG_SPEF] [LAYER_PARASITICS_FILE] PLATFORM_DIR
set fog_dir [file dirname [file normalize [info script]]]
proc fog_env {n {d ""}} { if {[info exists ::env($n)] && $::env($n) ne ""} { return $::env($n) }; return $d }

# ---- pure (tclsh-testable) ----
proc fog_value {corner same dlate dearly flate fearly} {
  # -> {latest-data minus clock   earliest-data minus clock}, "" for what has no arrival
  set hi ""; set lo ""
  if {$dlate ne "" && $flate ne ""} { set hi [expr {$dlate - ($same ? $flate : $fearly)}] }
  if {$dearly ne "" && $fearly ne ""} { set lo [expr {$dearly - ($same ? $fearly : $flate)}] }
  return [list $hi $lo]
}
proc fog_data_names {x} {
  # output ports that travel with fclk_out_<x>: the bus, the start pulse, and for cland_up its two status bits
  if {$x eq "cland_up"} { return {cland_up_ready cland_up_fault} }
  return [list $x cland_fstart_out_$x]
}
proc fog_worst {w v bit mode} {
  # w = {value bit}; mode hi keeps the largest, lo the smallest
  if {$v eq ""} { return $w }
  if {![llength $w] || ($mode eq "hi" ? $v > [lindex $w 0] : $v < [lindex $w 0])} { return [list $v $bit] }
  return $w
}
if {[info exists ::fog_lib_only]} { return }

# ---- OpenROAD ----
set ::ot_fwb_lib_only 1
source [file join $fog_dir fwdclk_balance.tcl]      ;# ot_fwb_arr: arrivals of one clock at a pin
set ::env(SMP_LIB_ONLY) 1
source [file join $fog_dir sender_margin_probe.tcl] ;# smp_upport, smp_odb_names: the tap port a clock net comes from

proc fog_launch_tap {pe} {
  # tap port behind the launching register or hard macro of a path end
  foreach pin [[$pe path] pins] {
    foreach name [smp_odb_names [get_full_name $pin]] {
      set it [[ord::get_db_block] findITerm $name]
      if {$it eq "NULL" || ![$it isInputSignal]} continue
      set n [$it getNet]
      if {$n eq "NULL"} continue
      if {[[$it getMTerm] getName] in {CLK CLKN} || [$n getSigType] eq "CLOCK"} { return [smp_upport $n] }       ;# the path runs from the output back: data pins come first
    }
  }
  return ""
}
proc fog_load {} {
  foreach l $::env(LIBS) {
    set g [file join [file dirname [file dirname $l]] .busfit [file tail $l]]; set use $l
    if {[file exists $g]} { set c [open $g]; gets $c h; close $c; if {[string first [lindex [exec sha256sum -- $l] 0] $h] >= 0} { set use $g } }
    read_liberty $use
  }
  read_db $::env(ODB)
  read_sdc $::env(SDC)
  set o [fog_env FOG_CORE_TAPS_FF]
  if {$::env(FOG_CORNER) eq "ff" && $o ne ""} { read_sdc $o }
  set real {}
  foreach c [all_clocks] { if {[llength [get_property $c sources]]} { lappend real $c } }
  set_propagated_clock $real
  switch -- [fog_env FOG_RC placement] {
    placement {
      source [fog_env LAYER_PARASITICS_FILE [file join [fog_env PLATFORM_DIR /OpenROAD-flow-scripts/flow/platforms/asap7] setRC.tcl]]
      estimate_parasitics -placement
    }
    extract {
      set f $::env(FOG_OUT).spef
      define_process_corner -ext_model_index 0 X
      extract_parasitics -ext_model_file [file join [fog_env PLATFORM_DIR /OpenROAD-flow-scripts/flow/platforms/asap7] rcx_patterns.rules]
      write_spef $f
      read_spef $f
    }
    spef { read_spef $::env(FOG_SPEF) }
    default { error "FOG_RC must be placement, extract or spef" }
  }
}
proc fog_ps {s} { return [expr {$s * 1e12}] }
proc fog_measure {} {
  set corner $::env(FOG_CORNER)
  set blk [ord::get_db_block]
  set f [open $::env(FOG_OUT).tmp w]
  puts $f "#corner $corner rc [fog_env FOG_RC placement] instances [llength [$blk getInsts]]"
  set nb [dict create]
  foreach i [$blk getInsts] { if {[regexp {^ot_fwb_(fclk_out_.+)_[0-9]+$} [$i getName] -> t]} { dict incr nb $t } }
  dict for {t n} $nb { puts $f "#buffers $t $n" }
  puts $f "port\tdata\tbits\tjudged\tmax_ps\tmax_bit\tmax_tap\tmin_ps\tmin_bit\tmin_tap\tclock_tap\tclock_late\tclock_early"
  # the outputs of the database, not of a log
  foreach bt [$blk getBTerms] {
    set port [$bt getName]; set x [ot_fwb_bus_of $port]
    if {$x eq "" || [$bt getIoType] ne "OUTPUT"} continue
    set fclock [regsub {\[[0-9]+\]$} $port {}]
    set groups {}; set n 0
    foreach d [fog_data_names $x] {
      set ps {}; set have [dict create]        ;# a scalar port answers to both patterns
      foreach q [list $d "$d\[*\]"] { foreach p [get_ports -quiet [list $q]] { set nm [get_full_name $p]; if {![dict exists $have $nm] && [get_property $p direction] in {output out}} { dict set have $nm 1; lappend ps $p } } }
      if {[llength $ps]} { lappend groups [list $d $ps]; incr n [llength $ps] }
    }
    if {!$n} { puts $f "$port\t-\t0\t0\t\t\t\t\t\t\t\t\t"; continue }
    if {[$bt getNet] eq "NULL" || ![llength [get_clocks -quiet $fclock]]} {
      foreach g $groups { puts $f "$port\t[lindex $g 0]\t[llength [lindex $g 1]]\t0\t\t\t\t\t\t\tno-clock\t\t" }
      continue
    }
    set fpin [sta::get_port_pin_error pin [lindex [get_ports -quiet [list $port]] 0]]
    set flate ""; set fearly ""
    dict for {s a} [ot_fwb_arr $fpin max 1 $fclock] { set flate $a }
    dict for {s a} [ot_fwb_arr $fpin min 1 $fclock] { set fearly $a }
    set ctap [smp_upport [$bt getNet]]
    foreach g $groups {
      lassign $g d ps
      set_output_delay 0 -clock [get_clocks $fclock] -add_delay $ps
      set hi {}; set lo {}; set seen {}
      foreach mode {max min} {
        foreach pe [find_timing_paths -path_delay $mode -to $ps -group_path_count 200000 -endpoint_path_count 4] {
          set tn ""; catch { set tn [get_name [$pe target_clk]] }
          if {$tn ne $fclock} continue
          set tag [[$pe path] tag]
          if {[lindex $tag 3] ne [fog_env OT_FWB_CLOCK clk] || [lindex $tag 4] ne "^"} continue       ;# launched by the rising edge of the block clock
          set tap [fog_launch_tap $pe]; set same [expr {$tap ne "" && $tap eq $ctap}]
          set a [fog_ps [$pe data_arrival_time]]; set bit [get_full_name [$pe pin]]
          dict set seen $bit 1
          if {$mode eq "max"} { set hi [fog_worst $hi [lindex [fog_value $corner $same $a "" $flate $fearly] 0] "$bit\t$tap" hi]
          } else { set lo [fog_worst $lo [lindex [fog_value $corner $same "" $a $flate $fearly] 1] "$bit\t$tap" lo] }
        }
      }
      foreach v {hi lo} { if {![llength [set $v]]} { set $v [list "" "\t"] } }
      puts $f "$port\t$d\t[llength $ps]\t[dict size $seen]\t[join $hi \t]\t[join $lo \t]\t$ctap\t$flate\t$fearly"
    }
  }
  puts $f "#END"
  close $f
  file rename -force $::env(FOG_OUT).tmp $::env(FOG_OUT)
}
fog_load
fog_measure
puts "OT_FCLK_OUT_MEASURED $::env(FOG_CORNER) $::env(FOG_OUT)"
