#!/usr/bin/env python3
"""ring_xs_gen.py OUT --stage-dir DIR --real DIGITS [--sched DIGITS | --depths FILE] [--case NAME] : programme for tb_s81sl_ring_xs.

One x vector (80 beats, FP8 window) goes from the leaves of 16 slices to all 16 x streamers over the real ring, followed directly by a second
one for the BF16 window that overlaps it.  The issuer words (slice offset, two gather windows, calendar prime and start, two GO) are ring
commands that enter at column 4 of each tier, between the x beats.  Every slice gets its own offset, the smallest legal one: its latest beat
arrives on the last edge at which the streamer may still read it.
--real: the registers in the simulated ring (0 none, 1 ci 1 dl 1, 2 ci 2 dl 1; slice 0 first); --sched: what the compiler assumes.
Cases: ok; offm1 every slice offset one edge too small, offm1@N only slice N; rdok / rdhit slice 5 copies a row locally while an RD beat comes
from the ring, one cycle apart / in one cycle.
Files: stim.mem, exp.mem (gather outputs and is_v / is_d of each slice, as calculated), ROM images, info.json."""
import argparse
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "s81_static_control")]
import ring_schedule as RS  # noqa: E402
import xs_program as XP  # noqa: E402
from pq_calendar import action_word, viamap  # noqa: E402

ISW = dict(go=(0, 1), ph=(1, 10), np=(11, 3), xbase=(14, 19), xps=(33, 19), obase=(52, 19), ops=(71, 19), fmt=(90, 2), prime=(93, 1), start=(94, 1),
           base=(95, 12), length=(107, 13), gw=(120, 1), gw_fam=(121, 1), gw_par=(122, 1), off_we=(123, 1), off=(124, 8))
RD, LS, LD = 4, 5, 4                       # local copy: lo pin -> ci LS; the read unpacker sees it LS - 1 after the lo pin
X0, OFFMIN, RD_SLICE = 400, 4, 5
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("out"); ap.add_argument("--stage-dir", required=True); ap.add_argument("--real", required=True)
ap.add_argument("--sched"); ap.add_argument("--case", default="ok"); ap.add_argument("--seed", type=int, default=1)
a = ap.parse_args(); rnd = random.Random(a.seed); OUT = Path(a.out); OUT.mkdir(parents=True, exist_ok=True)
stops = RS.declared(a.sched or a.real)


def isd(**f):
    w = 0
    for k, v in f.items():
        lo, n = ISW[k]
        assert 0 <= v < 1 << n, (k, v)
        w |= v << lo
    return w


# ---- calendar: q phase (tag 0) and BF16 phase (tag 2), streams one behind the other
P = [int(x, 16) for x in (Path(a.stage_dir) / "spine_phase.hex").read_text().split()]
S = [int(x, 16) for x in (Path(a.stage_dir) / "spine_stream.hex").read_text().split()]
pa, _, pc, _ = XP.pick_phases(P)
plan = [dict(p=pa, tag=0, fam=0), dict(p=pc, tag=2, fam=1)]
rows, reads = {}, [{}, {}]


def ev(t, **f):
    r = rows.setdefault(t, {})
    assert not set(f) & set(r), (t, f)
    r.update(f)


t = 60
for n, q in enumerate(plan):
    q["accept"] = 10 + 4 * n
    ev(q["accept"], accept_tag=q["tag"]); ev(q["accept"] + 20, cfg=1, cfg_tag=q["tag"])
    nb = q["p"]["nb"]
    for w, beats in enumerate(XP.words_beats(S, q["p"], q["fam"])):
        ev(t, stream_req=1, stream_tag=q["tag"], stream_pos=0, stream_fam=q["fam"], stream_lastpos=int(w == nb - 1), stream_lastop=int(w == nb - 1))
        ev(t + XP.ADDR_LEAD, stream_addr=q["p"]["sbase"] + w)
        for b in beats:
            reads[n].setdefault(b, t)
        t += 1
    t += 8
for n, q in enumerate(plan):
    ev(t + 10 + 4 * n, launch=1, launch_tag=q["tag"]); ev(t + 70 + 4 * n, retire_mask=1 << q["tag"])
TEND = t + 100; ev(TEND, phase_end=1); ts = sorted(rows); LEN = len(ts)
packed = [x << 75 | action_word(rows[x], action_bits=75) for x in ts]
(OUT / "pq_calendar_action.viamap.hex").write_text(viamap([w & (1 << 72) - 1 for w in packed]))
(OUT / "pq_calendar_time.viamap.hex").write_text(viamap([w >> 72 for w in packed]))
for k in (0, 1):
    (OUT / f"pq_phase{k}.viamap.hex").write_text(viamap(P[:4096] + [0] * (4096 - len(P))))
for k in range(4):
    (OUT / f"pq_stream{k}.viamap.hex").write_text(viamap(S[4096 * k:4096 * (k + 1)]))

# ---- ring: commands first (their distances are fixed), then the x beats around them
HEAD = XP.HE_LAT + XP.XS_LAG                                # start word on is_v at s, offset f: the request of row t reads x on edge s + t + f + HEAD


def attempt(tstart, tgw):
    ring = RS.Ring(stops); words = []                       # (tier, V date, word name, word, slice or None)
    for k in range(RS.NT):
        cmd = [(tgw - 30 + n, "off", RS.NT * n + k) for n in range(RS.NC)]
        cmd += [(tgw, "gwq", None), (tgw + 1, "gwb", None), (tstart - 20, "prime", None), (tstart, "start", None)]
        cmd += [(tstart + XP.GO_LAT + q["accept"], "go%d" % n, None) for n, q in enumerate(plan)]
        for d, nm, sl in cmd:
            words.append((k, d, nm, sl, ring.command(k, d, nm)))
    if a.case[:2] == "rd":                                   # the two beats of the local copy case need their slots too
        ring.book([("ci", RD_SLICE, x + LS) for x in rd_lo] + [x for r in rd_tin for x in rd_res(r)], "rd")
    sq, gq = RS.gather(ring, X0, "q"); sb, gb = RS.gather(ring, X0, "b")
    start = {i: d for w in words if w[2] == "start" for i, d in w[4].items()}
    off = {i: max(d - start[i] - HEAD - reads[n][b] for n, g in enumerate((gq, gb)) for d, _, b in g[i] if b in reads[n]) for i in range(RS.NS)}
    return words, sq, sb, gq, gb, start, off


def rd_res(tin):                                             # RD beat on the W pin of column 0, tier 1, that ends at RD_SLICE
    c = RD_SLICE // 2
    return [("E", 1, d, tin + RS.HOP * (d + 1)) for d in range(c)]


rd_lo = [X0 + 20 + 40 * n for n in range(3)]; c = RD_SLICE // 2
rd_tin = [x + LD - stops[RD_SLICE].dl - RS.P2D - RS.HOP * c + (0 if a.case == "rdhit" else 1) for x in rd_lo]
ts0, tgw, near = X0, X0 - 80, None
for _ in range(20):
    words, sq, sb, gq, gb, start, off = attempt(ts0, tgw)
    gw = {i: d for w in words if w[2] == "gwq" for i, d in w[4].items()}
    need = OFFMIN - min(off.values())
    late = max(gw[i] + 1 + off[i] + XP.XS_LAG + 2 - min(gq[i][0][0], gb[i][0][0]) for i in off)      # window open before the first beat
    if need == 0 and late <= 0:
        break
    if -8 <= need <= 0 and late <= 0:
        near = ts0, tgw
    ts0 -= need; tgw = min(tgw - max(late, 0), ts0 - 25)
else:                                                        # the exact smallest offset is not reached for every arrangement: up to 8 more
    if near is None:
        raise SystemExit("no start date found")
    words, sq, sb, gq, gb, start, off = attempt(*near)
assert max(off.values()) < 256
bad = {i: 0 for i in off}
if a.case.startswith("offm1"):
    for i in ([int(a.case.split("@")[1])] if "@" in a.case else off):
        bad[i] = 1

# ---- words, stimulus, expectation
MASK = [sum(1 << i for i in off if i % 2 == k) for k in (0, 1)]
W = dict(gwq=isd(gw=1, gw_fam=0, gw_par=0), gwb=isd(gw=1, gw_fam=1, gw_par=0), prime=isd(prime=1, base=0, length=LEN), start=isd(start=1, base=0, length=LEN))
for n, q in enumerate(plan):
    W["go%d" % n] = isd(go=1, ph=q["p"]["ph"], np=0, xbase=64, xps=8192, obase=98304, ops=2048, fmt=0)
N = max(start.values()) + XP.HE_LAT + TEND + max(off.values()) + 80
SW, L = 822, 4416; XW = 3260
stim, exp = [0] * N, [0] * N
hdr = lambda kind, hops, src, tag, p: 1 | kind << 1 | hops << 4 | src << 9 | tag << 13 | p << 21


def put(mem, t, lo, v):
    assert not mem[t] >> lo & v, ("two writes on one field", t, lo)
    mem[t] |= v << lo


def command(tier, t, mask, tgt, body):
    put(stim, t, L + SW * (RS.NT * RS.ROOT_COL + tier), hdr(RS.CTL, 0, 0, 0, mask | tgt << 16 | body << 26))


for k, d, nm, sl, arr in words:
    w = isd(off_we=1, off=off[sl] - bad[sl]) if nm == "off" else W[nm]
    command(k, d, MASK[k] if sl is None else 1 << sl, 2, w)
    for i, x in arr.items():
        if sl in (None, i):
            put(exp, x, XW * i + 3099, 1 | w << 1)
data = [[rnd.getrandbits(1024) for _ in range(80)] for _ in range(2)]
for n, (st, g) in enumerate(((sq, gq), (sb, gb))):
    kind = (RS.XQ, RS.XB)[n]
    for b, (i, leaf, x) in st.items():
        v = hdr(kind, 1, i, b, data[n][b])
        for q in range(4):
            put(stim, x + q, L + SW * i + 536, 1 << leaf | (q == 0) << 5 + leaf | (v >> 276 * q & (1 << 276) - 1) << 10)
    for i, arr in g.items():
        for d, src, b in arr:
            put(exp, d, XW * i + 1033 * src, 1 | n << 1 | b << 2 | data[n][b] << 9)
if a.case[:2] == "rd":
    k = RD_SLICE % 2; body = 0 | RD << 4 | (1 << RD_SLICE) << 12 | 3 << 28 | 64 << 31 | 1 << 44      # send unit: local copy to leaf 3, row 64, one row
    tc = tgw - 60; assert tc > 5; command(k, tc, 1 << RD_SLICE, 4, body)
    for x, tin in zip(rd_lo, rd_tin):
        put(stim, x, L + SW * RD_SLICE + 276, 1 << 259 | rnd.getrandbits(256))
        rdb = 1 << RD_SLICE | 1 << 16 | 128 << 19 | 0 << 29 | rnd.getrandbits(256) << 31
        put(stim, tin, 2208 * k, hdr(RD, c + 1, 0, 0, rdb))
for f, mem in (("stim.mem", stim), ("exp.mem", exp)):
    (OUT / f).write_text("".join("%x\n" % v for v in mem))
last = [max(d for v in g.values() for d, _, _ in v) for g in (gq, gb)]; first = [min(d for v in g.values() for d, _, _ in v) for g in (gq, gb)]
json.dump(dict(real=a.real, sched=a.sched or a.real, case=a.case, cycles=N, start=start, offsets=off, x_first_fragment=X0, gather_first=first, gather_last=last,
               beats_read=[len(r) for r in reads], phases=[q["p"]["ph"] for q in plan], calendar_rows=LEN), open(OUT / "info.json", "w"), indent=1)
print(f"RING_XS_GEN cycles {N} gather FP8 {first[0]}..{last[0]} BF16 {first[1]}..{last[1]} beats read {[len(r) for r in reads]} offsets {[off[i] for i in range(16)]}"
      f" commands per tier {len(words) // 2} during the gather {sum(1 for w in words if any(first[0] <= d <= last[1] for d in w[4].values()))}")
