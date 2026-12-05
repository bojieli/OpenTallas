read_db /kit/run/results/asap7/codex_kv3_west_composite/base/3_2_place_iop.odb
source /kit/pg_macro_reach.tcl
ot_pg_macro_reach bound_iop /audit
set b [ord::get_db_block]
set u [$b getDbUnitsPerMicron]
foreach n {rr_a rr_t10 rst_rl_204 rst_n} y {61.464 61.656 61.848 62.040} {
    set term [$b findBTerm $n]
    set valid 0
    foreach bp [$term getBPins] {
        foreach box [$bp getBoxes] {
            if {[[ $box getTechLayer] getName] eq "M4" && [$box xMin]==0 && [$box yMin]<=$y*$u && [$box yMax]>=$y*$u} {set valid 1}
        }
    }
    if {!$valid} {error "reset cut $n does not cover D1-parent pilot local site"}
    puts "Bound reset cut $n M4 $y"
}
