read_db /out/input.odb
set b [ord::get_db_block]
set rows [open /out/taps.tsv w]
puts $rows "net\tndr\tpin-layer\txlo\tylo\txhi\tyhi\tloads"
foreach bt [$b getBTerms] {
    set net [$bt getNet];set nm [$net getName]
    if {![regexp {^clk(_t[0-9]+|_c[0-9]+)?$} $nm]} continue
    set rule [$net getNonDefaultRule]
    set ndr [expr {$rule eq "NULL"?"-":[$rule getName]}]
    set inputs {}
    foreach t [$net getITerms] {if {[$t isInputSignal]} {
        set i [$t getInst];lassign [$i getLocation] x y
        lappend inputs "[[$i getMaster] getName]/[[$t getMTerm] getName]@$x,$y"
    }}
    foreach bp [$bt getBPins] {foreach box [$bp getBoxes] {
        puts $rows [join [list $nm $ndr [[$box getTechLayer] getName] [$box xMin] [$box yMin] [$box xMax] [$box yMax] [join $inputs |]] \t]
    }}
}
close $rows
