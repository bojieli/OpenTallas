foreach lib [glob /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/*RVT_TT*] {
    if {[file extension $lib] eq ".lib" || [file extension $lib] eq ".gz"} {read_liberty $lib}
}
set m ot_sram_1r1w2c_64x546_m1
read_db /lane/$m/work/results/asap7/$m/base/3_4_place_resized.odb
read_sdc /lane/$m/constraints.sdc
remove_buffers
report_design_area
detailed_placement
check_placement
write_db /lane/placed.odb
