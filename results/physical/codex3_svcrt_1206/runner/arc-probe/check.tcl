# Read-only diagnostic of the register family named by the inherited CTS error.
set platform /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach vt {RVT LVT SLVT} {
  foreach group {AO INVBUF OA SIMPLE SEQ} {
    set root [expr {$group in {INVBUF SEQ} ? "/work/nomcap" : $platform}]
    foreach lib [glob $root/asap7sc7p5t_${group}_${vt}_TT*.lib*] {read_liberty $lib}
  }
}
foreach lib [glob /work/macros/*_tt.lib] {read_liberty $lib}
read_db /base/1_synth.odb
source /work/clock_family.tcl
set target {u_bound.g_u_rsv_u_driver_g_setap_0_d_q[138]$_DFF_P_/CLK}
set found {}
foreach pin [all_registers -clock_pins] {
  if {[get_full_name $pin] eq $target} {set found $pin; break}
}
if {$found eq {}} { error "Inherited endpoint absent in the corrected synthesized graph" }
puts "ARC_PROBE $target master=[get_property [get_cells -of_objects $found] ref_name]"
report_edges -from $found
set ::ot_cf_active_cache {}
puts "ARC_PROBE_ACTIVE [ot_cf_active $found]"
