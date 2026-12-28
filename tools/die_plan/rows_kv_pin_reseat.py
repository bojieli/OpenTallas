#!/usr/bin/env python3
"""rows_kv_pin_reseat.py PLAN_IN RTL_DIR PLAN_OUT --types T [T ...]

SF-KV-PV 12-27: a pass-through station chain whose rank points were planned from a start other than the lane's face pin
has a first hop over the reach, although its rank count covers the path.  This row re-seats the ranks of such a chain
from the pin: SAME rank count, same netlist, 0 added cycles.  Only regs_um, from_um and note of that internal_stations
entry change.  An entry with any other key (bit_sites_um, ...), a netlist rank count unlike the plan's, or an assign
reading a middle rank leaves the chain alone.  The pin is the die port window (or the bus's own pin_um); the path is pin -> the old ranks from the best
join index -> to_um.  Ranks skip hard-core footprints.

A chain is left alone (and listed with the reason in the receipt) when it is not a plain pass-through: the first rank
reads anything but lane boundary flops, a middle rank has a second reader, the plan holds more than one entry for the
bus, there is no to_um, or no same-count seating keeps every hop (pin -> rank 0 and rank -> rank -> to_um) <= 405 um.
Writes PLAN_OUT and PLAN_OUT.receipt.json (plan_in sha); never touches PLAN_IN; refuses an existing PLAN_OUT.
Not a density check: run station_plan_gate.py on PLAN_IN and PLAN_OUT and drop a type that got worse."""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import relay_branch as RB  # noqa: E402

REACH = 405.0
STEP = 4.0
# the only entry keys a re-seat keeps consistent; any other (bit_sites_um, ...) seats flops by itself: chain left
PLAIN = {"conn", "regs_um", "from_um", "to_um", "note", "launch", "capture", "bits"}
SCHEMA = "opentallas.rows_kv_pin_reseat.v1"
OPP = dict(N="S", S="N", E="W", W="E")


def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def pins(J, t, bus):
    """per-bit local pin points of the input lane bus of type t (first instance); [] when unknown"""
    T = J["partition_types"][t]
    W, H = T["outline_um"]
    b = next((x for x in T["buses"] if x["name"] == bus and x["dir"] == "in"), None)
    if b and b.get("pin_um"):
        return [{"N": (a, H), "S": (a, 0), "W": (0, a), "E": (W, a)}[b["face"]] for a in b["pin_um"]]
    out = []
    for part in [p for p in J["partitions"] if p["type"] == t]:
        qs = [q for q in J["ports"] if q.get("face") and q.get("window_um")
              and q["dst"]["part"] == part["name"] and q["dst"]["bus"] == bus]
        if len(qs) != 1:
            return []
        q, o = qs[0], part["orient"]
        ox, oy = part["origin_um"]
        lo, hi = q["window_um"]
        face = OPP[q["face"]]
        fx, fy = o in ("MY", "R180"), o in ("MX", "R180")
        if (fy and face in "NS") or (fx and face in "EW"):
            face = OPP[face]
        for i in range(q["width"]):          # every instance: the master must reach all of them
            a = lo + (hi - lo) * i / max(1, q["width"] - 1)
            if face in "NS":
                x = a - ox
                out.append((W - x if fx else x, H if face == "N" else 0))
            else:
                y = a - oy
                out.append((W if face == "E" else 0, H - y if fy else y))
    return out


def boxes(T):
    out = []
    for c in T.get("hard_cores", []):
        (x, y), (w, h) = c["origin_um"], c["outline_um"]
        if c.get("orient") in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        out.append((x, y, x + w, y + h))
    return out


def inside(p, B):
    return any(b[0] + 0.5 < p[0] < b[2] - 0.5 and b[1] + 0.5 < p[1] < b[3] - 0.5 for b in B)


def at(path, s):
    for a, b in zip(path, path[1:]):
        d = md(a, b)
        if s <= d + 1e-9:
            dx, dy = abs(b[0] - a[0]), abs(b[1] - a[1])
            if s <= dx:          # x first, then y
                return [a[0] + (s if b[0] >= a[0] else -s), a[1]]
            return [b[0], a[1] + ((s - dx) if b[1] >= a[1] else -(s - dx))]
        s -= d
    return list(path[-1])


def seat(pp, regs, to, B, reach=REACH):
    """-> (new regs, start point) with the same count, or (None, reason)"""
    n = len(regs)
    xs, ys = sorted(p[0] for p in pp), sorted(p[1] for p in pp)
    p0 = [xs[len(xs) // 2], ys[len(ys) // 2]]
    old = [list(r) for r in regs] + [list(to)]

    def plen(path):
        return sum(md(a, b) for a, b in zip(path, path[1:]))

    why = "no join"
    for i in sorted(range(len(old)), key=lambda i: md(p0, old[i]) + plen(old[i:])):
        path = [p0] + old[i:]
        tot = plen(path)
        legal = [(s, p) for s, p in ((STEP * k, at(path, STEP * k)) for k in range(1, int(tot // STEP) + 1))
                 if not inside(p, B)]
        first = [(s, p) for s, p in legal if max(md(q, p) for q in pp) <= reach]
        if not first:
            why = "no legal first rank within reach of every pin"
            continue

        def greedy(h):
            c = [x for x in first if x[0] <= h]
            if not c:
                return None
            got = [c[-1]]
            while tot - got[-1][0] > h:
                nx = [x for x in legal if got[-1][0] < x[0] <= got[-1][0] + h]
                if not nx or len(got) >= n:
                    return None
                got.append(nx[-1])
            return got

        if len(first) == 0 or greedy(reach) is None:
            why = "needs more ranks"
            continue
        lo, hi = 1.0, reach
        while hi - lo > 2:
            m = (lo + hi) / 2
            lo, hi = (lo, m) if greedy(m) else (m, hi)
        got = greedy(hi)
        while len(got) < n:                  # spare ranks split the largest gap
            pos = [0.0] + [s for s, _ in got] + [tot]
            for k in sorted(range(len(pos) - 1), key=lambda k: pos[k] - pos[k + 1]):
                mid = (pos[k] + pos[k + 1]) / 2
                cand = [x for x in (first if k == 0 else legal) if pos[k] <= x[0] <= pos[k + 1]]
                if cand:
                    got = sorted(got + [min(cand, key=lambda x: abs(x[0] - mid))])
                    break
            else:
                break
        new = [[round(v, 3) for v in p] for _, p in got]
        chain = new + [list(to)]
        if len(new) == n and max(md(q, new[0]) for q in pp) <= reach + 1e-6 and \
                all(md(a, b) <= reach + 1e-6 for a, b in zip(chain, chain[1:])) and not any(inside(p, B) for p in new):
            return new, [round(v, 3) for v in p0]
        why = "seating failed the check"
    return None, why


def chain_feeds(N):
    """{out bus: [lane]} of the pass-through chains, {out bus: reason} of the others"""
    ist = {}
    for k, s in enumerate(N.st):
        m = s["kind"] != "assign" and re.fullmatch(r"u_ist_(o_\w+?)_(\d+)", s["inst"])
        if m:
            ist.setdefault(m[1], {})[int(m[2])] = k
    lane_q = {}
    for k, s in enumerate(N.st):
        if s["kind"] != "assign" and s["inst"].startswith("u_bin_i_"):
            lane_q[s["ports"].get("q", "").strip("{}").strip()] = s["inst"][len("u_bin_"):]
    feeds, bad = {}, {}
    for c, ks in ist.items():
        d = N.st[ks.get(0, -1)]["ports"].get("d", "") if 0 in ks else ""
        words = set(re.findall(r"[A-Za-z_]\w*", re.sub(r"\[[^\]]*\]|\d+'[bdh]\w+", " ", d)))
        if not words & set(lane_q):
            continue                          # not fed by a lane: not this row's case
        if words - set(lane_q):
            bad[c] = "first rank reads more than lane boundary flops"
            feeds[c] = sorted(lane_q[w] for w in words & set(lane_q))
            continue
        for i in sorted(ks)[:-1]:
            q = N.st[ks[i]]["ports"].get("q", "").strip("{}").strip()
            other = [N.st[x].get("inst") or f"assign {N.st[x]['lhs']}" for x in N.consumers(q)
                     if x != ks[i] and x != ks.get(i + 1)]
            if other:
                bad[c] = f"rank {i} has a second reader {other[0]}"
                break
        feeds[c] = sorted(lane_q[w] for w in words)
    return feeds, bad, {c: sorted(ks) for c, ks in ist.items()}


def reseat_type(J, t, N):
    T = J["partition_types"][t]
    B = boxes(T)
    feeds, bad, idx = chain_feeds(N)
    seated = T.get("relay_rank_sites", {})
    moves, left = [], {}
    for c in sorted(set(feeds) | set(bad)):
        E = [e for e in T.get("internal_stations", []) if e.get("conn") == "bus:" + c and e.get("regs_um")]
        if not E:
            continue
        regs = E[0]["regs_um"]
        lanes = feeds.get(c) or []
        pp = [p for lane in lanes for p in pins(J, t, lane)]
        if pp and max(md(p, regs[0]) for p in pp) <= REACH:
            continue                          # already within reach: not touched
        if c in bad:
            left[c] = bad[c]
        elif len(E) != 1:
            left[c] = f"{len(E)} plan entries"
        elif not pp:
            left[c] = "no pin data"
        elif set(E[0]) - PLAIN:
            left[c] = "entry has its own seats: " + ", ".join(sorted(set(E[0]) - PLAIN))
        elif any(c in k for k in seated):
            left[c] = "ranks seated by relay_rank_sites"
        elif idx[c] != list(range(len(regs))):
            left[c] = f"netlist has {len(idx[c])} ranks, plan {len(regs)}"
        elif not E[0].get("to_um"):
            left[c] = "no to_um"
        else:
            new, p0 = seat(pp, regs, E[0]["to_um"], B)
            if new is None:
                left[c] = p0
                continue
            moves.append(dict(type=t, conn=E[0]["conn"], lanes=lanes, ranks=len(regs), from_um=p0,
                              old_regs_um=regs, regs_um=new))
            E[0]["regs_um"], E[0]["from_um"] = new, p0
            E[0]["note"] = (E[0].get("note", "") + " | SF-KV-PV 12-27: ranks re-seated from the face pin, same count")
    return moves, left


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("plan_in")
    ap.add_argument("rtl_dir")
    ap.add_argument("plan_out")
    ap.add_argument("--types", nargs="+", required=True)
    a = ap.parse_args(argv)
    out = Path(a.plan_out)
    if out.exists():
        sys.exit(f"STOP {out} exists")
    raw = Path(a.plan_in).read_bytes()
    J = json.loads(raw)
    moves, left = [], {}
    for t in a.types:
        f = next((p for p in (Path(a.rtl_dir) / f"{t}_part.sv", Path(a.rtl_dir) / f"{t}.sv") if p.exists()), None)
        if f is None:
            sys.exit(f"STOP no netlist of {t} in {a.rtl_dir}")
        m, left[t] = reseat_type(J, t, RB.Netlist(f.read_text()))
        moves += m
        print(f"{t}: {len(m)} chains re-seated, {len(left[t])} left")
    body = (json.dumps(J, separators=(",", ":")) + "\n").encode()
    out.write_bytes(body)
    Path(str(out) + ".receipt.json").write_text(json.dumps(dict(
        schema=SCHEMA, tool=Path(__file__).name, plan_in=str(Path(a.plan_in).resolve()),
        plan_in_sha256=hashlib.sha256(raw).hexdigest(), out=str(out.resolve()),
        out_sha256=hashlib.sha256(body).hexdigest(), types=a.types, moves=moves, left=left,
        utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())), indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
