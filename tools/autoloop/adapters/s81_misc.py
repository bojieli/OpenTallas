#!/usr/bin/env python3
"""AUTOLOOP adapter of the remaining S81 SETUP types (serdes, seqhost, gunit, station cores).  No generator knob of these
is on main and under the 12-03 redesign none is mine to write: every request is answered REFUSED with the missing knob and
who holds it, so the loop reports STUCK with a reason instead of finding no adapter.

  s81_misc.py probe --type T
  s81_misc.py apply --request cut_request.json --out DIR
"""
import re
import sys

import s81_lss_common as C

# (type regex, bundle regex, reason) -- first match wins
RULES = [
    (r'serdes__', r'u_lpl|\blpl_|rc\[', 'LPL landing write-valid -> read mux: OT_S81_LPL_LOCALVLD is a kit-local patch (not on main); '
     'redesign puts it in the LPL landing tile (review serdes C5)'),
    (r'serdes__', r'u_chn|u_dmem|u_cmem', 'decode-core boundary register bank (+1 rck, whole decode word and valid) is planned, not '
     'written: ot_s81_serdes_rxdec_core (review serdes C6)'),
    (r'serdes__', r'.', 'no serdes knob on main for this bundle'),
    (r'seqhost__', r'.', 'seqhost fix is a clock-tap binding row (0 cycles) owned by NEARMISS; the loop does not touch NEARMISS types'),
    (r'gunit__', r'.', 'gunit relay bank at the core pin face / +1 on every l#f bus is a planned row, not written; no current-plan kit'),
    (r'ot_s81_sstn_', r'.', 'station hard core: the bound base566 view row is S81-CALVIEW2\'s; station depth is read by '
     'tools/s81_dv/station_depth.py'),
]
REP = {'serdes__': 'serdes__t1__clb45db5be', 'seqhost__': 'seqhost__t1', 'gunit__': 'gunit__t1'}


def why_of(typ, q):
    for tr, br, why in RULES:
        if re.match(tr, typ) and re.search(br, C.text_of(q)):
            return why
    return None


def probe(a):
    rep = next((v for k, v in REP.items() if a.type.startswith(k)), '')
    return {'type': a.type, 'representative': rep,
            'support': {f: 'NO: no knob on main (see apply reasons)' for f in ('FF', 'PORT', 'MACRO', 'LOOP', 'RESET', 'RESEAT')}}


def apply(a, req):
    out = []
    for q in req['requests']:
        why = why_of(req['type'], q)
        out.append(C.refused(q['id'], 'NO-GENERATOR-KNOB' if why else 'NOT-MY-FAMILY', why or 'not one of my types'))
    return C.finish('s81_misc', a, req, out)


def main(argv=None):
    return C.cli('s81_misc', __doc__, probe, apply, argv)


if __name__ == '__main__':
    sys.exit(main())
