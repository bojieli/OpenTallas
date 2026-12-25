#!/usr/bin/env python3
"""dly_sites_check.py TABLE.tsv NETLIST.v [--allow-resolvable] [--rewrite OUT.tsv]

Cheap post-synthesis gate for the opt-in DLY latch site table (dly_latch_sites.tsv, written by dly_latch_sites.py from the
plan row dly_latch_sites).  Every instance the table names (latch, launch, capture: columns 1, 3, 4) must exist in the
synthesized netlist (1_2_yosys.v), else dly_latch_sites.tcl dies with OT_DLY_LATCH_SITE at pre-CTS.

The table is keyed when the plan is written; the netlist is named when the kit is synthesized.  Two parts of a name drift
with the bound plan: the pin->RAM/station stage count after "u_pd"/"u_fl_pd" (L), and for pvg<g>_p<k>_<depth>_sg<n> chains
the ASTK chain depth.  dly_latch_sites.tcl (resolve/lead_key) resolves a missing name to the single netlist instance that
differs only in those two numbers; this tool uses the same key, so "resolvable" here means the in-kit pass will cope.

Exit 0: every name is present exactly (or, with --allow-resolvable, present or uniquely resolvable).
Exit 1: the missing / ambiguous names are listed.  --rewrite writes the table with every resolvable name replaced by the
netlist name (stale names that cannot be resolved are kept, and still fail the exit code).  Exit 2: usage / input error.

Seat geometry (DLY-SEAT-CHECK 12-16, kv3_pv_v6):
  dly_sites_check.py geom TABLE.tsv [--macro-place macro_place.tcl --macro-size INST=WxH ...] [--macro-box NAME=x,y,w,h ...]
      [--plan PLAN.json --type T] [--master-width MASTER=W ...] [--relay-size WxH]
judges what is knowable at gen time, with no ODB: every seat (table cols 7, 8 = x, y um; width from the master, height 0.270) against
the macro footprints (place_macro sites of macro_place.tcl + the given sizes, or explicit boxes), against the plan's own relay_sites
(approximated by a --relay-size box, default 1.080 x 0.270) and against the other seats.  Well-tap cells do not exist at gen time and
are not predicted: ot_dly_site::validate (dly_latch_sites.tcl, run before the spread) judges those.  Exit 0 clean, 1 findings, 2 usage.
"""
import re
import sys

PREFIX = "u_bound."
SEAT_H_UM = 0.270
MASTER_W_UM = {"DLLx1_ASAP7_75t_R": 0.810, "DHLx1_ASAP7_75t_R": 0.810}   # ASAP7: 15 sites x 0.054; others via --master-width
RELAY_UM = (1.080, 0.270)                                                # DFFHQNx1 (20 sites): approximation of a relay_sites seat
_DEPTH = re.compile(r"^(.*u_(?:fl_)?pd)[0-9]+(_.*_pvg[0-9]+_p[0-9]+_)[0-9]+(_sg[0-9]+)$")
_LEAD = re.compile(r"^(.*u_(?:fl_)?pd)[0-9]+(_ramw?_.*|_.*_sg[0-9]+)$")
_TOKEN = re.compile(r"\\?u_bound\.(u_(?:fl_)?pd[A-Za-z0-9_]*)")


def lead_key(base):
    """Same normalisation as ot_dly_site::lead_key in dly_latch_sites.tcl (on the instance base name); "" if none."""
    m = _DEPTH.match(base)
    if m:
        return f"{m[1]}#{m[2]}#{m[3]}"
    m = _LEAD.match(base)
    return f"{m[1]}#{m[2]}" if m else ""


_FLOP = re.compile(r"^\.(?:q|r\\?\[0\\?\])(\$_DFF_P_)$")
_INST_FULL = re.compile(r"\\?(u_bound\.u_(?:fl_)?pd[A-Za-z0-9_]*\.(?:q|r\\?\[0\\?\])\$_DFF_P_)(?=[\s(;,)])")


def flop_forms(suffix):
    """DLY-SITE-SPELL: the plain spellings of a dly_keep flop suffix ('.q$_DFF_P_' / '.r[0]$_DFF_P_'); [] for anything else."""
    m = _FLOP.match(suffix)
    return [f".q{m[1]}", f".r[0]{m[1]}"] if m else []


def netlist_flops(text):
    """Plain full names of the dly_keep flop instances/nets in the netlist (backslash escapes of brackets dropped)."""
    return {n.replace("\\", "") for n in _INST_FULL.findall(text)}


def netlist_names(text):
    """Chain instance base names (u_pd*/u_fl_pd*, under u_bound.) occurring in the netlist; cell/pin suffixes dropped."""
    return set(_TOKEN.findall(text))


def split_field(field):
    """'u_bound.u_pd3_x_sg0.q$_DFF_P_' -> ('u_bound.', 'u_pd3_x_sg0', '.q$_DFF_P_')."""
    pre = PREFIX if field.startswith(PREFIX) else ""
    rest = field[len(pre):]
    m = re.match(r"[A-Za-z0-9_]+", rest)
    base = m[0] if m else rest
    return pre, base, rest[len(base):]


def build_index(names):
    idx = {}
    for n in names:
        k = lead_key(n)
        if k:
            idx.setdefault(k, []).append(n)
    return idx


def fix_suffix(stem, suffix, flops):
    """-> (suffix, '' | 'missing' | 'ambiguous').  Exact flop spelling wins; the other one resolves; both or neither fail."""
    forms = flop_forms(suffix.replace("\\", ""))
    if not forms or not flops:
        return suffix, ""
    have = [x for x in forms if stem + x in flops]
    if len(have) == 2:
        return suffix, "ambiguous" if suffix.replace("\\", "") not in have else ""
    if not have:
        return suffix, "missing"
    return (suffix if have[0] == suffix.replace("\\", "") else have[0]), ""


def check(table_lines, netlist):
    """-> (rows, misses, counts); rows = field lists with resolvable names replaced; misses = (line, col, old, status, new)."""
    names = netlist_names(netlist)
    flops = netlist_flops(netlist)
    index = build_index(names)
    rows, misses = [], []
    counts = {"present": 0, "resolved": 0, "missing": 0, "ambiguous": 0}
    for ln, line in enumerate(table_lines, 1):
        if not line.strip():
            continue
        f = line.split("\t")
        if len(f) != 8:
            raise ValueError(f"line {ln}: expected 8 tab fields, got {len(f)}")
        for col in (0, 2, 3):
            pre, base, suf = split_field(f[col])
            if base in names:
                suf2, bad = fix_suffix(pre + base, suf, flops)
                if bad:
                    counts[bad] += 1
                    misses.append((ln, col, f[col], bad, f[col]))
                elif suf2 != suf:
                    counts["resolved"] += 1
                    misses.append((ln, col, f[col], "resolved", pre + base + suf2))
                    f[col] = pre + base + suf2
                else:
                    counts["present"] += 1
                continue
            hits = index.get(lead_key(base), []) if lead_key(base) else []
            status = "resolved" if len(hits) == 1 else ("ambiguous" if hits else "missing")
            if status == "resolved":
                suf, bad = fix_suffix(pre + hits[0], suf, flops)
                status = bad or status
            counts[status] += 1
            new = pre + hits[0] + suf if status == "resolved" else f[col]
            misses.append((ln, col, f[col], status, new))
            f[col] = new
        rows.append(f)
    return rows, misses, counts


def _overlap(a, b):
    """(x0, x1, y0, y1) intersection of two (x0, y0, x1, y1) boxes in um; None when they do not overlap (touching is clear)."""
    x0, x1 = max(a[0], b[0]), min(a[2], b[2])
    y0, y1 = max(a[1], b[1]), min(a[3], b[3])
    return (x0, x1, y0, y1) if x0 < x1 - 1e-9 and y0 < y1 - 1e-9 else None


def _describe(o):
    return f"x {o[0]:.3f}..{o[1]:.3f} um ({o[1] - o[0]:.3f} um) y {o[2]:.3f}..{o[3]:.3f} um ({o[3] - o[2]:.3f} um)"


def seat_findings(table_lines, macros=(), relays=(), master_width=None, relay_um=RELAY_UM):
    """Gen-time seat geometry.  macros: (name, x, y, w, h) um; relays: (name, x, y) um, lower-left of the plan relay seat.
    -> finding strings, each naming the seat, the blocker and the overlap in um.  ValueError on a bad row or unknown master."""
    width = dict(MASTER_W_UM, **(master_width or {}))
    seats, out = [], []
    for ln, line in enumerate(table_lines, 1):
        if not line.strip():
            continue
        f = line.split("\t")
        if len(f) != 8:
            raise ValueError(f"line {ln}: expected 8 tab fields, got {len(f)}")
        if f[1] not in width:
            raise ValueError(f"line {ln}: unknown master {f[1]} width (pass --master-width {f[1]}=W)")
        x, y = float(f[6]), float(f[7])
        seats.append((ln, f[0], (x, y, x + width[f[1]], y + SEAT_H_UM)))
    blockers = [(f"macro {n} [{x:g},{y:g} {w:g}x{h:g} um]", (x, y, x + w, y + h)) for n, x, y, w, h in macros]
    blockers += [(f"plan relay_site {n} [{x:g},{y:g}]", (x, y, x + relay_um[0], y + relay_um[1])) for n, x, y in relays]
    for k, (ln, name, box) in enumerate(seats):
        for what, b in blockers:
            o = _overlap(box, b)
            if o:
                out.append(f"line {ln}: seat {name} at ({box[0]:.3f}, {box[1]:.3f}) blocked by {what}, overlap {_describe(o)}")
        for ln2, name2, box2 in seats[:k]:
            o = _overlap(box, box2)
            if o:
                out.append(f"line {ln}: seat {name} at ({box[0]:.3f}, {box[1]:.3f}) blocked by other seat {name2} "
                           f"(line {ln2}), overlap {_describe(o)}")
    return out


def _kv(arg):
    k, sep, v = arg.partition("=")
    if not sep:
        raise ValueError(f"expected KEY=VALUE, got {arg!r}")
    return k, v


def geom_main(args):
    """`geom` subcommand; see the module doc."""
    import json
    opts = {k: [] for k in ("--macro-place", "--macro-size", "--macro-box", "--plan", "--type", "--master-width", "--relay-size")}
    pos = []
    i = 0
    while i < len(args):
        if args[i] in opts and i + 1 < len(args):
            opts[args[i]].append(args[i + 1])
            i += 2
        else:
            pos.append(args[i])
            i += 1
    if len(pos) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        lines = open(pos[0]).read().split("\n")
        macros = []
        for a in opts["--macro-box"]:
            n, v = _kv(a)
            x, y, w, h = (float(t) for t in v.split(","))
            macros.append((n, x, y, w, h))
        if opts["--macro-place"]:
            sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
            from kit_gen_lint import macro_place_sites
            sites, unread = macro_place_sites(open(opts["--macro-place"][0]).read())
            if unread:
                raise ValueError(f"unreadable placement line(s) in macro_place.tcl: {unread[:3]}")
            sizes = {}
            for a in opts["--macro-size"]:
                n, v = _kv(a)
                w, h = (float(t) for t in v.lower().split("x"))
                sizes[n] = (w, h)
            for n, (x, y, o) in sorted(sites.items()):
                if n not in sizes:
                    print(f"DLY_SITES_GEOM note: macro {n} has no --macro-size, not judged")
                    continue
                w, h = sizes[n]
                if o in ("R90", "R270", "MXR90", "MYR90"):
                    w, h = h, w
                macros.append((n, x, y, w, h))
        relays = []
        if opts["--plan"]:
            if not opts["--type"]:
                raise ValueError("--plan needs --type")
            row = json.load(open(opts["--plan"][0]))["partition_types"][opts["--type"][0]]
            relays = [(k, float(v[0]), float(v[1])) for k, v in (row.get("relay_sites") or {}).items()]
        mw = {k: float(v) for k, v in (_kv(a) for a in opts["--master-width"])}
        ru = tuple(float(t) for t in opts["--relay-size"][0].lower().split("x")) if opts["--relay-size"] else RELAY_UM
        found = seat_findings(lines, macros, relays, mw, ru)
    except (OSError, ValueError, KeyError) as e:
        print(f"DLY_SITES_GEOM error: {e}", file=sys.stderr)
        return 2
    for f in found:
        print(f"DLY_SITES_GEOM {f}")
    print(f"DLY_SITES_GEOM {len(found)} finding(s); judged against {len(macros)} macro(s), {len(relays)} plan relay site(s) and the "
          f"other seats (well-tap cells are judged in-kit by ot_dly_site::validate)")
    print("DLY_SITES_GEOM " + ("FAIL" if found else "PASS"))
    return 1 if found else 0


def main(argv):
    if len(argv) > 1 and argv[1] == "geom":
        return geom_main(argv[2:])
    args = [a for a in argv[1:]]
    allow = "--allow-resolvable" in args
    out = None
    if "--rewrite" in args:
        i = args.index("--rewrite")
        out = args[i + 1]
        del args[i:i + 2]
    args = [a for a in args if a != "--allow-resolvable"]
    if len(args) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        lines = open(args[0]).read().split("\n")
        net = open(args[1], errors="replace").read()
        rows, misses, counts = check(lines, net)
    except (OSError, ValueError) as e:
        print(f"DLY_SITES_CHECK error: {e}", file=sys.stderr)
        return 2
    if out:
        with open(out, "w") as fh:
            fh.write("".join("\t".join(r) + "\n" for r in rows))
    bad = [m for m in misses if m[3] in ("missing", "ambiguous")]
    stale = [m for m in misses if m[3] == "resolved"]
    for ln, col, name, status, new in misses[:10]:
        print(f"DLY_SITES_CHECK {status} line {ln} col {col + 1}: {name}" + (f" -> {new}" if status == "resolved" else ""))
    if len(misses) > 10:
        print(f"DLY_SITES_CHECK ... {len(misses) - 10} more")
    print(f"DLY_SITES_CHECK {len(rows)} rows: {counts['present']} names present, {counts['resolved']} stale-but-resolvable, "
          f"{counts['missing']} missing, {counts['ambiguous']} ambiguous")
    if bad or (stale and not allow):
        print("DLY_SITES_CHECK FAIL")
        return 1
    print("DLY_SITES_CHECK PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
