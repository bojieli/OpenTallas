#!/usr/bin/env python3
"""Keep the registers a bound type declares as separate copies (KEEP-LIST-1226).

bind.py writes relay stages of the flattened blocks straight into the bound top module (`reg [255:0] g_.._gd_s_0_u_src_<hash>_q;`).
An OT_KEEP_WIRES entry `Module:wire` finds no such module there, so yosys opt_merge folds stages with equal data into one flop
(leaf t5_r2: lanes 6 and 7 keep 3 of 771 flops each).  This tool writes `(* keep = 1 *)` in front of exactly these declarations; the
other lanes of the same source already carry it.  Ports, widths, clocks and cycles are unchanged.

  python3 -I bound_reg_keep.py apply KIT      before synthesis: marks the registers, writes KIT/bound_reg_keep.json; twice = no change
  python3 -I bound_reg_keep.py check KIT      before synthesis: every register the rule names is marked and every keep entry of
                                              config.mk names a register of the kit's sources; module not in the
                                              sources = NOTE, module there but none of its registers protected = FAIL, else WARN
  python3 -I bound_reg_keep.py netlist KIT [NETLIST.v] [--all]   after synthesis: declared registers against the flops of the netlist (report)
KIT = <kit>/gen/<type> (the folder with config.mk).  Exit 0 pass, 1 finding, 2 the kit cannot be read.

Marked: a register WITH a reader that (a) is a relay stage (`_gd_s_<n>_u`), or (b) is what an entry `Module:wire` means
(`_driver_<wire>_q`), or (c) has the same clocked data on at least one bit as another register of the bound module.
Never marked: registers nobody reads, constants, and anything inside an instance (ot_dp_dly delay lines, reset copies, landing cells).
"""
import collections
import glob
import json
import os
import re
import sys

SCHEMA = "opentallas.bound_reg_keep.v1"
KEEP = "(* keep = 1 *) "
DECL = re.compile(r'^([ \t]*)((?:\(\*[^\n]*?\*\)[ \t]*)*)reg[ \t]*(?:\[(\d+):0\])?[ \t]*(\w+)[ \t]*;', re.M)
STAGE = re.compile(r"_gd_s_\d+_u(?:_src_[0-9a-f]+)?_q$")
ALWAYS = re.compile(r"always\s*@\s*\(\s*posedge\s+(\w+(?:\s+or\s+(?:neg|pos)edge\s+\w+(?:\[\d+\])?)?)\s*\)(.*?)(?=\n[ \t]*(?:always|reg|assign|wire|\(\*|ot_|end|//|\w+\s+(?:#|\w))|\Z)", re.S)


def strip_comments(s):
    return re.sub(r"/\*.*?\*/", " ", re.sub(r"//[^\n]*", "", s), flags=re.S)


def split_top(e):
    out, d, c = [], 0, ""
    for ch in e:
        d += ch in "{(["
        d -= ch in "})]"
        if ch == "," and d == 0:
            out.append(c)
            c = ""
        else:
            c += ch
    return [x.strip() for x in out + [c] if x.strip()]


class Bound:
    def __init__(self, text):
        self.text = text
        s = strip_comments(text)
        self.width = {}
        for m in re.finditer(r"\b(?:wire|reg|input|output)\b\s*(?:wire\b|reg\b)?\s*(?:\[(\d+):0\])?\s*(\w+)\s*(?=[;,)=\n])", s):
            self.width.setdefault(m[2], int(m[1] or 0) + 1)
        self.regs = {}                                          # name -> (width, kept)
        for m in DECL.finditer(text):
            self.regs[m[4]] = (int(m[3] or 0) + 1, "keep" in m[2])
        self.assign = {m[1]: m[2] for m in re.finditer(r"^\s*assign\s+(\w+)\s*=\s*([^;]+);", s, re.M)}
        self.d = {}                                             # name -> (clock, [(guard text)], data)
        stm = re.compile(r"(\w+)\s*<=\s*([^;]+);")
        for m in ALWAYS.finditer(s):
            clk, body = m[1], m[2]
            names = {x[0] for x in stm.findall(body)}
            for n in names & set(self.regs):
                guard = re.sub(r"\s+", "", stm.sub(lambda x: "<%s>" % (x[2] if re.fullmatch(r"\s*(?:\d+'[bdh][0-9a-fA-F]+|\{\d+\{1'b[01]\}\})\s*", x[2]) else "D") if x[1] == n else "", body))
                data = [x[1] for x in stm.findall(body) if x[0] == n]
                self.d[n] = (clk, guard, data[-1].strip())
        # a reader is an instance pin, an output port, or a wire / register that has one itself (an unread stage behind an unread stage is unread)
        deps = {k: set(re.findall(r"[A-Za-z_]\w*", v)) for k, v in self.assign.items()}
        rest = s
        for m in ALWAYS.finditer(s):
            to = {x[0] for x in stm.findall(m[2])}
            for n in to:
                deps.setdefault(n, set()).update(set(re.findall(r"[A-Za-z_]\w*", m[2])) - (to if len(to) > 1 else {n}))
            if to:
                rest = rest.replace(m[0], "", 1)
        rest = re.sub(r"^\s*assign\s+\w+\s*=\s*[^;]+;", "", rest, flags=re.M)
        rest = re.sub(r"\b(?:wire|reg)\b\s*(?:\[[^\]]*\])?\s*\w+\s*;", "", rest)
        live, todo = set(), list(set(re.findall(r"[A-Za-z_]\w*", rest)) | set(re.findall(r"\boutput\b[^;,)]*?(\w+)\s*(?=[,)])", s)))
        while todo:
            n = todo.pop()
            if n not in live:
                live.add(n)
                todo += deps.get(n, ())
        self.read = {n: n in live for n in self.regs}

    def bits(self, e, w=None, depth=0):
        """expression -> list of bit keys, least significant first; an expression that is no plain bit list stays text"""
        e = e.strip()
        if depth > 30:
            return [("text", e, i) for i in range(w or 1)]
        if e.startswith("{") and e.endswith("}"):
            m = re.fullmatch(r"\{\s*(\d+)\s*\{(.*)\}\s*\}", e, re.S)
            if m:
                return self.bits(m[2], None, depth + 1) * int(m[1])
            out = []
            for x in reversed(split_top(e[1:-1])):
                out += self.bits(x, None, depth + 1)
            return out
        m = re.fullmatch(r"(\d+)'b([01]+)", e)
        if m:
            v = m[2].zfill(int(m[1]))
            return ["const" + c for c in reversed(v)]
        m = re.fullmatch(r"(\w+)\s*(?:\[(\d+)(?::(\d+))?\])?", e)
        if m and m[1] in self.width:
            n, wd = m[1], self.width[m[1]]
            hi = int(m[2]) if m[2] else wd - 1
            lo = int(m[3]) if m[3] else (hi if m[2] else 0)
            if n in self.assign and n not in self.regs:
                b = self.bits(self.assign[n], wd, depth + 1)
                b = (b + ["const0"] * wd)[:wd]
                return b[lo:hi + 1]
            return [(n, i) for i in range(lo, hi + 1)]
        return [("text", re.sub(r"\s+", "", e), i) for i in range(w or 1)]

    def twins(self):
        """register -> {other register: bits equal to a bit of it}.  Fixed point: stages behind equal stages are equal too."""
        db, guard = {}, {}
        for n, (clk, g, e) in self.d.items():
            w = self.regs[n][0]
            db[n] = (self.bits(e, w) + ["const0"] * w)[:w]
            gs = re.findall(r"[A-Za-z_]\w*(?:\[\d+\])?", g)
            res = g
            for x in sorted(set(gs), key=len, reverse=True):
                if x not in ("if", "else", "begin", "end", "D") and re.sub(r"\[\d+\]", "", x) in self.width:
                    res = res.replace(x, repr(self.bits(x)))
            guard[n] = (clk, res)
        cls = {(n, i): None for n in db for i in range(len(db[n]))}
        for _ in range(64):
            nxt, ids = {}, {}
            for (n, i) in cls:
                x = db[n][i]
                k = (guard[n], cls[x] if x in cls and cls[x] is not None else x)
                nxt[n, i] = ids.setdefault(k, len(ids))
            # class numbers are only names: compare the partition
            if len(set(nxt.values())) == len(set(cls.values())) and _:
                break
            cls = nxt
        mem = collections.defaultdict(list)
        for (n, i), c in cls.items():
            if not str(db[n][i]).startswith("const"):
                mem[c].append(n)
        out = collections.defaultdict(collections.Counter)
        for ns in mem.values():
            c = collections.Counter(ns)
            for n in c:
                for o in c:
                    if o != n:
                        out[n][o] += c[n]
        return dict(out)


def keep_entries(config):
    out = []
    for m in re.finditer(r"^(?:override )?export OT_KEEP_WIRES\s*(\+?|:?|\??)=\s*(.*)$", config, re.M):
        out = out + m[2].split() if m[1] == "+" else m[2].split()
    return list(dict.fromkeys(out))


def select(b, entries):
    wires = {e.split(":")[1] for e in entries if ":" in e}
    tw = b.twins()
    out = {}
    for n in b.regs:
        why = []
        if STAGE.search(n):
            why.append("stage")
        m = re.search(r"_driver_(\w+)_q$", n)
        if m and m[1] in wires:
            why.append("entry")
        if n in tw:
            why.append("twin")
        if why and b.read[n] and not (n in b.d and all(str(x).startswith("const") for x in b.bits(b.d[n][2]))):
            out[n] = (why, tw.get(n))
    return out


def marked(b, entries):
    """registers of the bound module that carry keep, in the source or through an entry"""
    out = {n for n, (_, k) in b.regs.items() if k}
    return out | ({e.split(":")[-1] for e in entries if ":" not in e or e.split(":")[0].endswith("_bound")} & set(b.regs))


def mark(text, names):
    names = set(names)
    return DECL.sub(lambda m: m[0] if m[4] not in names or "keep" in m[2] else m[1] + KEEP + m[0][len(m[1]):], text)


def source_registers(files):
    """-> (module -> register names, ports included; module -> those that carry keep in the source)"""
    mods, kept = collections.defaultdict(set), collections.defaultdict(set)
    for f in files:
        s = strip_comments(open(f, errors="replace").read())
        for m in re.finditer(r"\bmodule\s+\\?([^\s(#;]+)(.*?)\bendmodule\b", s, re.S):
            mods[m[1]]
            for d in re.finditer(r"((?:\(\*[^\n]*?\*\)\s*)?(?:output\s+)?)\b(?:reg|logic)\b(.*?)(?=[;)]|\b(?:input|output|inout|reg|logic)\b|\Z)", m[2], re.S):
                for x in split_top(re.sub(r"\[[^\]]*\]", " ", d[2])):
                    q = re.match(r"\s*(?:signed\s+)?\\?([A-Za-z_]\w*)", x)
                    if q:
                        mods[m[1]].add(q[1])
                        if "keep" in d[1]:
                            kept[m[1]].add(q[1])
    return mods, kept


def unmatched(entries, mods):
    """entries that name no register: Module:wire by module, a bare name in any module (ot_keep_regs.tcl)"""
    return [e for e in entries if not any((not e.count(":") or k == e.split(":")[0]) and e.split(":")[-1] in r for k, r in mods.items())]


class Netlist:
    """mapped netlist: flops per register, and for a declared bit without its own flop what drives its net now"""

    def __init__(self, path):
        self.count, self.qn, self.drv, tie = collections.Counter(), {}, {}, set()
        cell, inst, pin = "", "", {}
        for l in open(path, errors="replace"):
            m = re.match(r"^\s*(\w+_ASAP7_\w+)\s+(\S+)\s*\(", l)
            if m:
                cell, inst, pin = m[1], m[2].lstrip("\\"), {}
                if re.search(r"DFF|DLL|DHL", cell):
                    inst = re.sub(r"\$_\w+$", "", inst.replace("/", "."))
                    self.count[re.sub(r"\[\d+\]$", "", inst)] += 1
                continue
            m = cell and re.match(r"^\s*\.(\w+)\s*\((.*?)\s*\),?\s*$", l)
            if m:
                pin[m[1]] = m[2].strip().replace(" ", "")
            elif cell and l.strip() == ");":
                if re.search(r"DFF|DLL|DHL", cell):
                    self.qn.update({pin[p]: inst for p in ("QN", "Q") if p in pin})
                elif cell.startswith("TIE"):
                    tie |= set(pin.values())
                elif "Y" in pin:
                    self.drv[pin["Y"]] = pin["A"] if re.match(r"BUF|INV|CKINV|HB", cell) and "A" in pin else None
                cell = ""
        self.tie = tie

    def bit(self, reg, i, w):
        """"tied", the instance name of the flop whose output the net carries, or "" (no such net left, or logic drives it)"""
        a = None
        for n in ([f"{p}{reg}[{i}]" for p in ("\\u_bound.", "\\")] + ([f"{p}{reg}" for p in ("\\u_bound.", "\\")] if w == 1 else [])):
            if n in self.drv:
                a = self.drv[n]
        for _ in range(8):
            if a is None or a in self.tie or a in self.qn or a not in self.drv:
                break
            a = self.drv[a]
        return "" if a is None else "tied" if a in self.tie or a.startswith("1'") else self.qn.get(a, "")


def netlist(b, net):
    """[(name, declared, flops, merged bits, bits gone without a trace, example)] of the bound registers with fewer flops than declared.
    Merged = the net hangs on another register's flop, or an equal register (twins) still has flops while this one's net is gone.
    Not merged: constant bits, and registers nobody reads.  Gone without a trace, yet read: an equal register whose equality is not in the
    text (two memory banks with the same content: lanes 6 and 7 of leaf t5_r2), or a reader that ignores the bits."""
    n_of = lambda r: sum(net.count.get(p + r, 0) for p in ("u_bound.", ""))
    tw = b.twins()
    claimed = set()                                             # flops under a wire's name already given to a register: one flop, one bit
    out = []
    for r, (w, _k) in b.regs.items():
        c = n_of(r)
        if c >= w or not b.read[r]:
            continue
        src = [str(x).startswith("const") for x in b.bits(b.d[r][2])] if r in b.d else []
        got = [net.bit(r, i, w) for i in range(w)]
        own = re.compile(r"^(?:u_bound\.)?" + re.escape(r) + r"(?:\[\d+\])?$")
        into = [x for x in got if x and x != "tied" and not own.match(x)]
        named, rest_of = [], []
        for x in into:                                          # its own flop under the name of the wire behind it: not lost
            alias = re.sub(r"^u_bound\.|\[\d+\]$", "", x) not in b.regs and "." not in re.sub(r"^u_bound\.", "", x)
            if alias and x not in claimed:
                claimed.add(x)
                named.append(x)
            else:
                rest_of.append(x)
        c += len(named)
        into = rest_of
        const = sum(x == "tied" or (i < len(src) and src[i]) for i, x in enumerate(got))
        if c >= w:
            continue
        rest = max(0, w - c - const - len(into))
        mate = [(k, o) for o, k in tw.get(r, {}).items() if n_of(o)] if rest else []
        eq = min(rest, max(mate)[0]) if mate else 0
        if not into and not rest:
            continue                                            # only constant bits are missing
        out.append((r, w, c, len(into) + eq, rest - eq, into[0] if into else max(mate)[1] if eq else ""))
    return out


def paths(kit):
    kit = os.path.abspath(kit)
    g = glob.glob(os.path.join(kit, "rtl", "*_bound.sv"))
    if len(g) != 1:
        raise OSError("no single rtl/*_bound.sv in " + kit)
    return kit, re.sub(r"^s81p_|_bound\.sv$", "", os.path.basename(g[0])), g[0]


def keep_names(rtl_dir, entries):
    """generator (gen_phys.replica_keep_wires): `Module:reg` of the bound module's registers that must stay separate and that neither the
    source nor an entry already keeps; [] for a kit without a bound module or with nothing missing (its config.mk stays byte-identical)"""
    g = glob.glob(os.path.join(str(rtl_dir), "*_bound.sv"))
    if len(g) != 1:
        return []
    text = open(g[0], errors="replace").read()
    b = Bound(text)
    have = marked(b, entries)
    heads = [(m.start(), m[1]) for m in re.finditer(r"^[ \t]*module\s+(\w+)", text, re.M)]
    at = {m[4]: m.start() for m in DECL.finditer(text)}
    return ["%s:%s" % ([n for p, n in heads if p <= at[r]][-1], r) for r in select(b, entries) if r not in have]


def findings(kit, netlist_file):
    """kit_advisory.py, after synthesis: one line when registers that must stay separate were merged, else nothing"""
    try:
        kit, typ, f = paths(kit)
    except OSError:
        return []                                               # no bound module: nothing declared here
    b = Bound(open(f, errors="replace").read())
    want = select(b, keep_entries(open(os.path.join(kit, "config.mk"), errors="replace").read()))
    hit = [r for r in netlist(b, Netlist(netlist_file)) if r[0] in want]
    if not hit:
        return []
    e = max(hit, key=lambda r: r[3] + r[4])
    return [f"bound registers merged in synthesis: {len(hit)} of {len(want)} that must stay separate are short by {sum(r[3] + r[4] for r in hit)} flops, "
            f"e.g. {e[0]} declared {e[1]} flops {e[2]} (python3 -I bound_reg_keep.py netlist KIT)"]


def main(argv):
    if len(argv) < 2 or argv[0] not in ("apply", "check", "netlist"):
        print(__doc__)
        return 2
    try:
        kit, typ, f = paths(argv[1])
        config = open(os.path.join(kit, "config.mk")).read()
        text = open(f).read()
    except OSError as e:
        print("BOUND-REG-KEEP UNREADABLE", e)
        return 2
    b, entries = Bound(text), keep_entries(config)
    want = select(b, entries)
    if argv[0] == "netlist":
        v = [x for x in argv[2:] if x != "--all"]
        n = v[0] if v else (glob.glob(os.path.join(kit, "run/results/asap7/*/base/1_2_yosys.v")) or [""])[0]
        if not os.path.isfile(n):
            print("BOUND-REG-KEEP UNREADABLE no 1_2_yosys.v")
            return 2
        rows = netlist(b, Netlist(n))
        top = None if "--all" in argv else 12
        hit, look = [r for r in rows if r[0] in want], [r for r in rows if r[0] not in want]
        for tag, rr in (("SHORT", hit), ("LOOK", look)):
            for r in sorted(rr, key=lambda r: -r[3] - r[4])[:top]:
                print(f"BOUND-REG-KEEP {tag} {r[0]} declared {r[1]} flops {r[2]}: "
                      + "; ".join(([f"{r[3]} merged into {r[5]}"] if r[3] else []) + ([f"{r[4]} gone, target not visible"] if r[4] else [])))
        print(f"BOUND-REG-KEEP NETLIST {'WARN' if hit else 'PASS'} {typ}: {len(b.regs)} registers in the bound module, {len(want)} to stay separate, "
              f"{len(hit)} of these short by {sum(r[3] + r[4] for r in hit)} flops; {len(look)} others short by {sum(r[3] + r[4] for r in look)}; "
              f"{sum(not v for v in b.read.values())} registers without a reader are not counted")
        return 1 if hit else 0
    if argv[0] == "apply":
        add = [n for n in want if n not in marked(b, entries)]
        if add:
            new = mark(text, add)
            back = os.path.join(kit, "bound_before_reg_keep.txt")
            if not os.path.exists(back):
                open(back, "w").write(text)
            open(f + ".new", "w").write(new)
            os.rename(f + ".new", f)
            b = Bound(new)
        rec = dict(schema=SCHEMA, type=typ, added=add, kept={n: w for n, (w, _) in want.items()}, cycles_changed=0)
        if add or not os.path.exists(os.path.join(kit, "bound_reg_keep.json")):
            json.dump(rec, open(os.path.join(kit, "bound_reg_keep.json"), "w"), indent=1, sort_keys=True)
        print(f"BOUND-REG-KEEP APPLY {typ}: {len(b.regs)} registers in the bound module, {len(want)} to stay separate, {len(add)} newly marked "
              f"({sum(b.regs[n][0] for n in add)} bits)")
    miss = [n for n in want if n not in marked(b, entries)]
    src = [x for e in ("sv", "v") for x in glob.glob(os.path.join(kit, "rtl", "*." + e))]
    mods, kept = source_registers(src)
    none = unmatched(entries, mods)
    gone = [e for e in none if ":" in e and e.split(":")[0] not in mods]
    none = [e for e in none if e not in gone]
    hit = {e.split(":")[0] for e in entries if ":" in e and e not in none and e not in gone} | {m for m in kept if kept[m]}
    bare = [e for e in none if ":" in e and e.split(":")[0] not in hit]            # the module occurs, none of its registers is protected
    for n in miss[:20]:
        print("BOUND-REG-KEEP FAIL not marked:", n)
    for e in none[:20]:
        print("BOUND-REG-KEEP %s keep entry names no register:" % ("FAIL" if e in bare else "WARN"), e,
              "(no register of this module is protected)" if e in bare else "(others of this module are)" if ":" in e else "")
    for e in gone[:20]:
        print("BOUND-REG-KEEP NOTE keep entry of a module that is not in the sources:", e)
    ok = not miss and not bare
    print(f"BOUND-REG-KEEP CHECK {'PASS' if ok else 'FAIL'} {typ}: {len(want)} registers to stay separate, {len(miss)} not marked; {len(entries)} keep entries, "
          f"{len(none)} without a register, {len(gone)} of modules not in the sources")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
