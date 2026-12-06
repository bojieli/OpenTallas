if {[grt::have_routes]} {error "unexpected existing global routes before first full routing pass"}
source /work/exact_pre.tcl
proc verify_ranges {label} {
 set b [ord::get_db_block]
 foreach name {net255867 net255888 net255849 net458863 net458859 net458866} {
  set net [$b findNet $name]
  foreach {key value} {ot_grt_min_layer 6 ot_grt_max_layer 8} {
   set p [odb::dbIntProperty_find $net $key]
   if {$p eq "NULL" || [$p getValue]!=$value} {error "$label range failure $name $key"}
  }
 }
 puts "KVPV_RANGE_CHECK $label six data nets M6-M8"
}
verify_ranges before_clock_first
rename ::ot_gcf::route ::ot_gcf::route_source
proc ::ot_gcf::route {args} {
 verify_ranges before_signal_routing
 set result [uplevel 1 [list ::ot_gcf::route_source {*}$args]]
 verify_ranges after_signal_routing
 set dir $::env(RESULTS_DIR)
 puts "KVPV_FULL_SIGNAL_RANGE_GEOMETRY [exec python3 -I /out/ranges.py $dir/5_1_grt.clock_first_sig.seg > /out/full_signal_ranges.json]"
 return $result
}
