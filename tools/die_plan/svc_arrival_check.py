#!/usr/bin/env python3
"""S81 svc score-exchange arrival check (SVC-SCHED/GATE, 2026-12-03).

usage: svc_arrival_check.py BIND_DIR --tree TREE [--baseline bound|asbuilt] [--go-offset N] [--json OUT] [--tsv OUT]
exit: 0 PASS, 1 FAIL, 2 cannot determine (the gate treats 2 as FAIL).

The score exchange (dsdv_svc_sx / dsdv_svc_sx_hrow) is a static schedule: a node adds operand a + operand b when they
arrive and latches a sticky fault when a_v != b_v (dsdv_svc_sx_hrow.sv "wire mis").  Derivation of the arrival law
(rtl/dsrom_sys/s81_dv/svc_rs unless stated):
 * GO / stream hop, parent cs -> child cs: dsdv_svc_rs.sv cs (centre register) -> o0 -> o1 (g_do) | between the two
   slice wrappers | p0 -> p1 (g_di) -> child cs = 5 edges INSIDE the slices.
 * Score hop, source operand register -> next operand register: dsdv_svc_sx_hrow.sv go_f register -> dsdv_svc_sx.sv OUT
   stations A, B (NR + 1 = 2) | between the wrappers | IN station C (NR = 1) -> hrow pin flop gc = 5 edges inside.  Each
   dsfd_dvrly_276 station is one ot_s81_rly flop (rtl/dsrom_sys/s81_glue/dsfd_rly_masters_dv276.sv).
 * Between the wrappers.  As-built die (die_j6_h8_gp1076.v) puts dsdv_svc_busland_* (ot_s81_land D 4, strap k = 2) on
   every svc lane; ot_s81_land.sv: latency from the last relay to o is E + 1 edges, E = k + R0 - G, i.e. 3 -- that is
   bus_groups' asbuilt_stages 3.  The bound die has no busland (partitions keep o0/o1/p0/p1 and instantiate
   dsdv_svc_sx with NR 1); the lane's landed_stages (partition face flops + lane stages / landing, = LATCHECK
   "delivered") is everything between the wrappers.  So hop = 5 + landed_stages.  (--baseline asbuilt prints the other
   reading, hop = 5 + landed - asbuilt, for comparison only.)  The ROM's RS_HOP is what the generated gd values assume
   (5; 8 for the OT_SVC_GROUP72 ROM); it is not added to the physical hop.
 * Adder: FX = 5, output follows operand a (hrow u_v vdly); the next go register takes it like any other source.
 * Leaf: the slice's beat reaches its hrow pin flop at cs(slice) + gd(slice) + attention displacement, where the
   displacement is the att cut's registers (in + CUT_D, out + CUT_D; dsdv_svc_att_cut*.sv), OT_SVC_ATT_K plain stages
   (dsdv_svc_rs.sv g_attk, in + out) and the att<->rs seam lane stages (landed; as-built 0).  Constant terms common to
   all slices are dropped.  Self-check: with no lane stages beyond the ROM's assumption and no cut, all 15 nodes are equal.
 * Root node: its operands come from the two halves, whose GO is started separately (entries rsv_05 W, rsv_11 E).
   The E-W offset cs(11) - cs(05) is NOT in the bind: the GO words arrive on the entries' q pins from the attention
   slices s_3S / s_4S, and the common emission time upstream is not a lane property.  Unless given (--go-offset N or
   BIND_DIR/svc_go_arrival.json {"e_minus_w": N}) the root is UNDETERMINED and the required offset is reported.

Line references (live formG2f tree): dsdv_svc_rs.sv:190-195 (p0/p1), :230-241 (cs, o0/o1); dsdv_svc_sx.sv:98-103 (IN, NR),
:123-127 (OUT, NR + 1); dsdv_svc_sx_hrow.sv:159-161 (pin flop), :234-237 (go register); ot_s81_land.sv:20-24 (E + 1);
die_j6_h8_gp1076.v:9397 (ld_dn_03_01 .k(3'd2)).  Bound example: lane rsv__svc_0__svc_1 delivers 6 edges (partition face 1 +
landing 4 + face 1, bind_lane_asbuilt.json) between svc_0's leaf output and svc_1_rs's p0.  Where a directed link carries a
gather and a scatter word, bus_groups names only the sink cells: the wrapper declares gather before scatter (checked on
the bound wrapper source), so the lower cell number is the gather.

Gate (die "s81"): bind.py runs this in every bind and records OUT/bind_svc_arrival.json (a bind error only with the
as-built option svc_arrival_gate = "block"); row_gate.py makes a row that touches an svc_* type or svc lane NOT-READY
unless that record says PASS.  Rows that touch no svc type are not affected.

Inputs, all read: BIND_DIR/bus_groups.json; BIND_DIR/asbuilt.ys (defines, source list); the die netlist in it (instance
types, link wires); the bound sources (core per slice, cut depth); the role ROMs of the TREE."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

INTERNAL_HOP, FX = 5, 5
FACES = "nesw"
KIND_W = {805: "dn", 16: "up", 514: "pr"}


class Undetermined(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Undetermined(msg)


# ------------------------------------------------------------------ sources
def preprocess(text, defines):
    """`define / `undef / `ifdef / `ifndef / `elsif / `else / `endif only; comments stripped."""
    d, out, stack = dict(defines), [], []          # stack of [parent_on, this_on, taken]
    text = re.sub(r"/\*.*?\*/", " ", text, flags=re.S)
    for line in text.split("\n"):
        line = line.split("//")[0]
        s = line.strip()
        m = re.match(r"`(ifdef|ifndef|elsif|else|endif|define|undef)\b\s*(\w*)\s*(.*)", s)
        on = all(f[1] for f in stack)
        if m:
            op, name, rest = m.groups()
            if op in ("ifdef", "ifndef"):
                v = (name in d) == (op == "ifdef")
                stack.append([on, v, v])
            elif op == "elsif":
                f = stack[-1]
                f[1] = not f[2] and name in d
                f[2] = f[2] or f[1]
            elif op == "else":
                f = stack[-1]
                f[1], f[2] = not f[2], True
            elif op == "endif":
                stack.pop()
            elif on and op == "define":
                d[name] = rest.strip()
            elif on and op == "undef":
                d.pop(name, None)
            out.append("")
            continue
        out.append(line if on else "")
    return "\n".join(out), d


class Sources:
    def __init__(self, bind, tree):
        self.bind, self.tree = Path(bind), Path(tree)
        ys = self.bind / "asbuilt.ys"
        need(ys.is_file(), f"{ys} missing")
        toks = ys.read_text().split()
        self.defines, files, self.incs = {}, [], []
        for t in toks:
            if t.startswith("-D") and len(t) > 2:
                k, _, v = t[2:].partition("=")
                self.defines[k] = v
            elif t.startswith("-I"):
                self.incs.append(self.rebase(t[2:]))
            elif re.search(r"\.(sv|v)$", t):
                files.append(self.rebase(t))
        self.mods = {}
        for f in files:
            if not f.is_file():
                continue
            raw = f.read_text(errors="replace")
            if not re.search(r"^\s*module\s+(dsdv_svc_(rs|att)|dv_die)", raw, re.M):
                continue
            if re.search(r"^\s*module\s+dv_die\b", raw, re.M):
                self.die_text, self.die_file = raw, f
                continue
            txt, _ = preprocess(raw, self.defines)
            for m in re.finditer(r"^\s*module\s+(\w+)(.*?)^\s*endmodule", txt, re.M | re.S):
                self.mods[m.group(1)] = (f, m.group(0))
        need(hasattr(self, "die_text"), "no dv_die netlist in asbuilt.ys")

    def rebase(self, p):
        q = Path(p)
        if q.exists():
            return q
        if "/_postbind/out/" in p:
            return self.bind / p.split("/_postbind/out/", 1)[1]
        for mark in ("/rtl/", "/physical/"):
            if mark in p:
                return self.tree / mark.strip("/") / p.split(mark, 1)[1]
        return self.tree / q.name

    def header(self, name):
        for d in self.incs + [self.tree / "rtl/dsrom_sys/s81_dv/svc_rs"]:
            if (d / name).is_file():
                return d / name
        raise Undetermined(f"role ROM {name} not found")


def inst_re(modname):
    return re.compile(r"^\s*(%s)\b\s*(#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*(\w+)\s*\(" % modname, re.M)


def core_of(src, mtype):
    """follow the wrapper chain from a die instance type to the module that instantiates the attention share"""
    seen, cur = [], mtype
    if mtype in src.mods:
        w = src.mods[mtype][1]
        g, c = re.search(r"=\s*gi_v_[nesw]\b", w), re.search(r"=\s*si_v_[nesw]\b", w)
        need(not (g and c) or g.start() < c.start(), f"{mtype}: wrapper does not declare gather before scatter")
    while True:
        need(cur in src.mods, f"module {cur} not among the bound sources")
        seen.append(cur)
        body = src.mods[cur][1]
        body = body[body.index(cur) + len(cur):]
        att = inst_re(r"dsdv_svc_att(?!_mem)\w*").search(body)
        if att:
            return cur, body, att, seen
        subs = {m.group(1) for m in inst_re(r"dsdv_svc_rs(?!_up)\w*").finditer(body)}
        need(len(subs) == 1, f"{cur}: cannot identify the wrapped core ({sorted(subs)})")
        cur = subs.pop()
        need(cur not in seen, f"wrapper loop at {cur}")


def int_expr(expr, defines):
    e = re.sub(r"`(\w+)", lambda m: str(defines.get(m.group(1), "?")), expr)
    need(re.fullmatch(r"[\d\s+\-*()]+", e), f"cannot evaluate '{expr}'")
    return int(eval(e, {"__builtins__": {}}))


def cut_of(src, mtype):
    """(core module, att module, att-side registers each way)"""
    core, body, att, chain = core_of(src, mtype)
    amod, d = att.group(1), src.defines
    stray = [k for k in d if re.match(r"OT_SVC_(CUT|ATT_K)", k)
             and k not in body and k not in ("OT_SVC_ATT_K",)]
    need(not stray, f"{core}: defines {stray} are not referenced by the core text; depth unknown")
    depth = 0
    if "att_cut" in amod:
        need(amod in src.mods, f"module {amod} not among the bound sources")
        atext = src.mods[amod][1]
        m = re.search(r"parameter\s+integer\s+CUT_D\s*=\s*(\d+)", atext)
        if m:
            p = re.search(r"\.CUT_D\s*\(((?:[^()]|\([^()]*\))*)\)", att.group(2) or "")
            depth = int_expr(p.group(1), d) if p else int(m.group(1))
        else:
            need(re.search(r"cq_v\s*<=\s*q_v", atext) and re.search(r"l_v\s*<=\s*a_l_v", atext),
                 f"{amod}: unrecognised cut wrapper")
            depth = 1
    elif "g_attk" in body and "OT_SVC_ATT_K" in d:
        depth = int_expr(d["OT_SVC_ATT_K"], d)
    elif "OT_SVC_ATT_K" in d:
        raise Undetermined(f"{core}: OT_SVC_ATT_K defined but the core has no g_attk stages")
    return core, amod, depth


# ------------------------------------------------------------------ role ROMs
def rom_words(text, fn, width):
    body = text[text.index(f"function automatic [{width - 1}:0] {fn}"):]
    body = body[:body.index("endfunction")]
    return {int(s): int(h, 16) for s, h in re.findall(r"4'd(\d+):\s*%s = %d'h([0-9a-fA-F]+)" % (fn, width), body)}


def load_roles(src):
    d = src.defines
    g72 = "_group72" if "OT_SVC_GROUP72" in d else ""
    h8 = "_h8" if "OT_SVC_H8" in d else ""
    mut = "_mut_order" if "DSDV_SX_MUT_ORDER" in d else ""
    rsf = src.header(f"dsdv_svc_rs_roles{g72}.svh")
    sxf = src.header(f"dsdv_svc_sx_roles{mut}{g72}{h8}.svh")
    rst, sxt = rsf.read_text(), sxf.read_text()
    rs, sx = rom_words(rst, "rs_role", 22), rom_words(sxt, "sx_role", 44)
    need(len(rs) == 16 and len(sx) == 16, "role ROMs incomplete")
    hop = int(re.search(r"RS_HOP\s*=\s*(\d+)", rst).group(1))
    pvs = {}
    if "function automatic [9:0] rs_pvslot_all" in rst:
        body = rst[rst.index("function automatic [9:0] rs_pvslot_all"):]
        body, _ = preprocess(body[:body.index("endfunction")], d)
        pvs = {int(s): int(v) for s, v in re.findall(r"4'd(\d+):\s*rs_pvslot_all = 10'd(\d+)", body)}
    return dict(rs=rs, sx=sx, hop=hop, pvs=pvs, files=[str(rsf), str(sxf)])


def nbr(s, f):
    return s + (1, 2, -1, -2)[f]


# ------------------------------------------------------------------ lanes
def die_slices(src):
    types, links = {}, {}
    for m in re.finditer(r"^\s*(dsdv_svc_rs\w*)\s+(?:#\(.*?\)\s*)?u_rsv_(\d\d)\s*\((.*)\);\s*$", src.die_text, re.M):
        s = int(m.group(2))
        types[s] = m.group(1)
        for kind, a, b in re.findall(r"w_(dn|up|pr|sg|ss)_(\d\d)_(\d\d)_lnd", m.group(3)):
            if int(b) == s:
                links.setdefault((int(a), s), set()).add(kind)
    need(sorted(types) == list(range(16)), f"die netlist: {len(types)} svc slices found, need 16")
    return types, links


def slice_of(name):
    m = re.match(r"u_rsv_(\d\d)\b", name)
    return int(m.group(1)) if m else None


def nbits(ranges):
    return sum(h - l + 1 for l, h in ranges)


def read_lanes(bg, links):
    """(words, seams, other): words[(kind,a,b)] = {(asbuilt, landed): bits}; seams[(s,'in'|'out')] likewise"""
    cells, seams, other = {}, {}, []
    for g in bg["landing"]:
        gm = {}
        for m in g["members"]:
            a, b = slice_of(m["source"]), slice_of(g["sink"])
            key = (m["asbuilt_stages"], m["landed_stages"])
            w = nbits(m["sink_bits"])
            gm[key] = gm.get(key, 0) + w
            if b is None:
                continue
            cm = re.fullmatch(r"u_rsv_\d\d\.\$(\d+)", g["sink"])
            if a is not None and a != b and cm:
                c = cells.setdefault((a, b), {}).setdefault(int(cm.group(1)), {})
                c[key] = c.get(key, 0) + w
            elif a == b and g["sink_part"] != g["src_part"] and g["sink_part"].startswith("svc_"):
                way = "in" if ".u_att." in g["sink"] else "out" if ".u_att." in m["source"] else None
                if way:
                    c = seams.setdefault((b, way), {})
                    c[key] = c.get(key, 0) + w
        if g["sink_part"].startswith("svc_") and len({l - a for a, l in gm}) > 1:
            other.append(dict(sink=g["sink"], sink_part=g["sink_part"], src_part=g["src_part"],
                              stages=[dict(asbuilt=a, landed=l, bits=n) for (a, l), n in sorted(gm.items())]))
    words = {}
    for (a, b), kinds in sorted(links.items()):
        cc = cells.get((a, b), {})
        by_w = {}
        for n, st in cc.items():
            by_w.setdefault(sum(st.values()), []).append(n)
        for w, kind in KIND_W.items():
            if kind in kinds:
                need(len(by_w.get(w, [])) == 1, f"lane {kind} {a:02d}->{b:02d}: no unique {w}-bit word in bus_groups")
                words[(kind, a, b)] = dict(cc[by_w[w][0]])
        sk = [k for k in ("sg", "ss") if k in kinds]       # wrapper order: gather before scatter (cell numbers)
        for w in (1, 1076):
            got = sorted(by_w.get(w, []))
            need(len(got) == len(sk), f"link {a:02d}->{b:02d}: {len(got)} {w}-bit words for {sk}")
            for k, n in zip(sk, got):
                d = words.setdefault((k, a, b), {})
                for key, bits in cc[n].items():
                    d[key] = d.get(key, 0) + bits
    other = [o for o in other if not re.fullmatch(r"u_rsv_\d\d\.\$\d+", o["sink"]) and ".u_att." not in o["sink"]]
    return words, seams, other


# ------------------------------------------------------------------ arrival
class Model:
    def __init__(self, roles, lane, cut, sin, sout, e_off=0):
        self.rs, self.sx, self.lane, self.cut, self.sin, self.sout = roles["rs"], roles["sx"], lane, cut, sin, sout
        self.e_off = e_off
        self._cs = {}

    def cs(self, s):
        """(time of the slice's centre register, terms, entry sid)"""
        if s not in self._cs:
            par = (self.rs[s] >> 8) & 7
            if par == 0:
                t = self.e_off if s >= 8 else 0
                self._cs[s] = (t, [f"GO@{s:02d}={t}"], s)
            else:
                p = nbr(s, par - 1)
                t, terms, e = self.cs(p)
                n = self.lane("dn", p, s)
                self._cs[s] = (t + INTERNAL_HOP + n, terms + [f"dn {p:02d}>{s:02d} {INTERNAL_HOP}+{n}"], e)
        return self._cs[s]

    def share(self, s):
        t, terms, e = self.cs(s)
        gd = self.rs[s] >> 14
        return t + gd + self.cut[s] + self.sin[s], terms + [f"gd{s:02d}={gd}", f"in cut {self.cut[s]}+seam {self.sin[s]}"], e

    def leaf(self, s):
        t, terms, e = self.share(s)
        return t + self.cut[s] + self.sout[s], terms + [f"out cut {self.cut[s]}+seam {self.sout[s]}"], {e}

    def operand(self, u, code, depth=0):
        """operand register time at slice u for source code (1 leaf, 2..5 face)"""
        need(depth < 40 and 1 <= code <= 5, f"sx role: bad source code {code} at {u}")
        if code == 1:
            return self.leaf(u)
        f = code - 2
        n = nbr(u, f)
        c = (self.sx[n] >> (6 + 3 * ((f + 2) % 4))) & 7
        t, terms, e = self.out(n, c, depth + 1)
        st = self.lane("sg", n, u)
        return t + INTERNAL_HOP + st, terms + [f"sg {n:02d}>{u:02d} {INTERNAL_HOP}+{st}"], e

    def out(self, n, c, depth):
        if c == 6:
            t, terms, e = self.operand(n, self.sx[n] & 7, depth)
            _, _, eb = self.operand(n, (self.sx[n] >> 3) & 7, depth)
            return t + FX, terms + [f"add@{n:02d} {FX}"], e | eb
        return self.operand(n, c, depth)

    def nodes(self):
        res = []
        for s in range(16):
            ga, gb = self.sx[s] & 7, (self.sx[s] >> 3) & 7
            if ga:
                ta, a, ea = self.operand(s, ga)
                tb, b, eb = self.operand(s, gb)
                res.append(dict(sid=s, a=ta, b=tb, diff=ta - tb, a_terms=a, b_terms=b,
                                a_halves=sorted("E" if x >= 8 else "W" for x in ea),
                                b_halves=sorted("E" if x >= 8 else "W" for x in eb),
                                cross=(max(ea) >= 8) != (max(eb) >= 8)))
        return res

    def scatter_in(self, s, f, depth=0):
        """time the scatter beat reaches slice s's pin flop on face f"""
        need(depth < 40, f"sx role: scatter loop at {s}")
        n = nbr(s, f)
        c = (self.sx[n] >> (24 + 3 * ((f + 2) % 4))) & 7
        need(1 <= c <= 6, f"sx role: no scatter source {n}->{s}")
        t = self.scatter_in(n, c - 1, depth + 1) if c <= 4 else self.node_lane(n, depth + 1)
        return t + INTERNAL_HOP + self.lane("ss", n, s)

    def node_lane(self, s, depth=0):
        ss = (self.sx[s] >> 19) & 7
        if ss == 7:
            t, _, _ = self.operand(s, self.sx[s] & 7)
            return t + FX
        need(1 <= ss <= 4, f"sx role: bad scatter node source at {s}")
        return self.scatter_in(s, ss - 1, depth + 1)

    def tap(self, s):
        ts = (self.sx[s] >> 36) & 7
        need(1 <= ts <= 6, f"sx role: bad tap source at {s}")
        return self.scatter_in(s, ts - 1) if ts <= 4 else self.node_lane(s)

    def pv_at_entry(self, s, pvs):
        t = self.share(s)[0] + pvs + self.cut[s] + self.sout[s]
        cur = s
        while (self.rs[cur] >> 8) & 7:
            p = nbr(cur, ((self.rs[cur] >> 8) & 7) - 1)
            t += INTERNAL_HOP + self.lane("pr", cur, p)
            cur = p
        return t - self.cs(cur)[0]


def cite(tree, rel, pat):
    f = Path(tree) / rel
    if f.is_file():
        for i, line in enumerate(f.read_text(errors="replace").split("\n"), 1):
            if re.search(pat, line):
                return f"{rel}:{i}"
    return f"{rel}:? (pattern not found in this tree)"


def census(tree, roles, m, m0):
    r, lp = "rtl/dsrom_sys/s81_dv/svc_rs/", "tools/s81_dv/layer_prog/lower_svc.py"
    rel = {s: m.tap(s) - m.share(s)[0] - (m0.tap(s) - m0.share(s)[0]) for s in range(16)}
    pv = {s: m.pv_at_entry(s, v) - m0.pv_at_entry(s, v) for s, v in sorted(roles["pvs"].items())}
    spread = {h: (min(x), max(x)) for h, x in
              (("W", [pv[s] for s in pv if s < 8]), ("E", [pv[s] for s in pv if s >= 8])) if x}
    return [
        dict(item="gather node add (hrow)", kind="static, sticky fault",
             cite=cite(tree, r + "dsdv_svc_sx_hrow.sv", r"wire mis ="), bind="see nodes"),
        dict(item="scatter / SM tap forwarding (hrow)", kind="valid-driven (v travels with data; stray-valid check only)",
             cite=cite(tree, r + "dsdv_svc_sx_hrow.sv", r"wire sn_v ="),
             bind="tap time minus share start, drift vs ROM assumption, per sid: " + str(rel)),
        dict(item="P window pwin = jcs in [pio, pvo): classifies tap / root beats and P.V words", kind="static",
             cite=cite(tree, r + "dsdv_svc_rs.sv", r"wire pwin ="), bind=f"tap drift range {min(rel.values())}..{max(rel.values())}"),
        dict(item="P beat injection pfire / fault on collision with an engine score beat", kind="static (jcs == pio + 2 pk)",
             cite=cite(tree, r + "dsdv_svc_rs.sv", r"dsdv_svc_p_source #"), bind="per-sid share-start drift as tap drift"),
        dict(item="root P beat 2-cycle cadence under pwin", kind="static window, valid-driven beats",
             cite=cite(tree, r + "dsdv_svc_rs.sv", r"wire rtp"), bind="root tap drift sid 09 = %d" % rel[9]),
        dict(item="rs_pvslot_all P.V drain slots; return tree merges without arbitration", kind="static (two words in a cycle = fault)",
             cite=cite(tree, r + "dsdv_svc_att.sv", r"jc == pvo \+ 16'\(pvs\)") + ", " + cite(tree, r + "dsdv_svc_rs.sv", r"two words in one cycle"),
             bind="arrival-at-entry drift per owner sid: %s; per-half (min,max): %s (unequal = windows overlap / gap)" % (pv, spread)),
        dict(item="P return on the dn stream (entry pinj)", kind="static window",
             cite=cite(tree, r + "dsdv_svc_rs.sv", r"wire pinj ="), bind="dn stages per link as lane table; P_ARR must cover the longest path"),
        dict(item="up tree {done, fault, credits, acks}", kind="valid-driven counters, no date",
             cite=cite(tree, r + "dsdv_svc_rs.sv", r"module dsdv_svc_rs_up"), bind="latency only"),
        dict(item="RS_HOP / RS_PVW / RS_OFFMAX users in RTL", kind="constants baked into generated ROM values (gd, rs_pvslot*)",
             cite=cite(tree, r + "dsdv_svc_rs_roles.svh", r"RS_HOP = "), bind=f"ROM RS_HOP {roles['hop']}; physical hop = 5 + landed"),
        dict(item="compiler PIO0 / P_ARR / P_PO_M / PIO_EARLY", kind="static", cite=cite(tree, lp, r"^PIO0, P_ARR"),
             bind="P_ARR measured on the zero-stage DV die; add the longest bound root->entry->owner path drift"),
        dict(item="compiler PVS0 / KPV / PV_LAT", kind="static", cite=cite(tree, lp, r"^PVS0, KPV, PV_LAT"),
             bind=f"PV_LAT drift range {min(pv.values(), default=0)}..{max(pv.values(), default=0)}"),
        dict(item="compiler SOT_W_LAT", kind="static", cite=cite(tree, lp, r"^SOT_W_LAT ="),
             bind="share-relative; moves with att cut + seam stages"),
        dict(item="compiler DN_HOP = UP_HOP = RT_HOP = 5, GW_ARR, GW_SP", kind="static", cite=cite(tree, lp, r"^DN_HOP = "),
             bind="bound hop is 5 + landed per link (3..11)"),
    ]


def run(bind, tree, baseline="bound", e_off=None):
    bind = Path(bind)
    src = Sources(bind, tree)
    roles = load_roles(src)
    types, links = die_slices(src)
    words, seams, other = read_lanes(json.loads((bind / "bus_groups.json").read_text()), links)
    val = (lambda a, l: l) if baseline == "bound" else (lambda a, l: l - a)

    torn = []
    for (kind, a, b), st in sorted(words.items()):
        if len({val(*k) for k in st}) > 1:
            torn.append(dict(word=f"{kind}_{a:02d}_{b:02d}", stages={f"asbuilt {k[0]} landed {k[1]}": n for k, n in st.items()}))
    for (s, way), st in sorted(seams.items()):
        if len({val(*k) for k in st}) > 1:
            torn.append(dict(word=f"seam_{way}_{s:02d}", stages={f"asbuilt {k[0]} landed {k[1]}": n for k, n in st.items()}))

    def lane(kind, a, b):
        need((kind, a, b) in words, f"no {kind} lane {a:02d}->{b:02d}")
        st = words[(kind, a, b)]
        return val(*max(st, key=st.get))            # a torn word is already an E1 error; majority bits for E2

    cores, cut, sin, sout = {}, {}, {}, {}
    for s in range(16):
        core, att, depth = cut_of(src, types[s])
        cores[s] = dict(type=types[s], core=core, att=att, cut_d=depth)
        cut[s] = depth
        for way, d in (("in", sin), ("out", sout)):
            st = seams.get((s, way))
            d[s] = val(*max(st, key=st.get)) if st else 0
        need(((s, "in") in seams) == ((s, "out") in seams), f"slice {s:02d}: one-way att seam in bus_groups")
        cores[s].update(seam_in=sin[s], seam_out=sout[s])

    src_off = "--go-offset" if e_off is not None else None
    gof = bind / "svc_go_arrival.json"
    if e_off is None and gof.is_file():
        e_off, src_off = int(json.loads(gof.read_text())["e_minus_w"]), str(gof)
    m = Model(roles, lane, cut, sin, sout, e_off or 0)
    nodes = m.nodes()
    errors, undet = [], []
    for n in nodes:
        if n["cross"] and e_off is None:
            need(n["a_halves"] and set(n["a_halves"]) != set(n["b_halves"]), "root node halves")
            sign = 1 if "E" in n["a_halves"] else -1
            n["status"] = "UNDETERMINED"
            n["required_e_minus_w"] = -sign * n["diff"]
            undet.append(dict(code="SVC_ROOT_UNDETERMINED", sid=n["sid"], required_e_minus_w=n["required_e_minus_w"],
                              missing="cs(rsv_11) - cs(rsv_05): GO emission time of u_s_4S (E q pin) relative to u_s_3S (W q pin); "
                                      "not in the bind (give --go-offset or svc_go_arrival.json)"))
        elif n["diff"]:
            n["status"] = "MISMATCH"
            errors.append(dict(code="SVC_ARRIVAL_MISMATCH", sid=n["sid"], a=n["a"], b=n["b"], diff=n["diff"],
                               a_terms=n["a_terms"], b_terms=n["b_terms"]))
        else:
            n["status"] = "ALIGNED"
    errors += [dict(code="SVC_TORN_WORD", **t) for t in torn]
    zero = {s: 0 for s in range(16)}
    nominal = roles["hop"] - INTERNAL_HOP
    m0 = Model(roles, lambda k, a, b: nominal, zero, zero, zero, 0)
    verdict = "FAIL" if errors else "UNDETERMINED" if undet else "PASS"
    return dict(schema="opentallas.die_plan.svc_arrival.v1", verdict=verdict, baseline=baseline, bind=str(bind),
                tree=str(tree), rom_hop=roles["hop"], rom_files=roles["files"],
                e_minus_w=e_off, e_minus_w_source=src_off,
                misaligned_nodes=sum(n["status"] == "MISMATCH" for n in nodes), torn_words=len(torn),
                errors=errors, undetermined=undet, nodes=nodes, torn=torn, other_unequal_svc_sinks=other,
                slices={f"{s:02d}": cores[s] for s in cores},
                lanes={f"{k}_{a:02d}_{b:02d}": lane(k, a, b) for k, a, b in sorted(words)},
                census=census(tree, roles, m, m0))


def report(bind, tree, baseline="bound", e_off=None):
    """run(), with anything that cannot be read or recognised turned into an UNDETERMINED record"""
    try:
        return run(bind, tree, baseline, e_off)
    except Exception as e:  # noqa: BLE001 - a crash is "cannot determine", never a pass
        return dict(schema="opentallas.die_plan.svc_arrival.v1", verdict="UNDETERMINED", bind=str(bind), errors=[],
                    undetermined=[dict(code="SVC_ARRIVAL_CANNOT_DETERMINE", reason=f"{type(e).__name__}: {e}")])


def bind_check(out, tree, asbuilt):
    """bind.py hook: write OUT/bind_svc_arrival.json; -> (summary, bind errors: only with svc_arrival_gate = "block")"""
    rep = report(out, tree)
    try:
        rep["bound_identity"] = bound_identity(out)
    except (OSError, ValueError, KeyError, TypeError):
        # The report remains diagnostic; the row gate requires exact evidence.
        rep["bound_identity"] = None
    path = Path(out) / "bind_svc_arrival.json"
    path.unlink(missing_ok=True)
    path.write_text(json.dumps(rep, indent=1) + "\n")
    summ = {k: rep.get(k) for k in ("verdict", "misaligned_nodes", "torn_words")}
    errs = []
    if (asbuilt or {}).get("svc_arrival_gate") == "block" and rep["verdict"] != "PASS":
        errs.append(f"SVC_ARRIVAL {rep['verdict']}: misaligned nodes {summ['misaligned_nodes']}, torn words "
                    f"{summ['torn_words']} (bind_svc_arrival.json)")
    return summ, errs


def svc_touched(braw, raw, types=()):
    """svc types / svc lanes a plan change touches: changed partition_types, types named by changed lane / port /
    partition rows (gate_scope.plan_closure), changed lanes with an svc id, and explicitly named types.  Neighbours of
    touched types do not count."""
    import gate_scope as GS
    names = set(types or ())
    bt, nt = braw.get("partition_types") or {}, raw.get("partition_types") or {}
    names |= {t for t in set(bt) | set(nt) if bt.get(t) != nt.get(t)}
    names |= set(GS.plan_closure(braw, raw)[0])
    lane_budgets_base = (braw.get("latency") or {}).get("lanes") or {}
    lane_budgets_new = (raw.get("latency") or {}).get("lanes") or {}
    for key, x, y in (("lanes", braw.get("lanes"), raw.get("lanes")),
                      ("ports", braw.get("ports"), raw.get("ports")),
                      ("latency.lanes", lane_budgets_base, lane_budgets_new)):
        if isinstance(x, list) or isinstance(y, list):
            x = {e.get("id"): e for e in x or [] if isinstance(e, dict)}
            y = {e.get("id"): e for e in y or [] if isinstance(e, dict)}
        x, y = x or {}, y or {}
        names |= {f"{key}:{k}" for k in set(x) | set(y) if x.get(k) != y.get(k)}
    return sorted(n for n in names if re.search(r"(^|[:_])svc_", str(n)))


def bound_identity(bind_dir):
    """Hash the bound landing table and record the plan read by that bind."""
    root = Path(bind_dir)
    provenance = json.loads((root / "provenance_bind.json").read_text())["provenance"]
    with (root / "bus_groups.json").open("rb") as groups:
        digest = hashlib.file_digest(groups, "sha256").hexdigest()
    return {"plan_sha256": provenance["plan_sha256"], "bus_groups_sha256": digest}


def gate_record(bind_dir, plan_sha256=None):
    """Return the verdict only for the row's exact bound plan and landing data."""
    try:
        r = json.loads((Path(bind_dir) / "bind_svc_arrival.json").read_text())
        v = r["verdict"]
        if plan_sha256 is not None:
            identity = bound_identity(bind_dir)
            if identity["plan_sha256"] != plan_sha256 or r.get("bound_identity") != identity:
                return False, "stale SVC arrival record for the plan or bound landing table"
    except (OSError, ValueError, KeyError, TypeError) as e:
        return False, f"no readable SVC arrival record ({type(e).__name__})"
    return v == "PASS", f"{v}: misaligned nodes {r.get('misaligned_nodes')}, torn words {r.get('torn_words')}"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("bind_dir")
    ap.add_argument("--tree", required=True)
    ap.add_argument("--baseline", choices=("bound", "asbuilt"), default="bound")
    ap.add_argument("--go-offset", type=int, help="cs(rsv_11) - cs(rsv_05) in cycles")
    ap.add_argument("--json")
    ap.add_argument("--tsv")
    a = ap.parse_args(argv)
    rep = report(a.bind_dir, a.tree, a.baseline, a.go_offset)
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    if a.tsv:
        rows = ["sid\ta\tb\tdiff\tstatus\ta_path\tb_path"]
        rows += [f"{n['sid']:02d}\t{n['a']}\t{n['b']}\t{n['diff']}\t{n['status']}\t{' | '.join(n['a_terms'])}\t{' | '.join(n['b_terms'])}"
                 for n in rep.get("nodes", [])]
        Path(a.tsv).write_text("\n".join(rows) + "\n")
    print(f"svc_arrival_check: {rep['verdict']} baseline={a.baseline} misaligned_nodes={rep.get('misaligned_nodes')} "
          f"torn_words={rep.get('torn_words')}")
    for u in rep.get("undetermined", []):
        print("  ", u["code"], u.get("reason") or f"sid {u['sid']} needs e_minus_w {u['required_e_minus_w']}")
    for e in rep.get("errors", []):
        print("  ", e["code"], f"sid {e['sid']:02d} a {e['a']} b {e['b']} diff {e['diff']}" if "sid" in e else f"{e['word']} {e['stages']}")
    return {"PASS": 0, "FAIL": 1}.get(rep["verdict"], 2)


if __name__ == "__main__":
    sys.exit(main())
