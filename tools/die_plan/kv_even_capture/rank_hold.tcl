# One transparent-low guard per new launch register with an internal min-path
# violation. It closes on the register's own rising edge, then reopens at fall.
read_db /work/rank.odb
set b [ord::get_db_block]
set dll [[ord::get_db] findMaster DLLx1_ASAP7_75t_R]
set buf [[ord::get_db] findMaster BUFx16f_ASAP7_75t_R]
set need {}
set f [open /work/prior-min.tsv]
while {[gets $f row]>=0} {
    lassign [split $row "\t"] slack ep sp
    if {$slack<0 && [regexp {^(ingress_ff_[0-9]+)/QN$} $sp -> n]} {dict set need $n 1}
}
close $f
set k 0
dict for {name unused} $need {
    set ff [$b findInst $name]
    if {$ff eq "NULL"} {error "missing rank $name"}
    set qn [$ff findITerm QN]
    set net [$qn getNet]
    set latch [odb::dbInst_create $b $dll rankhold_[incr k]]
    $latch setLocation {*}[$ff getLocation]
    $latch setPlacementStatus PLACED
    set split [odb::dbNet_create $b rankhold_d_$k]
    $qn connect $split
    [$latch findITerm D] connect $split
    [$latch findITerm Q] connect $net
    [$latch findITerm CLK] connect [[$ff findITerm CLK] getNet]
}
set straps {}
set f [open /work/prior-max.tsv]
while {[gets $f row]>=0} {
    lassign [split $row "\t"] slack ep sp
    if {$slack<20 && [string match strap_hid* $sp] && [regexp {^(ingress_ff_[0-9]+)/D$} $ep -> n]} {
        dict set straps $n 1
    }
}
close $f
set pads 0
dict for {name unused} $straps {
    set ff [$b findInst $name]
    set d [$ff findITerm D]
    set net [$d getNet]
    set driver ""
    foreach t [$net getITerms] {if {[$t getIoType] eq "OUTPUT"} {set driver [$t getInst]; break}}
    if {$driver eq ""} {error "missing strap tree driver"}
    lassign [$driver getLocation] x y
    lassign [$ff getLocation] tx ty
    # Follow the nearest legal vertical side channel on long strap branches.
    set edge [expr {abs($x-36000)+abs($tx-36000)<abs($x-304000)+abs($tx-304000) ? 36000 : 304000}]
    foreach point [list [list $edge $y] [list $edge $ty] [list $tx $ty]] {
        lassign $point ex ey
        set len [expr {abs($ex-$x)+abs($ey-$y)}]
        set n [expr {int(ceil($len/85000.0))}]
        for {set j 1} {$j<=$n} {incr j} {
            set i [odb::dbInst_create $b $buf rankstrap_[incr pads]]
            set px [expr {round($x+($ex-$x)*$j/double($n))}]
            set py [expr {round($y+($ey-$y)*$j/double($n))}]
            $i setLocation $px $py
            $i setPlacementStatus PLACED
            set out [odb::dbNet_create $b rankstrapwire_$pads]
            [$i findITerm A] connect $net
            [$i findITerm Y] connect $out
            set net $out
        }
        set x $ex
        set y $ey
    }
    $d connect $net
}
puts "RANK_HOLD protected=$k strap_branches=[dict size $straps] strap_buffers=$pads"
detailed_placement -max_displacement {200 60}
check_placement
source /work/pg_connect.tcl
ot_pg_connect_all rankhold
ot_pg_require_bound rankhold
write_db /work/cor.odb
