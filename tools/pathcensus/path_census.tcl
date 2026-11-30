# path_census.tcl (PATHCENSUS 11-29): read-only dump of the failing TT setup paths of the CURRENT timing session.
# Sourced after the kit's own session has loaded the DB (path_census.py builds that session).  Writes $::env(PC_OUT).
#   P  idx slack role launch_clk_arrival startpoint endpoint arrival required margin capture_clk_delay
#   L  start_instance launch_clock_arrival (written after the paths; P column 5 is nan)
#   T  idx pin arrival kind(drv|load|port) master x_um y_um fanout net
# Times in ps, coordinates in um.  Never writes the DB.
proc pc_pe {pe m} { if {[catch {format %.2f [sta::time_sta_ui [$pe $m]]} v]} { return nan }; return $v }
proc pc_inst {pn} { set k [string last / $pn]; if {$k < 0} { return "" }; return [string range $pn 0 [expr {$k - 1}]] }
proc pc_census {out n} {
  set f [open $out w]
  set block [ord::get_db_block]
  set dbu [$block getDbUnitsPerMicron]
  set pes [find_timing_paths -path_delay max -group_path_count $n -endpoint_path_count 1 -unique_paths_to_endpoint -sort_by_slack -slack_max 0]
  puts $f "#census paths [llength $pes] n $n"
  if {![llength $pes]} { set pes [find_timing_paths -path_delay max -group_path_count 20 -endpoint_path_count 1 -sort_by_slack] }
  array set fo {}
  array set ck {}
  array set start_inst {}
  set i 0
  foreach pe $pes {
    if {[catch {
      set sp [get_property $pe startpoint]
      set ep [get_property $pe endpoint]
      set spn [get_full_name $sp]
      set launch nan
      if {![$sp is_top_level_port]} { set start_inst([pc_inst $spn]) 1 }
      puts $f [join [list P $i [format %.2f [get_property $pe slack]] [$pe check_role] $launch $spn [get_full_name $ep] \
        [pc_pe $pe data_arrival_time] [pc_pe $pe data_required_time] [pc_pe $pe margin] [pc_pe $pe target_clk_delay]] "\t"]
      foreach pt [get_property $pe points] {
        set pin [get_property $pt pin]
        set a [get_property $pt arrival]
        set pn [get_full_name $pin]
        set master "-"; set x -1; set y -1; set kind load; set nfo 0; set net "-"
        if {[$pin is_top_level_port]} {
          set kind port
          catch { set bt [$block findBTerm $pn]; set bb [$bt getBBox]; set x [format %.1f [expr {[$bb xMin] / double($dbu)}]]; set y [format %.1f [expr {[$bb yMin] / double($dbu)}]] }
        } else {
          if {[catch {
            set inst [[sta::sta_to_db_pin $pin] getInst]
            set master [[$inst getMaster] getName]
            set bb [$inst getBBox]
            set x [format %.1f [expr {([$bb xMin] + [$bb xMax]) / 2.0 / $dbu}]]
            set y [format %.1f [expr {([$bb yMin] + [$bb yMax]) / 2.0 / $dbu}]]
            # a hard macro pin: use the pin's own position, not the macro centre (half a tile away)
            if {[[$inst getMaster] isBlock]} {
              set pb [[sta::sta_to_db_pin $pin] getBBox]
              set x [format %.1f [expr {([$pb xMin] + [$pb xMax]) / 2.0 / $dbu}]]
              set y [format %.1f [expr {([$pb yMin] + [$pb yMax]) / 2.0 / $dbu}]]
            }
          } e] && ![info exists warned]} { set warned 1; puts "PC_WARN inst $pn: $e" }
          if {[$pin is_driver]} { set kind drv }
        }
        if {$kind eq "drv" || ($kind eq "port" && ![catch {$pin is_driver} d] && $d)} {
          catch {
            if {$kind eq "port"} { set dn [[sta::sta_to_db_port $pin] getNet] } else { set dn [[sta::sta_to_db_pin $pin] getNet] }
            set net [$dn getName]
            if {![info exists fo($net)]} { set fo($net) [expr {[llength [$dn getITerms]] + [llength [$dn getBTerms]] - 1}] }
            set nfo $fo($net)
          }
        }
        puts $f [join [list T $i $pn $a $kind $master $x $y $nfo $net] "\t"]
      }
    } err]} { puts $f "#skip $i $err" }
    incr i
  }
  # launch clock arrivals AFTER the walk: a pin property query can rebuild the search and free the PathEnds (segfault)
  foreach p [all_registers -clock_pins] { set ck([pc_inst [get_full_name $p]]) $p }
  foreach in [array names start_inst] {
    if {[info exists ck($in)]} { if {![catch {get_property $ck($in) arrival_max_rise} a]} { puts $f [join [list L $in $a] "\t"] } }
  }
  close $f
  puts "PC_CENSUS $out paths $i"
}
