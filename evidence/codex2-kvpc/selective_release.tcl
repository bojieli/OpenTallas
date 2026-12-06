set rects [open /out/footprints.tsv w]
foreach i [$b getInsts] {
    if {[[$i getMaster] isBlock] || [$i getPlacementStatus] ni {PLACED FIRM LOCKED}} continue
    set box [$i getBBox]
    puts $rects "[$i getId] [$box xMin] [$box yMin] [$box xMax] [$box yMax]"
}
close $rects
set release [exec python3 /scripts/overlap_cells.py /out/footprints.tsv]
foreach id $release {dict set added $id 1}
puts "SELECTIVE existing and new overlap cells [llength $release]"
