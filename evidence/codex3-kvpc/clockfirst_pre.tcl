source /scripts/preserve_grt.tcl
source /work/grt_clock_first.tcl
if {![llength [info commands ::ot_gcf_gr_orig]]} {error "clock-first routing unavailable"}
