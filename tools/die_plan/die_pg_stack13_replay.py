#!/usr/bin/env python3
"""die_pg_stack13_replay: offline replay of die_pg_stack13.build()'s seating loop (no OpenROAD, ~90 s, ~2 GB) and an independent
re-check of every pad it seats.  Reproduces the 12-23 real9test run exactly (564,059 pin rects, 124,337 jogs, 1,344 without
contact, 792 opposite_net_unseated with the old logic).

  die_pg_stack13_replay.py extract KIT_ABSTRACTS_DIR pins.json     M7 VDD/VSS pins + size of every kit LEF (stops at OBS)
  die_pg_stack13_replay.py replay  DATA_DIR [die_h_nm] [tools_dir]   DATA_DIR holds pins.json, insts.txt ("master inst" in
        combo.v order), places.txt ("inst x_um y_um orient" = combo.tcl ot_place), pg_blocked.json, name_map.json
Checks on the seated pads (opposite nets, box metric, the script's own both-full-width exception for M8/M9):
  M10/M11 spacing < 62, M8/M9 spacing < 120, VIA78 cut / M7-side metal outside its pin or M8 enclosure not covered by the pad,
  pad within 40 nm of the block's own M8/M9 metal (blocked list), pad outside its block instance."""
import collections, json, os, sys, time


def extract(lefdir, out):
    res = {}
    for fn in sorted(os.listdir(lefdir)):
        if not fn.endswith(".lef"):
            continue
        m, cur, layer, done, name = {"pins": {}}, None, None, set(), None
        for line in open(os.path.join(lefdir, fn)):
            t = line.split()
            if not t:
                continue
            if t[0] == "MACRO":
                name = t[1]
            elif t[0] == "SIZE":
                m["size"] = [round(float(t[1]) * 1000), round(float(t[3]) * 1000)]
            elif t[0] == "PIN":
                cur, layer = (t[1] if t[1] in ("VDD", "VSS") else None), None
            elif t[0] == "END" and len(t) > 1 and t[1] in ("VDD", "VSS"):
                done.add(t[1]); cur = None
            elif t[0] == "OBS":
                break
            elif cur and t[0] == "LAYER":
                layer = t[1]
            elif cur and t[0] == "RECT" and layer == "M7":
                m["pins"].setdefault(cur, []).append([round(float(v) * 1000) for v in t[1:5]])
            if len(done) == 2 and "size" in m:
                break
        res[name] = m
    json.dump(res, open(out, "w"))


def replay(data, die_h, tools):
    sys.path.insert(0, tools)
    import die_pg_stack13 as G
    pins = json.load(open(f"{data}/pins.json")); blk = json.load(open(f"{data}/pg_blocked.json"))
    names = G.master_names(json.load(open(f"{data}/name_map.json")), blk)
    places = {l.split()[0]: l.split() for l in open(f"{data}/places.txt")}
    insts = [l.split() for l in open(f"{data}/insts.txt")]
    rows = G.m14_rows(die_h, 1080)
    res, stats, unseated, rules, rects = G.PgPadReservations(), collections.Counter(), [], {}, []
    has_stagger = hasattr(G, "staggered_pins")
    t0 = time.time()
    for master, iname in insts:
        if master not in pins:
            continue
        w, h = pins[master]["size"]; _, X, Y, orient = places[iname]
        loc = (round(float(X) * 1000), round(float(Y) * 1000))
        bm = G.blocked_of(master, blk, names) or {}
        if master not in rules:
            native = [(n, tuple(r)) for n, rs in pins[master]["pins"].items() for r in rs]
            widths = G.pad_widths(native); lw = G.full_contact_lower_widths(native, widths); acc = G.narrow_pin_access(native)
            G.clear_lower_feature_edges(native, widths, lw, acc); cd = G.via78_cut_deltas(native, widths)
            rules[master] = widths, lw, acc, G.staggered_pins(native, widths, lw, acc) if has_stagger else {}
        widths, lower_widths, access, stagger = rules[master]
        for name, rs in pins[master]["pins"].items():
            for lp in rs:
                local = tuple(lp); pin = G.place_rect(orient, loc[0], loc[1], w, h, local)
                width = widths.get((name, local), G.PAD_W); lower = lower_widths.get((name, local), G.lower_pad_width(width))
                lc = (local[0] + local[2]) // 2; shift = access.get((name, local), lc) - lc; cx = None
                if shift:
                    lx = lc + shift; cx = loc[0] + (w - lx if orient in ("MY", "R180") else lx)
                col = next((v for kx, v in bm.items() if abs(int(kx) - lc) <= 2), ())
                col = [(loc[1] + h - b, loc[1] + h - a) if orient in ("MX", "R180") else (loc[1] + a, loc[1] + b) for a, b in col]
                got, why = G.contacts13(pin, name, loc[1], loc[1] + h, rows, [], col, 1080, (), res, width, access_x=cx, lower_width=lower)
                stats["pin_rects"] += 1
                kw = dict(stagger=stagger.get((name, local)), bounds=(loc[1], loc[1] + h)) if has_stagger else {}
                if not got:
                    j = G.jog13(pin, name, rows, [], col, (), reservations=res, width=width, access_x=cx, lower_width=lower, **kw)
                    if j:
                        x, yp, yr = j
                        r = G.M11_TOP_LANDING_HALF_HEIGHT if width != G.PAD_W else G.PAD_H // 2
                        res.add(name, x, min(yp, yr) - r, max(yp, yr) + r, width, pad_y=yp, lower_width=lower)
                        rects.append((name, "jog", x, yp, yr, width, lower, iname, pin, col, (loc[1], loc[1] + h)))
                        stats["jogged"] += 1
                        stats["jogged_in_overhang_tier"] += not pin[1] + G.PAD_H // 2 <= yp <= pin[3] - G.PAD_H // 2
                        stats["jogged_staggered"] += (name, local) in stagger
                    else:
                        stats["pin_rects_without_contact"] += 1; unseated.append((iname, name, pin))
                else:
                    for x, y in G.thin(got, 4):
                        r = G.PAD_H // 2
                        res.add(name, x, y - r, y + r, width, lower_width=lower)
                        rects.append((name, "dir", x, y, y, width, lower, iname, pin, col, (loc[1], loc[1] + h)))
                        stats["direct_stacks"] += 1
    print("replay", dict(stats), "seconds", round(time.time() - t0))
    check(G, rects, unseated)


def _viol(rs, S, skip_full):
    B = collections.defaultdict(list)
    for i, r in enumerate(rs):
        for bx in range((r[1] - S) // 1000, (r[3] + S) // 1000 + 1):
            for by in range((r[2] - S) // 1000, (r[4] + S) // 1000 + 1):
                B[bx, by].append(i)
    pairs = set()
    for lst in B.values():
        for a in lst:
            for b in lst:
                if b <= a or rs[a][0] == rs[b][0] or (skip_full and rs[a][6] == rs[b][6] == 288):
                    continue
                ra, rb = rs[a], rs[b]
                if max(rb[1] - ra[3], ra[1] - rb[3]) < S and max(rb[2] - ra[4], ra[2] - rb[4]) < S:
                    pairs.add((a, b))
    return len(pairs)


def check(G, R, unseated):
    up, lo = [], []
    bad_cut = bad_blk = bad_bounds = short_pins = 0
    for net, kind, x, yp, yr, w, lw, inst, pin, col, bnd in R:
        h = 100
        up.append((net, x - w // 2, min(yp, yr) - h, x + w // 2, max(yp, yr) + h, inst, lw))
        if kind == "jog":
            up.append((net, x - w // 2, yr - 110, x + w // 2, yr + 110, inst, lw))
        lo.append((net, x - lw // 2, yp - h, x + lw // 2, yp + h, inst, lw))
        cy = G.cut_y(pin, yp)
        short = pin[3] - pin[1] < 2 * G.VIA78_M7_HALF_HEIGHT
        short_pins += short
        bad_cut += not short and not (pin[1] + G.VIA78_M7_HALF_HEIGHT <= cy <= pin[3] - G.VIA78_M7_HALF_HEIGHT and abs(cy - yp) + G.VIA78_M8_HALF_HEIGHT <= h)
        bad_blk += any(a < yp + h + 40 and b > yp - h - 40 for a, b in col)
        bad_bounds += not (bnd[0] <= yp - h and yp + h <= bnd[1])
    print("seated pads", len(R), "| M10/M11 spacing<62:", _viol(up, 62, False), "| M8/M9 spacing<120:", _viol(lo, 120, True),
          "| VIA78 cut/enclosure bad:", bad_cut, "| pads within 40 nm of block M8/M9 metal:", bad_blk, "| pads outside instance:", bad_bounds,
          "| seated pads on pins shorter than the 54 nm VIA78 M7 metal (unchanged old behaviour, cut cannot fit):", short_pins, "| pins without contact:", len(unseated))


if __name__ == "__main__":
    if sys.argv[1] == "extract":
        extract(sys.argv[2], sys.argv[3])
    else:
        os.chdir(sys.argv[2])
        replay(".", int(sys.argv[3]) if len(sys.argv) > 3 else 17997120, sys.argv[4] if len(sys.argv) > 4 else os.path.dirname(os.path.abspath(__file__)))
