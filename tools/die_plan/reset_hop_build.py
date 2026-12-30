#!/usr/bin/env python3
"""RESET-HOP-BUILD: make every reset hop of a PLACED netlist at most --reach by construction.

reset_hop_build.tcl dumps the sequential cells of the database it runs in, this file decides which registers to duplicate
and where, and the Tcl applies it.  It works on the netlist and placement that the clock tree is about to be built on, so
there is no estimate from another build and no register name in any plan row.

  reset_hop_build.py DUMP ACTIONS REPORT.json [--reach 300] [--margin 20] [--max-loads 32] [--add-stages]

DUMP lines (tab separated):
  F  name x y outpin clock fixed    sequential cell (outpin: the output that carries the loads; QN inverts; fixed: 1 = FIRM /
                                    LOCKED, never moved: copies of it are made instead)
  D  name kind src x y inv          what feeds its data pin, through buffers / inverters: kind ff | port | logic
  B  x0 y0 x1 y1                    area no register can be placed in (hard macro, placement blockage)
  L  name load pin x y kind inv     leaf load of its output: kind async | macro | data (a D pin) | logic ; inv = inverters on
                                    the path from the output pin
ACTIONS lines:
  NEW  name src x y clock           a copy of register `src` (same data, reset and set nets)
  AT   name x y clock               move register `name` (clock: the tap net at the new place)
  MOVE load pin node inv            connect the load pin to the output of `node` (through an inverter when inv = 1)
  STAGE name src x y clock          as NEW; it is a pipeline stage (only with --add-stages: it adds one reset cycle)

Reset chain = registers that drive an asynchronous reset / set pin (or a macro reset pin), plus registers whose every data
load is a chain register.  A hop is chain register -> async pin, or chain register -> data pin of a chain register.
Copies are free (same release cycle).  A path from a fixed source (port capture register, or a register outside the chain)
to a sink, with n movable registers on it, can cover (n + 1) * reach; a longer one needs stages, which cost cycles: they are
reported as `need_stages` and the build stops unless --add-stages is given.
"""
import argparse
import json
import math
import re
import sys
from collections import defaultdict


class HopError(ValueError):
    pass


def l1(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def uv(p):
    return p[0] + p[1], p[0] - p[1]


def xy(u, v):
    return (u + v) / 2, (u - v) / 2


def parse(text):
    ffs, data, loads = {}, {}, defaultdict(list)
    for line in text.splitlines():
        f = line.split("\t")
        if f[0] == "F":
            ffs[f[1]] = dict(xy=(float(f[2]), float(f[3])), out=f[4], clock=f[5], fixed=f[6:7] == ["1"])
        elif f[0] == "D":
            data[f[1]] = dict(kind=f[2], src=f[3], xy=(float(f[4]), float(f[5])), inv=int(f[6]))
        elif f[0] == "L":
            loads[f[1]].append(dict(load=f[2], pin=f[3], xy=(float(f[4]), float(f[5])), kind=f[6], inv=int(f[7])))
    return ffs, data, loads


def parse_boxes(text):
    return [tuple(float(v) for v in f[1:5]) for f in (line.split("\t") for line in text.splitlines()) if f[0] == "B"]


def chain_of(ffs, data, loads):
    chain = {n for n in ffs if any(x["kind"] in ("async", "macro") for x in loads.get(n, ()))}
    grew = True
    while grew:
        grew = False
        for n in ffs:
            if n in chain:
                continue
            d = [x for x in loads.get(n, ()) if x["kind"] == "data"]
            # every data load is a chain register, or the register is a plain pipeline stage (fed straight by a register or
            # a port) that feeds one: the lane reset bit also drives other logic, and it is still on the reset path
            if d and (all(x["load"] in chain for x in d)
                      or (data.get(n, {}).get("kind") in ("ff", "port") and any(x["load"] in chain for x in d))):
                chain.add(n)
                grew = True
    return chain


class Build:
    def __init__(self, ffs, data, loads, reach, margin, max_loads, boxes=()):
        if not 0 <= margin < reach:
            raise HopError(f"margin {margin} um against a reach of {reach} um")
        self.ffs, self.data, self.loads = ffs, data, loads
        self.boxes = [b for b in boxes if b[2] > b[0] and b[3] > b[1]]
        self.reach, self.r, self.max_loads = reach, reach - margin, max_loads
        self.chain = chain_of(ffs, data, loads)
        self.actions = []
        # names of an earlier round of this build are taken
        self.serial = max([int(m) for n in ffs for m in re.findall(r"_rtap_hs?(\d+)", n)], default=0)
        self.moved = set()                           # registers this run moved: no longer a guide to the local clock tap
        self.pos = {n: f["xy"] for n, f in ffs.items()}
        # sinks of a node: [load, pin, xy, kind, inv]; data pins of chain registers are repointed when a copy is made
        self.sinks = {n: [dict(x) for x in loads.get(n, ()) if x["kind"] in ("async", "macro")
                          or (x["kind"] == "data" and x["load"] in self.chain)] for n in self.chain}

    def up(self, n):
        """the chain register that feeds n, or None when n hangs on a fixed source"""
        d = self.data.get(n)
        return d["src"] if d and d["kind"] == "ff" and d["src"] in self.chain else None

    def movable(self, n):
        d = self.data.get(n)
        return bool(d) and d["kind"] != "port"

    def source_xy(self, n):
        u = self.up(n)
        if u:
            return self.pos[u]
        d = self.data.get(n)
        return d["xy"] if d and d["kind"] in ("ff", "port") else self.pos[n]

    def order(self):
        """sinks first: a register is handled after every chain register it feeds (its copies are its sinks)"""
        kids = {n: {x["load"] for x in self.sinks[n] if x["kind"] == "data" and x["load"] in self.chain} - {n}
                for n in self.chain}
        done, out = set(), []
        for root in sorted(self.chain):
            stack = [(root, False)]
            seen = set()
            while stack:
                n, post = stack.pop()
                if post:
                    if n not in done:
                        done.add(n)
                        out.append(n)
                    continue
                if n in done or n in seen:
                    continue
                seen.add(n)
                stack.append((n, True))
                stack.extend((k, False) for k in sorted(kids[n]))
        return out

    # ---- depth: stages a fixed source needs so that (movable registers + 1) * reach covers every sink
    def depth_need(self):
        best = {}                                    # (head) -> stages needed on the paths below it
        for head in sorted(self.chain):
            if self.up(head) or not self.data.get(head) or self.data[head]["kind"] not in ("ff", "port"):
                continue
            src = self.data[head]["xy"]
            stack, need, far = [(head, 1 if self.movable(head) else 0, (head,))], 0, 0.0
            while stack:
                n, k, path = stack.pop()
                for x in self.sinks[n]:
                    if x["kind"] == "data":
                        if x["load"] not in path:
                            stack.append((x["load"], k + 1, path + (x["load"],)))
                        continue
                    d = l1(src, x["xy"])
                    # a sink the placed register already reaches needs nothing, whatever the source distance, only if the
                    # leg into that register is itself short
                    want = max(0, math.ceil(d / self.r - 1e-9) - 1 - k)
                    if want > need:
                        need, far = want, d
            if need:
                best[head] = (need, round(far, 1))
        return best

    def add_stages(self, head, n):
        """n copies of `head` in series between the fixed source and `head`; each is then a chain register of its own"""
        d = dict(self.data[head])
        src, here = d["xy"], self.pos[head]
        inverts = self.ffs[head]["out"] == "QN"
        prev = None
        for i in range(n):
            self.serial += 1
            name = f"{head}_rtap_hs{self.serial}"
            p = tuple(src[j] + (here[j] - src[j]) * (i + 1) / (n + 1) for j in range(2))
            self.ffs[name] = dict(self.ffs[head], xy=p, fixed=False)
            self.pos[name] = p
            self.chain.add(name)
            self.sinks[name] = []
            self.actions.append(("STAGE", name, head, p, self.clock_at(p, head)))
            if prev is None:
                self.data[name] = dict(d)            # same source net and inversion as head had: the copy keeps it
            else:
                self.data[name] = dict(kind="ff", src=prev, xy=self.pos[prev], inv=int(inverts))
                self.sinks[prev].append(dict(load=name, pin="D", xy=p, kind="data", inv=int(inverts)))
                self.actions.append(("MOVE", name, "D", prev, int(inverts)))
            prev = name
        # stage 0 takes head's own data net, inversions before it included, so head's data pin gets the same value back from the
        # last stage output: inverted exactly when that output is (QN).  d["inv"] is already inside the stages.
        inv = int(inverts)
        self.data[head] = dict(kind="ff", src=prev, xy=self.pos[prev], inv=inv)
        self.sinks[prev].append(dict(load=head, pin="D", xy=here, kind="data", inv=inv))
        self.actions.append(("MOVE", head, "D", prev, inv))

    def clock_at(self, p, src):
        """clock net of the nearest existing register: clk / clk_t<i> are taps of one clock, any other net is kept"""
        own = self.ffs[src]["clock"]
        if not re.fullmatch(r"clk(_t\d+)?", own):
            return own
        best = None
        for n, f in self.ffs.items():
            if n != src and n not in self.moved and "_rtap_h" not in n and re.fullmatch(r"clk(_t\d+)?", f["clock"]):
                key = (l1(f["xy"], p), n)
                if best is None or key < best[0]:
                    best = (key, f["clock"])
        return best[1] if best else own

    def pull(self):
        """top-down: a register farther than the reach from the register or port that feeds it moves toward it (its own far
        sinks then get copies, bottom-up); without this a stage the placer left beside its sinks keeps a long data leg"""
        for n in reversed(self.order()):
            if not self.movable(n) or self.ffs[n].get("fixed"):
                continue
            a, p = self.source_xy(n), self.pos[n]
            d = l1(a, p)
            if d <= self.reach - 2:
                continue
            q = tuple(a[j] + (p[j] - a[j]) * self.r / d for j in range(2))
            q = self.legal(q, [a], a)
            self.pos[n] = q
            self.moved.add(n)
            self.actions.append(("AT", n, q, self.clock_at(q, n)))
            for sinks in self.sinks.values():
                for x in sinks:
                    if x["kind"] == "data" and x["load"] == n:
                        x["xy"] = q

    def clusters(self, sinks):
        """greedy groups that fit one L1 ball of radius r, at most max_loads each"""
        side = 2 * self.r
        rest = sorted(sinks, key=lambda x: (uv(x["xy"]), x["load"], x["pin"]))
        out = []
        while rest:
            u0, v0 = uv(rest[0]["xy"])
            grp, lo_u, hi_u, lo_v, hi_v, keep = [], u0, u0, v0, v0, []
            for x in rest:
                u, v = uv(x["xy"])
                nu0, nu1, nv0, nv1 = min(lo_u, u), max(hi_u, u), min(lo_v, v), max(hi_v, v)
                if len(grp) < self.max_loads and nu1 - nu0 <= side + 1e-9 and nv1 - nv0 <= side + 1e-9:
                    grp.append(x)
                    lo_u, hi_u, lo_v, hi_v = nu0, nu1, nv0, nv1
                else:
                    keep.append(x)
            out.append(grp)
            rest = keep
        return out

    def seat(self, grp, anchor):
        """the point within r of every sink of the group that is nearest to the source"""
        us, vs = [uv(x["xy"])[0] for x in grp], [uv(x["xy"])[1] for x in grp]
        au, av = uv(anchor)
        p = xy(min(max(au, max(us) - self.r), min(us) + self.r), min(max(av, max(vs) - self.r), min(vs) + self.r))
        return self.legal(p, [x["xy"] for x in grp], anchor)

    def blocked(self, p, gap=2.0):
        return any(b[0] - gap < p[0] < b[2] + gap and b[1] - gap < p[1] < b[3] + gap for b in self.boxes)

    def legal(self, p, pts, anchor):
        """p, or when the legaliser would throw it out of a macro: the free point beside the boxes that keeps the sinks nearest"""
        if not self.blocked(p):
            return p
        cand, g = [], 2.0
        for x0, y0, x1, y1 in self.boxes:
            for q in [p, *pts]:
                qx, qy = min(max(q[0], x0 - g), x1 + g), min(max(q[1], y0 - g), y1 + g)
                cand += [(x0 - g, qy), (x1 + g, qy), (qx, y0 - g), (qx, y1 + g)]
        free = [q for q in cand + list(pts) if not self.blocked(q, gap=1.999)]
        if not free:
            return p
        far = lambda q: max((l1(q, s) for s in pts), default=0.0)
        return min(free, key=lambda q: (max(0.0, far(q) - self.r), l1(q, anchor), q))

    def fit(self, grp, anchor):
        """[(group, seat)]: a group whose only free seats are too far from some of its sinks is halved until each half fits"""
        p = self.seat(grp, anchor)
        if len(grp) == 1 or max(l1(p, x["xy"]) for x in grp) <= self.reach - 2:
            return [(grp, p)]
        us, vs = [uv(x["xy"])[0] for x in grp], [uv(x["xy"])[1] for x in grp]
        axis = 0 if max(us) - min(us) >= max(vs) - min(vs) else 1
        s = sorted(grp, key=lambda x: (uv(x["xy"])[axis], x["load"], x["pin"]))
        return self.fit(s[: len(s) // 2], anchor) + self.fit(s[len(s) // 2:], anchor)

    def place(self, n):
        sinks = self.sinks[n]
        here = self.pos[n]
        # only a hop that is really too long (or within 2 um of it) is touched; what is made is seated `margin` inside
        far = [x for x in sinks if l1(here, x["xy"]) > self.reach - 2]
        if not far:
            return
        if not self.movable(n):
            return                                   # a port capture register is never copied: verify() reports it
        anchor = self.source_xy(n)
        others = [x for x in self.loads.get(n, ()) if x["kind"] == "logic" or
                  (x["kind"] == "data" and x["load"] not in self.chain)]
        near = [x for x in sinks if x not in far]
        groups = [g for c in self.clusters(far) for g in self.fit(c, anchor)]
        moved_self = False
        if not near and not others and not self.ffs[n].get("fixed"):   # nothing holds the register where it is: it takes the first group
            first, p = groups[0]
            self.pos[n] = p
            self.moved.add(n)
            self.actions.append(("AT", n, p, self.clock_at(p, n)))
            self.sinks[n] = first
            groups, moved_self = groups[1:], True
        else:
            self.sinks[n] = near
        u = self.up(n)
        d = self.data.get(n)
        for grp, p in groups:
            self.serial += 1
            name = f"{n}_rtap_h{self.serial}"
            self.ffs[name] = dict(self.ffs[n], xy=p, fixed=False)
            self.pos[name] = p
            self.chain.add(name)
            self.sinks[name] = grp
            self.data[name] = dict(d)
            self.actions.append(("NEW", name, n, p, self.clock_at(p, n)))
            if u:
                self.sinks[u].append(dict(load=name, pin="D", xy=p, kind="data", inv=d["inv"]))
            for x in grp:
                self.actions.append(("MOVE", x["load"], x["pin"], name, x["inv"]))
                if x["kind"] == "data" and x["load"] in self.data:
                    self.data[x["load"]] = dict(self.data[x["load"]], src=name, xy=p)
        if moved_self and u:
            for x in self.sinks[u]:
                if x["load"] == n and x["kind"] == "data":
                    x["xy"] = self.pos[n]

    def verify(self):
        over = []
        n_hops = 0
        for n in sorted(self.chain):
            for x in self.sinks[n]:
                q = self.pos[x["load"]] if x["kind"] == "data" else x["xy"]
                n_hops += 1
                d = l1(self.pos[n], q)
                if d > self.reach + 1e-6:
                    over.append(dict(driver=n, sink=f"{x['load']}/{x['pin']}", um=round(d, 1)))
            d = self.data.get(n)
            if d and not self.up(n) and d["kind"] in ("ff", "port"):
                n_hops += 1
                L = l1(d["xy"], self.pos[n])
                if L > self.reach + 1e-6:
                    over.append(dict(driver=d["src"], sink=f"{n}/D", um=round(L, 1)))
        over.sort(key=lambda r: -r["um"])
        return n_hops, over


def solve(text, reach=300.0, margin=40.0, max_loads=32, add_stages=False):
    ffs, data, loads = parse(text)
    b = Build(ffs, data, loads, reach, margin, max_loads, parse_boxes(text))
    hops0, over0 = b.verify()
    need = b.depth_need()
    if add_stages:
        for head, (k, _far) in sorted(need.items()):
            b.add_stages(head, k)
    b.pull()
    for n in b.order():
        b.place(n)
    hops, over = b.verify()
    count = lambda k: sum(a[0] == k for a in b.actions)
    rep = dict(reach_um=reach, chain_registers=len(b.chain), hops_before=hops0, over_before=len(over0),
               worst_before_um=over0[0]["um"] if over0 else 0, hops_after=hops, over_after=len(over),
               worst_after=over[:20], copies=count("NEW"), moved=count("AT"), stages=count("STAGE"),
               added_reset_cycles=max([k for k, _f in need.values()], default=0) if add_stages else 0,
               need_stages=[dict(head=h, source=data[h]["src"] if not add_stages else None, stages=k, farthest_um=f)
                            for h, (k, f) in sorted(need.items())])
    return b.actions, rep


def dump_actions(actions):
    out = []
    for a in actions:
        if a[0] in ("NEW", "STAGE"):
            out.append(f"{a[0]}\t{a[1]}\t{a[2]}\t{a[3][0]:.3f}\t{a[3][1]:.3f}\t{a[4]}")
        elif a[0] == "AT":
            out.append(f"AT\t{a[1]}\t{a[2][0]:.3f}\t{a[2][1]:.3f}\t{a[3]}")
        else:
            out.append("\t".join(["MOVE", a[1], a[2], a[3], str(a[4])]))
    return "".join(x + "\n" for x in out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dump")
    ap.add_argument("actions")
    ap.add_argument("report")
    ap.add_argument("--reach", type=float, default=300.0)
    ap.add_argument("--margin", type=float, default=40.0, help="new registers are seated reach - margin from their sinks (legalisation moves them)")
    ap.add_argument("--max-loads", type=int, default=32)
    ap.add_argument("--add-stages", action="store_true", help="insert pipeline stages (adds reset cycles; LEC will not pass)")
    a = ap.parse_args(argv)
    with open(a.dump) as f:
        actions, rep = solve(f.read(), a.reach, a.margin, a.max_loads, a.add_stages)
    with open(a.actions, "w") as f:
        f.write(dump_actions(actions))
    with open(a.report, "w") as f:
        json.dump(rep, f, indent=1)
    print(f"RESET-HOP-BUILD chain {rep['chain_registers']} over {rep['over_before']} (worst {rep['worst_before_um']} um) -> "
          f"{rep['over_after']}; copies {rep['copies']}, moved {rep['moved']}, stages {rep['stages']} "
          f"(+{rep['added_reset_cycles']} reset cycles), sources short of depth {len(rep['need_stages'])}")
    return 0 if not rep["over_after"] else 3


if __name__ == "__main__":
    sys.exit(main())
