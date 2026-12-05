set pl /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach g {AO INVBUF OA SEQ SIMPLE} {
    set lib [glob $pl/asap7sc7p5t_${g}_RVT_TT_nldm*]
    read_liberty [lindex $lib 0]
}
read_liberty /work/macros/kv_cland_w1560_ew_0433f_tt.lib
read_db [lindex [glob /work/run/results/asap7/*/base/2_1_floorplan.odb] 0]
read_sdc /out/$::env(PERIOD).sdc
source /work/setRC_rcx.tcl
report_checks -path_delay max -from [get_ports writer_t] -to [get_pins u_cl/t_rst_n] -format full_clock_expanded -digits 4
