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
rd_v (rv) is a pure idle term of su8 (COORD 12-24 "rv yes"): same limit as busy.
PROVEN on the RTL (tb_su8_status.sv, rtl qfd_dv_s5_su8_rst3 + qfd_dv_s5_red/ot_hdc_vreduce): rd_v is the flop of l_ov at u_red, busy = (|vqs) is
combinational from it, so RISE_LAT = 1; su8's l_retire pin goes kff -> inflight, so inflight clears 2 edges after the pin, c_rd_v/c_red_busy 1 edge after
their pin.  The exact failing threshold of the RTL is D = min_pad + 1 (D <= min_pad passes, 7 fails at pad 6); this check keeps 2 cycles of margin
(min_pad - 2) for the lane-model gap (lane signals into u_red and into the pad are the same flops).  Usage:  su_status_slack.py <bound su_c rtl.sv> rf=2 rb=2
"""
import re
import sys

RISE_LAT = 1


def _dly(rtl, inst):
    """D of the 1-bit `ot_dp_dly` instance `inst`, None when there is none"""
    d = re.search(r"\bot_dp_dly\s*#\(\s*\.W\(1\)\s*,\s*\.D\((\d+)\)\s*\)\s*" + re.escape(inst) + r"\s*\(", rtl)
    return int(d.group(1)) if d else None


def retire_pad_depths(rtl):
    """{wire: MINIMUM depth} of the su8 l_retire pins.  `.l_retire({a[0], b[0], ...})` or the single bit `.l_retire(a[0])`.  Two pad forms:
      pdN_<net>[0]             ot_dp_dly #(.W(1), .D(N)) u_pdN_<net>                                   depth N
      r8b_strap_<site>[0]      ot_dp_dly #(.W(1), .D(F)) u_r8b_strap_<site>_f, then ot_dp_dly_cnt      depth F (the strap may be 0)
    Every pin must be one of them: a pin with no proven pad would have depth 0."""
    m = re.search(r"\.l_retire\(\s*(?:\{([^}]*)\}|([^(){}]+))\s*\)", rtl)
    if not m:
        raise ValueError("STATUS-SLACK-NO-L_RETIRE: no .l_retire(...) connection in the RTL")
    pins = [x.strip() for x in (m.group(1) if m.group(1) is not None else m.group(2)).split(",") if x.strip()]
    out, other = {}, []
    for pin in pins:
        w = re.fullmatch(r"(\w+)\[0\]", pin)
        wire = w.group(1) if w else ""
        pd = re.match(r"pd(\d+)_", wire)
        if pd:
            d = _dly(rtl, "u_" + wire)
            if d is None or d != int(pd.group(1)):
                raise ValueError(f"STATUS-SLACK-PAD-UNPROVEN {wire}: no ot_dp_dly with D={pd.group(1)} (found {d})")
            out[wire] = d
        elif wire.startswith("r8b_strap_"):
            d = _dly(rtl, "u_" + wire + "_f")
            bank = re.search(r"\bot_dp_dly_cnt\s*#\([^;]*?\)\s*u_" + re.escape(wire) + r"\s*\([^;]*\.d\(" + re.escape(wire) + r"_f\)[^;]*\.q\("
                             + re.escape(wire) + r"\)", rtl)
            if d is None or not bank:
                raise ValueError(f"STATUS-SLACK-PAD-UNPROVEN {wire}: fixed pad D={d}, strap bank {'found' if bank else 'missing'}")
            out[wire] = d
        else:
            other.append(pin)
    if not out:
        raise ValueError("STATUS-SLACK-NO-PAD: the l_retire connection has no landing pad wire")
    if other:
        raise ValueError(f"STATUS-SLACK-PAD-UNPROVEN {other[0]}: l_retire pin without a landing pad ({len(other)} such pins)")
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
    if rv > mx:
        errs.append(f"STATUS-SLACK-EXCEEDED class=rv depth={rv} > max={mx} (rd_v is a pure idle term of su8, same slack as busy)")
    return errs


if __name__ == "__main__":
    rtl = open(sys.argv[1]).read()
    dep = dict(a.split("=") for a in sys.argv[2:])
    try:
        e = check(rtl, {k: int(v) for k, v in dep.items()})
    except ValueError as x:                 # an l_retire connection it cannot read is never a pass: say so and stop (exit 2)
        print(f"STATUS-SLACK NOT-CHECKED {sys.argv[1]}: {x}")
        sys.exit(2)
    for x in e:
        print(x)
    print(f"max_busy_depth={max_busy_depth(rtl)} pads={sorted(set(retire_pad_depths(rtl).values()))}")
    sys.exit(1 if e else 0)
