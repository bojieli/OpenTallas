#!/usr/bin/env python3 -I
"""su_c status-net pipeline depth check (QC-PIPE-RTL 12-24, COORD: rows for red_fault, and for red_busy only after this check refuses anything
above the slack; no row for rd_v until the su8 netlist shows what it is paired with).

The glue RTL feeds the hard core u_suvm (su8) its lane events (l_retire, ...) through landing pads of depth N (`ot_dp_dly #(.D(N)) u_pdN_x_su_*`),
while the reducer u_red takes the same lane signals from the landing flops without that pad.  su8 therefore sees a lane's retire N cycles after
u_red sees its input, and the reducer's busy rises RISE_LAT cycles after u_red's input.  A busy delayed by D reaches su8 RISE_LAT + D cycles
after u_red's input; it must arrive strictly before su8's own retire view of the same lane (min pad over the l_retire pins), otherwise idle can be
true while the reduction works:
    D_rb <= min_pad - RISE_LAT - 1
A fault that arrives later than the busy fall can be lost behind a reported done, so   D_rf <= D_rb   (rf alone, with no rb row, is refused).
rd_v is not checked here: no row until su8's use of it is known.
RISE_LAT = 1 is an ASSUMPTION (busy = registered input valid, as in the native unit rtl/hdc/v41x/ot_hdc_v41x_vec_red.sv); it is not measured on the
as-built core.  Usage:  su_status_slack.py <bound su_c rtl.sv> rf=2 rb=2
"""
import re
import sys

RISE_LAT = 1


def retire_pad_depths(rtl):
    """{pin bit expr: depth} of the su8 l_retire pins: the pdN_ wires in `.l_retire({...})`, each checked against its ot_dp_dly D."""
    m = re.search(r"\.l_retire\(\{([^}]*)\}\)", rtl)
    if not m:
        raise ValueError("STATUS-SLACK-NO-L_RETIRE: no .l_retire({...}) connection in the RTL")
    out = {}
    for wire, n in re.findall(r"\b(pd(\d+)_[A-Za-z0-9_]+)\[0\]", m.group(1)):
        d = re.search(r"ot_dp_dly\s*#\(\s*\.W\(1\)\s*,\s*\.D\((\d+)\)\s*\)\s*u_" + re.escape(wire) + r"\b", rtl)
        if not d or int(d.group(1)) != int(n):
            raise ValueError(f"STATUS-SLACK-PAD-UNPROVEN {wire}: no ot_dp_dly with D={n} (found {d.group(1) if d else None})")
        out[wire] = int(n)
    if not out:
        raise ValueError("STATUS-SLACK-NO-PAD: the l_retire connection has no pdN_ landing pad wire")
    return out


def max_busy_depth(rtl):
    return min(retire_pad_depths(rtl).values()) - RISE_LAT - 1


def check(rtl, depths):
    """depths {"rf": n, "rb": n, "rv": n}; returns the list of refusal texts (empty = accepted)."""
    errs = []
    rf, rb, rv = (int(depths.get(k, 0)) for k in ("rf", "rb", "rv"))
    mx = max_busy_depth(rtl)
    if rb > mx:
        errs.append(f"STATUS-SLACK-EXCEEDED class=rb depth={rb} > max={mx} (min l_retire pad {mx + RISE_LAT + 1} - rise {RISE_LAT} - 1)")
    if rf > rb:
        errs.append(f"STATUS-ORDER-VIOLATION class=rf depth={rf} > rb depth={rb}: a fault arriving after the busy fall can be lost behind a reported done")
    if rv:
        errs.append(f"STATUS-RV-NO-ROW class=rv depth={rv}: rd_v gets no row until the su8 netlist shows its pairing (COORD 12-24)")
    return errs


if __name__ == "__main__":
    rtl = open(sys.argv[1]).read()
    dep = dict(a.split("=") for a in sys.argv[2:])
    e = check(rtl, {k: int(v) for k, v in dep.items()})
    for x in e:
        print(x)
    print(f"max_busy_depth={max_busy_depth(rtl)} pads={sorted(set(retire_pad_depths(rtl).values()))}")
    sys.exit(1 if e else 0)
