# tt_path_dump.tcl (TOOL-RCCAL 11-29, class C-CTS-TT-OPTIMISTIC-VS-GRT / P-GRT-TT-NO-PATH-REPORT): per-endpoint TT setup dump and
# top-N path report of the CURRENT timing session (any RC basis).  Sourced by tt_setup_repair.tcl in measure mode (and by the RC
# calibration probe).  It only reads timing; it never changes the DB.
#   ot_tt_path_dump FILE N   one row per endpoint for the N worst setup endpoints (worst path each):
#     E <tab> endpoint <tab> slack <tab> arrival <tab> required <tab> launch_lat <tab> data_delay <tab> wire_delay <tab> cell_delay
#       <tab> stages <tab> startpoint <tab> role <tab> wire_cap_ff (sum over the path's nets)
#   and one N row per net seen on those paths (first sight):
#     N <tab> net <tab> wire_cap_ff <tab> pin_cap_ff <tab> fanout <tab> wire_delay_ps (worst driver->load on the dumped paths)
#   Times in ps, caps in fF (sta UI units of the ASAP7 libraries).  launch_lat = arrival at the startpoint pin (the propagated launch
#   clock latency for a register start); data_delay = arrival - launch_lat; wire_delay = sum of driver->load steps; cell_delay = rest.
#   ot_tt_path_report FILE N  report_checks (full, with net / cap / slew / fanout fields) of the N worst endpoints, grouped by path group.
proc ot_tt_ui_t {v} { return [format %.3f [sta::time_sta_ui $v]] }
proc ot_tt_ui_c {v} { return [format %.4f [sta::capacitance_sta_ui $v]] }
# GRT-CAL 12-06: S rows (per stage of every dumped worst path) for the GRT-estimate vs extracted calibration (grt_cal.py):
#   S <tab> endpoint <tab> stage_idx <tab> net <tab> wire_cap_ff <tab> pin_cap_ff <tab> fanout <tab> wire_delay_ps <tab> driver_cell_delay_ps
# (driver_cell_delay = arrival(driver output pin) - arrival(previous point on the path); tt_corr.load ignores S rows.)
proc ot_tt_path_dump {file n} {
  set scene [sta::cmd_scene]
  set max max
  set pes [find_timing_paths -path_delay max -group_path_count $n -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack]
  set f [open $file w]
  puts $f "#tt_path_dump v1 endpoints [llength $pes] n $n"
  # GRT-CAL 12-06: every dump names its RC basis; an estimate is never a result (OT_TT_BASIS overrides when a SPEF is annotated)
  set ot_basis "GRT-ESTIMATE (optimistic, NOT extracted)"
  if {[info exists ::env(OT_TT_BASIS)] && $::env(OT_TT_BASIS) ne ""} { set ot_basis $::env(OT_TT_BASIS) }
  puts $f "#basis $ot_basis"
  set seen [dict create]
  set rows 0
  foreach pe $pes {
    if {[catch {
      set slack [ot_tt_ui_t [$pe slack]]
      set arr [ot_tt_ui_t [$pe data_arrival_time]]
      set req [ot_tt_ui_t [$pe data_required_time]]
      set role [$pe check_role]
      set ep [get_full_name [$pe pin]]
      set sp [get_full_name [get_property $pe startpoint]]
      set pts [get_property $pe points]
      set lat ""; set prev_pin ""; set prev_arr ""; set pp_arr ""; set wd 0.0; set nst 0; set pcap 0.0; set srows {}
      foreach pt $pts {
        set pin [get_property $pt pin]
        set a [get_property $pt arrival]
        if {$a eq "" || ![string is double -strict $a]} { set prev_pin ""; continue }
        set pn [get_full_name $pin]
        if {$lat eq ""} {
          if {$pn ne $sp} { continue }
          set lat $a; set prev_pin $pin; set prev_arr $a; set pp_arr $a; continue
        }
        if {$prev_pin ne "" && [$prev_pin is_driver] && [$pin is_load]} {
          set d [expr {$a - $prev_arr}]
          set wd [expr {$wd + $d}]
          incr nst
          set net [$pin net]
          if {$net ne "NULL" && $net ne ""} {
            set nn [get_full_name $net]
            set wc [ot_tt_ui_c [$net wire_capacitance $scene $max]]
            set pcap [expr {$pcap + $wc}]
            set ot_pc_s [ot_tt_ui_c [$net pin_capacitance $scene $max]]
            set ot_cd 0.0
            if {$pp_arr ne ""} { set ot_cd [expr {$prev_arr - $pp_arr}] }
            lappend srows [join [list S $ep $nst $nn $wc $ot_pc_s [llength [get_pins -quiet -of_objects $net -filter "direction==input"]] [format %.3f $d] [format %.3f $ot_cd]] "\t"]
            if {![dict exists $seen $nn]} {
              set pc [ot_tt_ui_c [$net pin_capacitance $scene $max]]
              set fo [llength [get_pins -quiet -of_objects $net -filter "direction==input"]]
              dict set seen $nn [list $wc $pc $fo $d]
            } elseif {$d > [lindex [dict get $seen $nn] 3]} {
              dict set seen $nn [lreplace [dict get $seen $nn] 3 3 $d]
            }
          }
        }
        set prev_pin $pin; set pp_arr $prev_arr; set prev_arr $a
      }
      if {$lat eq ""} { set lat 0.0 }
      set dd [expr {$arr - $lat}]
      puts $f [join [list E $ep $slack $arr $req [format %.3f $lat] [format %.3f $dd] [format %.3f $wd] [format %.3f [expr {$dd - $wd}]] $nst $sp $role [format %.4f $pcap]] "\t"]
      foreach sr $srows { puts $f $sr }
      incr rows
    } err]} { puts $f "#skip [catch {get_full_name [$pe pin]} x; set x] $err" }
  }
  dict for {nn v} $seen { puts $f [join [concat N $nn [lrange $v 0 2] [format %.3f [lindex $v 3]]] "\t"] }
  close $f
  puts "OT_TT_PATH_DUMP $file endpoints $rows nets [dict size $seen]"
  return $rows
}
proc ot_tt_path_report {file n} {
  set f [open $file w]
  puts $f "# ot_tt_path_report: report_checks -path_delay max -group_path_count $n -endpoint_path_count 1 (TT, this session's RC basis)"
  close $f
  report_checks -path_delay max -group_path_count $n -endpoint_path_count 1 -unique_paths_to_endpoint -format full_clock -fields {net cap slew fanout input_pin} -digits 2 >> $file
  puts "OT_TT_PATH_REPORT $file top $n"
}
