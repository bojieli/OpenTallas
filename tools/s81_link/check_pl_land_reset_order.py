#!/usr/bin/env python3
"""check_pl_land_reset_order.py NETLIST.v RTLIL [--control]

Gate of OT_S81_LPL_RVLD (ot_pl_land_local_r RVLD=1) on a synthesized netlist.  RVLD=1 drops the writer's slot-valid qualifier,
so for every writer/reader pair (joined by the bank nets) both reset orders must hold.  dw / dr = register stages from the
common reset source to the writer's / the reader's rq flop:
  release:   K + (dr - dw) > EPOCH_BIAS % D      (the reader never reads a slot before it is written)
  assertion: dr <= dw                            (the writer's reset does not assert before the reader's)
NETLIST = 1_2_yosys.v (module boundaries of ot_pl_land_local_r / _w kept), RTLIL = 1_1_yosys_canonicalize.rtlil (parameters).
Below the common source the reset path may hold only plain clocked flops, buffers and inverters, all on the writer's and
reader's one clock port, with equal polarity; anything else FAILs.  The source may be an async set / reset flop (the reset
synchroniser), which both sides must share.  --control re-runs the check on two mutated copies of the
netlist (one stage added before a reader's rsi: assertion order; two before a writer's: release order) and passes only if the
netlist passes and every planted copy FAILs: one stage before a reader, two before a writer, a broken reader under the
short paramod name and one under an unknown landing name.  Exit 0 = PASS.
"""
import re
import sys

ID = r"(?:\\\S+ |[A-Za-z_$][A-Za-z0-9_$]*)"
NET = re.compile(r"(\\\S+|[A-Za-z_$][A-Za-z0-9_$]*)\s*(\[\d+(?::\d+)?\])?")
INST = re.compile(r"^\s*(\\\S+|[A-Za-z_][A-Za-z0-9_$]*)\s+(\\\S+|[A-Za-z_][A-Za-z0-9_$]*)\s*\($")
PIN = re.compile(r"^\s*\.(\w+|\\\S+)\s*\((.*)\),?$")
BUF = re.compile(r"^(INV|BUF|CKINV|HB\d)")
FLOP = re.compile(r"^(DFF|SDF|ICG)")
PLAIN_FLOP = re.compile(r"^DFFHQN")
OUTPINS = ("Q", "QN", "Y", "CON", "SN", "H", "L", "GCLK")


def key(expr):
    """one net token -> canonical string (escaped names keep their backslash, select appended)"""
    m = NET.match(expr.strip())
    return (m.group(1) + (m.group(2) or "")) if m else expr.strip()


class Module:
    def __init__(self, name):
        self.name, self.cells, self.inputs, self.outputs, self.assign = name, {}, set(), set(), {}
        self.drv = None

    def drivers(self, mods):
        if self.drv is None:
            self.drv = {}
            for inst, (typ, pins) in self.cells.items():
                sub = mods.get(typ)
                for p, n in pins.items():
                    if (sub is None and p in OUTPINS) or (sub is not None and p in sub.outputs):
                        if not n.startswith("{"):
                            self.drv[key(n)] = (inst, p)
        return self.drv


# landing modules the gate knows.  Any other instantiated module whose name holds "ot_pl_land" FAILS.
SIDES = {"ot_pl_land_local_r": "r", "ot_pl_land_local_w": "w"}
WRAPPERS = {f"ot_pl_land_{n}{s}": s for n in ("", "chunk_", "split_", "vector_reset_") for s in "rw"}   # must hold a local of its side
HELPERS = {"ot_pl_land_reset_forest", "ot_pl_land_reset_forest3", "ot_pl_land_rst_copy", "ot_pl_land_field_copies",
           "ot_pl_land_field_copy_group", "ot_pl_land_field_copy_bit"}                                   # hold no writer / reader pair


def land_name(mod):
    """the ot_pl_land* component of a module name ($paramod$<hash>\\name or $paramod\\name\\W=...), else None"""
    return next((c for c in mod.split("\\") if "ot_pl_land" in c), None)


def classify(d):
    """every instantiated landing module must be known; a wrapper must still contain a local of its side"""
    errors = []

    def holds(mod, side, seen=()):
        for t, _ in d.mods[mod].cells.values() if mod in d.mods else ():
            if SIDES.get(land_name(t)) == side or (t not in seen and holds(t, side, seen + (t,))):
                return True
        return False
    for path, mod in [((), d.top)] + d.inst:
        for inst, (t, _) in d.mods[mod].cells.items():
            n = land_name(t)
            if n is None or n in HELPERS:
                continue
            where = "/".join(path + (inst,))
            if n in SIDES:
                if t not in d.mods:
                    errors.append(f"{where}: cannot classify {t}: no module body in the netlist")
            elif n not in WRAPPERS:
                errors.append(f"{where}: cannot classify landing module {t}")
            elif not holds(t, WRAPPERS[n]):
                errors.append(f"{where}: cannot classify {t}: wrapper without its local {WRAPPERS[n]} instance (flattened?)")
    return errors


def parse(lines):
    mods, m, inst = {}, None, None
    for line in lines:
        s = line.rstrip("\n")
        if s.startswith("module "):
            m = Module(s.split()[1].split("(")[0])
            mods[m.name] = m
            continue
        if m is None:
            continue
        t = s.strip()
        if inst is not None:
            if t == ");":
                inst = None
            else:
                pm = PIN.match(s)
                if pm:
                    m.cells[inst][1][pm.group(1)] = pm.group(2).strip()
            continue
        if t.startswith("endmodule"):
            m = None
        elif t.startswith("input ") or t.startswith("output "):
            d = m.inputs if t[0] == "i" else m.outputs
            d.add(t.rstrip(";").split()[-1])
        elif t.startswith("assign "):
            lhs, rhs = t[7:].rstrip(";").split(" = ", 1)
            if not lhs.startswith("{"):
                m.assign[key(lhs)] = rhs.strip()
        else:
            im = INST.match(s)
            if im and im.group(1) not in ("wire", "reg", "module"):
                inst = im.group(2)
                m.cells[inst] = (im.group(1), {})
    return mods


def params(rtlil):
    out, name = {}, None
    for line in rtlil:
        if line.startswith("module "):
            name = line.split()[1]
            name = name.lstrip("\\")
            out[name] = {}
        elif name and line.startswith("  parameter \\"):
            p = line.split()
            if len(p) >= 3:
                out[name][p[1][1:]] = p[2]
        elif line.startswith("end"):
            name = None
    return out


class Design:
    def __init__(self, mods):
        self.mods = mods
        used = {t for m in mods.values() for t, _ in m.cells.values()}
        tops = [n for n, m in mods.items() if n not in used and m.cells]
        self.top = max(tops, key=lambda n: len(mods[n].cells))
        self.inst = []            # (path tuple, module name) of every module instance

        def walk(mod, path):
            for i, (t, _) in mods[mod].cells.items():
                if t in mods:
                    self.inst.append((path + (i,), t))
                    walk(t, path + (i,))
        walk(self.top, ())

    def module(self, path):
        m = self.mods[self.top]
        for i in path:
            m = self.mods[m.cells[i][0]]
        return m

    def step(self, path, net):
        """driver of net in instance `path` -> (kind, path, payload)"""
        for _ in range(10000):
            m = self.module(path)
            d = m.drivers(self.mods).get(net)
            if d is None:
                if net in m.assign:
                    net = key(m.assign[net])
                    continue
                base = net.split("[")[0]
                if base != net and base in m.assign and re.fullmatch(ID.strip(), m.assign[base] + " " if m.assign[base].startswith("\\") else m.assign[base]):
                    net = m.assign[base].strip() + net[len(base):]
                    continue
                if base in m.inputs:
                    if not path:
                        return ("port", path, net)
                    parent = self.module(path[:-1])
                    pin = parent.cells[path[-1]][1].get(base)
                    if pin is None or pin.startswith("{"):
                        return ("other", path, net)
                    path, net = path[:-1], key(pin) + (net[len(base):] if base != net else "")
                    continue
                return ("other", path, net)
            inst, pin = d
            typ, pins = m.cells[inst]
            if typ in self.mods:          # output of a child instance: descend
                path, net = path + (inst,), pin
                continue
            return ("cell", path, (inst, typ, pins, pin))
        return ("other", path, net)

    def buffered(self, path, net):
        """follow buffers / inverters -> (kind, path, payload, inversion parity)"""
        inv = 0
        while True:
            kind, path, x = self.step(path, net)
            if kind == "cell" and BUF.match(x[1]):
                inv ^= 1 if "INV" in x[1] else 0
                net = key(x[2]["A"])
                continue
            return kind, path, x, inv

    def clock(self, path, net):
        kind, p, x, _ = self.buffered(path, net)
        return x if kind == "port" else f"{kind}:{'/'.join(p)}:{x[0] if kind == 'cell' else x}"

    def chain(self, path):
        """reset path of the landing instance `path`: (rq clock, [(node, parity so far)], problem)"""
        m = self.module(path)
        rq = None
        for i, (t, pins) in m.cells.items():
            if FLOP.match(t) and "D" in pins:
                kind, p, x, inv = self.buffered(path, key(pins["D"]))
                # the rq flop is the one whose D leaves the module through the rsi port with only buffers
                k2, n2 = kind, key(pins["D"])
                while n2 != "rsi":
                    d = m.drivers(self.mods).get(n2)
                    if d is None:
                        n2 = key(m.assign[n2]) if n2 in m.assign else None
                    else:
                        t2, p2 = m.cells[d[0]]
                        n2 = key(p2["A"]) if BUF.match(t2) else None
                    if n2 is None:
                        break
                if n2 == "rsi":
                    rq = (i, t, pins)
                    break
        if rq is None:
            return None, [], "no rq flop on rsi"
        out, parity, clk = [], 0, self.clock(path, key(rq[2]["CLK"]))
        node = (path, rq[0], rq[1], rq[2])
        seen = set()
        while True:
            p, inst, typ, pins = node
            name = "/".join(p + (inst,))
            if name in seen:
                return clk, out, "loop in reset path"
            seen.add(name)
            if not PLAIN_FLOP.match(typ):
                # an async set / reset flop (the reset synchroniser's last stage) is the SOURCE of the path: the writer and the
                # reader must both reach this same flop.  Never the rq flop itself.
                if not out or not FLOP.match(typ):
                    return clk, out, f"reset path flop {name} is {typ}"
                out.append((name, parity))
                return clk, out, None
            if self.clock(p, key(pins["CLK"])) != clk:
                return clk, out, f"reset path flop {name} on another clock"
            out.append((name, parity))
            kind, p2, x, inv = self.buffered(p, key(pins["D"]))
            parity ^= inv ^ 1                 # QN output of this flop plus inverters towards its source
            if kind == "cell" and FLOP.match(x[1]):
                node = (p2, x[0], x[1], x[2])
                continue
            out.append((f"src:{'/'.join(p2)}:{x[0] if kind == 'cell' else x}", parity))
            return clk, out, None


def check(netlist_lines, rtlil_lines, verbose=True):
    d = Design(parse(netlist_lines))
    par = params(rtlil_lines)
    sides = {"r": [], "w": []}
    for path, mod in d.inst:
        side = SIDES.get(land_name(mod))
        if side:
            sides[side].append((path, mod))
    top_alias = {}

    def bases(path, mod):
        """the top-level names the instance's bank connects to (ascending through wrapper module ports)"""
        out, todo = set(), [(path, "bank")]
        while todo:
            p, name = todo.pop()
            parent = d.module(p[:-1])
            expr = parent.cells[p[-1]][1].get(name, "")
            for m_ in NET.finditer(re.sub(r"\d+'[bhd][0-9a-fxz]+", "", expr)):
                b = m_.group(1)
                for _ in range(20):
                    a = parent.assign.get(b)
                    if a is None or a.startswith("{"):
                        break
                    b = NET.match(a).group(1)
                if len(p) > 1 and (b in parent.inputs or b in parent.outputs):
                    todo.append((p[:-1], b))
                else:
                    out.add((p[:-1], b))
        return out

    writers = [(p, m, bases(p, m), d.chain(p)) for p, m in sides["w"]]
    errors, pairs, unchecked, stats = classify(d), 0, 0, {}
    for path, mod in sides["r"]:
        name = "/".join(path)
        pr = par.get(mod.lstrip("\\"))
        if not pr or not all(k in pr for k in ("K", "D", "EPOCH_BIAS", "RVLD")):
            errors.append(f"{name}: parameters of {mod} not in the RTLIL")
            continue
        K, D, bias, rvld = (int(pr[k]) for k in ("K", "D", "EPOCH_BIAS", "RVLD"))
        if not rvld:
            unchecked += 1
            continue
        rb = bases(path, mod)
        mine = [w for w in writers if w[2] & rb]
        if not mine:
            errors.append(f"{name}: no writer found on its bank nets")
            continue
        rclk, rc, rerr = d.chain(path)
        for wp, _, _, (wclk, wc, werr) in mine:
            pairs += 1
            wname = "/".join(wp)
            if rerr or werr:
                errors.append(f"{name} <- {wname}: {rerr or werr}")
                continue
            if wclk != rclk:
                errors.append(f"{name} <- {wname}: writer clock {wclk} != reader clock {rclk}")
                continue
            wpos = {n: (i, par_) for i, (n, par_) in enumerate(wc)}
            common = next(((i, wpos[n][0], par_, wpos[n][1]) for i, (n, par_) in enumerate(rc) if n in wpos), None)
            if common is None:
                errors.append(f"{name} <- {wname}: no common reset source ({rc[-1][0]} / {wc[-1][0]})")
                continue
            dr, dw, pr_, pw_ = common
            if pr_ != pw_:
                errors.append(f"{name} <- {wname}: opposite reset polarity")
                continue
            stats[(dw, dr, K, bias % D)] = stats.get((dw, dr, K, bias % D), 0) + 1
            if not K + (dr - dw) > bias % D:
                errors.append(f"{name} <- {wname}: RELEASE order: K {K} + (dr {dr} - dw {dw}) <= bias {bias % D}")
            if not dr <= dw:
                errors.append(f"{name} <- {wname}: ASSERTION order: writer reset (dw {dw}) asserts before reader (dr {dr})")
    if not pairs and not errors:
        errors.append("no RVLD=1 writer/reader pair found (define off, or boundaries flattened)")
    if verbose:
        print(f"PL_LAND_RESET readers {len(sides['r'])} writers {len(sides['w'])} pairs {pairs} readers_RVLD0 {unchecked}")
        for (dw, dr, K, b), n in sorted(stats.items()):
            print(f"  dw {dw} dr {dr} K {K} bias {b}: {n} pairs")
        for e in errors[:12]:
            print("  FAIL", e[:400])
        print(f"PL_LAND_RESET_ORDER {'PASS' if not errors else 'FAIL'} errors {len(errors)}")
    return errors, d, sides


def mutate(lines, d, path, stages):
    """netlist copy with `stages` extra flops between the rsi of instance `path` and its driver"""
    parent = d.module(path[:-1])
    rsi = parent.cells[path[-1]][1]["rsi"]
    ck = parent.cells[path[-1]][1]["ck"]
    add, src = [], rsi
    for i in range(stages):
        add += [f"  wire ctl_q{i}, ctl_n{i};\n",
                f"  DFFHQNx1_ASAP7_75t_R ctl_ff{i}  (\n", f"    .CLK({ck} ),\n", f"    .D({src} ),\n", f"    .QN(ctl_n{i})\n", "  );\n",
                f"  INVx1_ASAP7_75t_R ctl_inv{i}  (\n", f"    .A(ctl_n{i}),\n", f"    .Y(ctl_q{i})\n", "  );\n"]
        src = f"ctl_q{i}"
    out, inmod, ininst = [], False, False
    for line in lines:
        if line.startswith("module "):
            inmod = line.split()[1].split("(")[0] == parent.name
        t = line.strip()
        if inmod:
            im = INST.match(line.rstrip("\n"))
            if im and im.group(2) == path[-1]:
                ininst = True
                out += add
            if ininst and t.startswith(".rsi("):
                line = f"    .rsi({src} ),\n"
            if t == ");":
                ininst = False
        out.append(line)
    return out


def rename(lines, old, new):
    """copy with module name `old` (as written in these lines) replaced by `new`"""
    pat = re.compile(re.escape(old) + r"(?=[\s(]|$)")
    return [pat.sub(lambda _: new, x) for x in lines]


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    with open(argv[0], errors="replace") as f:
        net = f.readlines()
    with open(argv[1], errors="replace") as f:
        rtl = f.readlines()
    errors, d, sides = check(net, rtl)
    if "--control" not in argv:
        return 1 if errors else 0
    ok = not errors
    rpath, rmod = sides["r"][0]
    plants = []
    for side, stages, want in (("r", 1, "ASSERTION"), ("w", 2, "RELEASE")):
        path = sides[side][0][0]
        plants.append((f"{stages} stage(s) before {'/'.join(path)[-60:]} rsi", want, mutate(net, d, path, stages), rtl))
    broken = mutate(net, d, rpath, 1)
    for label, new, want in (("broken reader under the short paramod name", "\\$paramod\\ot_pl_land_local_r\\W=s32'1", "ASSERTION"),
                             ("broken reader under an unknown landing name", "\\ot_pl_land_planted_r", "cannot classify")):
        plants.append((label, want, rename(broken, rmod, new), rename(rtl, rmod.lstrip("\\"), new.lstrip("\\"))))
    for label, want, n, r in plants:
        e, _, _ = check(n, r, verbose=False)
        hit = any(want in x for x in e)
        print(f"CONTROL {label}: {want} {'detected' if hit else 'NOT DETECTED'} ({len(e)} errors)")
        ok = ok and hit
    print(f"PL_LAND_RESET_ORDER_GATE {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
