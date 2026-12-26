#!/usr/bin/env python3
"""Prove two flattened RTLIL netlists of one module structurally equal, register by register.

  netlist_same.py GOLD.il GATE.il --top MODULE [--rename REGEX=TEXT ...]

Both come from yosys: proc; flatten; opt_expr; opt_clean; memory_collect; opt_clean.  State points (flops, memories, cells without a
model such as hard macros and SRAMs) are paired by name.  For each pair every input bit's logic cone, down to state points, module
inputs and constants, is hashed bit by bit; the netlists are equal when the state points pair one to one and all hashes agree, module
outputs included.  This is a structural proof: equal logic written differently is reported as different, never the other way round.
With --sat YOSYS each differing input bit is then given to the yosys SAT solver: both cones down to the nets that hash alike on the two
sides (free variables), which is again a proof when it holds; what the solver cannot prove stays a difference.
Memory read ports are compared one by one, so their order does not matter.  Exit 0 = equal.
"""
import argparse
import collections
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.setrecursionlimit(1000000)
TOK = re.compile(r"(\d+)'([01xzm-]*)|([\\$]\S+)(?: \[(\d+)(?::(\d+))?\])?|(-?\d+)|([{}])")
FF = re.compile(r"^\$(a|s)?(l)?dff|^\$_.*DFF|^\$dffsr|^\$_?dlatch|^\$sr$", re.I)


class Net:
    def __init__(self, path, top, ren=()):
        self.w, self.cells, self.par, self.io, self.ren = {}, {}, {}, {}, ren
        self.bitname = {}
        self.outp, self.body = {}, {}             # other module -> its output ports, digest of its content
        inside = typ = mod = None
        auto = {}
        self.init, last = {}, None                # initial values of the top's wires
        conns = []
        with open(path) as f:
            for line in f:
                if line.startswith("module "):
                    mod = line.split()[1]
                    inside = mod == "\\" + top
                    self.outp[mod], auto = set(), {}
                    self.body[mod] = hashlib.blake2b(digest_size=16)
                elif mod is None:
                    continue
                elif not inside:
                    if "attribute" not in line.split(None, 1)[:1] or line.startswith("  attribute \\init "):       # tool-made names by order of appearance
                        self.body[mod].update(re.sub(r"\$\S*\$\d+", lambda m: "$%d" % auto.setdefault(m[0], len(auto)), line).encode())
                    if line.startswith("  wire "):
                        t = line.split()
                        if "output" in t or "inout" in t:
                            self.outp[mod].add(t[-1])
                elif line.startswith(("  attribute", "    attribute")):
                    if inside and line.startswith("  attribute \\init "):
                        last = line.split()[-1]
                    continue
                elif line.startswith("  wire "):
                    t = line.split()
                    if last is not None:
                        self.init[t[-1]], last = last, None
                    self.w[t[-1]] = int(t[t.index("width") + 1]) if "width" in t else 1
                    for d in ("input", "output", "inout"):
                        if d in t:
                            self.io[t[-1]] = d
                elif line.startswith("  cell "):
                    _, typ, nm = line.split()
                    cur = self.cells[nm] = (typ, [], {})
                elif line.startswith("    parameter "):
                    cur[1].append(line.strip())
                elif line.startswith("    connect "):
                    _, p, s = line.split(None, 2)
                    cur[2][p] = s
                elif line.startswith("  connect "):
                    conns.append(line[10:].strip())
        if not self.w:
            raise SystemExit(f"{path}: module {top} not found")
        self.off, n = {}, 2
        for k, v in self.w.items():
            self.off[k] = n
            n += v
        self.uf = list(range(n))                  # bit 0 / 1 = constants
        for c in conns:
            v = self.sig(c)
            h = len(v) // 2
            for a, b in zip(v[:h], v[h:]):
                self.join(a, b)
        for nm, (typ, par, con) in self.cells.items():
            for p in con:
                con[p] = [self.find(b) for b in self.sig(con[p])]

    def find(self, b):
        if b < 0:
            return b
        r = b
        while self.uf[r] != r:
            r = self.uf[r]
        while self.uf[b] != r:
            self.uf[b], b = r, self.uf[b]
        return r

    def join(self, a, b):
        a, b = self.find(a), self.find(b)
        if a < 0 or b < 0:
            return
        if a > b:
            a, b = b, a
        self.uf[b] = a

    def sig(self, s):
        """bits, LSB first inside each operand; x / z = -1.  '{ a b }' lists the most significant part first"""
        out, stack = [], []
        for bw, bits, wn, hi, lo, dec, br in TOK.findall(s):
            if br == "{":
                stack.append([])
                continue
            if br == "}":
                p = stack.pop()
                v = [b for x in reversed(p) for b in x]
            elif wn:
                o, w = self.off[wn], self.w[wn]
                h = int(hi) if hi else w - 1
                l = int(lo) if lo else (h if hi else 0)
                v = list(range(o + l, o + h + 1))
            elif bw:
                v = [{"0": 0, "1": 1}.get(c, -1) for c in reversed(bits)]
                v += [v[-1] if v and v[-1] < 0 else 0] * (int(bw) - len(v))
            else:
                v = [int(dec) >> i & 1 for i in range(32)]
            (stack[-1] if stack else out).append(v)
        return [b for x in out for b in x]

    def nice(self, n):
        for a, b in self.ren:
            n = a.sub(b, n)
        return n

    def prepare(self):
        self.names = collections.defaultdict(list)
        for k, o in self.off.items():
            if k.startswith("\\"):
                nk = self.nice(k)
                for i in range(self.w[k]):
                    self.names[self.find(o + i)].append(f"{nk}[{i}]")
        self.drv, self.state = {}, {}
        for nm, (typ, par, con) in self.cells.items():
            if typ in ("$scopeinfo",):
                continue
            isff = bool(FF.match(typ))
            if isff:
                self.drv.update({b: ("ff", nm, i) for i, b in enumerate(con["\\Q"])})
            elif typ in ("$mem_v2", "$mem"):
                self.drv.update({b: ("mem", nm, i) for i, b in enumerate(con.get("\\RD_DATA", []))})
            elif typ.startswith("$"):
                self.drv.update({b: ("op", nm, i) for i, b in enumerate(con.get("\\Y", []))})
        for k, d in self.io.items():
            if d != "output":
                for i in range(self.w[k]):
                    self.drv[self.find(self.off[k] + i)] = ("in", k, i)


def h(*x):
    return hashlib.blake2b(repr(x).encode(), digest_size=12).digest()


def par(ps, name, d=0):
    for p in ps:
        t = p.split()
        q = t[1:] if t[1].startswith("\\") else t[2:]
        if q[0] == name:
            v = q[1]
            return int(v.split("'")[1].replace("x", "0") or "0", 2) if "'" in v else (int(v) if re.fullmatch(r"-?\d+", v) else v)
    return d


def bits_of(ps, name):
    for p in ps:
        t = p.split(None, 3)
        if name in t:
            v = p.split(name, 1)[1].strip()
            m = re.match(r"(\d+)'([01xz-]*)$", v)
            if m:
                return m[2].rjust(int(m[1]), "0")[::-1]
            return bin(int(v))[2:][::-1] if re.fullmatch(r"\d+", v) else v
    return ""


class Cone:
    def __init__(self, net, ids, outs):
        self.n, self.ids, self.outs, self.memo = net, ids, outs, {}
        self.in_, self.free = {}, collections.Counter()

    def bit(self, b):
        """iterative, so deep cones do not hit the stack limit"""
        memo, n = self.memo, self.n
        if b in memo:
            return memo[b]
        st = [b]
        while st:
            x = st[-1]
            if x in memo:
                st.pop()
                continue
            if x < 0:
                memo[x] = b"x"
            elif x < 2 and x not in n.drv:
                memo[x] = b"c%d" % x
            elif x in self.ids:
                memo[x] = h("s", self.ids[x])
            elif x in self.outs:
                memo[x] = h("o", self.outs[x])
            else:
                d = n.drv.get(x)
                if d is None:
                    self.free[x] += 1
                    memo[x] = h("undriven", min(n.names.get(x) or ["?"]))
                elif d[0] == "ff":                              # a register without a partner, reported by compare()
                    memo[x] = h("unpaired", id(n), d[1], d[2])
                elif d[0] == "in":
                    memo[x] = h("in", d[1], d[2])
                else:
                    typ, ps, con = n.cells[d[1]]
                    need = [(p, y) for p in sorted(con) for y in con[p] if p != "\\Y"] if d[0] == "op" else self.memport(d)[1]
                    miss = [y for _, y in need if y not in memo]
                    if miss:
                        st += miss
                        continue
                    if d[0] == "op":
                        k = self.in_.get(d[1])
                        if k is None:
                            k = self.in_[d[1]] = h(typ, sorted(ps), [(p, [memo[y] for y in con[p]]) for p in sorted(con) if p != "\\Y"])
                        memo[x] = h(k, d[2])
                    else:
                        memo[x] = h("rd", self.memport(d)[0], [memo[y] for _, y in need], self.memport(d)[2])
            if x in memo:
                st.pop()
        return memo[b]

    def memport(self, d):
        """asynchronous or synchronous read port of a memory without write ports (a table), or of a named memory"""
        typ, ps, con = self.n.cells[d[1]]
        W, A = par(ps, "\\WIDTH"), par(ps, "\\ABITS")
        p, i = divmod(d[2], W)
        need = [("a", y) for y in con["\\RD_ADDR"][A * p:A * p + A]] + [(q, con[q][p]) for q in ("\\RD_EN", "\\RD_CLK", "\\RD_ARST", "\\RD_SRST") if q in con]
        flags = [bits_of(ps, q)[p:p + 1] for q in ("\\RD_CLK_ENABLE", "\\RD_CLK_POLARITY", "\\RD_WIDE_CONTINUATION")]
        ident = (W, A, par(ps, "\\SIZE"), hashlib.sha256(bits_of(ps, "\\INIT").encode()).hexdigest() if par(ps, "\\WR_PORTS") == 0 else self.n.nice(d[1]))
        return (ident, flags), need, i


def sat_prove(ca, cb, todo, yosys, workdir, deep=False):
    """todo: {(gold bit, gate bit)} -> set of the pairs proven equal for every value of the shared nets.
    Shared nets are free, which forgets how they depend on each other; deep = only state points, module inputs and memory words are free."""
    common = set(ca.memo.values()) & set(cb.memo.values()) - {b"x"}
    text, wires, inputs = [], [], {}

    def side(c, tag):
        n, seen, cellno = c.n, {}, {}

        def leaf(key):
            return inputs.setdefault(key, f"\\i{len(inputs)}")

        def ref(x):
            """signal text of one bit; adds the driving cell to the work list when the bit is not shared"""
            m = c.memo.get(x)
            if x in (0, 1) and x not in n.drv:
                return f"1'{x}"
            d = n.drv.get(x)
            if m in common and not (deep and x not in c.ids and x not in c.outs and d is not None and d[0] == "op"):
                return leaf(m)
            if x < 0 or d is None or d[0] != "op":
                return leaf((tag, x) if x >= 0 else (tag, "x", len(inputs)))     # own free variable: can only make the proof fail
            if d[1] not in cellno:
                cellno[d[1]] = len(cellno)
                work.append(d[1])
            return f"\\{tag}{cellno[d[1]]} [{d[2]}]"

        work = []
        for x in sorted({t[tag == "b"] for t in todo}):
            seen[x] = ref(x)
        while work:
            nm = work.pop()
            typ, ps, con = n.cells[nm]
            k = cellno[nm]
            wires.append(f"  wire width {len(con[chr(92) + 'Y'])} \\{tag}{k}")
            body = [f"  cell {typ} \\c{tag}{k}"] + ["    " + q for q in ps]
            for q, v in con.items():
                body.append(f"    connect {q} " + (f"\\{tag}{k}" if q == "\\Y" else "{ " + " ".join(ref(y) for y in reversed(v)) + " }"))
            text.append("\n".join(body + ["  end"]))
        return seen

    sa, sb = side(ca, "a"), side(cb, "b")
    order = sorted(todo)
    for i, (x, y) in enumerate(order):
        wires.append(f"  wire output {len(inputs) + i + 1} \\o{i}")
        text.append(f"  cell $xor \\x{i}\n    parameter \\A_SIGNED 0\n    parameter \\B_SIGNED 0\n    parameter \\A_WIDTH 1\n    parameter \\B_WIDTH 1\n"
                    f"    parameter \\Y_WIDTH 1\n    connect \\A {sa[x]}\n    connect \\B {sb[y]}\n    connect \\Y \\o{i}\n  end")
    wires += [f"  wire input {i + 1} {w}" for i, w in enumerate(inputs.values())]
    f = Path(workdir) / "miter.il"
    f.write_text("module \\miter\n" + "\n".join(wires + text) + "\nend\n")

    def run(idx):
        cmd = "read_rtlil %s; hierarchy -top miter; opt_expr; opt_merge; opt_clean; sat -verify -timeout 600 %s" % (f, " ".join(f"-prove o{i} 0" for i in idx))
        q = subprocess.run([yosys, "-Q", "-T", "-p", cmd], capture_output=True, text=True)
        ok = q.returncode == 0 and "SAT proof finished - no model found: SUCCESS!" in q.stdout
        if not ok and "model found: FAIL!" not in q.stdout and "Interrupted" not in q.stdout:
            raise SystemExit("yosys could not judge the miter: " + (q.stderr or q.stdout)[-600:])
        return ok

    def split(idx):
        if not idx:
            return []
        if run(idx):
            return idx
        return [] if len(idx) == 1 else split(idx[:len(idx) // 2]) + split(idx[len(idx) // 2:])
    good = {order[i] for i in split(list(range(len(order))))}
    print(f"SAT{' to the state points' if deep else ''}: {len(order)} differing input bits, {len(good)} proven equal; {len(text) - len(order)} cells, {len(inputs)} free nets")
    if not deep and len(good) < len(order):
        good |= sat_prove(ca, cb, set(order) - good, yosys, workdir, True)
    return good


def compare(a, b, yosys=None, workdir=None):
    """-> list of differences"""
    diff = []
    soft = []                                     # (message, differing input bits): the solver may clear these

    def check(msg, xs, ys, same):
        """structure must agree; input bits that hash differently are left to the solver"""
        if not same or len(xs) != len(ys):
            diff.append(msg)
            return
        bad = {(x, y) for x, y in zip(xs, ys) if ca.bit(x) != cb.bit(y)}
        if bad:
            soft.append((msg, bad))
    for n in (a, b):
        n.prepare()
    A = {}
    ida, idb = {}, {}
    ffa = {x: v for x, v in a.drv.items() if v[0] == "ff"}
    ffb = {x: v for x, v in b.drv.items() if v[0] == "ff"}
    byname = {}
    for x in ffa:
        nm = a.names.get(x)
        if not nm:
            diff.append(f"gold register without a name: cell {ffa[x][1]}")
            continue
        ida[x] = min(nm)
        for q in nm:
            byname[q] = x
    taken = {}
    for x in ffb:
        hit = {byname[q] for q in b.names.get(x, ()) if q in byname}
        if len(hit) != 1:
            diff.append(f"gate register pairs with {len(hit)} gold registers: {(b.names.get(x) or [ffb[x][1]])[0]}")
            continue
        g = hit.pop()
        if g in taken:
            diff.append(f"two gate registers pair with {ida[g]}")
        taken[g] = x
        idb[x] = ida[g]
    diff += [f"gold register missing: {ida[g]}" for g in ida if g not in taken]

    def hard(n):
        r, outs = {}, {}
        for nm, (typ, ps, con) in n.cells.items():
            if not typ.startswith("$"):
                r[n.nice(nm)] = nm
                if typ not in n.outp:
                    raise SystemExit(f"no module {typ} in the netlist: the outputs of cell {nm} are unknown")
                for p, v in con.items():
                    if p in n.outp[typ]:                                     # only a driver names its net, never a pin that reads it
                        for i, y in enumerate(v):
                            outs.setdefault(y, []).append((n.nice(nm), p, i))
        return r, {y: sorted(v) for y, v in outs.items()}
    ha, oa = hard(a)
    hb, ob = hard(b)
    diff += [f"hard cell on one side only: {x}" for x in sorted(set(ha) ^ set(hb))]
    ca, cb = Cone(a, ida, oa), Cone(b, idb, ob)
    nbits = 0
    for g, x in taken.items():
        _, na, ia = ffa[g]
        _, nb, ib = ffb[x]
        (ta, pa, xa), (tb, pb, xb) = a.cells[na], b.cells[nb]
        w = len(xa["\\Q"])
        ports = [p for p in sorted(xa) if p != "\\Q"]
        za = [xa[p][ia if p in ("\\D", "\\AD") else 0] for p in ports]
        zb = [xb[p][ib if p in ("\\D", "\\AD") else 0] for p in ports] if sorted(xa) == sorted(xb) else []
        ra = [(q, bits_of(pa, q)[ia:ia + 1]) if "VALUE" in q else (q, par(pa, q)) for q in ("\\ARST_VALUE", "\\SRST_VALUE", "\\CLK_POLARITY", "\\EN_POLARITY", "\\ARST_POLARITY", "\\SRST_POLARITY", "\\ALOAD_POLARITY")]
        rb = [(q, bits_of(pb, q)[ib:ib + 1]) if "VALUE" in q else (q, par(pb, q)) for q in ("\\ARST_VALUE", "\\SRST_VALUE", "\\CLK_POLARITY", "\\EN_POLARITY", "\\ARST_POLARITY", "\\SRST_POLARITY", "\\ALOAD_POLARITY")]
        nbits += 1
        check(f"input logic differs: {ida[g]}", za, zb, ta == tb and ra == rb)
    ncell = 0
    for x in sorted(set(ha) & set(hb)):
        (ta, pa, xa), (tb, pb, xb) = a.cells[ha[x]], b.cells[hb[x]]
        ncell += 1
        same = a.nice(ta) == b.nice(tb) and a.body[ta].digest() == b.body[tb].digest() and sorted(pa) == sorted(pb) and {p: len(v) for p, v in xa.items()} == {p: len(v) for p, v in xb.items()}
        check(f"hard cell inputs differ: {x}", [y for p in sorted(xa) for y in xa[p]], [y for p in sorted(xb) for y in xb[p]], same)
    wm = lambda n: {n.nice(k): v for k, v in n.cells.items() if v[0] in ("$mem_v2", "$mem") and par(v[1], "\\WR_PORTS")}
    ma, mb = wm(a), wm(b)
    diff += [f"written memory on one side only: {x}" for x in sorted(set(ma) ^ set(mb))]
    for x in set(ma) & set(mb):
        (ta, pa, xa), (tb, pb, xb) = ma[x], mb[x]
        ps = [p for p in xa if p.startswith("\\WR_")]
        same = [q for q in sorted(pa) if "WR_" in q] == [q for q in sorted(pb) if "WR_" in q] and all(len(xa[p]) == len(xb.get(p, [])) for p in ps)
        check(f"memory write ports differ: {x}", [y for p in ps for y in xa[p]], [y for p in ps for y in xb.get(p, [])], same)
    nout = 0
    for k, d in a.io.items():
        if b.io.get(k) != d or a.w[k] != b.w.get(k):
            diff.append(f"port differs: {k}")
        elif d != "input":
            nout += a.w[k]
            check(f"output logic differs: {k}", [a.find(a.off[k] + i) for i in range(a.w[k])], [b.find(b.off[k] + i) for i in range(b.w[k])], True)
    diff += [f"port only in the gate: {k}" for k in b.io if k not in a.io]
    print(f"registers {len(ffa)} / {len(ffb)}, compared {nbits}; hard cells {ncell}; written memories {len(ma)}; output bits {nout}; "
          f"undriven bits read {len(ca.free)} / {len(cb.free)}")
    ia, ib = ({n.nice(k): v for k, v in n.init.items() if k.startswith("\\")} for n in (a, b))
    diff += [f"initial value differs: {k}" for k in sorted(set(ia) | set(ib)) if ia.get(k) != ib.get(k)]
    if not nbits:
        diff.append("nothing compared")
    good = sat_prove(ca, cb, set().union(*(x for _, x in soft)), yosys, workdir) if yosys and soft else set()
    diff += [m for m, x in soft if x - good]
    if workdir and soft:
        Path(workdir, "unproven.txt").write_text("".join(f"{m}\t{sorted(x - good)}\t"
            f"{[(a.names.get(p, ['-'])[0], b.names.get(q, ['-'])[0], a.drv.get(p), b.drv.get(q)) for p, q in sorted(x - good)[:3]]}\n" for m, x in soft if x - good))
    return diff


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("gold")
    ap.add_argument("gate")
    ap.add_argument("--top", required=True)
    ap.add_argument("--rename", nargs="*", default=[], metavar="REGEX=TEXT", help="applied to the names of both sides, e.g. a new generate block")
    ap.add_argument("--keep", metavar="DIR", help="keep the SAT problem (miter.il) and the list of unproven bits here")
    ap.add_argument("--sat", metavar="YOSYS", help="yosys binary: prove the structurally different input bits with its SAT solver")
    a = ap.parse_args(argv)
    ren = [(re.compile(x.rsplit("=", 1)[0]), x.rsplit("=", 1)[1]) for x in a.rename]
    with tempfile.TemporaryDirectory() as t:
        if a.keep:
            Path(a.keep).mkdir(parents=True, exist_ok=True)
        d = compare(Net(a.gold, a.top, ren), Net(a.gate, a.top, ren), a.sat, a.keep or t)
    c = collections.Counter(re.sub(r"\[\d+\]", "[*]", x) for x in d)
    for x, n in c.most_common(40):
        print(f"DIFF {n} x {x}")
    print("EQUAL" if not d else f"NOT EQUAL ({len(d)})")
    return 1 if d else 0


if __name__ == "__main__":
    sys.exit(main())
