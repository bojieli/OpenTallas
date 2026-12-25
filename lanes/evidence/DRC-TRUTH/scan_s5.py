#!/usr/bin/env python3
"""scan_s5.py DEF OUT.json [LAYER=M4]: deck rule M4.S.5 / M5.S.5 on the MERGED parent routing of a DEF (regular nets only: wires, via pads, patches).
Per track every net's shapes are merged into intervals; two intervals on adjacent tracks (gap < 25 nm) that run in parallel for 1..43 nm are a site.
Not read: special nets, pins, macro metal.  Streams the DEF, plain python."""
import sys, re, json, collections
DEF, OUT = sys.argv[1], sys.argv[2]; LAYER = sys.argv[3] if len(sys.argv) > 3 else "M4"
HORIZ = LAYER in ("M2", "M4", "M6", "M8"); HW = {"M4": 12, "M5": 12}[LAYER]
PAD = {"M4": {"VIA34": (20, 12), "VIA45": (23, 12)}, "M5": {"VIA45": (12, 23), "VIA56": (12, 27)}}[LAYER]
tracks = collections.defaultdict(list)      # cross coordinate (centre) -> [(lo, hi, net)]
stats = collections.Counter(); unknown = collections.Counter()
tok = re.compile(r"\(|\)|[^\s()]+")
def add(x0, y0, x1, y1, net):
    if HORIZ:
        if y1 - y0 != 2 * HW: stats["odd_height"] += 1; return
        tracks[(y0 + y1) // 2].append((x0, x1, net))
    else:
        if x1 - x0 != 2 * HW: stats["odd_width"] += 1; return
        tracks[(x0 + x1) // 2].append((y0, y1, net))
def stmt(layer, body, net):
    t = tok.findall(body); i = 0; pts = []; last = None
    while i < len(t):
        if t[i] == "(":
            j = t.index(")", i); a = t[i + 1:j]; i = j + 1
            x = last[0] if a[0] == "*" else int(a[0]); y = last[1] if a[1] == "*" else int(a[1]); ext = int(a[2]) if len(a) > 2 else None
            last = (x, y); pts.append((x, y, ext))
        elif t[i] == "RECT":
            j = t.index(")", i); a = [int(v) for v in t[i + 2:j]]; i = j + 1
            if layer == LAYER and last: add(last[0] + a[0], last[1] + a[1], last[0] + a[2], last[1] + a[3], net); stats["patch"] += 1
        elif t[i] in ("MASK", "TAPERRULE", "STYLE"): i += 2
        elif t[i] in ("TAPER", "VIRTUAL"): i += 1
        else:
            v = t[i]; i += 1
            if last and (v in PAD):
                dx, dy = PAD[v]; add(last[0] - dx, last[1] - dy, last[0] + dx, last[1] + dy, net); stats["pad"] += 1
            elif last and v.upper().startswith("VIA") and LAYER[1] in v: unknown[v] += 1
    if layer == LAYER and len(pts) >= 2:
        for (xa, ya, ea), (xb, yb, eb) in zip(pts, pts[1:]):
            ea = HW if ea is None else ea; eb = HW if eb is None else eb
            if HORIZ and ya == yb and xa != xb:
                if xa > xb: xa, xb, ea, eb = xb, xa, eb, ea
                add(xa - ea, ya - HW, xb + eb, ya + HW, net); stats["wire"] += 1
            elif not HORIZ and xa == xb and ya != yb:
                if ya > yb: ya, yb, ea, eb = yb, ya, eb, ea
                add(xa - HW, ya - ea, xa + HW, yb + eb, net); stats["wire"] += 1
            else: stats["wrongway_or_point"] += 1
insec = False; net = None; buf = None; lay = None
with open(DEF, errors="replace") as f:
    for line in f:
        s = line.strip()
        if not insec:
            if s.startswith("NETS "): insec = True
            continue
        if s.startswith("END NETS"): break
        if s.startswith("- "): net = s.split()[1]; stats["nets"] += 1
        m = re.match(r"^(\+ ROUTED|\+ FIXED|NEW)\s+(\S+)\s+(.*)$", s)
        if m:
            stmt(m.group(2), m.group(3).rstrip(";"), net)
sites = []
keys = sorted(tracks)
def merge(iv):
    out = []
    for lo, hi, n in sorted(iv):
        if out and out[-1][2] == n and lo <= out[-1][1]: out[-1][1] = max(out[-1][1], hi)
        else: out.append([lo, hi, n])
    return out
merged = {}
for k in keys:
    by = collections.defaultdict(list)
    for lo, hi, n in tracks[k]: by[n].append((lo, hi, n))
    allv = []
    for n, iv in by.items(): allv += merge(iv)
    merged[k] = sorted(allv)
import bisect
for idx, k in enumerate(keys):
    for k2 in keys[idx + 1:]:
        gap = k2 - k - 2 * HW
        if gap >= 25: break
        if gap <= 0: continue
        A, B = merged[k], merged[k2]; starts = [b[0] for b in B]; j0 = 0
        for lo, hi, n in A:
            j = max(0, bisect.bisect_left(starts, lo) - 64)       # intervals of one net never overlap; different nets may: look back a little
            while j < len(B) and B[j][0] < hi:
                o0, o1 = max(lo, B[j][0]), min(hi, B[j][1])
                if 0 < o1 - o0 < 44: sites.append((o0, o1, k + HW, k2 - HW, n, B[j][2]))
                j += 1
json.dump(dict(layer=LAYER, stats=stats, unknown_vias=unknown, tracks=len(keys), sites=sites), open(OUT, "w"))
print(LAYER, dict(stats), "unknown vias", dict(unknown), "tracks", len(keys), "sites", len(sites), sorted(collections.Counter(s[1] - s[0] for s in sites).items())[:50])
