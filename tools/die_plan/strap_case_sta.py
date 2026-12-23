#!/usr/bin/env python3
"""strap_case_sta: die STA constants of the buried strap_* inputs as set_case_analysis, gated by the tie rows.

A strap constant (plan id_straps / count straps) is a constant on the die only because its pin is tied to VDD / VSS
(strap_tie.py).  The die STA therefore sets set_case_analysis on every strap pin, and only after strap_case_tie_check says
every bit has a tie row of the same value (MISSING / WRONG / CONFLICT / BEYOND_WIDTH = refuse, nothing is emitted).  No false
path: a false path would stay true when a tie went missing.  A pin the netlist does not have stops the STA (exit 3).

  die_sta.py ... --strap-case strap_values.json ties.json
"""
import json

import strap_case_tie_check as SC


class StrapCaseRed(ValueError):
    pass


class StrapCaseInput(ValueError):
    """a values / ties file that is not what strap_tie.py writes (unreadable, not JSON, wrong schema or shape)"""


def load_lines(values_path, ties_path, only=None):
    """lines() from the two files; StrapCaseInput on a bad file, StrapCaseRed on a red tie check (callers exit 2 on both)"""
    try:
        values = json.load(open(values_path))
        ties = json.load(open(ties_path))
        if not isinstance(ties, dict) or ties.get("schema") != "opentallas.strap_tie.v1":
            raise StrapCaseInput(f"{ties_path}: schema {ties.get('schema') if isinstance(ties, dict) else type(ties).__name__!r}, "
                                 "need opentallas.strap_tie.v1")
        return lines(values, ties, only)
    except StrapCaseRed:
        raise
    except StrapCaseInput:
        raise
    except (SC.InputError, OSError, ValueError, KeyError, AttributeError, TypeError) as e:
        raise StrapCaseInput(f"{values_path} / {ties_path}: {e}") from e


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
