# Guide clip for QC tiles: global-route guide boxes of DATA nets on M10/M11 are moved onto M9 (same x/y footprint), so the detail router (which follows the
# guides stored in the tile db) is not guided onto M10/M11 for data signals.  Clock nets (ck_*), reset/START nets (landing_start_*, rst*, reset, start) are untouched.
# RESET_AS_CLOCK=1 (odb mode): clock (ck_*, some are typed SIGNAL in the tile db) and reset/START nets get sigType CLOCK so that `set_routing_layers -signal M2-M9 -clock M2-M13` keeps them (and clocks) on the upper layers
# while data nets stay on M2-M9 (the router follows layers by net type; guides alone do not stop it leaving them).
# BLOCK_UPPER=1 (odb mode): M10/M11 (BLOCK_LAYERS) routing obstructions over every gcell (GCELL_NM=2700) not touched by a guide of a kept net, so data nets cannot be routed
# up there even off-guide; kept nets still find their guide gcells free.
# Env: IN OUT (odb)  [FROM=M10,M11] [TO=M9] [KEEP_RE=...]  [GUIDE_IN GUIDE_OUT: text mode on a route.guide file instead of a db]
import os, re, sys

KEEP_RE = r"^ck_|rst|reset|start"


def keep(net, keep_re=KEEP_RE):
    return re.search(keep_re, net) is not None


def reset_start(net):
    """reset/START data-path exception nets (allowed on M10-M11): not a ck_ clock, name has rst / reset / start."""
    return not net.startswith("ck_") and re.search(r"rst|reset|start", net) is not None


def blocked_rects(die, boxes, g):
    """Rects (x0, y0, x1, y1) that cover the die area except every g-aligned gcell touched by a box of `boxes`; row-merged.  Used to stop the router from entering
    M10/M11 gcells that no clock/reset/START guide needs (the router leaves the guides of a data net when it likes, DRT-0155 only checks the layer range)."""
    free = set()
    for x0, y0, x1, y1 in boxes:
        for i in range(x0 // g, (x1 - 1) // g + 1):
            for j in range(y0 // g, (y1 - 1) // g + 1): free.add((i, j))
    i0, i1, j0, j1 = die[0] // g, (die[2] - 1) // g, die[1] // g, (die[3] - 1) // g
    out = []
    for j in range(j0, j1 + 1):
        i = i0
        while i <= i1:
            if (i, j) in free: i += 1; continue
            s = i
            while i <= i1 and (i, j) not in free: i += 1
            out.append((max(s * g, die[0]), max(j * g, die[1]), min(i * g, die[2]), min((j + 1) * g, die[3])))
    return out


def clip_text(text, frm=("M10", "M11"), to="M9", keep_re=KEEP_RE):
    """route.guide text (net name, '(', 'x0 y0 x1 y1 Mn' lines, ')') -> (new text, boxes moved); duplicate boxes made by the move are dropped."""
    out, net, moved, seen = [], None, 0, set()
    for line in text.splitlines():
        t = line.split()
        if len(t) == 5 and net is not None and not keep(net, keep_re):
            if t[4] in frm:
                t[4] = to; moved += 1
            key = tuple(t)
            if key in seen and t[4] == to: continue
            seen.add(key); line = " ".join(t)
        elif len(t) == 1 and t[0] not in "()":
            net, seen = t[0], set()
        out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else ""), moved


def main():
    if os.environ.get("GUIDE_IN"):
        new, n = clip_text(open(os.environ["GUIDE_IN"]).read(), tuple(os.environ.get("FROM", "M10,M11").split(",")), os.environ.get("TO", "M9"), os.environ.get("KEEP_RE", KEEP_RE))
        open(os.environ["GUIDE_OUT"], "w").write(new); print("GUIDECLIP boxes moved", n, flush=True); return
    import odb
    db = odb.dbDatabase.create(); odb.read_db(db, os.environ["IN"]); tech = db.getTech(); blk = db.getChip().getBlock()
    frm = set(os.environ.get("FROM", "M10,M11").split(",")); to = tech.findLayer(os.environ.get("TO", "M9")); kr = os.environ.get("KEEP_RE", KEEP_RE)
    moved = kept = retyped = 0
    for net in blk.getNets():
        if os.environ.get("RESET_AS_CLOCK") == "1" and keep(net.getName(), kr) and net.getSigType() == "SIGNAL":
            net.setSigType("CLOCK"); retyped += 1
        gs = [g for g in net.getGuides() if g.getLayer().getName() in frm]
        if not gs: continue
        if keep(net.getName(), kr): kept += len(gs); continue
        for g in gs:
            b = g.getBox(); cong = g.isCongested(); term = g.isConnectedToTerm(); jmp = g.isJumper()
            odb.dbGuide.destroy(g)
            n = odb.dbGuide.create(net, to, to, b, cong)
            n.setIsConnectedToTerm(term); n.setIsJumper(jmp); moved += 1
    nobs = 0
    if os.environ.get("BLOCK_UPPER") == "1":
        g = int(os.environ.get("GCELL_NM", "2700")); die = blk.getDieArea(); d = (die.xMin(), die.yMin(), die.xMax(), die.yMax())
        for ln in os.environ.get("BLOCK_LAYERS", "M10,M11").split(","):
            lay = tech.findLayer(ln); boxes = []
            for net in blk.getNets():
                if keep(net.getName(), kr):
                    for gd in net.getGuides():
                        if gd.getLayer().getName() == ln: b = gd.getBox(); boxes.append((b.xMin(), b.yMin(), b.xMax(), b.yMax()))
            for r in blocked_rects(d, boxes, g): odb.dbObstruction.create(blk, lay, *r); nobs += 1
    print("GUIDECLIP obstructions", nobs, "boxes moved", moved, "kept (clock/reset/START)", kept, "ck_/reset/START nets retyped CLOCK", retyped, flush=True)
    odb.write_db(db, os.environ["OUT"]); sys.stdout.flush(); os._exit(0)


if __name__ == "__main__":
    main()
