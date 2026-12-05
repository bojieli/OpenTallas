read_db /seed/$::env(SEED_ODB)
if {![design_is_routed]} {error "seed lacks complete routing"}
set dbu [[ord::get_db_block] getDbUnitsPerMicron]
foreach {label cx} {left 151.32 right 462.36} {
    set area {}
    foreach v [list [expr {$cx - 0.5}] 595.8 [expr {$cx + 0.5}] 596.6] {
        lappend area [expr {round($dbu * $v)}]
    }
    puts "ACTUAL_ROUTED_BOX $label $dbu $area"
    drt::check_drc -box $area -output_file /out/$::env(CASE)_$label.rpt
}
puts CHECKED_BOTH_ROUTED_BOXES
