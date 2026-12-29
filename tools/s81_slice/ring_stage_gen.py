#!/usr/bin/env python3
"""ring_stage_gen.py OUT --plan 1111 --sched 1111 [--ci 1111] [--seed N --cycles N --case mix|full|rdok|rdhit|ciok|cihit|xmix|xfull|xfok|xfhit|sook|sohit|sois] [--ring 4|16] [--hb 0000]

Stimulus and expected outputs for tb_s81sl_ring_stage: four neighbour slices (columns 2..5 of one tier) of ring stop + control plane with one
register stage (D 1) on the control inject pins (ci_dir, ci_b) and on the six delivery pins (dl_*) of the slices whose --plan digit is 1.
Every beat gets an entry date from a slot booking (line E / W, V, inject slot, one CTL and one RD a cycle, leaf unpacker); --sched is the
stage set the booking assumes.  sched == plan is the compiler that knows the stages; sched 0000 on plan 1111 is the date NOT shifted.
--ci: registers on the ci pins that the booking assumes, a digit a slice (default: as --sched; 2 = row D 2).
full: every line slot and inject slot the booking allows is filled (there is no back-pressure: the ring is only scheduled).
The COVER line counts, on accepted beats: inject into the slot a delivered beat just left; inject directly behind / before a passing
beat; inject behind an inject; ci and dl valid in one cycle at the control plane and at the ring stop.
rdok: a local RD loop-back and a delivered RD one cycle apart, both orders; rdhit: the same pair in one cycle.
Latencies in cycles, pin to pin: ring pin -> dl 2, dl -> ci (CTL re-inject, SC relay) 3, ci -> line / V 2, dl -> c_v LC, dl -> sw LR,
lo -> ci LS, lo -> sw (local copy) LL.
--ring 16: all 16 stops in sid order (sid = 2 * column + tier), two lines of 8, V out of a stop on the V pin of its column partner LV later.
ciok: a passing beat directly before / behind an injected one; cihit: both in one cycle.
xmix / xfull: mix / full plus exchange beats: on the lines, as four V fragments, from the leaves (xf), and SO gather words of the attention side
(three bi words -> one XB beat on ci, line or V; only slices with an --hb digit 1, ot_s81sl_xrt3).  xfok / xfhit: a leaf's own x beat beside / on
a ci beat of the send path; sook / sohit: the same with an SO beat; sois: the issuer command is_v dated to the cycle of the SO gather.
--egress: ot_s81sl_rstopt_xo at s_0N sends flagged exchange beats (bit 20) out on its west line to the HEAD die: line beats from E that end there,
own beats and V-assembled beats."""
import argparse, random, collections
P2D, D2C, C2L, LC, LR, LS, LL, LP, LV, LSO, X4 = 2, 3, 2, 3, 4, 5, 8, 4, 3, 3, 3
import os
CTL, XQ, XB, NX, RD, SC = 0, 1, 2, 3, 4, 5
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--plan", default="1111"); ap.add_argument("--sched", default=""); ap.add_argument("--ci", default=""); ap.add_argument("--hb", default=""); ap.add_argument("--egress", action="store_true"); ap.add_argument("--ring", type=int, default=4)
ap.add_argument("--seed", type=int, default=1); ap.add_argument("--cycles", type=int, default=3000); ap.add_argument("--case", default="mix")
a = ap.parse_args(); NS = a.ring; R16 = NS == 16; NT = 2 if R16 else 1; NC = NS // NT
COL = [i // 2 for i in range(16)] if R16 else [2, 3, 4, 5]; SID = list(range(16)) if R16 else [2 * c for c in COL]
pos = lambda i: divmod(i, NT)                         # (place on its line, tier)
def head(i, b): return a.egress and R16 and i == 1 and b >> 1 & 7 == XB and b >> 20 & 1
def nbr(i, s): return i + s * NT if 0 <= i // NT + s < NC else None
a.sched = a.sched or a.plan
HB = [int(x) for x in a.hb or '0' * NS]; XT = a.case[0] == 'x' and a.case[1:] in ('mix', 'full'); a.case = a.case[1:] if XT else a.case; rnd = random.Random(a.seed); N = a.cycles; T0 = 140 if R16 else 60; plan = [int(x) for x in a.plan]; sched = [int(x) for x in a.sched]; cis = [int(x) for x in a.ci or a.sched]
def beat(kind, hops, src, tag, p): return 1 | kind << 1 | hops << 4 | src << 9 | tag << 13 | p << 21
def rehdr(b, hops=None, src=None):
    if hops is not None: b = b & ~(31 << 4) | hops << 4
    if src is not None: b = b & ~(15 << 9) | src << 9
    return b
cfg = [None] * NS; cov = collections.defaultdict(set); acc = [False]
def mark(k, *x):
    if acc[0]: cov[k].add(x)
def build(ev, st):
    """all consequences of one event under stage set st -> (resources, writes)"""
    res = []; wr = []
    def deliver(i, t, b, side):                       # beat on dl pins of the ring stop at t, at u_xr at t + stage
        kind = b >> 1 & 7
        if kind in (XQ, XB): gather(i, t, 1 if side == "e" else 2, b); return     # beat travelling east came from W: source 1
        u = t + st[i]; mark('dlr', i, t); mark('dlx', i, u); kind = b >> 1 & 7; mask = b >> 21 & 0xffff
        if kind == CTL and mask >> SID[i] & 1:
            res.append(("ctl", i, u)); tgt = b >> 37 & 31
            if tgt == 2: wr.append(("is", i, u + LC, b >> 47 & (1 << 160) - 1))
            if tgt == 0: wr.append(("c", i, u + LC, (b >> 42 & 31, b >> 47 & (1 << 160) - 1)))
        if kind == CTL and side == "v": inject(i, u + D2C, rehdr(b, 0), 3)
        if kind == SC and side != "v" and cfg[i] == "sc": inject(i, u + D2C, b & (1 << 276) - 1, 4)
        if kind == RD and (side == "v" or mask >> SID[i] & 1): mark("drd", i, u)
        if kind == RD and side == "v": rdw(i, u, b >> 4 & 7, b >> 7 & 1023, [b >> 17 & (1 << 256) - 1], LR)
        if kind == RD and side != "v" and mask >> SID[i] & 1:
            n = (b >> 50 & 3) + 1; d = b >> 52
            rdw(i, u, b >> 37 & 7, b >> 40 & 1023, [d >> 256 * k & (1 << 256) - 1 for k in range(n)], LR)
    def gather(i, t, s, b): res.append(("g%d" % s, i, t)); wr.append(("g%d" % s, i, t, 1 | (b >> 1 & 7 == XB) << 1 | (b >> 13 & 127) << 2 | (b >> 21 & (1 << 1024) - 1) << 9))
    def own(i, w, b):                                 # assembled beat of this stop: both lines (a side without hops is skipped) and gather 0
        gather(i, w, 0, b)
        if COL[i] != 7: line(i, w, rehdr(b, 7 - COL[i], SID[i]), +1)
        if COL[i]: line(i, w, rehdr(b, COL[i], SID[i]), -1)
        if head(i, b): mark('egr', i, w); line(i, w, rehdr(b, 1, SID[i]), -1)
    def train(i, w, b):                               # four fragments out on V from w
        for k in range(4): res.append(("v", i, w + k)); wr.append(("vo", i, w + k, b >> 276 * k & (1 << 276) - 1))
        if R16: vtrain(i ^ 1, w + LV, b)
    def vtrain(i, t, b):
        for k in range(4): res.append(("vpin", i, t + k))
        own(i, t + 3 + X4, b)
    def rdw(i, u, leaf, row, ds, lat):
        res.append(("rd", i, u))
        for k in range(-1, len(ds) + 1): res.append(("leaf", i, leaf, u + k))
        for k, d in enumerate(ds): wr.append(("sw", i, u + lat + k, (leaf, row + 2 * k, d)))
    def inject(i, t, b, dr):                          # ci pins of u_xr at t; bit 0 E, 1 W, 2 V
        mark('cix', i, t); mark('cir', i, t + cis[i])
        for q, s in ((1, 1), (2, -1)):
            if dr & q: mark('inj', i, s, t + cis[i] + C2L)
        res.append(("ci", i, t)); w = t + cis[i] + C2L
        if dr & 1: line(i, w, rehdr(b, 7 - COL[i], SID[i]) if not b >> 4 & 31 else b, +1)
        if dr & 2: line(i, w, rehdr(b, COL[i], SID[i]) if not b >> 4 & 31 else b, -1)
        if b >> 1 & 7 == XB and dr & 3: gather(i, w, 0, b)
        if dr & 4 and b >> 1 & 7 == XB: train(i, w, b); return
        if dr & 4:
            res.append(("v", i, w)); wr.append(("vo", i, w, b & (1 << 276) - 1))
            if R16: res.append(("vpin", i ^ 1, w + LV)); deliver(i ^ 1, w + LV + P2D, b & (1 << 276) - 1, "v")
    def line(i, w, b, s):                             # line output of stop i at w = input pin of the next stop at w
        res.append(("E" if s > 0 else "W", i, w)); wr.append(("E" if s > 0 else "W", i, w, b)); enter(nbr(i, s), w, b, s)
    def enter(i, t, b, s):
        if i is None: return
        deliver(i, t + P2D, b, "e" if s > 0 else "w"); h = b >> 4 & 31
        mark('pass' if h > 1 else 'free', i, s, t + 2)
        if s < 0 and h == 1 and head(i, b): mark('egr', i, t); line(i, t + 2, b, s)
        if h > 1: line(i, t + 2, rehdr(b, h - 1), s)
    k = ev[0]
    if k == "ring": _, t, s, b, ti = ev; i = ti if s > 0 else NS - NT + ti; res.append(("pin", ti, s, t)); enter(i, t, b, s)
    elif k == "vx": _, t, i, b = ev; vtrain(i, t, b)
    elif k == "xf":                                    # a leaf's own beat, fragments at t .. t + 3: V two later, line and gather 3 after the last
        _, t, i, leaf, b = ev
        for q in range(4): res.append(("xf", i, t + q))
        train(i, t + C2L, b); own(i, t + 3 + X4, b)
    elif k == "so":                                    # bi words lo, hi, header at t - 2 .. t
        _, t, i, idx, rt, d = ev
        for q in range(3): res.append(("bi", i, t - q))
        inject(i, t + LSO, beat(XB, 0, SID[i], idx, d), 3 if rt == 1 else 4)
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
            mark("lrd", i, t + LS - 1); res.append(("ci", i, t + LS)); rdw(i, t + LS - 1, RW[i][0], RW[i][1], ds, LL - LS + 1)   # read unpacker input: one flop after dl, none after ci
    return res, wr
def mk_rd(mask, leaf, row, n, pk): return mask << 21 | leaf << 37 | row << 40 | (n - 1) << 50 | pk << 52
R = lambda b: rnd.getrandbits(b)
MK = [0] * NS; RW = [(rnd.randrange(5), 2 * rnd.randrange(400)) for _ in range(NS)]; NP = [1] * NS
used = set(); events = []; writes = []; cnt = collections.Counter()
def offer(ev, force=False):
    res, wr = build(ev, sched)
    if not force and (len(set(res)) != len(res) or any(r in used for r in res)): return False
    used.update(res); events.append(ev); acc[0] = True; writes.extend(build(ev, sched)[1]); acc[0] = False; cnt[ev[0]] += 1; return True
roles = ["line", "local", "sc", "pair"] * (NS // 4); rnd.shuffle(roles)
if a.case not in ("mix", "full"): roles = ["line", "local", "sc", "pair"] * (NS // 4)
for i in range(NS):                                   # send configurations first, over the V pin of a neighbour's line
    r = roles[i]; me = i; MK[i] = {"line": sum(1 << SID[j] for j in (nbr(i, -1), nbr(i, 1)) if j is not None), "local": 1 << SID[i], "sc": 0,
                                   "pair": 1 << (SID[i] ^ 1)}[r]
    NP[i] = 1 if r == "pair" else 1 + rnd.randrange(4)
    body = {"line": 3, "local": 0, "sc": 0, "pair": 4}[r] | RD << 4 | (1 if r == "line" else 0) << 7 | MK[i] << 12 | RW[i][0] << 28 \
        | RW[i][1] << 31 | (NP[i] - 1) << 41 | (r == "sc") << 43 | (r == "local") << 44
    assert offer(("ring", 5 + 9 * pos(i)[0], 1, beat(CTL, pos(i)[0] + 1, 0, 0, 1 << SID[i] | 4 << 16 | body << 26), pos(i)[1]))
for i in range(NS): cfg[i] = roles[i]
if a.case in ("mix", "full"):
    M = (9 if a.case == "mix" else 20) * NS // 4
    for _ in range(N * M):
        t = rnd.randrange(T0, N - 60) if a.case == "mix" else T0 + _ // M if _ < (N - 60 - T0) * M else rnd.randrange(T0, N - 60); k = rnd.random()
        if XT and R(2) == 0:
            i = rnd.randrange(NS); b = beat(rnd.choice([XQ, XB]), 1, R(4), R(8), R(1024)); q = R(2)
            if q == 0: offer(("ring", t, rnd.choice([1, -1]), rehdr(b, rnd.randrange(1, 9)), i % NT))
            elif q == 1: offer(("vx", t, i, b))
            elif q == 2: offer(("xf", t, i, rnd.randrange(5), b))
            else:
                i = rnd.choice([j for j in range(NS) if HB[j]] or [-1])
                if i >= 0: offer(("so", t, i, R(7), 1 + R(1), R(1024)))
        elif k < .55:
            kind = rnd.choice([CTL, RD, SC, SC]); s = rnd.choice([1, -1]); h = rnd.randrange(1, 9)
            if kind == CTL: p = R(16) | R(5) << 21 | R(160) << 26
            elif kind == RD: p = mk_rd(1 << rnd.choice(SID), rnd.randrange(5), 2 * R(8), 1 + R(2), R(1024)) >> 21
            else: p = R(160)
            offer(("ring", t, s, beat(kind, h, R(4), R(8), p), rnd.randrange(NT) if R16 else 0))
        elif k < .75:
            i = rnd.randrange(NS)
            if R(2): offer(("v", t, i, beat(CTL, R(5), R(4), R(8), R(16) | R(5) << 21 | R(160) << 26)))
            else: offer(("v", t, i, 1 | RD << 1 | rnd.randrange(5) << 4 | 2 * R(8) << 7 | R(256) << 17))
        else:
            i = rnd.randrange(NS)
            if cfg[i] != "sc": offer(("lo", t, i, rnd.randrange(5), [R(256) for _ in range(NP[i])]))
elif a.case in ("xfok", "xfhit", "sook", "sohit", "sois"):
    i = (8 if a.case[0] == "s" else 4) if R16 else 0; c, ti = pos(i)
    for j in range(min(40, (N - 60 - T0) // 40)):
        t = T0 + 40 * j; d = 0 if a.case[2:] == "hit" else (1 if j & 1 else -1)
        if a.case[0] == "s": ok = offer(("so", t, i, R(7), 1, R(1024))); w = t + LSO + cis[i] + C2L
        else: ok = offer(("lo", t, i, 0, [R(256) for _ in range(NP[i])])); w = t + LS + cis[i] + C2L
        if a.case == "sois":
            s = 1 if j & 2 else -1; hop = c + 1 if s > 0 else NC - c
            e = ("ring", w - LC - sched[i] - P2D - 2 * (hop - 1), s, beat(CTL, hop, 0, 0, 1 << SID[i] | 2 << 16 | R(160) << 26), ti)
        else: e = ("xf", w + d - 3 - X4, i, j % 5, beat(XB, 1, SID[i], R(7), R(1024)))
        assert ok and offer(e, a.case[2:] == "hit")
elif a.case in ("ciok", "cihit"):                      # a leaf row pair goes out on the line; a beat on its way through meets it
    i = 4 if R16 else 0; c, ti = pos(i)
    for j in range(min(40, (N - 60 - T0) // 40)):
        t = T0 + 40 * j; s = 1 if j & 2 else -1; k = c + 1 if s > 0 else NC - c
        d = 0 if a.case == "cihit" else (1 if j & 1 else -1)
        ok = offer(("lo", t, i, 0, [R(256) for _ in range(NP[i])]))
        assert ok and offer(("ring", t + LS + cis[i] + C2L + d - 2 * k, s, beat(CTL, k + 1, 0, 0, R(160) << 26), ti), a.case == "cihit")
else:                                                 # slice 1 copies locally; an RD beat from the ring meets it
    for j in range(min(40, (N - 60 - T0) // 40)):
        t = T0 + 40 * j; i = 5 if R16 else 1; c, ti = pos(i); leaf = (RW[i][0] + 1 + j % 4) % 5; u = t + LS - 1
        d = 0 if a.case == "rdhit" else (1 if j & 1 else -1)
        ok = offer(("lo", t, i, 0, [R(256) for _ in range(NP[i])]))
        s = 1 if j & 2 else -1; hop = c + 1 if s > 0 else NC - c
        tin = u + d - sched[i] - P2D - 2 * (hop - 1)
        assert ok and offer(("ring", tin, s, beat(RD, hop, 0, 0, mk_rd(1 << SID[i], leaf, 2 * R(8), 1, R(256)) >> 21), ti), a.case == "rdhit")
# files: one word a cycle.  stimulus: line W pin, line E pin, V pin / lo of each slice; expected: E, W, V, c, sw of each slice
B = 1 << 0; sW = [[0] * N for _ in range(NT)]; sE = [[0] * N for _ in range(NT)]; sV = [[0] * N for _ in range(NS)]; sL = [[0] * N for _ in range(NS)]; sX = [[0] * N for _ in range(NS)]; sB = [[0] * N for _ in range(NS)]
for e in events:
    if e[0] == "ring": (sW if e[2] > 0 else sE)[e[4]][e[1]] = e[3]
    elif e[0] == "vx":
        for q in range(4): sV[e[2]][e[1] + q] = e[3] >> 276 * q & (1 << 276) - 1
    elif e[0] == "xf":
        for q in range(4): sX[e[2]][e[1] + q] = 1 << e[3] | (q == 0) << 5 + e[3] | (e[4] >> 276 * q & (1 << 276) - 1) << 10
    elif e[0] == "so":                                # B word {data [52 +: 1024], route [6:5], header [4], kind 2, valid}; the pin leaves out [36:7]
        hd = e[3] | 0x5A << 32
        for q, B_ in enumerate((5 | (e[5] & (1 << 512) - 1) << 52, 5 | (e[5] >> 512) << 52, 5 | 1 << 4 | e[4] << 5 | hd << 52)): sB[e[2]][e[1] - 2 + q] = B_ & 127 | B_ >> 37 << 7
    elif e[0] == "v": sV[e[2]][e[1]] = e[3]
    else:
        n = len(e[4])
        for q in range(n): sL[e[2]][e[1] - n + 1 + q] = 1 << 259 | e[3] << 256 | e[4][q]
X = {(k, i): [0] * N for k in ("E", "W", "vo", "c", "sw", "g0", "g1", "g2", "is") for i in range(NS)}
for k, i, t, v in writes:
    if t >= N: continue
    if k == "c": v = v[0] << 160 | v[1] if v[0] else 0
    if k == "is": v = 1 | v << 1
    if k == "sw": X[k, i][t] |= (1 << 266 | v[1] << 256 | v[2]) << 267 * v[0]      # one field a leaf
    else: X[k, i][t] = v
w = {"E": 1104, "W": 1104, "vo": 276, "c": 165, "sw": 1335, "g0": 1033, "g1": 1033, "g2": 1033, "is": 161}
with open(a.out + "/stim.mem", "w") as f:
    for t in range(N):
        v = sum((sW[k][t] | sE[k][t] << 1104) << 2208 * k for k in range(NT)); o = 2208 * NT
        for i in range(NS): v |= sV[i][t] << o | sL[i][t] << o + 276 | sX[i][t] << o + 536 | sB[i][t] << o + 822; o += 1868
        f.write("%x\n" % v)
with open(a.out + "/exp.mem", "w") as f:
    for t in range(N):
        v = 0; o = 0
        for i in range(NS):
            for k in ("E", "W", "vo", "c", "sw", "g0", "g1", "g2", "is"): v |= X[k, i][t] << o; o += w[k]
        f.write("%x\n" % v)
hit = lambda A, B, d=0: sum(1 for x in cov[A] if (*x[:-1], x[-1] + d) in cov[B])
cv = dict(reuse=hit('inj', 'free'), behind=hit('inj', 'pass', -1), before=hit('inj', 'pass', 1), inject_run=hit('inj', 'inj', -1), xr=hit('cix', 'dlx'), stop=hit('cir', 'dlr'), local_rd=hit('lrd', 'drd', -1) + hit('lrd', 'drd', 1))
print('COVER', cv, 'head egress', len(cov['egr']))
assert a.case != 'full' or min(cv.values()) >= 100, 'full case misses a coincidence'
busy = sum(1 for i in range(NS) for t in range(N) for k in ("E", "W") if X[k, i][t]) / (2.0 * NS * N)
print("GEN ring %d plan %s sched %s ci %s seed %d roles %s events %s line slots used %.0f%% writes %s" % (NS, a.plan, a.sched, a.ci or a.sched, a.seed, "/".join(roles),
      dict(cnt), 100 * busy, dict(collections.Counter(x[0] for x in writes))))
