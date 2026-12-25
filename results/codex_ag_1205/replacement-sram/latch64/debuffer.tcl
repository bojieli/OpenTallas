foreach lib [glob /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/*RVT_TT*] {
    if {[file extension $lib] eq ".lib" || [file extension $lib] eq ".gz"} {read_liberty $lib}
}
set master ot_sram_1r1w2c_64x546_m1
read_db /lane/$master/work/results/asap7/$master/base/1_synth.odb
read_sdc /lane/$master/constraints.sdc
puts "ORIGINAL CELLS"
report_design_area
remove_buffers
puts "AFTER BUFFER REMOVAL"
report_design_area
write_db /lane/debuffered.odb
