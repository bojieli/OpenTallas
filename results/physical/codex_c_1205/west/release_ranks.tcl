set b [ord::get_db_block]
set data [open /work/rank_sites.tsv]
set count 0
while {[gets $data line]>=0} {
    lassign $line reg x y
    set suffix [expr {[string match */eq $reg] ? {$_DFF_PN0_} : {$_DFF_P_}}]
    set i [$b findInst "${reg}${suffix}"]
    if {$i eq "NULL" || [$i getPlacementStatus] ne "FIRM"} {error "unexpected rank $reg"}
    $i setPlacementStatus PLACED
    incr count
}
close $data
if {$count != 4228} {error "unexpected rank count $count"}
puts "FT6 released $count FIRM stations at existing positions for detailed placement"
