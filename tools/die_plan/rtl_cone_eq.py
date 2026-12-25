#!/usr/bin/env python3
"""Compare two flat yosys JSON netlists register by register.

  rtl_cone_eq.py A.json B.json [--neutral MODULE:PARAM=VALUE ...]      exit 0 = EQUAL, 1 = DIFFERENT

Both sides are elaborated, flattened and constant folded, never merged or mapped.  A state bit (flop, latch, output of a black box) is
identified by its hierarchical net name or instance path.  EQUAL means: the same ports, the same set of state bits, the same cell type
and parameters for each, and for every input pin of each of them, and every output port, the same tree of logic cells back to the same
state bits and ports.  That is a structural proof: no solver, no reset or reachability assumption.  Names that exist on one side only
are allowed when another name of the same bit exists on both sides (a new alias wire is not a difference).

An instance of a module that was not read keeps its pins without directions.  Each pin is then compared by what it is tied to: a known
driver, or, for a bit without one, the set of such pins on it.  --neutral drops a parameter of such an instance when it holds the value
named: for a parameter the module has, with that default, and that only one side writes out.
"""
import hashlib
import json
import sys

NEUTRAL = {}
STATE = ("dff", "sr", "latch", "mem", "ff")


def is_state(ctype, cell, black):
    return ctype in black or (ctype.startswith("$") and any(ctype.lstrip("$_").lower().find(s) >= 0 for s in STATE)) or not ctype.startswith("$")


def load(path):
    d = json.load(open(path))["modules"]
    tops = [(n, m) for n, m in d.items() if m["attributes"].get("top")]
    if len(tops) != 1:
        raise SystemExit(f"{path}: {len(tops)} top modules")
    black = {n for n, m in d.items() if n != tops[0][0]}
    left = [c["type"] for c in tops[0][1]["cells"].values() if c["type"] in d and d[c["type"]]["cells"]]
    if left:
        raise SystemExit(f"{path}: not flat, {left[0]} has cells")
    return tops[0][1], black


def h(*a):
    return hashlib.sha256(repr(a).encode()).digest()[:16]


def params(c):
    return tuple(sorted((k, str(v)) for k, v in c.get("parameters", {}).items() if k not in ("MEMID",) and not is_neutral(c["type"], k, v)))


def is_neutral(ctype, k, v):
    want = NEUTRAL.get((ctype, k))
    return want is not None and set(str(v)) <= {"0", "1"} and int(str(v), 2) == want


def names_of(m):
    n = {}
    for k, w in m["netnames"].items():
        if k.startswith("$") or w.get("hide_name"):
            continue
        for i, b in enumerate(w["bits"]):
            if isinstance(b, int):
                n.setdefault(b, []).append((k, i))
    return n


def states(m, black):
    """state cells: key -> (cell, name set).  Flops are split per bit, so vectors cut at other places still match."""
    nm = names_of(m)
    out = []
    for cn, c in m["cells"].items():
        t = c["type"]
        if not is_state(t, c, black):
            continue
        if t.startswith("$") and "Q" in c["connections"]:
            for i, q in enumerate(c["connections"]["Q"]):
                out.append((c, i, frozenset(nm.get(q, ())), q))
        else:
            out.append((c, None, frozenset([("cell:" + cn, 0)]), None))
    return out


def side(m, black, sid):
    """sid: state index -> shared id.  Returns the source hash per bit and the driver table."""
    src, drv = {}, {}
    for k, p in m["ports"].items():
        if p["direction"] != "output":
            for i, b in enumerate(p["bits"]):
                src[b] = h("port", k, i)
    for (c, i, _, q), s in sid:
        if i is not None:
            src[q] = h("state", s)
        else:
            for pn, dr in c.get("port_directions", {}).items():
                if dr != "input":
                    for j, b in enumerate(c["connections"][pn]):
                        if isinstance(b, int):
                            src[b] = h("state", s, pn, j)
    for cn, c in m["cells"].items():
        if is_state(c["type"], c, black):
            continue
        for pn, dr in c["port_directions"].items():
            if dr == "output":
                for j, b in enumerate(c["connections"][pn]):
                    if isinstance(b, int):
                        drv[b] = (c, pn, j)
    loose = {}
    for (c, i, _, _q), s in sid:
        if i is None and not c.get("port_directions"):
            for pn, bits in c["connections"].items():
                for j, b in enumerate(bits):
                    if isinstance(b, int) and b not in src and b not in drv:
                        loose.setdefault(b, []).append((s, pn, j))
    for b, pins in loose.items():
        src[b] = h("tied", sorted(pins))
    memo = dict(src)
    cellh = {}

    def ins(c):
        return [b for pn, dr in sorted(c["port_directions"].items()) if dr == "input" for b in c["connections"][pn]]

    def get(b):
        if not isinstance(b, int):
            return h("const", b)
        st = [b]
        while st:
            x = st[-1]
            if x in memo:
                st.pop()
                continue
            if x not in drv:
                memo[x] = h("undriven")
                st.pop()
                continue
            c, pn, j = drv[x]
            miss = [y for y in ins(c) if isinstance(y, int) and y not in memo]
            if miss:
                if len(st) > 2000000:
                    raise SystemExit("combinational loop")
                st.extend(miss)
                continue
            if id(c) not in cellh:
                cellh[id(c)] = h(c["type"], params(c), tuple((p, tuple(memo[y] if isinstance(y, int) else h("const", y) for y in c["connections"][p]))
                                                              for p, dr in sorted(c["port_directions"].items()) if dr == "input"))
            memo[x] = h(cellh[id(c)], pn, j)
            st.pop()
        return memo[b]
    return get


def compare(pa, pb, show=8):
    (ma, ba), (mb, bb) = load(pa), load(pb)
    bad = []
    sa, sb = states(ma, ba), states(mb, bb)
    byname = {}
    for i, s in enumerate(sb):
        for n in s[2]:
            byname[n] = i
    ida, idb, used = [], [], set()
    for i, s in enumerate(sa):
        hit = {byname[n] for n in s[2] if n in byname}
        if len(hit) != 1 or hit & used:
            bad.append(("state bit only in A, or ambiguous", sorted(s[2])[:2]))
            continue
        j = hit.pop()
        used.add(j)
        ida.append((s, i))
        idb.append((sb[j], i))
    for j, s in enumerate(sb):
        if j not in used:
            bad.append(("state bit only in B", sorted(s[2])[:2]))
    ga, gb = side(ma, ba, ida), side(mb, bb, idb)
    pins = 0
    for (x, _), (y, _) in zip(ida, idb):
        ca, cb = x[0], y[0]
        pw = lambda c: tuple(p for p in params(c) if x[1] is None or p[0] not in ("WIDTH", "ARST_VALUE", "SRST_VALUE"))
        rv = lambda c, i: tuple(str(c["parameters"][k])[::-1][i:i + 1] for k in ("ARST_VALUE", "SRST_VALUE") if k in c.get("parameters", {})) if i is not None else ()
        if ca["type"] != cb["type"] or pw(ca) != pw(cb) or rv(ca, x[1]) != rv(cb, y[1]):
            bad.append(("cell differs", sorted(x[2])[:2]))
            continue
        if set(ca["connections"]) != set(cb["connections"]):
            bad.append(("pins", sorted(x[2])[:2]))
            continue
        for p in ca["connections"]:
            if ca.get("port_directions", {}).get(p, "input") != "input":
                continue
            va, vb = ca["connections"][p], cb["connections"].get(p, [])
            if x[1] is not None and p == "D":
                va, vb = [va[x[1]]], [vb[y[1]]]
            pins += len(va)
            if len(va) != len(vb) or any(ga(u) != gb(v) for u, v in zip(va, vb)):
                bad.append(("input cone of pin " + p, sorted(x[2])[:2]))
    ports = lambda m: {k: (p["direction"], len(p["bits"])) for k, p in m["ports"].items()}
    if ports(ma) != ports(mb):
        bad.append(("ports", sorted(set(ports(ma).items()) ^ set(ports(mb).items()))[:4]))
    else:
        for k, p in ma["ports"].items():
            if p["direction"] != "input":
                pins += len(p["bits"])
                if any(ga(u) != gb(v) for u, v in zip(p["bits"], mb["ports"][k]["bits"])):
                    bad.append(("output port", k))
    return bad, len(sa), len(sb), pins


def main(a):
    a = list(a)
    while "--neutral" in a:
        i = a.index("--neutral")
        mod, rest = a[i + 1].split(":")
        p, v = rest.split("=")
        NEUTRAL[(mod, p)] = int(v)
        del a[i:i + 2]
    if len(a) != 2:
        raise SystemExit(__doc__)
    bad, na, nb, pins = compare(*a)
    ok = not bad and na == nb and na > 0
    print(("EQUAL" if ok else "DIFFERENT"), f"state {na} / {nb}, pin bits compared {pins}, differences {len(bad)}", bad[:8] if bad else "")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
