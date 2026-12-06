set lf /OpenROAD-flow-scripts/flow/platforms/asap7/lef
read_lef /work/tech.lef
foreach f [glob $lf/asap7sc7p5t_28_*1x*.lef] {read_lef $f}
foreach f [glob /lefs/*.lef] {
 set new /out/[file tail $f]
 if {[file exists $new]} {set f $new}
 read_lef $f
}
read_def $::env(INPUT)
if {[info exists ::env(ODB)]} {write_db $::env(ODB)}
drt::check_drc -box {600700 1157000 601800 1158200} -output_file $::env(REPORT)
puts LOCAL_NATIVE_COMPLETE
