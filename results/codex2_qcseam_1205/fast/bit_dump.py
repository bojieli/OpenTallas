"""Write per-bit slack from the existing STA group traversal without an additional timing query."""
from pathlib import Path


def instrument(sta):
    original=sta.sta_tcl
    def wrapped(*args,**kwargs):
        out_txt=Path(args[6])
        path=out_txt.with_name(out_txt.stem+"_bits.tsv")
        result=original(*args,**kwargs)
        loop="set ot_cand {}"
        event='if {$best eq ""} { continue }; incr n($dly)'
        close="foreach i [lsort [array names ffarr]]"
        if any(result.count(s)!=1 for s in (loop,event,close)):
            raise ValueError("Unrecognized die_sta per-bit reporting loop")
        return result.replace(loop, f"set bitfile [open {{{path}}} w]\nputs $bitfile \"group\\tdst_pin\\tsrc_pin\\tcheck\\tslack_ps\"\n"+loop).replace(event,
            'if {$best eq ""} { continue }; puts $bitfile [join [list $gname $d $s $dly $best] "\\t"]; incr n($dly)').replace(close,"close $bitfile\n"+close)
    sta.sta_tcl=wrapped
