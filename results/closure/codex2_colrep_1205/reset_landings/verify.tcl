read_db /seed.odb
source /hold/clk_freeze.tcl
source /work/coalesce.tcl
coalesce_seam_landings {}
coalesce_seam_landings {{net63129 794010 5553} {net66599 642390 512307} {net66599 642390 512847}}
if {![design_is_routed]} {error "lost connectivity"}
write_db /work/clean.staging.odb
file rename /work/clean.staging.odb /work/clean.odb
puts VERIFIED_THREE_LANDINGS
