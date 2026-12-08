#!/usr/bin/env python3
"""core_record_cosim.py LECPY LECDIR [--cycles N] [--shift S]: sequential random co-simulation of lec.py's gold.aig (RTL as the parents
elaborate it) and gate.aig (netlist of record).  Port-based only: register names and added internal stages do not matter.
Same zero logical start state, same stimulus, reset held first; output ports compared after warm-up at shifts -S..S.
Black-box output pins get the same random value on both sides; black-box input pins are compared like outputs."""
import argparse, importlib.util, json, random, re, sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("lecpy"); ap.add_argument("lecdir")
ap.add_argument("--cycles", type=int, default=220); ap.add_argument("--shift", type=int, default=4)
ap.add_argument("--rst", type=int, default=16); ap.add_argument("--warm", type=int, default=48)
ap.add_argument("--quiet", type=int, default=12)
ap.add_argument("--static", default=r"^(sid|gid|hid|bsel|strap\w*|kid|inst_id|cfg_k|id_i|pos_id|lane_id)$")
ap.add_argument("--valid", action="append", default=[], help="DATA=VALID: compare output DATA only where output VALID is 1 on both sides")
ap.add_argument("--reset", action="append", default=[], help="PORT=ASSERTED_VALUE for a reset not named like one")
ap.add_argument("--json")
a = ap.parse_args()
spec = importlib.util.spec_from_file_location("lecmod", a.lecpy); L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)
N = 256; ALL = (1 << N) - 1
d = Path(a.lecdir)

def side(name):
    aig = L.read_aig(d / (name + ".aig")); amap = L.read_map(d / (name + ".map"))
    I, Ln = aig["I"], aig["L"]
    pis = {}
    for idx, names in amap["input"].items():
        pis[idx] = "pi:" + L.port_key(*names[0])
    latch = []
    for idx in range(Ln):
        key, inv = None, False
        for n, b in amap["latch"].get(idx, ()):
            key, inv = L.flop_key(n)
            if key: break
        latch.append((key, inv))
    return aig, pis, latch

G, T = side("gold"), side("gate")
ports = sorted({k for s in (G, T) for k in s[1].values()})
base = {p: re.sub(r"\[\d+\]$", "", p[3:]) for p in ports}
widths = {}
for p in ports: widths[base[p]] = widths.get(base[p], 0) + 1
try:
    rj = json.loads((d / "lec.json").read_text())
    asserted = ((rj.get("noreset_constants") or {}).get("reset_asserted") or {}).get("gold") or {}
except (OSError, ValueError):
    asserted = {}
resets = {k: v for k, v in asserted.items() if k in base}
RST = re.compile(r"(^|_)([a-z]?rst|reset|por)(_?n|_ni|_in)?$")
for p in ports:                      # every reset-named 1-bit port (wrst_n, rrst_n, rst_in, t_rst_n ...), also beside lec's own list
    b = base[p]
    m = RST.search(b)
    if p not in resets and widths[b] == 1 and m:
        resets[p] = 0 if (m[3] in ("n", "_n", "_ni", "_in")) else 1
for x in a.reset:
    n, v = x.split("=")
    for p in ports:
        if base[p] == n:
            resets[p] = int(v)
clocks = {p for p in ports if re.search(r"(^|_)(clk|ck|fclk)$", base[p]) and widths[base[p]] == 1}
statics = {p for p in ports if re.search(a.static, base[p])}

def stimulus(seed, density):
    rnd = random.Random(seed)
    st = {p: rnd.getrandbits(N) for p in statics}
    bb = {}
    out = []
    for c in range(a.cycles):
        v = {}
        for p in ports:
            if p in resets:
                on = c < a.rst
                v[p] = ALL if (resets[p] == 1) == on else 0
            elif p in statics:
                v[p] = st[p]
            elif c < a.rst + a.quiet:        # no traffic until every reset relay has released
                v[p] = 0
            elif widths[base[p]] <= 2 and density != 0.5:
                x = rnd.getrandbits(N)
                for _ in range(2):
                    x = (x & rnd.getrandbits(N)) if density < 0.5 else (x | rnd.getrandbits(N))
                v[p] = x
            else:
                v[p] = rnd.getrandbits(N)
        out.append(v)
    return out

def run(S, stim, seed):
    aig, pis, latch = S
    I, Ln, A = aig["I"], aig["L"], aig["A"]
    ands = aig["ands"]
    r0 = ands[0::2].tolist(); r1 = ands[1::2].tolist()
    body = ["def f(v):"]
    base_i = I + Ln + 1
    def lit(x):
        if x == 0: return "0"
        if x == 1: return "M"
        return "(v[%d]^M)" % (x >> 1) if x & 1 else "v[%d]" % (x >> 1)
    chunk = []
    funcs = []
    for k in range(A):
        chunk.append(" v[%d]=%s&%s" % (base_i + k, lit(r0[k]), lit(r1[k])))
        if len(chunk) == 20000 or k == A - 1:
            ns = {"M": ALL}
            exec("def f(v):\n" + "\n".join(chunk) + "\n", ns)
            funcs.append(ns["f"]); chunk = []
    v = [0] * (base_i + A)
    state = [ALL if inv else 0 for key, inv in latch]
    obs_idx = {}
    for i, (key, inv) in enumerate(latch):
        if key and key.startswith("lec_po_"):
            obs_idx["po:" + key[7:]] = (i, False)
        elif key and (".%si_" % L.BB) in key:
            obs_idx["bb:" + key] = (i, False)
    bbo = [(i, key) for i, (key, inv) in enumerate(latch) if key and (".%so_" % L.BB) in key]
    obs = {k: [] for k in obs_idx}
    nxt = aig["latches"]
    rnd_bb = {}
    for c, vals in enumerate(stim):
        for idx in range(I):
            v[idx + 1] = vals.get(pis.get(idx), 0)
        for i in range(Ln):
            v[I + 1 + i] = state[i]
        for i, key in bbo:
            h = (key, c)
            v[I + 1 + i] = random.Random("%d %s %d" % (seed, key, c)).getrandbits(N)
        for f in funcs: f(v)
        new = []
        for x in nxt:
            w = v[x >> 1] if x > 1 else (ALL if x == 1 else 0)
            if x & 1 and x > 1: w ^= ALL
            new.append(w)
        for k, (i, _) in obs_idx.items():
            obs[k].append(new[i])
        state = new
    return obs

res = dict(resets=resets, statics=sorted({base[p] for p in statics}), clocks=sorted(base[p] for p in clocks), runs=[])
worst = "MATCH"
rank = {"MATCH": 0, "SHIFT": 1, "DIFF": 2}
for seed, density in ((1, 0.5), (2, 0.15), (3, 0.85)):
    stim = stimulus(seed, density)
    og, ot = run(G, stim, seed), run(T, stim, seed)
    keys = sorted(set(og) & set(ot))
    start = a.rst + a.warm
    per = {}
    for k in keys:
        b = re.sub(r"\[\d+\]$", "", k)
        r = per.setdefault(b, dict(bits=0, mism={s: 0 for s in range(-a.shift, a.shift + 1)}, active=0, first=None))
        r["bits"] += 1
        g, t = og[k], ot[k]
        if len(set(g[start:])) > 1 or (g[start:] and g[start] not in (0, ALL)): r["active"] += 1
        vk = dict(v.split("=") for v in a.valid).get(b[3:])
        vk = vk and "po:" + vk
        for s in r["mism"]:
            m = 0
            for c in range(start, a.cycles - a.shift):
                m |= (g[c] ^ t[c + s]) & ((og[vk][c] & ot[vk][c + s]) if vk else ALL)
            r["mism"][s] += bin(m).count("1")
        if r["first"] is None:
            for c in range(start, a.cycles - a.shift):
                x = (g[c] ^ t[c]) & ((og[vk][c] & ot[vk][c]) if vk else ALL)
                if x:
                    r["first"] = dict(bit=k, cycle=c, patterns=bin(x).count("1"), pattern=(x & -x).bit_length() - 1)
                    break
    diff, shift = [], {}
    for b, r in per.items():
        if r["mism"][0] == 0: continue
        z = [s for s, m in r["mism"].items() if m == 0]
        if z: shift[b] = min(z, key=abs)
        else:
            diff.append(dict(port=b, bits=r["bits"], mismatching_bit_patterns=r["mism"][0], first=r["first"], statics_at_first={base[p]: None for p in statics}))
    verdict = "DIFF" if diff else "SHIFT" if shift else "MATCH"
    if diff and statics:
        for e in diff:
            n = e["first"]["pattern"]
            sv = {}
            for p in statics:
                m = re.search(r"\[(\d+)\]$", p)
                sv[base[p]] = sv.get(base[p], 0) | (((stim[0][p] >> n) & 1) << int(m[1] if m else 0))
            e["statics_at_first"] = sv
    res["runs"].append(dict(seed=seed, density=density, verdict=verdict, ports=len(per), only_gold=len(set(og) - set(ot)), only_gate=len(set(ot) - set(og)),
                            active_ports=sum(1 for r in per.values() if r["active"]), diff=diff[:12], n_diff=len(diff), shift=dict(list(shift.items())[:12]), n_shift=len(shift)))
    if rank[verdict] > rank[worst]: worst = verdict
    if worst == "DIFF": break
res["verdict"] = "COSIM-" + worst
if a.json: Path(a.json).write_text(json.dumps(res, indent=1))
r = res["runs"][-1]
print(res["verdict"], "ports", r["ports"], "active", r["active_ports"], "diff", r["n_diff"], "shift", r["n_shift"], json.dumps(r["diff"][:2])[:400], json.dumps(r["shift"])[:300])
