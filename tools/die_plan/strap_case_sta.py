#!/usr/bin/env python3
"""strap_case_sta: die STA constants of the buried strap_* inputs as set_case_analysis, gated by the tie rows.

A strap constant (plan id_straps / count straps) is a constant on the die only because its pin is tied to VDD / VSS
(strap_tie.py).  The die STA therefore sets set_case_analysis on every strap pin, and only after strap_case_tie_check says
every bit has a tie row of the same value (MISSING / WRONG / CONFLICT / BEYOND_WIDTH = refuse, nothing is emitted).  No false
path: a false path would stay true when a tie went missing.  A pin the netlist does not have stops the STA (exit 3).

  die_sta.py ... --strap-case strap_values.json ties.json
"""
import sys

import strap_case_tie_check as SC


class StrapCaseRed(ValueError):
    pass


def lines(values, ties, only=None):
    """Tcl lines (list) for every strap bit of `values`, after the tie check; StrapCaseRed when any bit is not OK."""
    rows, extra = SC.check(values, ties, only)
    s = SC.summarize(rows, extra)
    if s["red"]:
        bad = "; ".join(f"{n['type']} {n['inst']}: {','.join(n['pins'])}" for n in s["not_ok"][:6])
        raise StrapCaseRed(f"strap_case_tie_check RED ({s['MISSING']} missing, {s['WRONG']} wrong, {s['CONFLICT']} conflict, "
                           f"{s['BEYOND_WIDTH']} beyond width): {bad}")
    out = ['proc ot_sc {v cands} { foreach c $cands { set p [get_pins -quiet $c]; if {[llength $p]} { '
           'set_case_analysis $v $p; return } }; puts "OT_STRAP_CASE_MISS $cands"; exit 3 }']
    n = 0
    width = {(r["inst"], r["pin"]): 0 for r in rows}
    for r in rows:
        width[(r["inst"], r["pin"])] = max(width[(r["inst"], r["pin"])], r["bit"] + 1)
    for r in rows:
        cands = [f"{r['inst']}/{r['pin']}[{r['bit']}]"] + ([f"{r['inst']}/{r['pin']}"] if width[(r["inst"], r["pin"])] == 1 else [])
        out.append(f"ot_sc {1 if r['want'] == 'VDD' else 0} {{{' '.join(cands)}}}")
        n += 1
    out.append(f'puts "OT_STRAP_CASE bits {n}"')
    return out
