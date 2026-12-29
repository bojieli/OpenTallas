#!/usr/bin/env python3
"""S81 svc score-exchange arrival check (SVC-SCHED/GATE, 2026-12-03).

usage: svc_arrival_check.py BIND_DIR --tree TREE [--baseline bound|asbuilt] [--go-offset N] [--json OUT] [--tsv OUT]
       svc_arrival_check.py BIND_DIR --tree TREE --event-base BASE_PLAN --event-plan PLAN      (publish apply check)
exit: 0 PASS, 1 FAIL, 2 cannot determine / root GO unproven.  With --event-*: 0 admit, 1 refuse.

What blocks (die s81; SVC-SCHED/GATE2 12-04):
 * a plan event that touches an svc type / svc lane / the svc latency table, or a gate asked only for svc types (their own
   readiness): a same-half node mismatch, a torn svc word, an unreadable / unrecognised input or a stale record refuses
   ROW-READY (row_gate.py) and the tree switch (publish_apply.py apply).
 * ROOT_GO_UNPROVEN (the E/W GO offset of the root node: no authenticated producer receipt) is reported and does NOT
   refuse adoption; it means svc functional sign-off / count is not proven (record field functional_signoff_ok).
 * any other event: report only.
Torn words cover the exchange, GO, P.V and seam words and the HBM read beat controller -> slice.  Each names its service partitions
(slices): both ends, and the ones that only pass it on when bind_latency.json is there (slices_complete).
Not checked here: the P.V / return-tree windows (rs_pvslot*), the compiler dates, equal latency inside the attention
engines of the two cores, and added stages inside the dn / sx paths of a core (INTERNAL_HOP and FX are constants).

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

Start offsets (OT_SVC_GDX, from #1445 b8e31edf123, 1bb48636b45, d5df7995c1c).  Every slice has a start offset (0..511 cycles, loaded by the
boot CFG frame).  The check derives the smallest offsets that make all nodes meet (start_offsets) and judges the nodes with them; the
frame must load exactly these values, which this check cannot see: the record names them as a condition (BOOT_START_OFFSETS).  While the E - W GO offset is not given, they hold inside each half
only.  start_offsets_used says whether they were counted.  P.V pads and SO dates with offsets: #1445, not here.

Output register of two scatter words (OT_SVC_SOX_10 / OT_SVC_SOX_12, dsdv_svc_sx.sv, SVC-RTL 12-25): the valid and the n low bits of the
word a slice sends over one face leave one cycle later.  output_registers() adds that cycle to exactly these bits, so a word whose die
lanes differ by it is whole, and one whose lanes do not is torn.  The slice is told by its face masks, as in the RTL.

Line references (live formG2f tree): dsdv_svc_rs.sv:190-195 (p0/p1), :230-241 (cs, o0/o1); dsdv_svc_sx.sv:98-103 (IN, NR),
:123-127 (OUT, NR + 1); dsdv_svc_sx_hrow.sv:159-161 (pin flop), :234-237 (go register); ot_s81_land.sv:20-24 (E + 1);
die_j6_h8_gp1076.v:9397 (ld_dn_03_01 .k(3'd2)).  Bound example: lane rsv__svc_0__svc_1 delivers 6 edges (partition face 1 +
landing 4 + face 1, bind_lane_asbuilt.json) between svc_0's leaf output and svc_1_rs's p0.  Where a directed link carries a
gather and a scatter word, bus_groups names only the sink cells: the wrapper declares gather before scatter (checked on
the bound wrapper source), so the lower cell number is the gather.

bind.py records OUT/bind_svc_arrival.json with the exact plan and landing table SHA (never reading a claimed GO
offset). row_gate.py validates that identity and applies the blocking rule above.

Attention displacement per direction = core cut registers (g_cutr, CUT_KR) + att cut (CUT_D) + g_attk (ATT_K), each as
the bound core text declares it; the rs role ROM is the one the bound rs sources `include.

Inputs, all read: BIND_DIR/bus_groups.json; BIND_DIR/asbuilt.ys (defines, source list); the die netlist in it (instance
types, link wires); the bound sources (core per slice, cut depth); the role ROMs of the TREE."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

INTERNAL_HOP, FX = 5, 5
START_MAX = 511                                          # 9 bits a slice in the boot CFG frame
ROOT = "ROOT_GO_UNPROVEN"
BOOT = "BOOT_START_OFFSETS"                               # condition: the boot CFG frame loads the start offsets the nodes were judged with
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
        if on and "`" in line and not s.startswith("`include"):
            for _ in range(4):                     # object-like macros with a value (`define NAME 4)
                new = re.sub(r"`(\w+)", lambda x: d[x.group(1)] if re.fullmatch(r"[\w\s+\-*()]+", d.get(x.group(1), "")) else x.group(0), line)
                if new == line:
                    break
                line = new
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
        self.mods, self.raw = {}, {}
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
                self.raw[m.group(1)] = raw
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

    def header(self, name, near=()):
        """include resolution order: the including file's directory, then -I, then the tree's svc_rs"""
        for d in list(near) + self.incs + [self.tree / "rtl/dsrom_sys/s81_dv/svc_rs"]:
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


def int_expr(expr, defines, params=None):
    e = re.sub(r"`(\w+)", lambda m: str(defines.get(m.group(1), "?")), expr)
    e = re.sub(r"\b[A-Za-z_]\w*\b", lambda m: str((params or {}).get(m.group(0), "?")), e)
    need(re.fullmatch(r"[\d\s+\-*()]+", e), f"cannot evaluate '{expr}'")
    return int(eval(e, {"__builtins__": {}}))


def local_params(body, defines):
    """localparam integer NAME = expr; of a preprocessed module body, those that evaluate"""
    out = {}
    for name, expr in re.findall(r"\blocalparam\s+integer\s+(\w+)\s*=\s*([^;,]+?)\s*;", body):
        try:
            out[name] = int_expr(expr, defines, out)
        except (Undetermined, SyntaxError, ValueError):
            pass
    return out


def cut_of(src, mtype):
    """(core module, att module, attention-side registers each way)"""
    core, body, att, chain = core_of(src, mtype)
    amod, d = att.group(1), src.defines
    raw = src.raw.get(core, body)
    stray = [k for k in d if re.match(r"OT_SVC_(CUT|ATT_K)", k) and k not in raw and k != "OT_SVC_ATT_K"]
    need(not stray, f"{core}: defines {stray} are not referenced by the core source; depth unknown")
    lp, depth = local_params(body, d), 0

    def stages(label, name, define):
        if not re.search(r":\s*%s\b" % label, body):
            return 0
        if name in lp:
            return lp[name]
        need(define in d, f"{core}: {label} stages present but {name} cannot be evaluated")
        return int_expr(d[define], d)

    depth += stages("g_cutr", "CUT_KR", "OT_SVC_CUT_KR")          # core registers between cs and the att, both ways
    depth += stages("g_attk", "AK_K", "OT_SVC_ATT_K")             # plain stages around the att, both ways
    if "att_cut" in amod:
        need(amod in src.mods, f"module {amod} not among the bound sources")
        atext = src.mods[amod][1]
        m = re.search(r"parameter\s+integer\s+CUT_D\s*=\s*(\d+)", atext)
        if m:
            p = re.search(r"\.CUT_D\s*\(((?:[^()]|\((?:[^()]|\([^()]*\))*\))*)\)", att.group(2) or "")
            depth += int_expr(p.group(1), d, lp) if p else int(m.group(1))
        else:
            need(re.search(r"cq_v\s*<=\s*q_v", atext) and re.search(r"l_v\s*<=\s*a_l_v", atext),
                 f"{amod}: unrecognised cut wrapper")
            depth += 1
    elif "OT_SVC_ATT_K" in d and not re.search(r":\s*g_attk\b", body):
        raise Undetermined(f"{core}: OT_SVC_ATT_K defined but the core has no g_attk stages")
    return core, amod, depth


# ------------------------------------------------------------------ role ROMs
def rom_words(text, fn, width):
    body = text[text.index(f"function automatic [{width - 1}:0] {fn}"):]
    body = body[:body.index("endfunction")]
    pairs = re.findall(r"4'd(\d+):\s*%s = %d'h([0-9a-fA-F]+)" % (fn, width), body)
    need(len({s for s, _ in pairs}) == len(pairs), f"{fn}: a sid appears twice in the ROM")
    return {int(s): int(h, 16) for s, h in pairs}


def bound_include(src, pat):
    """the header names the bound modules really `include (preprocessed), with the including directories"""
    found = {}
    for name, (f, body) in src.mods.items():
        if not re.fullmatch(r"dsdv_svc_rs(_c\w*)?|dsdv_svc_sx(_hrow)?", name):       # the slice's own modules (not the die glue)
            continue
        for h in re.findall(r'^\s*`include\s+"(%s)"' % pat, body, re.M):
            found.setdefault(h, set()).add(f.parent)
    need(len(found) <= 1, f"bound sources include different role ROMs: {sorted(found)}")
    return next(iter(found.items()), (None, set()))


def load_roles(src):
    d = src.defines
    g72 = "_group72" if "OT_SVC_GROUP72" in d else ""
    h8 = "_h8" if "OT_SVC_H8" in d else ""
    mut = "_mut_order" if "DSDV_SX_MUT_ORDER" in d else ""
    # the rs ROM is what the slice sources include (dsdv_svc_rs.sv includes the plain one even under OT_SVC_GROUP72);
    # the sx ROM sits in the hard leaf dsdv_svc_sx_hrow, selected there by these defines
    rsn, near = bound_include(src, r"dsdv_svc_rs_roles\w*\.svh")
    sxn, snear = bound_include(src, r"dsdv_svc_sx_roles\w*\.svh")
    rsf = src.header(rsn or f"dsdv_svc_rs_roles{g72}.svh", sorted(near))
    sxf = src.header(sxn or f"dsdv_svc_sx_roles{mut}{g72}{h8}.svh", sorted(snear))
    rst, _ = preprocess(rsf.read_text(), d)
    sxt, _ = preprocess(sxf.read_text(), d)
    rs, sx = rom_words(rst, "rs_role", 22), rom_words(sxt, "sx_role", 44)
    need(len(rs) == 16 and len(sx) == 16, "role ROMs incomplete")
    hop = int(re.search(r"RS_HOP\s*=\s*(\d+)", rst).group(1))
    pvs = {}
    if "function automatic [9:0] rs_pvslot_all" in rst:
        body = rst[rst.index("function automatic [9:0] rs_pvslot_all"):]
        body = body[:body.index("endfunction")]
        pvs = {int(s): int(v) for s, v in re.findall(r"4'd(\d+):\s*rs_pvslot_all = 10'd(\d+)", body)}
    files = [str(rsf), str(sxf)]
    return dict(rs=rs, sx=sx, hop=hop, pvs=pvs, files=files,
                sha256={f: hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in files})


def nbr(s, f):
    return s + (1, 2, -1, -2)[f]


# ------------------------------------------------------------------ lanes
def die_links(roles):
    """the links the role ROMs ask for, {(a, b): kinds}: what the die text must name.  A word nobody looks for is never clean."""
    links = {}
    for s in range(16):
        par = (roles["rs"][s] >> 8) & 7
        if par:
            p = nbr(s, par - 1)
            links.setdefault((p, s), set()).add("dn")
            links.setdefault((s, p), set()).update(("up", "pr"))
        for f in range(4):
            for kind, lo in (("sg", 6), ("ss", 24)):
                if (roles["sx"][s] >> (lo + 3 * f)) & 7:
                    links.setdefault((s, nbr(s, f)), set()).add(kind)
    return links


def die_channels(src):
    """{slice: HBM pseudo channels}: the bits of its read valid port rv in the die text"""
    out = {}
    for m in re.finditer(r"^\s*dsdv_svc_rs\w*\s+(?:#\(.*?\)\s*)?u_rsv_(\d\d)\s*\((.*)\);\s*$", src.die_text, re.M):
        rv = re.search(r"\.rv\(([^()]*)\)", m.group(2))
        out[int(m.group(1))] = sum(int(h) - int(l) + 1 for h, l in re.findall(r"\[(\d+):(\d+)\]", rv.group(1))) if rv else 0
    return out


def parts_of(bg, cell):
    """the partitions that hold cells of one die instance, by bus_groups"""
    c = re.compile(re.escape(cell) + r"\b")
    return {g["sink_part"] for g in bg["landing"] if c.match(g["sink"])} | {g["src_part"] for g in bg["landing"] if any(c.match(m["source"]) for m in g["members"])}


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
    """(words, seams, other, members): words[(kind,a,b)] = {(asbuilt, landed): bits}; seams[(s,'in'|'out')] likewise"""
    cells, seams, other, mem = {}, {}, [], {}      # mem: the same words -> [(sink part, source part, member)], for Routes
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
                mem.setdefault((a, b, int(cm.group(1))), []).append((g["sink_part"], g["src_part"], m))
            elif a == b and g["sink_part"] != g["src_part"] and g["sink_part"].startswith("svc_"):
                way = "in" if ".u_att." in g["sink"] else "out" if ".u_att." in m["source"] else None
                if way:
                    c = seams.setdefault((b, way), {})
                    c[key] = c.get(key, 0) + w
                    mem.setdefault((b, way), []).append((g["sink_part"], g["src_part"], m))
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
                mem[(kind, a, b)] = mem[(a, b, by_w[w][0])]
        sk = [k for k in ("sg", "ss") if k in kinds]       # wrapper order: gather before scatter (cell numbers)
        for w in (1, 1076):
            got = sorted(by_w.get(w, []))
            need(len(got) == len(sk), f"link {a:02d}->{b:02d}: {len(got)} {w}-bit words for {sk}")
            for k, n in zip(sk, got):
                d = words.setdefault((k, a, b), {})
                mem.setdefault((k, a, b), []).extend(mem[(a, b, n)])
                for key, bits in cc[n].items():
                    d[key] = d.get(key, 0) + bits
    other = [o for o in other if not re.fullmatch(r"u_rsv_\d\d\.\$\d+", o["sink"]) and ".u_att." not in o["sink"]]
    return words, seams, other, mem


# (SO, SI, GO, GI) face masks of the slice -> (define, face the register sits on); the same table is in dsdv_svc_sx.sv
SOX = {0xA33A: ("OT_SVC_SOX_10", 1), 0x8888: ("OT_SVC_SOX_12", 3)}


def output_registers(src, types, words, mem):
    """Add the extra output register to its bits of the scatter word (`words` is changed in place).  -> records for the report, [] = no
    define set.  The evidence is the as-built define list, the as-built source text and the slice's face masks: the exchange is a closed
    module in the bound netlist, so the register itself cannot be seen there."""
    on = [d for d, _ in SOX.values() if d in src.defines]
    if not on:
        return []
    rec = src.bind / "asbuilt_sources.json"              # the exchange is a leaf: asbuilt.ys reads its port stub, this record names its source
    need(rec.is_file(), f"{', '.join(on)} set, but {rec} is missing")
    rec, texts = json.loads(rec.read_text()), []
    for name in sorted({*rec.get("lib", ()), *rec.get("full", ())}):
        p = src.rebase(name)
        raw = p.read_bytes() if p.is_file() else b""
        if re.search(rb"^\s*module\s+dsdv_svc_sx\b", raw, re.M):
            need(hashlib.sha256(raw).hexdigest() == rec.get("sha256", {}).get(name), f"{p} is not the file the elaboration read")
            texts.append(raw.decode(errors="replace"))
    need(len(texts) == 1, f"{', '.join(on)} set, but {len(texts)} as-built sources define dsdv_svc_sx")
    body = preprocess(texts[0], src.defines)[0]
    out = []
    for s, t in sorted(types.items()):
        need(t in src.mods, f"module {t} not among the bound sources")
        fm = {int(x, 16) >> 24 for x in re.findall(r"\.FM\s*\(\s*40'h([0-9a-fA-F]{10})\s*\)", src.mods[t][1])}
        need(len(fm) == 1, f"{', '.join(on)} set, but the face masks of slice {s:02d} ({t}) are not found")
        define, face = SOX.get(fm.pop(), (None, 0))
        if define not in on:
            continue
        need(re.search(r"`(?:ifdef|elsif)\s+%s\b" % define, texts[0]) and re.search(r"begin\s*:\s*g_sox\b", body),
             f"{define} set, but the as-built dsdv_svc_sx has no such register")
        n, key = int_expr(src.defines[define], src.defines), ("ss", s, nbr(s, face))
        need(0 <= n <= 1076 and key in words, f"{define}={n}: no scatter word ss_{s:02d}_{nbr(s, face):02d} or width out of range")
        if not n:
            continue
        size, st, moved = {}, {}, 0
        for _, _, m in mem[key]:
            size[m["source"]] = size.get(m["source"], 0) + nbits(m["sink_bits"])
        need(sorted(size.values()) == [1, 1076], f"ss_{key[1]:02d}_{key[2]:02d}: valid and data are not told apart in bus_groups ({sorted(size.values())})")
        for _, _, m in mem[key]:
            bits = m.get("source_bits")
            need(bits and nbits(bits) == nbits(m["sink_bits"]), f"ss_{key[1]:02d}_{key[2]:02d}: a member without its source bits")
            w = nbits(bits)
            late = w if size[m["source"]] == 1 else sum(max(0, min(h, n - 1) - lo + 1) for lo, h in bits)
            for extra, k in ((1, late), (0, w - late)):
                if k:
                    q = (m["asbuilt_stages"], m["landed_stages"] + extra)
                    st[q] = st.get(q, 0) + k
            moved += late
        words[key] = st
        out.append(dict(slice=f"{s:02d}", word=f"ss_{key[1]:02d}_{key[2]:02d}", define=f"{define}={n}", bits=moved, cycles=1,
                        evidence="as-built define, source and face masks; NOT seen in the bound netlist (dsdv_svc_sx is a closed module there)"))
    return out


HBM_PORTS = {"r_data": 256, "r_tag": 17, "r_beat": 4, "rv": 1}      # one read beat; rk (credit) and wd (write done) are pulses of their own


def hbm_returns(bg, channels):
    """{(slice, pseudo channel): ({(asbuilt, landed): bits}, members)}: the read beat controller -> slice, which the slice takes
    on one edge (dsfd_svc_pc: rv qualifies r_data, r_tag and r_beat).  Every channel of the die text must be found; it may be missing
    only when slice and controller sit in one and the same partition, because then nothing crosses."""
    out = {}
    for g in bg["landing"]:
        sm = re.match(r"u_rsv_(\d\d)\b.*\bg_pc\[(\d)\]\.u_pc$", g["sink"])
        if not sm:
            continue
        for m in g["members"]:
            if m["source"].startswith("u_ctrl_") and m.get("sink_port") in HBM_PORTS:
                st, mem = out.setdefault((int(sm.group(1)), int(sm.group(2))), ({}, []))
                key = (m["asbuilt_stages"], m["landed_stages"])
                st[key] = st.get(key, 0) + nbits(m["sink_bits"])
                mem.append((g["sink_part"], g["src_part"], m))
    for (s, pc), (st, _) in out.items():
        need(sum(st.values()) == sum(HBM_PORTS.values()), f"HBM read beat of slice {s} channel {pc}: {sum(st.values())} bits in bus_groups")
        for port, w in HBM_PORTS.items():
            n = sum(nbits(m["sink_bits"]) for _, _, m in out[(s, pc)][1] if m["sink_port"] == port)
            need(n == w, f"HBM read beat of slice {s} channel {pc}: {n} bits of {port} in bus_groups, need {w}")
    for s in range(16):
        n = channels.get(s, 0)
        need(n, f"slice {s:02d}: no HBM read valid port rv in the die text")
        got = {pc for t, pc in out if t == s}
        need(got <= set(range(n)), f"slice {s:02d}: HBM channels {sorted(got)} in bus_groups, the die text has {n}")
        if got != set(range(n)):
            here, ctrl = parts_of(bg, f"u_rsv_{s:02d}"), parts_of(bg, f"u_ctrl_{s:02d}")
            need(not got and len(here) == 1 and here == ctrl,
                 f"slice {s:02d}: HBM read beat of {n - len(got)} channel(s) not found in bus_groups (slice in {sorted(here)}, controller in {sorted(ctrl)})")
    return out


class Routes:
    """bit-to-lane map of bind_latency.json: which lanes, end to end, carry a source bit into its last lane.  The bind writes that
    file after this check, so inside a bind (or beside an older one) there is no map and only the two end partitions are named."""

    def __init__(self, bind):
        lat, bg = Path(bind) / "bind_latency.json", Path(bind) / "bus_groups.json"
        self.ok = lat.is_file() and lat.stat().st_mtime >= bg.stat().st_mtime
        self.bus = {b["lane"]: b for b in json.loads(lat.read_text())["buses"]} if self.ok else {}
        self.by = {}

    def parts(self, lane, k):
        """(leaf bit, partitions passed) of bit k of a lane"""
        seen = []
        while True:
            b = self.bus[lane]
            seen += [b["src"], b["dst"]]
            x = b["source_bits"][k]
            if x[0] != "forward":
                return tuple(x[1:4]), seen
            need(len(seen) < 80, f"bind_latency: forward loop at lane {lane}")
            lane, k = x[1], x[2]

    def slices(self, members):
        """(service partitions the word starts in, passes or ends in, map complete)"""
        out, full = set(), self.ok
        for sink_part, src_part, m in members:
            out |= {sink_part, src_part}
            lane = m.get("lane")
            if lane not in self.bus:
                full = False
                continue
            if lane not in self.by:
                t = self.by[lane] = {}
                for k in range(len(self.bus[lane]["source_bits"])):
                    leaf, seen = self.parts(lane, k)
                    t.setdefault(leaf, set()).update(seen)
            cell, _, port = m["source"].rpartition(".")
            hit = [self.by[lane][(cell, port, b)] for lo, hi in m.get("source_bits", []) for b in range(lo, hi + 1) if (cell, port, b) in self.by[lane]]
            full = full and bool(hit) and len(hit) == nbits(m["source_bits"])
            out |= set().union(*hit)
        return sorted(p for p in out if p.startswith("svc_")), full


# ------------------------------------------------------------------ arrival
class Model:
    def __init__(self, roles, lane, cut, sin, sout, e_off=0, start=None):
        self.rs, self.sx, self.lane, self.cut, self.sin, self.sout = roles["rs"], roles["sx"], lane, cut, sin, sout
        self.e_off = e_off
        self.start = dict(start or {})                   # start offset of the slice's program behind gd (RTL OT_SVC_GDX)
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
        k = self.start.get(s, 0)
        return (t + gd + k + self.cut[s] + self.sin[s],
                terms + [f"gd{s:02d}={gd}"] + ([f"start offset {k}"] if k else []) + [f"in cut {self.cut[s]}+seam {self.sin[s]}"], e)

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

    def leaves(self, u, code, depth=0):
        """the slices whose own score beat is in the operand of slice u with source code `code`"""
        need(depth < 40 and 1 <= code <= 5, f"sx role: bad source code {code} at {u}")
        if code == 1:
            return {u}
        f = code - 2
        n = nbr(u, f)
        c = (self.sx[n] >> (6 + 3 * ((f + 2) % 4))) & 7
        if c == 6:
            return self.leaves(n, self.sx[n] & 7, depth + 1) | self.leaves(n, (self.sx[n] >> 3) & 7, depth + 1)
        return self.leaves(n, c, depth + 1)

    def solve_start(self, across):
        """the smallest start offsets that make both operands of every node meet.  The nodes form one binary tree over the 16
        slices, so delaying all slices of the earlier operand never disturbs a node below it.  across = False: the node that
        joins the two halves is left alone (the E - W GO offset is not known) and each half starts at offset 0."""
        half = lambda ls: {x >= 8 for x in ls}
        pairs = []
        for s in range(16):
            ga, gb = self.sx[s] & 7, (self.sx[s] >> 3) & 7
            if ga:
                pairs.append((s, ga, gb, self.leaves(s, ga), self.leaves(s, gb)))
        self.start = {s: 0 for s in range(16)}
        for s, ga, gb, la, lb in sorted(pairs, key=lambda p: len(p[3] | p[4])):
            need(not la & lb, f"sx role: node {s} adds a slice to itself")
            if half(la) != half(lb) and not across:
                continue
            d = self.operand(s, ga)[0] - self.operand(s, gb)[0]
            for x in (lb if d > 0 else la):
                self.start[x] += abs(d)
        for grp in ([range(16)] if across else [range(8), range(8, 16)]):
            low = min(self.start[x] for x in grp)
            for x in grp:
                self.start[x] -= low
        return dict(self.start)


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


def run(bind, tree, baseline="bound", e_off=None, use_go_file=True, start=None):
    """start: True = the slices have start offsets (default: the bind defines OT_SVC_GDX); derived here, reported, and the nodes judged with them"""
    bind = Path(bind)
    src = Sources(bind, tree)
    roles = load_roles(src)
    types, links = die_slices(src)
    bg = json.loads((bind / "bus_groups.json").read_text())
    want = die_links(roles)
    miss = sorted(f"{k}_{a:02d}_{b:02d}" for (a, b), ks in want.items() for k in ks - links.get((a, b), set()))
    need(not miss, f"links of the role ROMs not found in the die text: {miss}")
    words, seams, other, mem = read_lanes(bg, links)
    registers = output_registers(src, types, words, mem)
    for s in range(16):
        here = {p for p in parts_of(bg, f"u_rsv_{s:02d}") if p.startswith("svc_")}
        need(len(here) < 2 or {(s, "in"), (s, "out")} <= set(seams), f"slice {s:02d} sits in {sorted(here)} but no att seam was found in bus_groups")
    routes = Routes(bind)
    val = (lambda a, l: l) if baseline == "bound" else (lambda a, l: l - a)

    torn = []

    def judge(word, st, members):
        if len({val(*k) for k in st}) > 1:
            slices, full = routes.slices(members)
            torn.append(dict(word=word, stages={f"asbuilt {k[0]} landed {k[1]}": n for k, n in st.items()}, slices=slices, slices_complete=full))

    for (kind, a, b), st in sorted(words.items()):
        judge(f"{kind}_{a:02d}_{b:02d}", st, mem[(kind, a, b)])
    for (s, way), st in sorted(seams.items()):
        judge(f"seam_{way}_{s:02d}", st, mem[(s, way)])
    for (s, pc), (st, members) in sorted(hbm_returns(bg, die_channels(src)).items()):
        judge(f"hbm_{s:02d}_pc{pc}", st, members)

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
    if use_go_file and e_off is None and gof.is_file():
        e_off, src_off = int(json.loads(gof.read_text())["e_minus_w"]), str(gof)
    m = Model(roles, lane, cut, sin, sout, e_off or 0)
    why = "OT_SVC_GDX in the as-built defines" if "OT_SVC_GDX" in src.defines else "no OT_SVC_GDX in the as-built defines"
    if start is not None:
        why = f"--start-offsets given ({why})"
    start = "OT_SVC_GDX" in src.defines if start is None else start
    offs = m.solve_start(across=e_off is not None) if start else None
    nodes = m.nodes()
    errors, undet = [], []
    if offs and max(offs.values()) > START_MAX:
        errors.append(dict(code="SVC_START_RANGE", why=f"a start offset above {START_MAX} cycles is needed: "
                           + ", ".join(f"{s:02d}={v}" for s, v in sorted(offs.items()) if v > START_MAX)))
    for n in nodes:
        if n["cross"] and e_off is None:
            need(n["a_halves"] and set(n["a_halves"]) != set(n["b_halves"]), "root node halves")
            sign = 1 if "E" in n["a_halves"] else -1
            n["status"] = "UNDETERMINED"
            n["required_e_minus_w"] = -sign * n["diff"]
            undet.append(dict(code=ROOT, sid=n["sid"], required_e_minus_w=n["required_e_minus_w"],
                              missing="cs(rsv_11) - cs(rsv_05): GO emission time of u_s_4S (E q pin) relative to u_s_3S (W q pin); "
                                      "not in the bind (give --go-offset or svc_go_arrival.json)"))
        elif n["diff"]:
            n["status"] = "MISMATCH"
            errors.append(dict(code="SVC_ARRIVAL_MISMATCH", sid=n["sid"], a=n["a"], b=n["b"], diff=n["diff"],
                               a_terms=n["a_terms"], b_terms=n["b_terms"]))
        else:
            n["status"] = "ALIGNED"
    if len({u["required_e_minus_w"] for u in undet}) > 1:      # no single GO offset can align them: a real mismatch
        errors.append(dict(code="SVC_ARRIVAL_MISMATCH", sid=undet[0]["sid"], a=None, b=None, diff=None,
                           required_e_minus_w=[u["required_e_minus_w"] for u in undet]))
    errors += [dict(code="SVC_TORN_WORD", **t) for t in torn]
    zero = {s: 0 for s in range(16)}
    nominal = roles["hop"] - INTERNAL_HOP
    m0 = Model(roles, lambda k, a, b: nominal, zero, zero, zero, 0)
    verdict = "FAIL" if errors else "UNDETERMINED" if undet else "PASS"
    boot = [f"{BOOT} " + " ".join(f"{s:02d}={v}" for s, v in sorted(offs.items()))] if offs and any(offs.values()) else []
    # no authenticated producer receipt for the E/W GO offset exists: a given offset is a model, never a proof
    return dict(schema="opentallas.die_plan.svc_arrival.v1", verdict=verdict, baseline=baseline, bind=str(bind),
                adoption_ok=not errors and baseline == "bound", conditions=[ROOT] + boot, functional_signoff_ok=False,
                rom_sha256=roles["sha256"],
                tree=str(tree), rom_hop=roles["hop"], rom_files=roles["files"],
                e_minus_w=e_off, e_minus_w_source=src_off,
                misaligned_nodes=sum(n["status"] == "MISMATCH" for n in nodes), torn_words=len(torn),
                errors=errors, undetermined=undet, nodes=nodes, torn=torn, other_unequal_svc_sinks=other, output_registers=registers,
                start_offsets=offs and {f"{s:02d}": v for s, v in sorted(offs.items())}, start_offsets_used=dict(used=bool(start), why=why),
                slices={f"{s:02d}": cores[s] for s in cores},
                lanes={f"{k}_{a:02d}_{b:02d}": lane(k, a, b) for k, a, b in sorted(words)},
                census=census(tree, roles, m, m0))


def report(bind, tree, baseline="bound", e_off=None, use_go_file=True, start=None):
    """run(), with anything that cannot be read or recognised turned into an UNDETERMINED record"""
    try:
        return run(bind, tree, baseline, e_off, use_go_file, start)
    except Exception as e:  # noqa: BLE001 - a crash is "cannot determine", never a pass
        return dict(schema="opentallas.die_plan.svc_arrival.v1", verdict="UNDETERMINED", bind=str(bind), errors=[],
                    adoption_ok=False, conditions=[ROOT], functional_signoff_ok=False,
                    undetermined=[dict(code="SVC_ARRIVAL_CANNOT_DETERMINE", reason=f"{type(e).__name__}: {e}")])


def groups_sha256(bind_dir):
    return hashlib.sha256((Path(bind_dir) / "bus_groups.json").read_bytes()).hexdigest()   # not hashlib.file_digest: absent on python 3.10


OVERRIDE_ENV = "OT_ALLOW_TORN_WORDS"       # = bind.py --allow-torn-words (the repo's other binds: --allow-* flags, OT_* env)


def allow_from_env(env=None):
    """the word list file named by the environment, None without one"""
    return (os.environ if env is None else env).get(OVERRIDE_ENV) or None


class WordListError(ValueError):
    """--allow-torn-words without a usable list of exact words: nothing is allowed"""


def torn_word_list(allow):
    """(entries, sha256) of the approved list, (empty, None) without the option.  One entry per line, first column: the word as the check
    prints it (dn_09_08) or `sid 1` for a misaligned node; # = comment.  COORD 12-25: only the words of the list pass, a 25th stops."""
    if not allow:
        return frozenset(), None
    if allow is True or str(allow) in ("1", "true", "yes"):
        raise WordListError("a list file is required (one exact word per line)")
    try:
        data = Path(allow).read_bytes()
        rows = [ln.split("\t")[0].strip() for ln in data.decode().splitlines()]
    except (OSError, UnicodeDecodeError) as exc:
        raise WordListError(f"list {allow}: {type(exc).__name__}: {exc}") from exc
    entries = [x for x in rows if x and not x.startswith("#")]
    bad = [x for x in entries if not re.fullmatch(r"\w+|sid \d+", x)]
    if bad or not entries:
        raise WordListError(f"list {allow}: " + (f"not an exact word: {bad[:3]}" if bad else "no word in it"))
    return frozenset(entries), hashlib.sha256(data).hexdigest()


def _sid(n):
    try:
        return f"sid {int(n.get('sid'))}"
    except (TypeError, ValueError):
        return "sid ?"


def split_allowed(torn, nodes, entries):
    """(allowed torn, allowed nodes, other torn, other nodes)"""
    return ([t for t in torn if str(t["word"]) in entries], [n for n in nodes if _sid(n) in entries],
            [t for t in torn if str(t["word"]) not in entries], [n for n in nodes if _sid(n) not in entries])


def stop_findings(rep):
    """(torn words, misaligned nodes) of a report: the findings that STOP the bind.  Torn = bits of ONE svc word with different
    stage counts (rep['torn'], code SVC_TORN_WORD).  Misaligned = a node whose two operands arrive in different cycles
    (rep['nodes'] status MISMATCH) or the no-single-GO-offset mismatch (code SVC_ARRIVAL_MISMATCH).  Same definitions as run()."""
    torn = list(rep.get("torn") or [])
    nodes = [n for n in rep.get("nodes") or [] if n.get("status") == "MISMATCH"]
    nodes += [e for e in rep.get("errors") or [] if e.get("code") == "SVC_ARRIVAL_MISMATCH" and e.get("a") is None]   # per-node errors repeat the MISMATCH nodes
    nodes += [e for e in rep.get("errors") or [] if e.get("code") == "SVC_START_RANGE"]     # the boot CFG frame cannot carry the offset
    return torn, nodes


def stop_lines(torn, nodes):
    out = [f"SVC_TORN_WORD {t['word']}: stage counts {t['stages']}" for t in torn]
    for n in nodes:
        if n.get("code") == "SVC_START_RANGE":
            out.append(f"{n['code']} {n['why']}")
            continue
        out.append(f"SVC_MISALIGNED_NODE sid {n.get('sid')} a {n.get('a')} b {n.get('b')} diff {n.get('diff')}"
                   + (f" required_e_minus_w {n['required_e_minus_w']}" if n.get("required_e_minus_w") else ""))
    return out


TRIAL_ENV = "OT_BIND_TRIAL"                # = bind.py --trial: a DO_NOT_COUNT bind
TRIAL_MARKER = "DO_NOT_COUNT_TORN_WORDS.json"
ELAB_MARKER = "DO_NOT_COUNT_OLD_ELABORATION.json"  # = elab_fresh.MARKER
PADS_MARKER = "DO_NOT_COUNT_STALE_PADS.json"       # = pad_table_check.MARKER; spelled out, this file also travels alone (publish_apply.py)
VPORT_MARKER = "DO_NOT_COUNT_VPORT_LIMITS.json"         # vport_limits.bind_check: a trial beyond a V port's compiled limits
GATE_ENV = "OT_PLAN_GATE_PRE"
GATE_WARN_MARKER = "DO_NOT_COUNT_PLAN_GATE_WARN.json"   # GATE-WARN 12-25 (COORD): the plan gate of this bind only warned


def trial_from_env(env=None):
    return (os.environ if env is None else env).get(TRIAL_ENV) == "1"


def gate_warn_line(plan_sha):
    return f"PLAN-GATE-WARN {GATE_ENV}=warn: the plan gate of die plan {plan_sha} only warned, its findings stopped nothing; never export"


def note_gate_mode(out, plan, cmd, mode):
    """GATE-WARN 12-25 (COORD): a bind or elab with OT_PLAN_GATE_PRE=warn marks OUT, so that every kit made from it is marked, whoever starts the kit and with
    whatever environment.  Only a bind whose gate refuses again takes the marker away; `off` and a new elab leave it."""
    marker = Path(out) / GATE_WARN_MARKER
    if mode == "warn":
        sha = hashlib.sha256(Path(plan).read_bytes()).hexdigest()
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.write_text(json.dumps(dict(do_not_count=True, flag=f"{GATE_ENV}=warn", plan_sha256=sha, findings=[gate_warn_line(sha)]), indent=1) + "\n")
    elif mode != "off" and cmd in ("bind", "all"):
        marker.unlink(missing_ok=True)


def bind_do_not_count(out):
    """the markers a bind left in OUT (trial / torn-word override, svc zero-cycle options, plan gate on warn) as one dict, {} without one; an unreadable marker
    still counts as one"""
    got = []
    for name in (TRIAL_MARKER, OPTIONS_MARKER, CORE_REGS_MARKER, PADS_MARKER, VPORT_MARKER, ELAB_MARKER, GATE_WARN_MARKER):
        p = Path(out) / name
        if not p.is_file():
            continue
        try:
            d = json.loads(p.read_text())
            got.append(d if isinstance(d, dict) and d else dict(findings=[f"{name}: marker without content"]))
        except (OSError, ValueError) as exc:
            got.append(dict(findings=[f"{name}: unreadable marker: {exc}"]))
    if not got:
        return {}
    return dict(got[0], do_not_count=True, flag=", ".join(str(d.get("flag")) for d in got),
                findings=[x for d in got for x in d.get("findings") or ["marker without findings"]])


# SVC-OPTIONS 12-25 (SVC-RTL): registers moved without a cycle or a port changing; released per type, all four or none, and never counted until
# the bench has run with the same mix of types
ZERO_CYCLE_OPTIONS = ("OT_SVC_PBUF_RAQ", "OT_S81_SVC_PBUF_RDREG", "OT_SVC_RS_ROLE_STATIC", "OT_SVC_PVQ_MACRO")
OPTIONS_MARKER = "DO_NOT_COUNT_SVC_OPTIONS.json"


def zero_cycle_options(defines, type_defines, out, scoped):
    """-> stop lines of the four options; writes / removes OPTIONS_MARKER in OUT.  defines = the manifest's die-wide defines,
    type_defines = {type: its plan row's verilog_defines} (the kit reads those even where the bind does not)."""
    marker = Path(out) / OPTIONS_MARKER
    marker.unlink(missing_ok=True)
    wide = {str(d).removeprefix("-D").split("=", 1)[0].strip() for d in defines or ()}
    stop, on = [], []
    for where, extra in [("the as-built manifest", ()), *((f"type {t}", v) for t, v in sorted((type_defines or {}).items()))]:
        own = {str(d).split("=", 1)[0].strip() for d in extra or ()}
        if extra and not own & set(ZERO_CYCLE_OPTIONS):
            continue                                       # a type row without an option adds nothing to the manifest's own line
        have = [o for o in ZERO_CYCLE_OPTIONS if o in wide | own]
        if not have or (where != "the as-built manifest" and not own):
            continue
        missing = [o for o in ZERO_CYCLE_OPTIONS if o not in have]
        if missing:
            stop.append(f"SVC_OPTIONS_INCOMPLETE {where}: {', '.join(have)} without {', '.join(missing)} (all four or none)")
        else:
            on.append(where)
    if "the as-built manifest" in on and not scoped:
        stop.append("SVC_OPTIONS_DIE_WIDE the as-built manifest switches the four options on in all 16 slices: not allowed in a full die bind")
    if on:
        marker.write_text(json.dumps(dict(do_not_count=True, flag="svc zero-cycle options", findings=[
            f"SVC_OPTIONS {w}: zero-cycle options, gating bench with this mix of types not run" for w in on]), indent=1) + "\n")
    return stop


# SVC-CORE-REGS 12-25 (SVC-RTL): a merge core hardened with pin registers answers later than the source the slice is written against.  Valid and
# data of a P.V word pass through the core, its beat number does not: the slice must be built with OT_SVC_MERGE_PR = those cycles, or beats that
# follow each other closer than that carry a later beat's number, and no fault bit tells.  LEF sha256 (first 8) -> cycles more than the source,
# read in the netlist of that view; a view that is not here stops, it never counts as 0.
MERGE_CORE = "ot_s81_svc_merge_h4"
MERGE_VIEWS = {"45369d92": 2}
MERGE_DEFINE, PVQ_DEFINE = "OT_SVC_MERGE_PR", "OT_SVC_PVQ_WR"
CORE_REGS_MARKER = "DO_NOT_COUNT_SVC_CORE_REGS.json"


def define_value(name, *lists):
    """value of a define for one type: the last list that names it decides (type row after manifest); "0" = not defined, "" = defined without one"""
    got = "0"
    for ls in lists:
        for d in ls or ():
            k, _, v = str(d).removeprefix("-D").removeprefix("+define+").strip().partition("=")
            if k.strip() == name:
                got = v.strip()
    return got


def core_regs(raw, defines, base, out, scoped=False, types=None, trial=False):
    """-> stop lines; with trial none, but CORE_REGS_MARKER in OUT (a DO_NOT_COUNT bind).  raw = the plan, defines = the as-built manifest's,
    types = the types a scoped bind emits (None = all): the merge rule is judged on those, the P.V store delay always over all slices."""
    marker = Path(out) / CORE_REGS_MARKER
    marker.unlink(missing_ok=True)
    bad, wr = [], {}
    for t, d in sorted((raw.get("partition_types") or {}).items()):
        lefs = sorted({str(c.get("lef") or "") for c in d.get("hard_cores") or [] if c.get("module") == MERGE_CORE})
        if not lefs:
            continue
        own = d.get("verilog_defines")
        wr.setdefault(define_value(PVQ_DEFINE, defines, own), []).append(t)
        if scoped and types is not None and t not in types:
            continue
        have = define_value(MERGE_DEFINE, defines, own)
        for lef in lefs:
            try:
                sha = hashlib.sha256((Path(base) / lef).read_bytes()).hexdigest()[:8] if lef else "none"
            except OSError:
                sha = "unreadable"
            want = MERGE_VIEWS.get(sha)
            if want is None:
                bad.append(f"SVC_MERGE_VIEW_UNKNOWN type {t}: {MERGE_CORE} view {sha} ({lef or 'no lef'}) is not in MERGE_VIEWS: read its netlist, "
                           "do not assume 0 cycles")
            elif have != str(want):
                bad.append(f"SVC_MERGE_PR type {t}: its {MERGE_CORE} view {sha} has {want} more register cycles than the source, {MERGE_DEFINE} is "
                           f"{have or 'without a value'}: beat numbers of close P.V words would be wrong without a fault")
    if len(wr) > 1:
        bad.append(f"SVC_PVQ_WR_MIXED {PVQ_DEFINE} differs between the service slices, one drain date cannot fit: "
                   + "; ".join(f"{v or 'no value'}: {', '.join(ts)}" for v, ts in sorted(wr.items())))
    if bad and trial:
        marker.write_text(json.dumps(dict(do_not_count=True, flag="svc core registers", findings=bad), indent=1) + "\n")
        return []
    return bad


def word_slices(word):
    """slice numbers a torn word belongs to: dn_09_08 -> {9, 8}, seam_in_11 -> {11}"""
    return {int(x) for x in re.findall(r"_(\d\d)(?!\d)", str(word))}


def bound_slices(path_types, emitted):
    """svc slices (u_rsv_NN) that own a cell of an emitted type; path_types = bind._path_types().
    None (= every torn word stops) when an svc type is emitted and no slice is recognised: a renamed cell must not disarm the stop"""
    emitted = set(emitted)
    got = {int(n) for path, tys in path_types.items() if emitted & set(tys) for n in re.findall(r"\bu_rsv_(\d\d)\b", str(path))}
    # STREET-SLICES 12-26 (COORD): a street station type named after svc units (street_stn__svc_14__svc_15) owns no slice cell.  It answers
    # for the words of the units its name gives; it is not an svc type whose cells were lost (that stopped its bind on EVERY torn word).
    named = {t: {int(n) for n in re.findall(r"(?<![A-Za-z0-9])svc_(\d+)", str(t))} for t in emitted if str(t).startswith("street_")}
    if not got and any(is_svc(t) and not named.get(t) for t in emitted):
        return None
    return got.union(*named.values())


def owns_slices(slices):
    """a scoped bind answers for svc slices: a non-empty set, or None (= an svc type is emitted and no slice was recognised)"""
    return slices is None or bool(slices)


def trial_override(findings, torn_words):
    return dict(flag="--trial", env=TRIAL_ENV, torn_words=torn_words, misaligned_nodes=0, findings=findings)


def list_override(allow, sha, torn, nodes, stale):
    return dict(flag="--allow-torn-words", env=OVERRIDE_ENV, torn_words=len(torn), misaligned_nodes=len(nodes), findings=stop_lines(torn, nodes),
                list=str(allow), list_sha256=sha, listed_not_found=stale)


def write_marker(out, plan_sha256, override):
    (Path(out) / TRIAL_MARKER).write_text(json.dumps(dict(do_not_count=True, plan_sha256=plan_sha256, **override), indent=1) + "\n")


def bind_check(out, tree, plan_sha256, allow=None, scoped=False, slices=None, trial=None):
    """Check the exact plan being read by the native bind.  Torn words / misaligned nodes STOP the bind (default) unless
    each is on the list `allow` (bind.py --allow-torn-words FILE, or env OT_ALLOW_TORN_WORDS=FILE).  Returns the summary for bind_report plus
    'stop' (list of finding lines, [] = none) and 'override' (None, or the recorded override); bind.py enforces it.
    The full record bind_svc_arrival.json carries the same 'override' and 'stop' fields.
    TORN-WORD-SCOPED 12-25: a scoped bind stops too when a torn word belongs to one of its own slices (`slices`; None = not known =
    every torn word), because the parts of the word arrive in different cycles on the plan's lanes whatever else is bound.  Only a bind
    marked as a trial (bind.py --trial / OT_BIND_TRIAL=1) or the torn-word override passes, and its OUT gets TRIAL_MARKER."""
    allow = allow_from_env() if allow is None else allow
    trial = trial_from_env() if trial is None else bool(trial)
    list_error, entries, list_sha = [], frozenset(), None
    try:
        entries, list_sha = torn_word_list(allow)
    except WordListError as exc:
        list_error = [f"SVC_TORN_WORD_LIST {exc}"]
    marker = Path(out) / TRIAL_MARKER
    marker.unlink(missing_ok=True)
    rep = report(out, tree, e_off=None, use_go_file=False)
    rep["bound_identity"] = {"plan_sha256": plan_sha256, "bus_groups_sha256": groups_sha256(out)}
    torn, nodes = stop_findings(rep)
    lines = stop_lines(torn, nodes)
    found = {str(t["word"]) for t in torn} | {_sid(n) for n in nodes}
    stale = sorted(entries - found)
    override = None
    own = []
    # UNDETERMINED is never silent: 'reason' entries = the check could not read / recognise its input (stops a full bind);
    # the root GO offset (sid 9, no authenticated producer receipt) is a named, non-stopping reason.
    undet = rep.get("undetermined") or []
    rep["undetermined_reasons"] = [u.get("reason") or f"root GO offset unproven: sid {u.get('sid')} needs e_minus_w {u.get('required_e_minus_w')}"
                                   for u in undet]
    cannot = [f"SVC_ARRIVAL_UNDETERMINED {u['reason']}" for u in undet if u.get("reason")]
    if scoped and not owns_slices(slices):      # a scoped bind that emits no svc slice: "cannot tell" is recorded, not its own fault
        cannot = []
    if scoped:        # scoped unit bind (OT_BIND_ONLY_TYPES / --types): torn words of its own slices stop; every finding is an OPEN DIE OBLIGATION
        # a seam (core <-> att half) is NOT judged here: it carries the P.V output word beside the exchange words, and that word may be padded on
        # its own (SVC-RTL 12-25; the word class seam_pv_NN comes with #1222), so unequal seam lanes alone are no proof of a torn word
        own = [t for t in torn if not str(t["word"]).startswith("seam_") and (slices is None or word_slices(t["word"]) & set(slices))]
        if trial and (own or cannot):                  # whatever the flag lets through marks the bind, "cannot tell" too
            override = trial_override(stop_lines(own, []) + cannot, len(own))
            own = []
            cannot = []
        elif own and entries:                          # the list opens its exact words only: not "cannot tell", not another word
            listed, _, own, _ = split_allowed(own, [], entries)
            if listed:
                override = list_override(allow, list_sha, listed, [], stale)
        rep["open_die_obligation"] = dict(torn_words=len(torn), misaligned_nodes=len(nodes), findings=lines) if lines else None
    elif lines and entries:
        lt, ln_, torn_left, nodes_left = split_allowed(torn, nodes, entries)
        lines = stop_lines(torn_left, nodes_left)
        if lt or ln_:
            override = list_override(allow, list_sha, lt, ln_, stale)
    rep["override"] = override
    rep["torn_word_list"] = dict(path=str(allow), sha256=list_sha, entries=len(entries), not_found=stale, error=list_error) if allow else None
    rep["stop"] = (stop_lines(own, []) if scoped else lines) + cannot + list_error      # the list opens torn words / nodes only
    if override:
        write_marker(out, plan_sha256, override)
    path = Path(out) / "bind_svc_arrival.json"
    path.unlink(missing_ok=True)
    path.write_text(json.dumps(rep, indent=1) + "\n")
    res = {k: rep.get(k) for k in ("verdict", "adoption_ok", "conditions", "misaligned_nodes", "torn_words")}
    for k in ("start_offsets_used", "start_offsets"):
        if rep.get(k):
            res[k] = rep[k]
    if rep.get("output_registers"):
        res["output_registers"] = rep["output_registers"]
    res.update(override=override, stop=rep["stop"], torn_word_list=rep["torn_word_list"], open_die_obligation=rep.get("open_die_obligation"),
               undetermined_reasons=rep["undetermined_reasons"])
    return res


def bind_decision(out, tree, plan_sha256, allow=None, scoped=False, slices=None, trial=None):
    """What bind.py does with the check (one place, testable): {'summary': for bind_report['svc_arrival'], 'logs': lines to print,
    'stop': lines that become bind errors + rc 1}.
    full bind: torn words / misaligned nodes / cannot-determine / a raised check STOP (override: torn words / nodes only);
    scoped bind: a torn word of one of its own slices STOPS (not with --trial / the override: then loud + TRIAL_MARKER in OUT); every
    other finding is recorded as summary['open_die_obligation'], rc unchanged.  Loud log lines in both modes."""
    try:
        res = bind_check(out, tree, plan_sha256, allow=allow, scoped=scoped, slices=slices, trial=trial)
    except Exception as exc:  # noqa: BLE001
        passed = trial_from_env() if trial is None else bool(trial)       # a word list says nothing about a check that did not run
        dec = raised_decision(exc, scoped, stop=owns_slices(slices) and not passed)
        if scoped and passed and owns_slices(slices):
            ov = trial_override([f"SVC_ARRIVAL_CHECK_RAISED {type(exc).__name__}: {exc}"[:300]], 0)
            write_marker(out, plan_sha256, ov)
            dec["summary"]["override"] = ov
            dec["logs"].append(f"bind: DO_NOT_COUNT: {TRIAL_MARKER} written ({ov['flag']}): the arrival check did not run")
        return dec
    logs = [f"bind: SVC-ARRIVAL UNDETERMINED: {r}" for r in res["undetermined_reasons"]]
    wl = res.get("torn_word_list")
    if wl:
        logs.append(f"bind: TORN WORD LIST {wl['path']} sha256 {wl['sha256']} entries {wl['entries']}")
        logs += [f"bind: TORN WORD LIST: {x} is listed and not torn in this bind (take it off the list)" for x in wl["not_found"]]
    if res.get("override"):
        ov = res["override"]
        logs.append(f"bind: OVERRIDE torn words allowed: {ov['torn_words']} words, {ov['misaligned_nodes']} nodes")
        logs.append(f"bind: DO_NOT_COUNT: {TRIAL_MARKER} written ({ov['flag']})")
        logs += [f"bind: DO_NOT_COUNT {x}" for x in ov["findings"]]
    ob = res.get("open_die_obligation")
    if ob:
        logs.append(f"bind: SVC-ARRIVAL OPEN DIE OBLIGATION (scoped bind): {ob['torn_words']} words, {ob['misaligned_nodes']} nodes")
        logs += [f"bind: SVC-ARRIVAL SEAM NOT JUDGED (a tear here did not stop this bind): {x}" for x in ob.get("findings") or []
                 if x.startswith("SVC_TORN_WORD seam_")]      # COORD 12-25: listed by name until #1222 judges the P.V word apart
    return dict(summary=res, logs=logs, stop=list(res["stop"]))


def raised_decision(exc, scoped, stop=False):
    msg = f"{type(exc).__name__}: {exc}"[:300]
    return dict(summary=dict(verdict="UNDETERMINED", error=msg, scoped=scoped),
                logs=[f"bind: SVC-ARRIVAL CHECK RAISED: {msg}"],
                stop=[] if scoped and not stop else [f"SVC_ARRIVAL_CHECK_RAISED {msg}"])


def enforce(res):
    """SystemExit naming the words / nodes with their counts when bind_check() found torn words / misaligned nodes and no override."""
    if res.get("stop"):
        raise SystemExit("svc_arrival_check: STOP torn words / misaligned nodes (override: --allow-torn-words FILE or "
                         f"{OVERRIDE_ENV}=FILE, a list of exact words):\n  " + "\n  ".join(res["stop"]))


def is_svc(name):
    return bool(re.search(r"(^|[:_. ])svc(_|\b)", str(name)))


def svc_touched(braw, raw, types=()):
    """svc types / svc lanes a plan change touches: changed partition_types, types named by changed lane / port /
    partition rows (gate_scope.plan_closure), changed lanes / latency tables with an svc name, and an explicit type list
    made only of svc types.  Neighbours of touched types, and svc types listed beside others, do not count."""
    import gate_scope as GS
    names = set()
    asked = [str(t) for t in types or () if t]
    if asked and all(is_svc(t) for t in asked):               # a gate asked only for svc types: their own readiness
        names |= set(asked)
    bt, nt = braw.get("partition_types") or {}, raw.get("partition_types") or {}
    names |= {t for t in set(bt) | set(nt) if bt.get(t) != nt.get(t)}
    touched, why = GS.plan_closure(braw, raw)
    names |= set(touched)
    names |= {w for w in why if w.startswith("global value ") and not w.startswith("global value latency.") and is_svc(w)}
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
    la, lb = braw.get("latency") or {}, raw.get("latency") or {}
    names |= {f"latency.table:{k}" for k in set(la) | set(lb) if k != "lanes" and is_svc(k) and la.get(k) != lb.get(k)}
    return sorted(n for n in names if is_svc(n))


def gate_record(bind_dir, plan_sha256=None):
    """(adoption admissible, why) only for the row's exact bound plan and landing data.  Fails closed.  ROOT_GO_UNPROVEN
    does not refuse adoption (see the module text); a mismatch, a torn word or cannot-determine does."""
    try:
        r = json.loads((Path(bind_dir) / "bind_svc_arrival.json").read_text())
        v, ok, cond = r["verdict"], r["adoption_ok"] is True, r["conditions"]
        if plan_sha256 is not None:
            identity = {"plan_sha256": plan_sha256, "bus_groups_sha256": groups_sha256(bind_dir)}
            if r.get("bound_identity") != identity:
                return False, "stale SVC arrival record for the plan or bound landing table"
    except (OSError, ValueError, KeyError, TypeError) as e:
        return False, f"no readable SVC arrival record ({type(e).__name__})"
    why = f"{v}: misaligned nodes {r.get('misaligned_nodes')}, torn words {r.get('torn_words')}; {', '.join(cond)}"
    cannot = [u.get("reason") for u in r.get("undetermined") or [] if u.get("reason")]
    return ok, why + (f"; cannot determine: {cannot[0]}" if cannot else "")


def gate_decision(braw, raw, types, bind_dir, plan_sha256):
    """row_gate: (ROW-READY record, refusal text or None).  bind_dir None = the gate has no bind."""
    hit = svc_touched(braw, raw, types)
    ok, why = gate_record(bind_dir, plan_sha256) if bind_dir else (False, "no bind")
    rec = dict(touched=hit[:40], ok=ok, why=why, blocking=bool(hit), conditions=[ROOT], functional_signoff_ok=False)
    msg = f"SVC_ARRIVAL (svc-touching row: {', '.join(hit[:3])}): {why}"[:900] if hit and not ok else None
    if msg and os.environ.get("OT_LATENCY_STRICT") != "1":           # OWNER 12-06: arrival checks are advisory (OT_LATENCY_STRICT=1 refuses)
        rec["advisory"] = msg
        return rec, None
    return rec, msg


def event_check(bind_dir, tree, base_plan, plan):
    """publish apply: is the switch base_plan -> plan, built on bind_dir, admissible?  Computed fresh from the bind."""
    pb = Path(plan).read_bytes()
    touched = svc_touched(json.loads(Path(base_plan).read_text()), json.loads(pb))
    rep = report(bind_dir, tree, use_go_file=False)
    why = (f"{rep['verdict']}: misaligned nodes {rep.get('misaligned_nodes')}, torn words {rep.get('torn_words')}"
           + "".join(f"; cannot determine: {u['reason']}" for u in rep.get("undetermined", []) if u.get("reason")))
    ok = rep.get("adoption_ok") is True
    try:
        built = json.loads((Path(bind_dir) / "provenance_bind.json").read_text())["provenance"]["plan_sha256"]
        if built != hashlib.sha256(pb).hexdigest():
            ok, why = False, f"bind {bind_dir} was built from another plan ({str(built)[:12]}); " + why
    except (OSError, ValueError, KeyError, TypeError) as e:
        ok, why = False, f"bind {bind_dir} has no readable plan provenance ({type(e).__name__}); " + why
    adv = os.environ.get("OT_LATENCY_STRICT") != "1" and bool(touched) and not ok and ("misaligned" in why or "torn" in why or "cannot determine" in why) \
        and "another plan" not in why and "no readable plan provenance" not in why         # arrival findings advisory; identity / provenance stay blocking
    return dict(touched=touched[:40], blocking=bool(touched) and not adv, ok=ok, admit=ok or not touched or adv, why=why, advisory=adv,
                conditions=rep.get("conditions"))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("bind_dir")
    ap.add_argument("--tree", required=True)
    ap.add_argument("--baseline", choices=("bound", "asbuilt"), default="bound")
    ap.add_argument("--go-offset", type=int, help="cs(rsv_11) - cs(rsv_05) in cycles")
    ap.add_argument("--start-offsets", action="store_true",
                    help="judge as if the bind had -DOT_SVC_GDX (default: only when it defines it): derive the slices' start offsets")
    ap.add_argument("--json")
    ap.add_argument("--tsv")
    ap.add_argument("--event-base", help="the live plan the switch replaces")
    ap.add_argument("--event-plan", help="the candidate plan")
    ap.add_argument("--allow-torn-words", metavar="FILE",
                    help=f"standalone: exit 0 instead of 1 when every torn word / misaligned node is on this list (also env {OVERRIDE_ENV}=FILE); recorded in --json")
    a = ap.parse_args(argv)
    if a.event_base or a.event_plan:
        r = event_check(a.bind_dir, a.tree, a.event_base, a.event_plan)
        print("SVC_APPLY " + json.dumps(r))
        return 0 if r["admit"] else 1
    rep = report(a.bind_dir, a.tree, a.baseline, a.go_offset, start=a.start_offsets or None)
    torn, nodes = stop_findings(rep)
    lst = a.allow_torn_words or allow_from_env()
    try:
        entries, list_sha = torn_word_list(lst)
    except WordListError as exc:
        print(f"svc_arrival_check: SVC_TORN_WORD_LIST {exc}")
        return 1
    _, _, torn_left, nodes_left = split_allowed(torn, nodes, entries)
    allowed = bool(torn or nodes) and not torn_left and not nodes_left
    stale = sorted(entries - {str(t["word"]) for t in torn} - {_sid(n) for n in nodes})
    rep["override"] = list_override(lst, list_sha, torn, nodes, stale) if allowed else None
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    if a.tsv:
        rows = ["sid\ta\tb\tdiff\tstatus\ta_path\tb_path"]
        rows += [f"{n['sid']:02d}\t{n['a']}\t{n['b']}\t{n['diff']}\t{n['status']}\t{' | '.join(n['a_terms'])}\t{' | '.join(n['b_terms'])}"
                 for n in rep.get("nodes", [])]
        Path(a.tsv).write_text("\n".join(rows) + "\n")
    print(f"svc_arrival_check: {rep['verdict']} baseline={a.baseline} misaligned_nodes={rep.get('misaligned_nodes')} "
          f"torn_words={rep.get('torn_words')}")
    print("   conditions:", ", ".join(rep.get("conditions", [])), "(blocks svc functional sign-off / count only)")
    if rep.get("start_offsets_used"):
        used = rep["start_offsets_used"]
        print(f"   start offsets {'COUNTED' if used['used'] else 'NOT counted'}: {used['why']}")
    if rep.get("start_offsets"):
        print("   the boot frame must load:", " ".join(f"{s}={v}" for s, v in rep["start_offsets"].items()), "(cycles; not compared with the frame)")
    for r in rep.get("output_registers", []):
        print(f"   output register {r['define']}: {r['bits']} bits of {r['word']} +1 cycle ({r['evidence']})")
    for u in rep.get("undetermined", []):
        print("  ", u["code"], u.get("reason") or f"sid {u['sid']} needs e_minus_w {u['required_e_minus_w']}")
    for e in rep.get("errors", []):
        print("  ", e["code"], f"sid {e['sid']:02d} a {e['a']} b {e['b']} diff {e['diff']}" if "sid" in e else e["why"] if "why" in e else f"{e['word']} {e['stages']}")
    if allowed:
        print(f"OVERRIDE torn words allowed: {len(torn)} words, {len(nodes)} nodes")
        return 0
    return {"PASS": 0, "FAIL": 1}.get(rep["verdict"], 2)


if __name__ == "__main__":
    sys.exit(main())
