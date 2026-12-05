set m $::env(MODULE)
set c $::env(CORNER)
read_db /input/6_final.odb
if {$m ne [[ord::get_db_block] getName]} {error "wrong block"}
if {$c eq "TT"} {write_abstract_lef /out/$m.lef}
set libroot /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM
foreach f [lsort [glob $libroot/asap7sc7p5t_*_RVT_${c}_nldm_*.lib*]] {read_liberty $f}
read_liberty /sram/$::env(SRAM)_[string tolower $c].lib
read_sdc /input/6_final.sdc
read_spef /input/6_final.spef
set_propagated_clock [get_clocks clk]
if {abs([get_property [get_clocks clk] period]-833)>0.001} {error "unexpected clock"}
set_clock_latency -source 0 [all_clocks]
write_timing_model /out/${m}_[string tolower $c].lib
puts "REGENERATED $m $c"
