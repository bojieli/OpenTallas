#!/usr/bin/env python3
"""ring_stage_gen.py OUT --plan 1111 --sched 1111 [--seed N --cycles N --case mix|rdok|rdhit]

Stimulus and expected outputs for tb_s81sl_ring_stage: four neighbour slices (columns 2..5, tier N) of ring stop + control plane with one
register stage (D 1) on the control inject pins (ci_dir, ci_b) and on the six delivery pins (dl_*) of the slices whose --plan digit is 1.
Every beat gets an entry date from a slot booking (line E / W, V, inject slot, one CTL and one RD a cycle, leaf unpacker); --sched is the
stage set the booking assumes.  sched == plan is the compiler that knows the stages; sched 0000 on plan 1111 is the date NOT shifted.
rdok: a local RD loop-back and a delivered RD one cycle apart, both orders; rdhit: the same pair in one cycle.
Latencies in cycles, pin to pin: ring pin -> dl 2, dl -> ci (CTL re-inject, SC relay) 3, ci -> line / V 2, dl -> c_v LC, dl -> sw LR,
lo -> ci LS, lo -> sw (local copy) LL."""
import argparse, random, collections
P2D, D2C, C2L, LC, LR, LS, LL, LP = 2, 3, 2, 3, 4, 5, 8, 4
import os
CTL, XQ, XB, NX, RD, SC = 0, 1, 2, 3, 4, 5
NS = 4; COL = [2, 3, 4, 5]; SID = [2 * c for c in COL]
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--plan", default="1111"); ap.add_argument("--sched", default="")
ap.add_argument("--seed", type=int, default=1); ap.add_argument("--cycles", type=int, default=3000); ap.add_argument("--case", default="mix")
a = ap.parse_args(); a.sched = a.sched or a.plan
rnd = random.Random(a.seed); N = a.cycles; T0 = 60; plan = [int(x) for x in a.plan]; sched = [int(x) for x in a.sched]
def beat(kind, hops, src, tag, p): return 1 | kind << 1 | hops << 4 | src << 9 | tag << 13 | p << 21
def rehdr(b, hops=None, src=None):
    if hops is not None: b = b & ~(31 << 4) | hops << 4
    if src is not None: b = b & ~(15 << 9) | src << 9
    return b
cfg = [None] * NS
def build(ev, st):
    """all consequences of one event under stage set st -> (resources, writes)"""
    res = []; wr = []
    def deliver(i, t, b, side):                       # beat on dl pins of the ring stop at t, at u_xr at t + stage
        u = t + st[i]; kind = b >> 1 & 7; mask = b >> 21 & 0xffff
        if kind == CTL and mask >> SID[i] & 1:
            res.append(("ctl", i, u)); tgt = b >> 37 & 31
            if tgt == 0: wr.append(("c", i, u + LC, (b >> 42 & 31, b >> 47 & (1 << 160) - 1)))
        if kind == CTL and side == "v": inject(i, u + D2C, rehdr(b, 0), 3)
        if kind == SC and side != "v" and cfg[i] == "sc": inject(i, u + D2C, b & (1 << 276) - 1, 4)
        if kind == RD and side == "v": rdw(i, u, b >> 4 & 7, b >> 7 & 1023, [b >> 17 & (1 << 256) - 1], LR)
        if kind == RD and side != "v" and mask >> SID[i] & 1:
            n = (b >> 50 & 3) + 1; d = b >> 52
            rdw(i, u, b >> 37 & 7, b >> 40 & 1023, [d >> 256 * k & (1 << 256) - 1 for k in range(n)], LR)
    def rdw(i, u, leaf, row, ds, lat):
        res.append(("rd", i, u))
        for k in range(-1, len(ds) + 1): res.append(("leaf", i, leaf, u + k))
        for k, d in enumerate(ds): wr.append(("sw", i, u + lat + k, (leaf, row + 2 * k, d)))
    def inject(i, t, b, dr):                          # ci pins of u_xr at t; bit 0 E, 1 W, 2 V
        res.append(("ci", i, t)); w = t + st[i] + C2L
        if dr & 1: line(i, w, rehdr(b, 7 - COL[i], SID[i]) if not b >> 4 & 31 else b, +1)
        if dr & 2: line(i, w, rehdr(b, COL[i], SID[i]) if not b >> 4 & 31 else b, -1)
        if dr & 4: res.append(("v", i, w)); wr.append(("vo", i, w, b & (1 << 276) - 1))
    def line(i, w, b, s):                             # line output of stop i at w = input pin of the next stop at w
        res.append(("E" if s > 0 else "W", i, w)); wr.append(("E" if s > 0 else "W", i, w, b)); enter(i + s, w, b, s)
    def enter(i, t, b, s):
        if not 0 <= i < NS: return
        deliver(i, t + P2D, b, "e" if s > 0 else "w"); h = b >> 4 & 31
        if h > 1: line(i, t + 2, rehdr(b, h - 1), s)
    k = ev[0]
    if k == "ring": _, t, s, b = ev; i = 0 if s > 0 else NS - 1; res.append(("pin", s, t)); enter(i, t, b, s)
    elif k == "v": _, t, i, b = ev; res.append(("vpin", i, t)); deliver(i, t + P2D, b, "v")
    else:                                             # lo row pairs, one a cycle, last at t
        _, t, i, leaf, ds = ev; n = len(ds)
        for q in range(n): res.append(("lo", i, t - q))
        pk = sum(d << 256 * q for q, d in enumerate(ds))
        if cfg[i] == "line": inject(i, t + LS, beat(RD, 1, SID[i], 0, 0) | mk_rd(MK[i], RW[i][0], RW[i][1], n, pk), 3)
        elif cfg[i] == "pair":
            res.append(("ci", i, t + LP + 1))             # the pack-done pulse follows the pair word and may not meet another inject
            inject(i, t + LP, 1 | RD << 1 | RW[i][0] << 4 | RW[i][1] << 7 | ds[0] << 17, 4)
        elif cfg[i] == "local":
            res.append(("ci", i, t + LS)); rdw(i, t + LS - 1, RW[i][0], RW[i][1], ds, LL - LS + 1)   # read unpacker input: one flop after dl, none after ci
    return res, wr
def mk_rd(mask, leaf, row, n, pk): return mask << 21 | leaf << 37 | row << 40 | (n - 1) << 50 | pk << 52
R = lambda b: rnd.getrandbits(b)
MK = [0] * NS; RW = [(rnd.randrange(5), 2 * rnd.randrange(400)) for _ in range(NS)]; NP = [1] * NS
used = set(); events = []; writes = []; cnt = collections.Counter()
def offer(ev, force=False):
    res, wr = build(ev, sched)
    if not force and (len(set(res)) != len(res) or any(r in used for r in res)): return False
    used.update(res); events.append(ev); writes.extend(build(ev, sched)[1]); cnt[ev[0]] += 1; return True
roles = ["line", "local", "sc", "pair"]; rnd.shuffle(roles)
if a.case != "mix": roles = ["line", "local", "sc", "pair"]
for i in range(NS):                                   # send configurations first, over the V pin of a neighbour's line
    r = roles[i]; me = i; MK[i] = {"line": sum(1 << SID[j] for j in (i - 1, i + 1) if 0 <= j < NS), "local": 1 << SID[i], "sc": 0,
                                   "pair": 1 << (SID[i] ^ 1)}[r]
    NP[i] = 1 if r == "pair" else 1 + rnd.randrange(4)
    body = {"line": 3, "local": 0, "sc": 0, "pair": 4}[r] | RD << 4 | (1 if r == "line" else 0) << 7 | MK[i] << 12 | RW[i][0] << 28 \
        | RW[i][1] << 31 | (NP[i] - 1) << 41 | (r == "sc") << 43 | (r == "local") << 44
    assert offer(("ring", 5 + 9 * i, 1, beat(CTL, i + 1, 0, 0, 1 << SID[i] | 4 << 16 | body << 26)))
for i in range(NS): cfg[i] = roles[i]
if a.case == "mix":
    for _ in range(N * 9):
        t = rnd.randrange(T0, N - 60); k = rnd.random()
        if k < .55:
            kind = rnd.choice([CTL, RD, SC, SC]); s = rnd.choice([1, -1]); h = rnd.randrange(1, 9)
            if kind == CTL: p = R(16) | R(5) << 21 | R(160) << 26
            elif kind == RD: p = mk_rd(1 << rnd.choice(SID), rnd.randrange(5), 2 * R(8), 1 + R(2), R(1024)) >> 21
            else: p = R(160)
            offer(("ring", t, s, beat(kind, h, R(4), R(8), p)))
        elif k < .75:
            i = rnd.randrange(NS)
            if R(2): offer(("v", t, i, beat(CTL, R(5), R(4), R(8), R(16) | R(5) << 21 | R(160) << 26)))
            else: offer(("v", t, i, 1 | RD << 1 | rnd.randrange(5) << 4 | 2 * R(8) << 7 | R(256) << 17))
        else:
            i = rnd.randrange(NS)
            if cfg[i] != "sc": offer(("lo", t, i, rnd.randrange(5), [R(256) for _ in range(NP[i])]))
else:                                                 # slice 1 copies locally; an RD beat from the ring meets it
    for j in range(40):
        t = T0 + 40 * j; i = 1; leaf = (RW[i][0] + 1 + j % 4) % 5; u = t + LS - 1
        d = 0 if a.case == "rdhit" else (1 if j & 1 else -1)
        ok = offer(("lo", t, i, 0, [R(256) for _ in range(NP[i])]))
        s = 1 if j & 2 else -1; hop = 2 if s > 0 else 3
        tin = u + d - sched[i] - P2D - 2 * (hop - 1)
        assert ok and offer(("ring", tin, s, beat(RD, hop, 0, 0, mk_rd(1 << SID[i], leaf, 2 * R(8), 1, R(256)) >> 21)), a.case == "rdhit")
# files: one word a cycle.  stimulus: line W pin, line E pin, V pin / lo of each slice; expected: E, W, V, c, sw of each slice
B = 1 << 0; sW = [0] * N; sE = [0] * N; sV = [[0] * N for _ in range(NS)]; sL = [[0] * N for _ in range(NS)]
for e in events:
    if e[0] == "ring": (sW if e[2] > 0 else sE)[e[1]] = e[3]
    elif e[0] == "v": sV[e[2]][e[1]] = e[3]
    else:
        n = len(e[4])
        for q in range(n): sL[e[2]][e[1] - n + 1 + q] = 1 << 259 | e[3] << 256 | e[4][q]
X = {(k, i): [0] * N for k in ("E", "W", "vo", "c", "sw") for i in range(NS)}
for k, i, t, v in writes:
    if t >= N: continue
    if k == "c": v = v[0] << 160 | v[1] if v[0] else 0
    if k == "sw": X[k, i][t] |= (1 << 266 | v[1] << 256 | v[2]) << 267 * v[0]      # one field a leaf
    else: X[k, i][t] = v
w = {"E": 1104, "W": 1104, "vo": 276, "c": 165, "sw": 1335}
with open(a.out + "/stim.mem", "w") as f:
    for t in range(N):
        v = sW[t] | sE[t] << 1104; o = 2208
        for i in range(NS): v |= sV[i][t] << o | sL[i][t] << o + 276; o += 536
        f.write("%x\n" % v)
with open(a.out + "/exp.mem", "w") as f:
    for t in range(N):
        v = 0; o = 0
        for i in range(NS):
            for k in ("E", "W", "vo", "c", "sw"): v |= X[k, i][t] << o; o += w[k]
        f.write("%x\n" % v)
busy = sum(1 for i in range(NS) for t in range(N) for k in ("E", "W") if X[k, i][t]) / (2.0 * NS * N)
print("GEN plan %s sched %s seed %d roles %s events %s line slots used %.0f%% writes %s" % (a.plan, a.sched, a.seed, "/".join(roles),
      dict(cnt), 100 * busy, dict(collections.Counter(x[0] for x in writes))))
