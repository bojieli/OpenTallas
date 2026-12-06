read_db /work/run/results/asap7/dp_kv3_pv_v2/base/2_floorplan.odb
set b [ord::get_db_block]
set fh [open /out/check.tsv]
set n 0
while {[gets $fh l]>=0} {
    lassign [split $l "\t"] name layer x y
    set t [$b findBTerm $name]
    if {$t eq "NULL"} {error "Missing BTerm $name"}
    set count 0
    foreach p [$t getBPins] {
        foreach box [$p getBoxes] {
            if {[[$box getTechLayer] getName] eq $layer && [$box xMin]+[$box xMax]==2*$x && [$box yMin]+[$box yMax]==2*$y} {incr count}
        }
    }
    if {$count!=1} {error "Physical seam mismatch $name $layer $x $y $count"}
    incr n
}
if {$n!=1344} {error "Incomplete geometry coverage: $n"}
puts "SEAM_PHYSICAL $n v2 BTerms exactly at two-type solved positions"
