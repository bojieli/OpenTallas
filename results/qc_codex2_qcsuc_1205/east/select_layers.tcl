source /work/loop_strip.tcl
set su_block [ord::get_db_block]
set su_dbu [$su_block getDbUnitsPerMicron]
set nets [dict create]
set seen_paths 0
set file [open /work/promoted_nets.tsv w]
puts $file "net\tpath_pin_distance_um\tthreshold_layer\tpath_slack_ps\tendpoint"
foreach pe [find_timing_paths -path_delay max -group_path_count 800 -endpoint_path_count 1 -unique_paths_to_endpoint -slack_max 75 -sort_by_slack] {
  incr seen_paths
  set sp [get_full_name [get_property $pe startpoint]]
  set live 0
  set prev ""
  set saved {}
  foreach pin [lreverse [[$pe path] pins]] {
    if {[get_full_name $pin] eq $sp} {set live 1}
    if {!$live} continue
    set p [ls_point $su_block $su_dbu $pin]
    if {$prev ne "" && [llength $p] && [llength $saved] && [$pin is_load] && [$prev is_driver]} {
      set sta_net [$pin net]
      if {$sta_net ne "NULL" && $sta_net ne ""} {
        set dbnet [sta::sta_to_db_net $sta_net]
        set length [expr {abs([lindex $p 0]-[lindex $saved 0])+abs([lindex $p 1]-[lindex $saved 1])}]
        if {$length>=65 && $dbnet ne "NULL" && [$dbnet getSigType] eq "SIGNAL" && ![$dbnet isSpecial] && ![dict exists $nets $dbnet]} {
          set layer [expr {$length>=120 ? 6 : 4}]
          dict set nets $dbnet $layer
          puts $file [join [list [$dbnet getName] [format "%.1f" $length] $layer [format "%.2f" [sta::time_sta_ui [$pe slack]]] [get_full_name [$pe pin]]] "\t"]
        }
      }
    }
    set saved $p
    set prev $pin
  }
}
close $file
if {![dict size $nets]} {error "No critical signal nets selected"}
dict for {n lay} $nets {grt::ot_set_net_layer_range $n $lay 8}
puts "EAST_PROMOTE selected [dict size $nets] nets across $seen_paths paths"
ot_tt_wns original
set ::env(OT_EST_NET_LAYERS) 1
estimate_parasitics -placement
ot_tt_wns promotion_estimate
write_db /work/run/results/asap7/dp_sle_su_c/base/4_cts.odb

