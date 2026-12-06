#!/usr/bin/env python3
"""rows_kv_pvreseat.py PLAN_IN PLAN_OUT EVENT.json --repo ROOT [--types T1,T2] [--jobs N]

KV-STREET 11-29 pv-family row (FABLE KV pv GRT review, lanes/KV-STREET-PVREVIEW-1129.md): positions / orients only, never a core shape.
  C1 each join core is centred between the pair cores below and above it (604.8 -> 578.88: 25.92 um lower, strips 51.8 / 51.8 um);
  C2 a pair core closer than EDGE_MIN to the type outline in x moves DX = 21.6 um inward (edge strip 14.7 -> 36.3 um);
  C3 a pair core whose signal-pin face points away from its join is mirrored about its horizontal axis (R0 <-> MX, MY <-> R180);
     the pins keep their x order.
Everything else follows through the street_rule legalize pipeline (core_place.write_type riding coordinates and stations, free_remap,
re-site of points under moved cores, ft-hop / reach / EQ guards, clock tap repair, reset re-select, G0): this script only replaces the
legalizer's move solver by the targets above.
"""
import argparse
import sys
from pathlib import Path

G = 4.32
DX = 21.6
EDGE_MIN = 35.0


def targets(t):
    """-> ({inst: [x, y]}, {inst: 'MX'}) of the pv type t"""
    W = float(t["outline_um"][0])
    cores = t["hard_cores"]
    pairs = [h for h in cores if h.get("module") == "kv3_pv_pair"]
    joins = [h for h in cores if "pv_join" in h.get("module", "")]
    move, flip, newj = {}, {}, []
    for j in joins:
        x, y = j["origin_um"]
        w, h = j["outline_um"]
        col = [p for p in pairs if p["origin_um"][0] < x + w and x < p["origin_um"][0] + p["outline_um"][0]]
        below = [p["origin_um"][1] + p["outline_um"][1] for p in col if p["origin_um"][1] < y]
        above = [p["origin_um"][1] for p in col if p["origin_um"][1] > y]
        if not below or not above:
            raise SystemExit(f"{j['inst']}: no pair core below and above the join")
        ny = round(round((max(below) + min(above) - h) / 2 / G) * G, 4)
        if ny != round(y, 4):
            move[j["inst"]] = [x, ny]
        newj.append((x, ny, w, h))
    for p in pairs:
        x, y = p["origin_um"]
        w, h = p["outline_um"]
        nx = x
        if x < EDGE_MIN:
            nx = round(x + DX, 4)
        elif W - (x + w) < EDGE_MIN:
            nx = round(x - DX, 4)
        if nx != x:
            move[p["inst"]] = [nx, y]
        j = min((j for j in newj if x < j[0] + j[2] and j[0] < x + w), key=lambda j: abs(j[1] - y))
        face_up = p.get("orient", "R0") in ("MX", "R180")          # the LEF signal face is the bottom one in R0
        if face_up != (y + h / 2 < j[1] + j[3] / 2):
            flip[p["inst"]] = "MX"
    # a small ring / landing core beside a moved column that the move would cover moves with it (same dx)
    for c in cores:
        if c in pairs or c in joins:
            continue
        cx, cy = c["origin_um"]
        cw, ch = c["outline_um"]
        for p in pairs:
            if p["inst"] not in move or move[p["inst"]][0] == p["origin_um"][0]:
                continue
            nx, ny = move[p["inst"]]
            w, h = p["outline_um"]
            if cx < nx + w + G and nx < cx + cw + G and cy < ny + h and ny < cy + ch:
                move[c["inst"]] = [round(cx + nx - p["origin_um"][0], 4), cy]
                break
    return move, flip


def rebalance(SR, t, base, reach=405.0, rounds=12, span=240.0, step=4.32):
    """ft hops a re-sited register left over max(base hop, reach): re-place a register of the over hop, with its bit-site row, at the
    nearest free point that lowers the larger excess of its two hops (0 cycles).  base = ft_hops of the unmoved type.  -> [records]"""
    W, H = t["outline_um"]
    boxes = SR._core_rects(t)

    def free(p):
        return 0 <= p[0] <= W and 0 <= p[1] <= H and not any(r[0] - 0.5 < p[0] < r[2] + 0.5 and r[1] - 0.5 < p[1] < r[3] + 0.5 for r in boxes)

    def l1(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    out = []
    n = int(span / step)
    for k, f in enumerate(t.get("ft_slots") or []):
        regs = [r for r in f.get("regs_um") or [] if isinstance(r, list)]
        if not regs:
            continue
        sites = f.get("bit_sites_um") or []
        off = len(regs) - len(sites)
        a = SR.RS.face_point(W, H, f.get("in_face", "W"), f.get("in_window_um"))
        b = SR.RS.face_point(W, H, f.get("out_face", "E"), f.get("out_window_um"))
        lim = [max(x, reach) for x in base[k]]
        for _ in range(rounds):
            ch = [a] + [r[:2] for r in regs] + [b]
            hops = SR.ft_hops(dict(t, ft_slots=[f]))[0]
            if len(lim) != len(hops):
                break
            changed = False
            for j in sorted(range(len(hops)), key=lambda j: lim[j] - hops[j]):
                if not hops[j] > lim[j] + 0.01:
                    continue
                for i in (j - 1, j):
                    if not 0 <= i < len(regs):
                        continue
                    prev, p, nxt = ch[i], regs[i][:2], ch[i + 2]

                    def excess(q):
                        return max(l1(prev, q) - lim[i], l1(q, nxt) - lim[i + 1])

                    cur = excess(p)
                    row = i - off
                    srow = sites[row] if 0 <= row < len(sites) else []
                    cands = []
                    for ix in range(-n, n + 1):
                        for iy in range(-n, n + 1):
                            dx, dy = ix * step, iy * step
                            m = excess((p[0] + dx, p[1] + dy))
                            if m < cur - 0.5:
                                cands.append((round(max(m, 0.0), 3), abs(dx) + abs(dy), dx, dy))
                    for _m, _d, dx, dy in sorted(cands):
                        q = [round(p[0] + dx, 3), round(p[1] + dy, 3)]
                        pts = [[round(x[0] + dx, 3), round(x[1] + dy, 3)] for x in srow]
                        if free(q) and all(free(x) for x in pts):
                            out.append(dict(slot=k, reg=i, before=p, after=q))
                            regs[i][0], regs[i][1] = q
                            for x, y in zip(srow, pts):
                                x[0], x[1] = y
                            changed = True
                            break
                    if changed:
                        break
                if changed:
                    break
            if not changed:
                break
    return out


def install(SR, target_fn=None):
    target_fn = target_fn or targets
    import numpy as np
    state = {}

    def edge_flips(M, cores, W, H, cfg, windows=None):
        t = M.t
        move, flip = target_fn(t)
        pos = M.cbb[:, :2].copy()
        flips = {}
        for inst in set(move) | set(flip):
            i = M.idx[inst]
            k = M.cid[i]
            if len(M.CL[k]) != 1 or M.cfix[k]:
                raise SystemExit(f"{M.name}: {inst} is in a multi-core or fixed cluster")
            if inst in move:
                pos[k] = np.array(move[inst], float)
            flips[k] = dict(inst=inst, rel=flip.get(inst, "R0"))
        state["pos"] = pos
        state["hops"] = SR.ft_hops(t)
        return flips, None

    def one_pass(M, items, axis, W, H, cfg, partners, fixed_k, windows=None, fix_ft=False, grow=True):
        one_pass.relaxed = 0
        return state["pos"].copy(), (W if axis == "x" else H), [0.0] * len(items), []

    one_pass.relaxed = 0
    base_resite = SR.resite_under_cores

    def resite_under_cores(t, cfg):
        out = base_resite(t, cfg)
        return out + rebalance(SR, t, state["hops"], float(cfg.get("reach_limit_um", 405.0)))

    SR.resite_under_cores = resite_under_cores
    SR.edge_flips = edge_flips
    SR.one_pass = one_pass
    SR.legalize_type = SR._legalize_type          # one pass: the targets are relative to the base type


def main(argv=None, target_fn=None, *, reach=None, added_registers=4):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan_in")
    ap.add_argument("plan_out")
    ap.add_argument("event")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--types", help="default: every kv3_pv* type of the plan")
    ap.add_argument("--jobs", default="8")
    ap.add_argument("--bins-dir")
    ap.add_argument("--tools", help="die_plan tools directory holding street_rule.py (default: this file's directory)")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.tools or Path(__file__).resolve().parent)))
    import json
    import street_rule as SR
    install(SR, target_fn)
    types = a.types or ",".join(t for t in json.loads(Path(a.plan_in).read_text())["partition_types"] if t.startswith("kv3_pv"))
    cmd = ["legalize", a.plan_in, "--types", types, "--die", "qwen_kvsys", "--repo", a.repo, "--out-plan", a.plan_out,
           "--event", a.event, "--out", a.event + ".rows.json", "--rs-halving", "off", "--jobs", a.jobs,
           "--set", "rounds=1", "--set", "attempts=1", "--set", "face_passes=0", "--set", "resite_under=1", "--set", f"add_regs={added_registers}",
           "--bins-dir", a.bins_dir or str(Path(a.plan_out).resolve().parent / "street_rule_bins")]
    if reach is not None:
        cmd.extend(["--set", f"reach={reach}"])
    return SR.main(cmd)


if __name__ == "__main__":
    sys.exit(main())
