"""klayout -b -r: greedy M4 line-end repair by metal ADDITION (patch stub on the owning routed net), judged by the deck's own M4 section.
-rd gds=flat.gds -rd shapes=m4.json -rd deck=beol.lydrc -rd work=DIR -> DIR/edits.json (patches in nm), DIR/eval.log
A candidate is accepted only if its window has strictly fewer M4 markers and no marker that the untouched window does not have, the patch
touches no other-net M4 (PDN, pins and foreign nets), and accepted patches of one round are >= 600 nm apart; rounds repeat until no gain."""
import json, os, subprocess, re, pya
ly = pya.Layout(); ly.read(gds)
top = ly.top_cell(); dbu = ly.dbu; L = ly.find_layer(40, 0)
S = [tuple(s) for s in json.load(open(shapes))]
BAN = {(b[0], tuple(b[1])) for b in json.load(open(work + "/ban.json"))}      # (net, rect nm) of stubs that added a router-rule marker
src = open(deck, encoding="utf-8").read()
src = open(deck, encoding="utf-8").read()
sec = src[src.index("###   M4"):src.index("###   V4")]
rules = "\n".join(l for l in sec.replace("\r", "").split("\n") if l.startswith(("m4", "(m4"))).replace("&gt;", ">").replace("&lt;", "<").replace("&amp;", "&")
assert "M4.S.5" in rules and "M4.W.3" in rules
open(work + "/mini.drc", "w", encoding="utf-8").write("source($in_gds)\nreport(\"m4\", $report_file)\nm4 = input(40, 0)\n" + rules + "\n")
def nm(v): return int(round(v / 1000.0 / dbu))
m4 = pya.Region(top.begin_shapes_rec(L)); m4.merge()
EOL_FWD = 48
HX, HY, IX, IY = 700, 450, 260, 200      # clip half window, judged half window (nm)
def drc(tiles, tag):
    """tiles: [(cx, cy, patches)] -> per tile set of (category, bbox rel nm)"""
    o = pya.Layout(); o.dbu = dbu; c = o.create_cell("T"); lo = o.layer(40, 0)
    PX, PY, NC = 4000, 3000, 40
    for i, (cx, cy, pat) in enumerate(tiles):
        win = pya.Box(nm(cx - HX), nm(cy - HY), nm(cx + HX), nm(cy + HY))
        r = m4 & pya.Region(win)
        for p in pat:
            r += pya.Region(pya.Box(nm(p[0]), nm(p[1]), nm(p[2]), nm(p[3]))) & pya.Region(win)
        r.merge()
        # on-grid shift: multiples of the tile pitch keep every edge on the 1 nm grid
        t = pya.Trans(nm((i % NC) * PX - cx), nm((i // NC) * PY - cy))
        c.shapes(lo).insert(r.transformed(t))
    g, rep = "%s/%s.gds" % (work, tag), "%s/%s.lyrdb" % (work, tag)
    o.write(g)
    subprocess.check_call(["klayout", "-b", "-r", work + "/mini.drc", "-rd", "in_gds=" + g, "-rd", "report_file=" + rep], stdout=subprocess.DEVNULL)
    db = pya.ReportDatabase("x"); db.load(rep)
    res = [set() for _ in tiles]
    for cat in db.each_category():
        for it in db.each_item_per_category(cat.rdb_id()):
            v = next(it.each_value())
            p = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", v.to_s().split(":", 1)[1])]
            xs, ys = [q * 1000 for q in p[::2]], [q * 1000 for q in p[1::2]]
            mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
            gx, gy = int(round(mx / PX)), int(round(my / PY)); i = gy * NC + gx
            rx, ry = mx - gx * PX, my - gy * PY
            if 0 <= i < len(tiles) and abs(rx) <= IX and abs(ry) <= IY:
                res[i].add((cat.name().strip("'"), round(min(xs) - gx * PX), round(min(ys) - gy * PY), round(max(xs) - gx * PX), round(max(ys) - gy * PY)))
    return res
def full(tag):
    g, rep = "%s/%s.gds" % (work, tag), "%s/%s.lyrdb" % (work, tag)
    o = pya.Layout(); o.dbu = dbu; c = o.create_cell("T"); c.shapes(o.layer(40, 0)).insert(m4); o.write(g)
    subprocess.check_call(["klayout", "-b", "-r", work + "/mini.drc", "-rd", "in_gds=" + g, "-rd", "report_file=" + rep], stdout=subprocess.DEVNULL)
    db = pya.ReportDatabase("x"); db.load(rep); out = []
    for cat in db.each_category():
        for it in db.each_item_per_category(cat.rdb_id()):
            v = next(it.each_value())
            p = [float(x) * 1000 for x in re.findall(r"-?\d+(?:\.\d+)?", v.to_s().split(":", 1)[1])]
            out.append((cat.name().strip("'"), min(p[::2]), min(p[1::2]), max(p[::2]), max(p[1::2])))
    return out
def candidates(mk, fine=False):
    _, a, b, c, d = mk; mx, my = (a + c) / 2, (b + d) / 2
    near = [s for s in S if s[2] >= mx - 150 and s[0] <= mx + 150 and s[3] >= my - 130 and s[1] <= my + 130]
    tr = {}
    for s in near:
        tr.setdefault((s[4], s[1], s[3]), [])
    for s in S:
        k = (s[4], s[1], s[3])
        if k in tr:
            tr[k].append((s[0], s[2]))
    out = []
    for (net, y0, y1), iv in tr.items():
        if y1 - y0 != 24:
            continue
        u = []
        for l, h in sorted(iv):
            if u and l <= u[-1][1]:
                u[-1][1] = max(u[-1][1], h)
            else:
                u.append([l, h])
        for l, h in u:
            for end, sign, far in ((h, 1, int(a)), (l, -1, int(c))):
                if abs(end - mx) > 70:
                    continue
                tg = {far + sign * k for k in (44, 45, 48, 52, 60, 72)} | {end + sign * k for k in ((8, 12, 16, 20, 22, 24, 28, 32, 36, 40, 44, 48, 64, 96) if fine else (8, 16, 24, 40, 44, 48, 64, 96))}
                # LEF58 EOLKEEPOUT (router rule, forward 48 nm): the new tip keeps 48 nm to the next metal of another net on its track
                ahead = [(s[0] if sign > 0 else s[2]) for s in near if s[4] != net and s[1] < y1 and s[3] > y0 and (s[0] - end if sign > 0 else end - s[2]) > 0]
                room = min(ahead, key=lambda v: (v - end) * sign) - sign * EOL_FWD if ahead else None
                if room is not None:
                    tg = {t for t in tg if (t - room) * sign <= 0} | {room}
                for t in sorted(tg):
                    ln = (t - end) * sign
                    if 0 < ln <= 130:
                        out.append((ln, net, (min(end - sign * 1, t), y0, max(end - sign * 1, t), y1)))
    ok = []
    for ln, net, p in sorted(out):
        box = pya.Box(nm(p[0]), nm(p[1]), nm(p[2]), nm(p[3]))
        own = pya.Region()
        for s in near:
            if s[4] == net:
                own.insert(pya.Box(nm(s[0]), nm(s[1]), nm(s[2]), nm(s[3])))
        foreign = (m4 & pya.Region(box.enlarged(nm(1), nm(1)))) - own.sized(nm(1) )
        if foreign.is_empty() and (net, p) not in BAN:
            ok.append((net, p))
    return ok
edits = []
for rnd in range(8):
    M = full("full%d" % rnd)
    print("ROUND", rnd, "markers", len(M), {k: sum(1 for m in M if m[0] == k) for k in {m[0] for m in M}}, flush=True)
    if not M:
        break
    tiles, meta = [], []
    for j, m in enumerate(M):
        cx, cy = int((m[1] + m[3]) / 2), int((m[2] + m[4]) / 2)
        tiles.append((cx, cy, [])); meta.append((j, None, None))
        for net, p in candidates(m):
            tiles.append((cx, cy, [p])); meta.append((j, net, p))
    res = drc(tiles, "cand%d" % rnd)
    base, best = {}, {}
    for (j, net, p), r in zip(meta, res):
        if net is None:
            base[j] = r
        elif r < base[j] or (len(r) < len(base[j]) and r <= base[j]):
            key = (len(r), p[2] - p[0])
            if j not in best or key < best[j][0]:
                best[j] = (key, net, p)
    picked = []
    for j, (key, net, p) in sorted(best.items(), key=lambda kv: kv[1][0]):
        if all(abs(p[0] - q[0]) > 600 or abs(p[1] - q[1]) > 400 for _, q in picked):
            picked.append((net, p))
    print("ROUND", rnd, "tiles", len(tiles), "fixable", len(best), "picked", len(picked), flush=True)
    if not picked:                    # no single stub helps: two stubs on two different tips (both tracks short of room)
        tiles, meta = [], []
        for j, m in enumerate(M[:12]):
            cx, cy = int((m[1] + m[3]) / 2), int((m[2] + m[4]) / 2)
            c = candidates(m, True)
            two = [(x, y) for k, x in enumerate(c) for y in c[k + 1:] if x[1][1] != y[1][1]]
            for x, y in two[:3000]:
                tiles.append((cx, cy, [x[1], y[1]])); meta.append((j, x, y))
        res = drc(tiles, "pair%d" % rnd) if tiles else []
        done = {}
        for (j, x, y), r in zip(meta, res):
            if len(r) < len(base.get(j, ())) and r <= base.get(j, set()):
                key = (len(r), x[1][2] - x[1][0] + y[1][2] - y[1][0])
                if j not in done or key < done[j][0]:
                    done[j] = (key, x, y)
        for j, (key, x, y) in sorted(done.items()):
            if all(abs(x[1][0] - q[0]) > 600 or abs(x[1][1] - q[1]) > 400 for _, q in picked[::2]):
                picked += [x, y]
        print("ROUND", rnd, "pair tiles", len(tiles), "fixable", len(done), "picked stubs", len(picked), flush=True)
    if not picked:
        for j, m in enumerate(M[:20]):
            print("  UNFIXED", m, "base", len(base.get(j, ())))
        break
    for net, p in picked:
        m4.insert(pya.Box(nm(p[0]), nm(p[1]), nm(p[2]), nm(p[3])))
        S.append((p[0], p[1], p[2], p[3], net, "stub"))
        edits.append(dict(net=net, rect=p))
    m4.merge()
M = full("final")
print("FINAL_M4", len(M), "edits", len(edits))
json.dump(dict(edits=edits, remaining=M), open(work + "/edits.json", "w"), indent=1)
