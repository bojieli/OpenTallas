set fh [open /out/clock_arrivals.tsv w]
foreach side {e w} {
 set inst u_bound.u_u_e13${side}.u_view
 foreach port {clk_c0 clk_c1 clk_c2} {
  set pin [get_pins $inst/$port]
  foreach mode {min max} {
   foreach rf {rise fall} {
    set arrive {}
    foreach vertex [$pin vertices] {
     if {$vertex eq "NULL"} continue
     set iter [$vertex path_iterator $rf $mode]
     while {[$iter has_next]} {
      set path [$iter next]
      set tag [$path tag]
      if {[lindex $tag 3] ne "clk"} continue
      set time [sta::time_sta_ui [$path arrival]]
      if {[lindex $tag 4] eq "v"} {set time [expr {$time-416.5}]}
      lappend arrive [list [format %.6f $time] $tag]
     }
     $iter finish
    }
    puts $fh [join [list $side $port $mode $rf $arrive] "\t"]
   }
  }
 }
 set reset [get_pins -of_objects [get_cells $inst] -filter {name =~ rst_n_pin*}]
 if {[llength $reset]!=1} {error "missing reset $inst"}
 foreach mode {min max} {report_checks -to $reset -path_delay $mode -format full_clock_expanded -digits 3}
}
close $fh
