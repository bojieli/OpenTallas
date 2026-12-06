foreach f [glob $::env(LIBDIR)/*RVT_$::env(CORNER)_nldm*.lib*] {
  set n [file tail $f]
  if {![string match *.gz $n]} {append n .gz}
  if {[regexp {^asap7sc7p5t_(INVBUF|SEQ)_RVT_} $n]} {
    set f /nomcap/$n
    if {![file isfile $f]} {error "missing exact nominal clock Liberty $f"}
  }
  read_liberty $f
}
read_db /out/clock_routed.odb
read_spef /out/clock_rcx.spef
create_clock -name vclk -period 833.0
set_driving_cell -lib_cell $::env(OT_SCOPE_INPUT_MASTER) -pin Y [get_ports root]
set_input_delay 0 -clock vclk [get_ports root]
set_load 3.0 [get_ports t_*]
if {[file isfile /out/measured_tap_loads_$::env(CORNER).tcl]} {
  source /out/measured_tap_loads_$::env(CORNER).tcl
}
set_output_delay 0 -clock vclk [get_ports t_*]
report_checks -path_delay min_max -format end
report_parasitic_annotation
report_check_types -max_slew -max_capacitance -violators
set fh [open /out/tap_edges_$::env(CORNER).txt w]
source /out/edge_readout.tcl
close $fh
