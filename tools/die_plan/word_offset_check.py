#!/usr/bin/env python3
"""word_offset_check.py: do all pieces of one word keep their relative arrival cycle when station rows change?

    word_offset_check.py --bind-out BIND/out --base BASE_PLAN --plan NEW_PLAN [--part P ...] [--plant TYPE:BUS:+N]
                         [--model frozen|table|both] [--out REPORT.json]

WHY.  A station row (partition_types.<type>.internal_stations, conn "bus:<bus>") sets the register stages of one out or in
bus of a partition type.  The gates price each LANE (lane_asbuilt_latency LATCHECK-1, plan_gate_pre ISTCYC / reprice).
Nothing checks a WORD: the bits that one receiver register bank, landing pad or leaf port takes together can come over
several lanes, from several station rows, and from the receiver's own leaf.  When one row gets more stages than another,
every lane can still pass its own check while the word is torn by whole cycles (kv3_pv_v3 12-22: o_vport_WS_0_out_v_lo_p
and _p_2 / _p_3; o_vport_E_N_vo_d4_p, _d4_p_2 and the receiver's own leaf bits).

WHAT.  Own structural trace of the bound RTL (no bind code is imported): every bit is followed backwards through
ot_dp_st / ot_dp_dly / ot_dp_dly_keep / clock landings and assigns, across the plan's ports into the sending partition,
until it reaches a leaf output (an as-built module pin), a die pin or a constant.  A path knows which station chains
(u_ist_<bus>_<k>) and which lane pads (u_lpad_<port>) it passed.  Its arrival under a plan is

    arrival(plan) = bound stages  + sum over its station chains (plan stages - bound stages)
                                  + sum over its lane pads      (plan D      - bound D)        [model "table" only]

Two receiver models, both reported:
  frozen : every receiver keeps its bound RTL (it is not bound again): only the station rows move.
  table  : the lane pads are refilled to the plan's latency table, as a new bind does (D = bound D + table change
           - source station change, never below the in-bus stations packed into the pad, never below 0);
           the per-bit landing pads (u_pd*) stay as bound.  What this model still lists is what a new bind has to absorb
           in its landing pads.
A GROUP is a set of bits taken together:
  REG   the d input of one register bank (boundary flop, station, lane pad)
  PAD   the landing-pad trunks of one pad id (u_pd<D>_<net>_<bit>_t_<pad>)
  PORT  one input port of one leaf instance
  LANE  one out bus of a partition that is a plan port
A group is an OFFENDER when its bits do not all have the same (arrival(new) - arrival(base)).  Bits of the receiver's
own leaf have difference 0 by construction, so a word that mixes them with a moved lane is found too.
Exit 0: no offender in the chosen model(s); 1: offenders; 2: usage or unreadable input.

LIMITS (printed in the report, never silent): paths that end in a partition without RTL, in an undriven net, or that
enter a station chain in the middle; plan rows whose bus has no chain in the bound RTL (rows of kind core:, rows
inserted by the kit after the bind) are not modelled and are counted.  Depth inside a leaf is not traced.
"""
import argparse
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

REG_MODULES = {                       # module: ((d port, q port, depth or the name of the depth parameter), ..)
    "ot_dp_st": (("d", "q", 1), ("ea", "eq", 1)),
    "ot_dp_dly": (("d", "q", "D"),),
    "ot_dp_dly_keep": (("d", "q", "D"),),
    "ot_dp_dly_cnt": (("d", "q", 0),),            # strap-set depth: not modelled, the path is marked
    "ot_dp_clk_landing_cas": (("d", "q", 0),),    # landing cycles are a lane constant: not a plan row
    "ot_dp_clk_landing": (("d", "q", 0),),
}
EPOCH = ("", -1)
IST = re.compile(r"^u_ist_(.+)_(\d+)$")
LPAD = re.compile(r"^u_lpad_(.+)$")
PADTRUNK = re.compile(r"^u_pd\d+_.+_t_(\d+)$")
TOK = re.compile(r"\s*(\d*'[sS]?[bBhHdDoO][0-9a-fA-FxXzZ_?]+|\d+|[A-Za-z_][\w$]*|[{},\[\]:~])")
KEYWORDS = ("generate", "endgenerate", "always", "initial", "localparam", "parameter", "genvar", "function", "reg ",
            "logic ", "for ", "if ", "begin", "end")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def strip_comments(text):
    text = re.sub(r"//[^\n]*", "", text)
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"\(\*[^\n]*?\*\)", "", text)
    return re.sub(r"^\s*`[^\n]*", "", text, flags=re.M)


def close_paren(s, i):
    """index just after the parenthesis that closes s[i] == '('"""
    depth = 0
    for j in range(i, len(s)):
        c = s[j]
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return j + 1
    raise ValueError("unbalanced parenthesis")


def split_top(s):
    out, depth, start = [], 0, 0
    for j, c in enumerate(s):
        if c in "({[":
            depth += 1
        elif c in ")}]":
            depth -= 1
        elif c == "," and depth == 0:
            out.append(s[start:j])
            start = j + 1
    out.append(s[start:])
    return [x.strip() for x in out if x.strip()]


def module_directions(paths):
    """{module: {port: 'input' | 'output' | 'inout'}} from every module header / port declaration in the files"""
    out = {}
    for p in paths:
        try:
            text = strip_comments(Path(p).read_text(errors="replace"))
        except OSError:
            continue
        for m in re.finditer(r"\bmodule\s+(\w+)(.*?)\bendmodule\b", text, flags=re.S):
            dirs = {}
            for dm in re.finditer(r"\b(input|output|inout)\b\s*(?:wire\b|reg\b|logic\b|tri\b)?\s*(?:signed\b)?\s*"
                                  r"((?:\[[^\]]*\]\s*)*)([\w$\s,]*)", m.group(2)):
                for nm in dm.group(3).split(","):
                    nm = nm.strip()
                    if re.fullmatch(r"[A-Za-z_][\w$]*", nm or "") and nm not in ("input", "output", "inout", "wire"):
                        dirs[nm] = dm.group(1)
            out.setdefault(m.group(1), dirs)
    return out


class Elem:
    __slots__ = ("inst", "module", "depth", "kind", "name")

    def __init__(self, inst, module, depth):
        self.inst, self.module, self.depth, self.kind, self.name = inst, module, depth, None, None
        m = IST.match(inst)
        if m:
            self.kind, self.name = "ist", m.group(1)
        elif LPAD.match(inst):
            self.kind, self.name = "lpad", LPAD.match(inst).group(1)
        elif module == "ot_dp_dly_cnt":
            self.kind, self.name = "cnt", inst


class Module:
    """one partition module of the bound RTL, resolved to bits"""

    def __init__(self, text, directions):
        text = strip_comments(text)
        m = re.search(r"\bmodule\s+(\w+)\s*", text)
        if not m:
            raise ValueError("no module")
        self.name = m.group(1)
        i = text.index("(", m.end() - 1)
        j = close_paren(text, i)
        self.width, self.inputs, self.outputs = {}, set(), set()
        for pm in re.finditer(r"\b(input|output)\s+(?:wire\s+)?(?:\[(\d+):(\d+)\]\s*)?(\w+)", text[i:j]):
            hi, lo = int(pm.group(2) or 0), int(pm.group(3) or 0)
            self.width[pm.group(4)] = (hi, lo)
            (self.inputs if pm.group(1) == "input" else self.outputs).add(pm.group(4))
        end = text.rfind("endmodule")
        body = text[text.index(";", j) + 1:end]
        self.drv, self.leafo, self.elems = {}, {}, []
        self.regs, self.leaf_in = [], []           # (elem index, d bits) ; (inst, module, port, bits)
        self.unparsed = collections.Counter()
        self.guessed_dir = 0
        self.ist_len = collections.Counter()
        self.lpad_d = {}
        insts = []
        stmts = [s.strip() for s in body.split(";")]
        for s in stmts:                              # declarations first: widths are needed by every expression
            if s.startswith("wire"):
                self._wire(s)
        assigns = []
        for s in stmts:
            if not s or s.startswith("wire"):
                continue
            if s.startswith("assign"):
                assigns.append(s)
                continue
            if s.startswith(KEYWORDS):
                self.unparsed[s.split()[0]] += 1
                continue
            try:
                insts.append(self._instance(s))
            except ValueError:
                self.unparsed["statement"] += 1
        for s in assigns:
            try:
                lhs, rhs = s[len("assign"):].split("=", 1)
                lb, rb = self.bits(lhs), self.bits(rhs)
            except ValueError:
                self.unparsed["assign"] += 1
                continue
            for k, ref in enumerate(lb):
                if ref is not None:
                    self.drv[ref] = (None, rb[k] if k < len(rb) else None)
        leaves = []
        for module, params, inst, conns in insts:
            if module not in REG_MODULES:
                leaves.append((module, inst, conns))
                continue
            for dport, qport, depth in REG_MODULES[module]:
                if dport not in conns or qport not in conns:
                    continue
                if isinstance(depth, str):
                    try:
                        depth = int(params.get(depth, "x"))
                    except ValueError:
                        self.unparsed["depth parameter"] += 1
                        depth = 0
                try:
                    db, qb = self.bits(conns[dport]), self.bits(conns[qport])
                except ValueError:
                    self.unparsed["register connection"] += 1
                    continue
                e = Elem(inst, module, depth)
                self.elems.append(e)
                ei = len(self.elems) - 1
                if e.kind == "ist" and dport == "d":
                    self.ist_len[e.name] += 1
                if e.kind == "lpad":
                    self.lpad_d[e.name] = depth
                for k, ref in enumerate(qb):
                    if ref is not None:              # the epoch bit is made anew at every station: not a data piece
                        self.drv[ref] = (ei, EPOCH if dport == "ea" else db[k] if k < len(db) else None)
                if dport == "d":
                    self.regs.append((ei, db))
        claimed = {}
        for module, inst, conns in leaves:           # leaf outputs: by the module header, else by what is undriven
            dirs = directions.get(module)
            for port, expr in conns.items():
                try:
                    b = self.bits(expr)
                except ValueError:
                    self.unparsed["leaf connection"] += 1
                    continue
                if dirs is not None and port in dirs:
                    is_out = dirs[port] != "input"
                else:
                    refs = [r for r in b if r is not None]
                    is_out = bool(refs) and all(r not in self.drv and r[0] not in self.inputs for r in refs)
                    hit = [r for r in refs if r in claimed] if is_out else []
                    if hit:                          # two leaves on one undriven net: the one named in the net drives it
                        is_out = inst[2:] in hit[0][0] and claimed[hit[0]][2:] not in hit[0][0]
                    self.guessed_dir += 1
                if is_out:
                    for k, ref in enumerate(b):
                        if ref is not None and ref not in self.drv:
                            self.leafo[ref] = (inst, port)
                            claimed[ref] = inst
                else:
                    self.leaf_in.append((inst, module, port, b))
        self.leaf_in = [(i, m_, p, b) for i, m_, p, b in self.leaf_in]

    def _wire(self, s):
        m = re.match(r"wire\s*(?:\[(\d+):(\d+)\])?\s*(.*)$", s, flags=re.S)
        hi, lo = int(m.group(1) or 0), int(m.group(2) or 0)
        for nm in m.group(3).split(","):
            nm = nm.split("=")[0].strip()
            if nm:
                self.width[nm] = (hi, lo)

    def _instance(self, s):
        m = re.match(r"(\w+)\s*", s)
        if not m:
            raise ValueError(s[:40])
        module, i, params = m.group(1), m.end(), {}
        if s[i:i + 1] == "#":
            k = s.index("(", i)
            j = close_paren(s, k)
            for c in split_top(s[k + 1:j - 1]):
                pm = re.match(r"\.(\w+)\s*\((.*)\)$", c, flags=re.S)
                if pm:
                    params[pm.group(1)] = pm.group(2).strip()
            i = j
        m = re.match(r"\s*(\w+)\s*\(", s[i:])
        if not m:
            raise ValueError(s[:40])
        inst = m.group(1)
        k = i + m.end() - 1
        j = close_paren(s, k)
        conns = {}
        for c in split_top(s[k + 1:j - 1]):
            pm = re.match(r"\.(\w+)\s*\((.*)\)$", c, flags=re.S)
            if not pm:
                raise ValueError(c[:40])
            if pm.group(2).strip():
                conns[pm.group(1)] = pm.group(2)
        return module, params, inst, conns

    def bits(self, expr):
        """the expression as a list of (net, bit) from bit 0 upwards; None = a constant bit"""
        toks = TOK.findall(expr)
        if "".join(toks) != re.sub(r"\s+", "", expr):
            raise ValueError("expression: " + expr[:60])
        out, pos = self._expr(toks, 0)
        if pos != len(toks):
            raise ValueError("expression: " + expr[:60])
        return out

    def _expr(self, t, p):
        tok = t[p]
        if tok == "~":
            return self._expr(t, p + 1)
        if tok == "{":
            if t[p + 1].isdigit() and t[p + 2] == "{":
                inner, q = self._expr(t, p + 2)
                if t[q] != "}":
                    raise ValueError("replication")
                return inner * int(t[p + 1]), q + 1
            parts, q = [], p + 1
            while True:
                b, q = self._expr(t, q)
                parts.append(b)
                if t[q] == ",":
                    q += 1
                elif t[q] == "}":
                    break
                else:
                    raise ValueError("concatenation")
            out = []
            for b in reversed(parts):
                out += b
            return out, q + 1
        if "'" in tok:
            return [None] * int(tok.split("'")[0] or 32), p + 1
        if tok.isdigit():
            return [None] * 32, p + 1
        if not re.match(r"[A-Za-z_]", tok):
            raise ValueError("token " + tok)
        hi, lo = self.width.get(tok, (0, 0))
        if p + 1 < len(t) and t[p + 1] == "[":
            a = int(t[p + 2])
            if t[p + 3] == ":":
                b = int(t[p + 4])
                if t[p + 5] != "]":
                    raise ValueError("slice")
                return [(tok, k) for k in range(b, a + 1)], p + 6
            if t[p + 3] != "]":
                raise ValueError("index")
            return [(tok, a)], p + 4
        return [(tok, k) for k in range(lo, hi + 1)], p + 1


class Plan:
    def __init__(self, path):
        self.path = str(path)
        d = json.loads(Path(path).read_bytes())
        self.sha = d.get("slim_of_sha256") or sha(path)
        self.source = d.get("slim_of") or self.path
        self.parts = {p["name"]: p["type"] for p in d["partitions"]}
        ports = {p["id"]: p for p in d["ports"]}
        self.inport, self.outport, self.lane_of_in = {}, collections.defaultdict(list), {}
        for ln in d["lanes"]:
            for pid in ln["ports"]:
                p = ports[pid]
                self.inport[(p["dst"]["part"], p["dst"]["bus"])] = (p["src"]["part"], p["src"]["bus"], ln["id"])
                self.outport[(p["src"]["part"], p["src"]["bus"])].append((p["dst"]["part"], p["dst"]["bus"], ln["id"]))
        self.cycles = {k: int(v["cycles"]) for k, v in d.get("latency", {}).get("lanes", {}).items()}
        self.stations, self.other_rows = {}, collections.Counter()
        for t, rec in d["partition_types"].items():
            for row in rec.get("internal_stations") or []:
                conn = str(row.get("conn", ""))
                if conn.startswith("bus:"):
                    key = (t, conn[4:])
                    self.stations[key] = self.stations.get(key, 0) + len(row.get("regs_um") or [])
                else:
                    self.other_rows[(t, conn.split(":")[0])] += 1

    def plant(self, spec):
        t, bus, n = spec.rsplit(":", 2)
        if (t, bus) not in self.stations:
            raise SystemExit(f"--plant: no station row bus:{bus} in type {t}")
        self.stations[(t, bus)] += int(n)


class Check:
    def __init__(self, bind_out, base, new, rtl_dirs=None, leaf_src=None):
        self.out = Path(bind_out)
        self.base, self.new = base, new
        self.rtl_dirs = [Path(x) for x in (rtl_dirs or [])] or [self.out / "native_internal_stations", self.out / "rtl"]
        srcs = [self.out / "asbuilt_lib_stubs.sv"] + [Path(x) for x in (leaf_src or [])]
        bf = self.out / "bind.f"
        if bf.exists():
            srcs += [Path(x.strip()) for x in bf.read_text().splitlines() if x.strip() and not x.strip().startswith(("+", "-", "#", "/" + "/"))]
        self.directions = module_directions([p for p in srcs if p.exists()])
        self.mods, self.memo, self.rtl_used = {}, {}, {}
        self.bind_lane = {}
        p = self.out / "bind_lane_asbuilt.json"
        if p.exists():
            rows = json.loads(p.read_bytes())["lanes"]
            for r in (rows.values() if isinstance(rows, dict) else rows):
                self.bind_lane[r["lane"]] = r

    def rtl_path(self, t):
        for d in self.rtl_dirs:
            for cand in (d / t / f"{t}_part.sv", d / t / f"{t}.sv", d / f"{t}_part.sv", d / f"{t}.sv"):
                if cand.exists():
                    return cand
        return None

    def mod(self, part):
        t = self.new.parts.get(part)
        if t not in self.mods:
            p = self.rtl_path(t) if t else None
            self.mods[t] = Module(p.read_text(errors="replace"), self.directions) if p else None
            if p:
                self.rtl_used[t] = str(p)
        return self.mods[t]

    def trace(self, part, name, bit):
        """(origin, bound stages, (plan-set elements passed, ..)) of one bit of one partition instance"""
        path, cur, seen = [], (part, name, bit), set()
        while True:
            res = self.memo.get(cur)
            if res is not None:
                break
            if cur in seen:
                res = (("loop", cur[0], cur[1]), 0, ())
                break
            seen.add(cur)
            p, n, b = cur
            mod = self.mod(p)
            if mod is None:
                res = self.memo[cur] = (("no-rtl", p, n), 0, ())
                break
            d = mod.drv.get((n, b))
            if d is not None:
                ei, src = d
                add = (0, None)
                if ei is not None:
                    e = mod.elems[ei]
                    add = (e.depth, (e.kind, p, e.name) if e.kind else None)
                path.append((cur, add))
                if src is None or src is EPOCH:
                    res = (("const",), 0, ())
                    break
                cur = (p, src[0], src[1])
                continue
            lo = mod.leafo.get((n, b))
            if lo is not None:
                res = self.memo[cur] = (("leaf", p, lo[0], lo[1]), 0, ())
                break
            if n in mod.inputs:
                s = self.new.inport.get((p, n))
                if s is None:
                    res = self.memo[cur] = (("pin", p, n), 0, ())
                    break
                if s[0] not in self.new.parts:
                    res = self.memo[cur] = (("die", s[0], s[1]), 0, ())
                    break
                path.append((cur, (0, None)))
                cur = (s[0], s[1], b)
                continue
            res = self.memo[cur] = (("undriven", p, n), 0, ())
            break
        for cur, (dd, k) in reversed(path):
            o, dep, keys = res
            res = self.memo[cur] = (o, dep + dd, keys + (k,) if k else keys)
        return res

    # ---- plan-set depths -------------------------------------------------------------------------------------------
    def ist_depth(self, plan, part, bus):
        """(stages under the plan, bound stages, modelled?)"""
        t = self.new.parts[part]
        bound = self.mods[t].ist_len[bus]
        n = plan.stations.get((t, bus))
        return (bound, bound, False) if n is None else (n, bound, True)

    def lpad_depth(self, plan, part, port):
        """lane pad D under the plan when the receiver is bound again (model table)"""
        t = self.new.parts[part]
        bound = self.mods[t].lpad_d[port]
        s = self.new.inport.get((part, port))
        if s is None or s[2] not in self.bind_lane or s[2] not in plan.cycles:
            return bound, bound, False
        row = self.bind_lane[s[2]]
        src_t = self.new.parts.get(s[0])
        src_now = plan.stations.get((src_t, s[1]))
        src_bound = int(row.get("source", {}).get("bound_ist", 0))
        dsrc = 0 if src_now is None else src_now - src_bound
        d = bound + (plan.cycles[s[2]] - int(row["table"])) - dsrc
        return max(d, plan.stations.get((t, port), 0), 0), bound, True

    def arrival(self, plan, res, model):
        o, dep, keys = res
        seen = collections.Counter(keys)
        flags = set()
        for (kind, part, name), cnt in seen.items():
            if kind == "ist":
                n, bound, ok = self.ist_depth(plan, part, name)
                if cnt != bound:
                    if self.ist_depth(self.base, part, name)[0] != self.ist_depth(self.new, part, name)[0]:
                        flags.add("inside-a-changed-chain")
                    continue
                dep += n - bound
                if not ok:
                    flags.add("chain-without-row")
            elif kind == "lpad" and model == "table":
                n, bound, ok = self.lpad_depth(plan, part, name)
                dep += n - bound
                if not ok:
                    flags.add("pad-without-lane")
            elif kind == "cnt":
                flags.add("strap-count-pad")
        return dep, flags

    # ---- groups ----------------------------------------------------------------------------------------------------
    def groups(self, part):
        mod = self.mod(part)
        if mod is None:
            return
        pads = collections.defaultdict(list)
        for ei, db in mod.regs:
            e = mod.elems[ei]
            m = PADTRUNK.match(e.inst)
            if m:
                pads[m.group(1)] += db
            elif len(db) > 1:
                yield "REG", e.inst, db
        for pad, db in sorted(pads.items()):
            yield "PAD", f"pad {pad}", db
        for inst, module, port, b in mod.leaf_in:
            if len(b) > 1:
                yield "PORT", f"{inst}.{port} ({module})", b
        for o in sorted(mod.outputs):
            if (part, o) in self.new.outport:
                hi, lo = mod.width[o]
                yield "LANE", o + " -> " + ",".join(sorted({d[0] for d in self.new.outport[(part, o)]})), \
                    [(o, k) for k in range(lo, hi + 1)]

    def describe(self, res):
        o, dep, keys = res
        s = {"leaf": lambda: f"leaf {o[1]}.{o[2]}.{o[3]}", "die": lambda: f"die pin {o[2]}",
             "pin": lambda: f"pin {o[1]}.{o[2]} (no plan port)", "const": lambda: "constant",
             "no-rtl": lambda: f"NO RTL {o[1]}.{o[2]}", "undriven": lambda: f"UNDRIVEN {o[1]}.{o[2]}",
             "loop": lambda: f"LOOP {o[1]}.{o[2]}"}[o[0]]()
        via = []
        for (kind, part, name), cnt in sorted(collections.Counter(keys).items()):
            if kind == "ist":
                a, b = self.ist_depth(self.base, part, name)[0], self.ist_depth(self.new, part, name)[0]
                via.append(f"stations {part}.{name} {a}->{b}" if a != b else f"stations {part}.{name} {a}")
            elif kind == "lpad":
                a, b = self.lpad_depth(self.base, part, name)[0], self.lpad_depth(self.new, part, name)[0]
                via.append(f"lane pad {part}.{name} bound {self.mods[self.new.parts[part]].lpad_d[name]}, table {a}->{b}")
        return s, via

    def check_part(self, part):
        """rows for every group of the partition; a row: class, name, bits, pieces, offender flags"""
        rows = []
        for cls, name, bitrefs in self.groups(part):
            pieces = collections.OrderedDict()
            for k, ref in enumerate(bitrefs):
                if ref is None:
                    continue
                res = self.trace(part, ref[0], ref[1])
                if res[0][0] == "const":
                    continue
                key = (res[0], tuple(sorted(collections.Counter(res[2]).items())), res[1])
                pieces.setdefault(key, [res, []])[1].append(k)
            if not pieces:
                continue
            out, flags = [], set()
            for key, (res, idx) in pieces.items():
                rec = {"bits": len(idx), "first": idx[0], "last": idx[-1], "bound": res[1]}
                for model in ("frozen", "table"):
                    a, fa = self.arrival(self.base, res, model)
                    b, fb = self.arrival(self.new, res, model)
                    rec[model] = (a, b)
                    flags |= fa | fb
                rec["origin"], rec["via"] = self.describe(res)
                rec["limit"] = res[0][0] in ("no-rtl", "undriven", "loop")
                out.append(rec)
            row = {"part": part, "class": cls, "group": name, "bits": sum(r["bits"] for r in out), "pieces": out,
                   "sources": len({(r["origin"], tuple(r["via"])) for r in out}), "flags": sorted(flags)}
            for model in ("frozen", "table"):
                row["offender_" + model] = len({r[model][1] - r[model][0] for r in out}) > 1
                row["moved_" + model] = any(r[model][1] != r[model][0] for r in out)
            rows.append(row)
        return rows

    def start_parts(self):
        """partitions that own a changed station row, or receive a lane whose table cycles changed"""
        changed_types = {t for (t, bus) in set(self.base.stations) | set(self.new.stations)
                         if self.base.stations.get((t, bus)) != self.new.stations.get((t, bus))}
        parts = {p for p, t in self.new.parts.items() if t in changed_types}
        for (dp, db), (sp, sb, lid) in self.new.inport.items():
            if self.base.cycles.get(lid) != self.new.cycles.get(lid) and dp in self.new.parts:
                parts.add(dp)
        return sorted(parts), sorted(changed_types)

    def run(self, parts=None, follow=True):
        todo, changed_types = self.start_parts()
        if parts:
            todo = list(parts)
        done, rows = [], []
        while todo:
            part = todo.pop(0)
            if part in done:
                continue
            done.append(part)
            prows = self.check_part(part)
            rows += prows
            if not follow:
                continue
            mod = self.mod(part)
            for r in prows:                       # follow only the out buses that carry a moved bit
                if r["class"] == "LANE" and (r["moved_frozen"] or r["moved_table"]):
                    bus = r["group"].split(" -> ")[0]
                    for dp, db, lid in self.new.outport[(part, bus)]:
                        if dp in self.new.parts and dp not in done and dp not in todo:
                            todo.append(dp)
        return rows, done, changed_types

    def self_check(self, parts):
        """does the base plan describe the bound RTL?  station rows against chain lengths, table against the bind"""
        out = {"plan_ports_without_rtl_port": [], "rows_checked": 0, "rows_differ_from_bound": [], "rows_without_chain": [], "chains_without_row": [],
               "lanes_checked": 0, "lane_tables_differ_from_bind": []}
        for part in parts:
            mod, t = self.mod(part), self.new.parts[part]
            if mod is None:
                continue
            for (pp, bus) in sorted(set(self.new.inport) | set(self.new.outport)):
                if pp == part and bus not in mod.inputs and bus not in mod.outputs:
                    io = "in" if (pp, bus) in self.new.inport else "out"
                    lid = self.new.inport[(pp, bus)][2] if io == "in" else self.new.outport[(pp, bus)][0][2]
                    out["plan_ports_without_rtl_port"].append(f"{part} ({t}) {io} {bus} lane {lid}: table "
                                                              f"{self.base.cycles.get(lid)} -> {self.new.cycles.get(lid)}")
            for plan, tag in ((self.base, "base"), (self.new, "new")):
                for (tt, bus), n in sorted(plan.stations.items()):
                    if tt != t:
                        continue
                    if bus not in mod.ist_len:
                        packed = bus in mod.lpad_d
                        if tag == "new":
                            out["rows_without_chain"].append(f"{t}.{bus}: {n} stage(s), "
                                                             + ("packed into the lane pad" if packed else "NOT MODELLED"))
                    elif tag == "base":
                        out["rows_checked"] += 1
                        if mod.ist_len[bus] != n:
                            out["rows_differ_from_bound"].append(f"{t}.{bus}: base plan {n}, bound RTL {mod.ist_len[bus]}")
            for bus in sorted(mod.ist_len):
                if (t, bus) not in self.new.stations:
                    out["chains_without_row"].append(f"{t}.{bus}: {mod.ist_len[bus]} bound stage(s)")
            for port in sorted(mod.lpad_d):
                s = self.new.inport.get((part, port))
                if s and s[2] in self.bind_lane:
                    out["lanes_checked"] += 1
                    tb = int(self.bind_lane[s[2]]["table"])
                    if self.base.cycles.get(s[2]) != tb:
                        out["lane_tables_differ_from_bind"].append(f"{s[2]} {part}.{port}: base plan "
                                                                   f"{self.base.cycles.get(s[2])}, bind {tb}")
        return out


def pieces_text(r, model):
    out = []
    for p in sorted(r["pieces"], key=lambda p: p["first"]):
        a, b = p[model]
        moved = [v for v in p["via"] if "->" in v and v.split(" ")[-1].split("->")[0] != v.split("->")[-1]]
        out.append(f"        bits {p['first']}..{p['last']} ({p['bits']}): arrival {a} -> {b} ({b - a:+d})  from {p['origin']}"
                   + ("; " + "; ".join(moved) if moved else ""))
    return out


def report(chk, rows, done, changed_types, selfc, models, limit=40, show=()):
    L = []
    L.append("WORD-OFFSET CHECK (structural, measured on the bound RTL; station and pad depths taken from the plans)")
    L.append(f"  bind out : {chk.out}")
    L.append(f"  base plan: {chk.base.source}  sha256 {chk.base.sha}")
    L.append(f"  new plan : {chk.new.source}  sha256 {chk.new.sha}")
    L.append(f"  types with changed station rows: {', '.join(changed_types) or 'none'}")
    L.append(f"  partitions checked ({len(done)}): {', '.join(done)}")
    ch = sorted((k, chk.base.stations.get(k), chk.new.stations.get(k)) for k in set(chk.base.stations) | set(chk.new.stations)
                if chk.base.stations.get(k) != chk.new.stations.get(k))
    for (t, bus), a, b in ch:
        L.append(f"    row {t} bus:{bus}: {a} -> {b} stage(s)")
    lc = sorted((k, chk.base.cycles.get(k), chk.new.cycles.get(k)) for k in set(chk.base.cycles) | set(chk.new.cycles)
                if chk.base.cycles.get(k) != chk.new.cycles.get(k))
    for k, a, b in lc:
        L.append(f"    lane {k}: table {a} -> {b} cycle(s)")
    L.append("SELF-CHECK of the model against the bind")
    L.append(f"  plan ports that the bound RTL does not have (this bind is NOT the bind of this plan there; such lanes are "
             f"not checked): {len(selfc['plan_ports_without_rtl_port'])}")
    for x in selfc["plan_ports_without_rtl_port"][:limit]:
        L.append("    " + x)
    L.append(f"  station rows of the base plan with a bound chain: {selfc['rows_checked']}, differing: "
             f"{len(selfc['rows_differ_from_bound'])}")
    for x in selfc["rows_differ_from_bound"][:limit]:
        L.append("    " + x)
    L.append(f"  lane pads with a bind table: {selfc['lanes_checked']}, base plan table differing: "
             f"{len(selfc['lane_tables_differ_from_bind'])}")
    for x in selfc["lane_tables_differ_from_bind"][:limit]:
        L.append("    " + x)
    L.append(f"  plan rows (bus:) without a bound chain: {len(selfc['rows_without_chain'])}")
    for x in selfc["rows_without_chain"][:limit]:
        L.append("    " + x)
    L.append(f"  bound chains without a plan row: {len(selfc['chains_without_row'])}")
    for x in selfc["chains_without_row"][:limit]:
        L.append("    " + x)
    lim = collections.Counter()
    for r in rows:
        for p in r["pieces"]:
            if p["limit"]:
                lim[p["origin"].split(" ")[0] + " " + r["part"]] += p["bits"]
        for f in r["flags"]:
            lim["flag " + f + " " + r["part"]] += 1
    L.append("LIMITS met: " + (", ".join(f"{k}: {v}" for k, v in sorted(lim.items())) or "none"))
    for t, m in sorted(chk.mods.items()):
        if m is not None and (m.unparsed or m.guessed_dir):
            L.append(f"  {t}: not parsed {dict(m.unparsed)}, leaf pin directions guessed {m.guessed_dir}")
    L.append("GROUPS  (multi = fed by more than one source piece)")
    L.append("  part            class  groups   multi  moved(frozen) OFFENDERS(frozen)  moved(table) OFFENDERS(table)")
    tot = collections.Counter()
    for part in done:
        for cls in ("REG", "PAD", "PORT", "LANE"):
            rs = [r for r in rows if r["part"] == part and r["class"] == cls]
            if not rs:
                continue
            c = (len(rs), sum(r["sources"] > 1 for r in rs), sum(r["moved_frozen"] for r in rs),
                 sum(r["offender_frozen"] for r in rs), sum(r["moved_table"] for r in rs), sum(r["offender_table"] for r in rs))
            tot["frozen"] += c[3]
            tot["table"] += c[5]
            L.append(f"  {part:15s} {cls:5s} {c[0]:7d} {c[1]:7d} {c[2]:14d} {c[3]:17d} {c[4]:13d} {c[5]:16d}")
    for model in models:
        off = [r for r in rows if r["offender_" + model]]
        L.append("")
        L.append(f"OFFENDERS, model {model}: {len(off)} group(s)")
        sig = collections.OrderedDict()
        for r in off:
            key = (r["part"], r["class"] in ("PORT", "PAD"),
                   tuple(sorted({(p["origin"], p[model][1] - p[model][0]) for p in r["pieces"]})))
            sig.setdefault(key, []).append(r)
        order = sorted(sig.items(), key=lambda kv: (not kv[0][1], done.index(kv[0][0])))
        L.append(f"  words (PORT, PAD): {sum(len(v) for k, v in order if k[1])} group(s) in {sum(1 for k, v in order if k[1])} "
                 f"signature(s); carriers (REG, LANE): {sum(len(v) for k, v in order if not k[1])} group(s) in "
                 f"{sum(1 for k, v in order if not k[1])} signature(s)")
        for n, ((part, _w, _), rs) in enumerate(order):
            if n >= limit:
                L.append(f"  ... {len(sig) - limit} more signature(s) in the json")
                break
            r = rs[0]
            names = ", ".join(f"{x['class']} {x['group']}" for x in rs[:4]) + (f" and {len(rs) - 4} more" if len(rs) > 4 else "")
            L.append(f"  [{n + 1}] {part}: {names}")
            L += pieces_text(r, model)
    for rx in show:
        L.append("")
        L.append(f"SHOWN groups matching {rx!r} (model {models[-1]}; arrival = stages from the source leaf pin to the group input)")
        for r in rows:
            if re.search(rx, r["part"] + " " + r["class"] + " " + r["group"]):
                L.append(f"  {r['part']}: {r['class']} {r['group']}" + (" OFFENDER" if r["offender_" + models[-1]] else ""))
                L += pieces_text(r, models[-1])
    L.append("")
    L.append("VERDICT " + "  ".join(f"{m}: {'FAIL ' + str(tot[m]) + ' offender group(s)' if tot[m] else 'PASS'}" for m in models))
    return "\n".join(L), tot


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--bind-out", required=True)
    ap.add_argument("--base", required=True, help="the plan before the rows moved (the plan of the bind)")
    ap.add_argument("--plan", required=True, help="the plan to judge")
    ap.add_argument("--part", action="append", help="check only these partitions (default: all touched, followed downstream)")
    ap.add_argument("--no-follow", action="store_true")
    ap.add_argument("--rtl-dir", action="append")
    ap.add_argument("--leaf-src", action="append", help="more files with the module headers of the leaves (pin directions)")
    ap.add_argument("--show", action="append", default=[], help="REGEX: print the pieces of every group whose name matches")
    ap.add_argument("--plant", action="append", default=[], help="TYPE:BUS:+N add N stages to a row of the new plan (fault proof)")
    ap.add_argument("--model", choices=("frozen", "table", "both"), default="both")
    ap.add_argument("--out")
    ap.add_argument("--limit", type=int, default=40)
    a = ap.parse_args(argv)
    try:
        base, new = Plan(a.base), Plan(a.plan)
    except (OSError, ValueError, KeyError) as e:
        print(f"word_offset_check: cannot read a plan: {e!r}", file=sys.stderr)
        return 2
    for spec in a.plant:
        new.plant(spec)
    chk = Check(a.bind_out, base, new, a.rtl_dir, a.leaf_src)
    rows, done, changed_types = chk.run(a.part, follow=not a.no_follow)
    if not done or all(chk.mods.get(new.parts.get(p)) is None for p in done):
        if not done:
            print("word_offset_check: the two plans have the same station rows and tables: nothing moved, nothing to check")
            return 0
        print("word_offset_check: no bound RTL found for the partitions to check", file=sys.stderr)
        return 2
    selfc = chk.self_check(done)
    models = ("frozen", "table") if a.model == "both" else (a.model,)
    text, tot = report(chk, rows, done, changed_types, selfc, models, a.limit, a.show)
    if a.plant:
        text = f"PLANTED FAULT {a.plant} (not in the plan file)\n" + text
    print(text)
    if a.out:
        Path(a.out).write_text(json.dumps({"schema": "opentallas.word_offset_check.v1", "bind_out": str(chk.out),
                                           "base": {"path": base.source, "sha256": base.sha},
                                           "plan": {"path": new.source, "sha256": new.sha}, "planted": a.plant,
                                           "partitions": done, "rtl": chk.rtl_used, "self_check": selfc,
                                           "offenders": {m: tot[m] for m in models},
                                           "rows": [r for r in rows if r["offender_frozen"] or r["offender_table"]]}, indent=1))
    return 1 if any(tot[m] for m in models) else 0


if __name__ == "__main__":
    sys.exit(main())
