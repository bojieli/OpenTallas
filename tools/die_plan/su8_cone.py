#!/usr/bin/env python3 -I
"""Forward cone of the three red status inputs of the as-built su8 core (6_final.v, db3f2140): which gates and flops they reach.
QC-PIPE-RTL 12-24.  Usage: su8_cone.py 6_final.v   (prints a table; exit 1 if a fact the pipeline rows rely on changes).
Facts checked (db3f2140, record 429b350f): red_busy and rd_v each reach exactly ONE gate, the OR4 that is a term of the next-state NOR of the
registered idle; red_fault reaches exactly ONE gate, an OR4 into the D of a sticky fault flop (the flop output feeds the same OR back)."""
import re
import sys
from collections import defaultdict

SEQ = re.compile(r"^(DFF|DHL|DLL|SDF|ICG|DFL)")


def parse(text):
    cells = []   # (type, name, {pin: net})
    for m in re.finditer(r"^\s*(\w+)\s+(\S+)\s*\((.*?)\);", text, re.S | re.M):
        typ, name, body = m.group(1), m.group(2), m.group(3)
        if typ in ("module", "input", "output", "wire", "assign"):
            continue
        pins = dict((p, n.strip()) for p, n in re.findall(r"\.(\w+)\(\s*([^)]*?)\s*\)", body))
        if pins:
            cells.append((typ, name, pins))
    return cells


OUT_PINS = ("Y", "Q", "QN", "CON", "SN", "H", "L", "Z")


def cone(cells, start, maxdepth=6):
    fan = defaultdict(list)
    for i, (t, n, p) in enumerate(cells):
        for pin, net in p.items():
            if pin not in OUT_PINS:
                fan[net].append((i, pin))
    res = []
    seen = set()
    frontier = [(start, 0, [])]
    while frontier:
        net, d, path = frontier.pop(0)
        for i, pin in fan.get(net, []):
            t, n, p = cells[i]
            step = f"{t}:{n}.{pin}"
            if SEQ.match(t):
                res.append((d + 1, "FLOP", step, path + [step]))
                continue
            if (i, pin) in seen:
                continue
            seen.add((i, pin))
            outs = [v for k, v in p.items() if k in OUT_PINS]
            if d + 1 >= maxdepth:
                res.append((d + 1, "DEEP", step, path + [step]))
                continue
            for o in outs:
                frontier.append((o, d + 1, path + [step]))
            if not outs:
                res.append((d + 1, "SINK", step, path + [step]))
    return res


def main(path):
    cells = parse(open(path).read())
    nets = {"rd_v": "c_rd_v", "red_busy": "c_red_busy", "red_fault": "c_red_fault"}
    ok = True
    for pin, net in nets.items():
        fan = [(t, n) for t, n, p in cells for k, v in p.items() if v == net and k not in OUT_PINS]
        c = cone(cells, net)
        print(f"{pin}: first-level gates {fan}")
        for d, kind, step, p in c:
            print(f"   depth {d} {kind} {step}   via {' > '.join(p)}")
        if len(fan) != 1 or not fan[0][0].startswith("OR4"):
            ok = False
            print(f"   FACT BROKEN: {pin} must reach exactly one OR4")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))


def backward(cells, flop_name_sub, maxdepth=8):
    drv = {}
    for i, (t, n, p) in enumerate(cells):
        for pin, net in p.items():
            if pin in OUT_PINS:
                drv[net] = i
    start = [i for i, (t, n, p) in enumerate(cells) if flop_name_sub in n and SEQ.match(t)][0]
    leaves = []
    stack = [(cells[start][2]["D"], 0)]
    seen = set()
    while stack:
        net, d = stack.pop()
        i = drv.get(net)
        if i is None:
            leaves.append(("PIN", net, d)); continue
        t, n, p = cells[i]
        if SEQ.match(t):
            leaves.append(("FLOP", n, d)); continue
        if (i, d) in seen or d >= maxdepth:
            continue
        seen.add((i, d))
        for pin, v in p.items():
            if pin not in OUT_PINS and not v.startswith("1'b"):
                stack.append((v, d + 1))
    return sorted(set(leaves))
