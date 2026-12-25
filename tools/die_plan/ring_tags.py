"""Forwarded-ring tags derived from the SDC's own clock definitions (TOOLFIX 12-23, COORD order).

The golden constraint.sdc carries '# OT_FWD_RING_INPUTS <fclk_in_X> <ports>' and optionally '# OT_FWD_RING_MIN <ps>' comment lines
(landing_contract.ring_input_sdc); signoff.fwd_ring_inputs / fwd_ring_min and hold_gate.tcl / vclk_measured_hold.tcl read ONLY those lines.  A
post-route SDC (6_final.sdc, kitless --allow-postroute-sdc) is written by the STA and has no comment lines, so every forwarded ring input was
timed against vclk (forwarded_excluded 8 instead of 16399).  The same information is in the clock definitions: a forwarded ring clock is a
'create_clock -name fclk_in_<X>' that is the -clock of at least one set_input_delay, and its ring ports are exactly the ports of those
delays (bit index folded to [*]).  No tolerance, no list of names: a clock with no input delay is not a ring input.  Comment lines only: the SDC's
semantics do not change."""
import re
import sys
from pathlib import Path

CLOCK_RX = re.compile(r"^\s*create_clock\b.*?-name\s+(?:\{(fclk_in_[^}\s]+)\}|(fclk_in_\S+))", re.M)
DELAY_RX = re.compile(r"^\s*set_input_delay\b(?P<body>.*)$", re.M)
CLK_RX = re.compile(r"-clock\s+(?:\[get_clocks\s+(?:\{(?P<a>[^}]+)\}|(?P<b>[^\]\s]+))\s*\]|\{(?P<c>[^}]+)\}|(?P<d>[^\s\[\]{}]+))")
PORT_RX = re.compile(r"\[get_ports\s+(?:\{(?P<a>[^}]+)\}|(?P<b>[^\]\s]+))\s*\]")
KIND_RX = re.compile(r"(?:^|\s)-(max|min)\b")
BIT_RX = re.compile(r"^(.*)\[(\d+)\]$")
TAG = "# OT_FWD_RING_INPUTS"
MIN_TAG = "# OT_FWD_RING_MIN"


class RingTagsError(ValueError):
    """an SDC form the derivation cannot read: refused, never silently read as 'no ring input'"""


def _rank(p):
    for i, pre in enumerate(("cland_dn_ready_", "cland_dn_fault_", "cland_fstart_in_")):
        if p.startswith(pre):
            return 1 + i, p
    return 0, p


def derive(sdc_text):
    """-> ([(clock, [selectors])] sorted by clock, ring_min or None).  ring_min is set only when every -min of every ring port is one value."""
    clocks = {m.group(1) or m.group(2) for m in CLOCK_RX.finditer(sdc_text)}
    ports, mins = {}, []
    for m in DELAY_RX.finditer(sdc_text):
        body = m.group("body")
        if body.rstrip().endswith("\\"):
            raise RingTagsError("set_input_delay line continued with a backslash (%s...): its clock and ports cannot be read line by line" % m.group(0).strip()[:80])
        c = CLK_RX.search(body)
        ck = next((g for g in c.group("a", "b", "c", "d") if g), None) if c else None
        if ck not in clocks:
            continue
        if re.search(r"\[get_ports\s+-", body) or re.search(r"\[get_ports\s+[^{\s\]]*\[", body):
            raise RingTagsError("ring set_input_delay with an option or an unbraced selector on clock %s (%s...): refused, not read as no delay" % (ck, body.strip()[:80]))
        for pm in PORT_RX.finditer(body):
            for p in (pm.group("a") or pm.group("b")).split():
                if p.endswith("[*]"):          # the golden SDC names the whole bus
                    ports.setdefault(ck, {}).setdefault(p[:-3], set()).update(("*", "**"))
                    continue
                b = BIT_RX.match(p)
                ports.setdefault(ck, {}).setdefault(b.group(1) if b else p, set()).add(b.group(2) if b else None)
        rest = PORT_RX.sub(" ", CLK_RX.sub(" ", body))
        val = next((float(t) for t in rest.split() if re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", t)), None)    # the value: before the flags (STA write) or after them (golden)
        kind = KIND_RX.search(rest)
        if kind and kind.group(1) == "min" and val is not None:
            mins.append(val)
    # a bus of several bits is 'name[*]'; a port that only ever shows [0] is a one-bit vector ([0:0], bit0_ports) = the scalar name of the golden tag
    sel = lambda base, idx: base + "[*]" if len(idx) > 1 else base
    tags = [(ck, sorted((sel(b, i) for b, i in ports[ck].items()), key=_rank)) for ck in sorted(ports)]
    return tags, (mins[0] if mins and len(set(mins)) == 1 else None)


def tag_lines(sdc_text, with_min=False):
    """the comment lines to add; [] when the SDC already carries any OT_FWD_RING line (never doubled, never overridden) or has no ring clock"""
    if any(ln.startswith((TAG + " ", MIN_TAG + " ")) for ln in sdc_text.splitlines()):
        return []
    tags, mn = derive(sdc_text)
    if not tags:
        return []
    out = ["# OT_FWD_RING_DERIVED from the create_clock / set_input_delay lines of this SDC (ring_tags.py); comments only"]
    if with_min and mn is not None:      # opt-in: a uniform -min cannot be told from the vclk overlay hold_in_min (same -85 on pv38472fb8), so it is not claimed by default
        out.append("%s %.4f" % (MIN_TAG, mn))
    out += ["%s %s %s" % (TAG, ck, " ".join(sel)) for ck, sel in tags]
    return out


def main(argv):
    txt = Path(argv[1]).read_text(errors="replace")
    print("\n".join(tag_lines(txt, with_min="--with-min" in argv)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
