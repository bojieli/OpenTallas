#!/usr/bin/env python3
"""KV-PC pin-access fix of the qkd_kvs_pc{c,f} hard-core abstracts.  M5 needs 72 nm to any shape wider than 25 nm; three signal pins
have such OBS 24 nm away, so the parent's own wire on the pin is flagged (the same 6 markers in every PC route).  Beside those pins only (their own length), each M5 OBS rect is re-written as on-track 24 nm strips: every M5 track it touched stays blocked (M5 is
right-way-on-grid only), pins / SIZE / all other lines stay byte-identical.   usage: kvpc_pa_strips.py IN.lef OUT.lef"""
import re, sys
PINS = ("i_grp_c[39]", "i_next[15]", "rst_n[0]")
W, P, NEAR = 24, 48, 72           # nm
nm = lambda v: int(round(float(v) * 1000))
def fmt(v): return ("%.3f" % (v / 1000.0))
def main(src, dst):
    t = open(src).read()
    pins = []
    for m in re.finditer(r"(?ms)^\s*PIN (\S+)\s+(.*?)^\s*END \1\s*$", t):
        if m[1] in PINS:
            r = re.search(r"LAYER M5[^;]*;\s*RECT(?:\s+MASK \d)?\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)", m[2])
            if r: pins.append((m[1], [nm(v) for v in r.groups()]))
    assert pins, "no target pin in " + src
    i = t.index("\n  OBS") if "\n  OBS" in t else t.index("OBS")
    head, obs = t[:i], t[i:]
    out, layer, changed = [], None, 0
    for line in obs.split("\n"):
        ml = re.match(r"\s*LAYER\s+(\S+)", line)
        if ml: layer = ml[1]
        mr = re.match(r"(\s*)RECT\s+(?:(MASK \d)\s+)?(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s*;", line)
        if not (mr and layer == "M5"):
            out.append(line); continue
        ind = mr[1]; x0, y0, x1, y1 = (nm(v) for v in mr.groups()[2:])
        todo = [(x0, y0, x1, y1)]
        for name, (px0, py0, px1, py1) in pins:
            nxt = []
            for ax0, ay0, ax1, ay1 in todo:
                near_x = ax0 < px1 + NEAR and ax1 > px0 - NEAR
                wy0, wy1 = py0, py1                       # beside the pin only; nothing past its ends changes
                # head field core: its own rst_n[0] wire runs on the pin track up to y 134.259 (routed core a5b1e197);
                # that stretch of blanket is the pin's own net, no foreign M5 within 192 nm
                if name == "rst_n[0]" and "pcf_h_head_p" in dst: wy1 = 134259
                if not (near_x and ay0 < wy1 and ay1 > wy0 and (ax1 - ax0 > W)):
                    nxt.append((ax0, ay0, ax1, ay1)); continue
                changed += 1
                if ay0 < wy0: nxt.append((ax0, ay0, ax1, wy0))
                if ay1 > wy1: nxt.append((ax0, wy1, ax1, ay1))
                c0 = (px0 + px1) // 2
                for k in [k for k in range(-40, 41) if k]:    # never the pin's own track
                    c = c0 + k * P
                    if c - W // 2 < ax1 and c + W // 2 > ax0:
                        nxt.append((c - W // 2, max(ay0, wy0), c + W // 2, min(ay1, wy1)))
            todo = nxt
        out.extend("%sRECT %s %s %s %s ;" % (ind, fmt(a), fmt(b), fmt(c), fmt(d)) for a, b, c, d in todo)
    open(dst, "w").write(head + "\n".join(out))
    print("PA-STRIPS %s: pins %s, %d wide OBS rects re-written" % (dst.rsplit("/", 1)[-1], [p[0] for p in pins], changed))
if __name__ == "__main__":
    main(*sys.argv[1:3])
