from pathlib import Path
import sys
src, dst = map(Path,sys.argv[1:])
sites=(dst/"sites.tsv").read_text().splitlines()
assert len(sites)==sum(len(line.split("\t")[3].split(",")) for line in (dst/"plan.tsv").read_text().splitlines()) and len({s.split("\t")[0] for s in sites})==len(sites)
tcl=(src/"insert.tcl").read_text()
tcl=tcl.replace('set new {};','''set slots {}
set fp [open /out/sites.tsv r]
foreach line [split [string trim [read $fp]] "\n"] {
    lassign [split $line "\t"] nm xx yy orient
    dict set slots $nm [list $xx $yy $orient]
}
close $fp
set new {};''')
tcl=tcl.replace('$ni setOrient $orient; $ni setLocation $x $y;', '''lassign [dict get $slots [$ni getName]] xsite ysite osite
    $ni setOrient $osite; $ni setLocation $xsite $ysite;''')
tcl=tcl.replace('\ndetailed_placement\n','\n')
(dst/"insert.tcl").write_text(tcl)
