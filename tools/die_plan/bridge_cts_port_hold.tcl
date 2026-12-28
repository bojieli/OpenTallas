# bridge_cts_port_hold.tcl (SVC-LO-C 12-25; bridge_cts.py, OT_GEN_BRIDGE_CTS=1): lists EVERY negative hold end with start and end, repairs hold with margin, lists again
source [file join [file dirname [info script]] hold_sdc_guard.tcl]   ;# HOLD-SDC-1116: the repair below sees the sign-off IO constraints
proc ph_list {tag} { set f [open $::env(RESULTS_DIR)/bridge_cts_hold_$tag.tsv w]; puts $f "slack\tstart\tend\tstart_port\tend_port"; set cnt(1) 0; set cnt(0) 0; set w(0) 0; set w(1) 0; set blk [ord::get_db_block]
  foreach q [list {} [list -from [all_registers -clock_pins]]] { foreach pe [find_timing_paths -path_delay min {*}$q -slack_max 0 -group_path_count 200000 -unique_paths_to_endpoint] {
    set s [get_full_name [get_property $pe startpoint]]; set e [get_full_name [get_property $pe endpoint]]; if {[info exists seen($s,$e)]} continue; set seen($s,$e) 1
    set sp [expr {[$blk findBTerm $s] ne "NULL"}]; set ep [expr {[$blk findBTerm $e] ne "NULL"}]; set sl [get_property $pe slack]; set k [expr {$sp||$ep}]; incr cnt($k); if {$sl<$w($k)} {set w($k) $sl}
    puts $f "$sl\t$s\t$e\t$sp\t$ep" } }
  close $f; puts "OT_PH $tag negative hold paths: with a port $cnt(1) worst $w(1); register to register $cnt(0) worst $w(0)" }
estimate_parasitics -placement
ph_list before
set nc 0; foreach n [[ord::get_db_block] getNets] { if {[$n getSigType] eq "CLOCK" && ![$n isDoNotTouch]} { $n setDoNotTouch 1; lappend ph_ck $n; incr nc } }
puts "OT_PH protect $nc clock nets"
set ph_rc [catch {repair_timing -hold -hold_margin 30 -setup_margin 60 -max_buffer_percent 100 -skip_last_gasp} ph_msg]
if {[info exists ph_ck]} { foreach n $ph_ck { $n setDoNotTouch 0 } }
if {$ph_rc} { error "OT_PH hold repair failed: $ph_msg" }   ;# a failed repair stops the clock step, it is not only printed
estimate_parasitics -placement
ph_list after
