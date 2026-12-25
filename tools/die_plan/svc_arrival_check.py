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
Checked for the P.V return tree: equal added delay of all owners of a half (SVC_PV_UNEQUAL).  The SO gather words leave the same slices without passing the
padded P.V output, so each slice is dated by its own stretches (record field so_paths): they must add up to the slice's P.V drift
(SVC_SO_PATH; the hardware does not report a gather word one cycle off).  Not checked here: the rs_pvslot* windows themselves, the compiler dates, equal latency inside the attention
engines of the two cores, and added stages inside the dn / sx paths of a core (INTERNAL_HOP and FX are constants).

With -DOT_SVC_GDX every slice has a start offset (0..127 cycles, loaded by the boot CFG frame).  The check then derives the
smallest offsets that make all nodes meet (start_offsets) and judges the nodes, the P.V return and the SO dates with them;
pv_pad = the cycles each slice's P.V drain must start later to level its half (0..127): with -DOT_SVC_GDX the slice loads them from
the same frame, so the return is judged with them; without it they are stages to add, and the unequal half stops.  While the E - W GO offset is not given, the
offsets hold inside each half only.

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

if not Path(__file__).with_name("svc_cycles.py").is_file():      # publish_apply sends both files into one folder; in the repository it lies with the compiler
    sys.path.append(str(Path(__file__).resolve().parents[1] / "s81_dv/layer_prog"))
import svc_cycles  # noqa: E402  (per-slice stretches of the SO dates: one derivation for the bind and the compiler)

INTERNAL_HOP, FX = 5, 5
ROOT = "ROOT_GO_UNPROVEN"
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
    else:                                                 # no OT_SVC_ALLQ: the per-stage owners, index {st, sid}
        pvs = {int(i) & 15: int(v) for i, v in re.findall(r"6'd(\d+):\s*rs_pvslot = 8'd(\d+)", rst)}
    need(any(s < 8 for s in pvs) and any(s >= 8 for s in pvs), "rs role ROM: no P.V drain slots for both halves")
    files = [str(rsf), str(sxf)]
    return dict(rs=rs, sx=sx, hop=hop, pvs=pvs, files=files,
                sha256={f: hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in files})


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
    """(words, seams, other): words[(kind,a,b)] = {(asbuilt, landed): bits}; seams[(s,'in'|'out'|'pv')] likewise"""
    cells, seams, other, mem = {}, {}, [], {}      # mem: the same words -> [(sink part, source part, member)], for route_slices
    # the att half's P.V output word (pv_ov + pv_od) is its own seam class 'pv'
    pvsrc = pv_out_sources(bg)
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
                if way == "out" and m["source"] in pvsrc:
                    way = "pv"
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


HBM_PORTS = {"r_data": 256, "r_tag": 17, "r_beat": 4, "rv": 1}      # one read beat; rk (credit) and wd (write done) are pulses of their own


def hbm_returns(bg):
    """{(slice, pseudo channel): ({(asbuilt, landed): bits}, members)}: the read beat controller -> slice, which the slice takes
    on one edge (dsfd_svc_pc: rv qualifies r_data, r_tag and r_beat)"""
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


def pv_out_sources(bg):
    """Source cells of the att half's P.V output word: pv_od[512:0] = the driver of u_den_stamp.pv_d (cell $n of the att half's
    port gates), pv_ov = the 1-bit cell $n-1 (dsdv_svc_att lists pv_ov directly before pv_od).  run() needs 514 bits per cut slice."""
    out, one = set(), set()
    for g in bg["landing"]:
        for m in g["members"]:
            if ".u_att." not in m["source"]:
                continue
            if re.fullmatch(r"u_rsv_\d\d(\.u)*\.u_den_stamp", g["sink"]) and m["sink_port"] == "pv_d":
                out.add(m["source"])
            elif nbits(m["sink_bits"]) == 1:
                one.add(m["source"])
    for src in list(out):
        cm = re.fullmatch(r"(.*\.u_att\.\$)(\d+)(\.Y)", src)
        v = cm and f"{cm.group(1)}{int(cm.group(2)) - 1}{cm.group(3)}"
        if v in one:
            out.add(v)
    return out


def nbits_of(stages):
    return sum(stages.values())


# ------------------------------------------------------------------ arrival
class Model:
    def __init__(self, roles, lane, cut, sin, sout, e_off=0, spv=None, start=None):
        self.rs, self.sx, self.lane, self.cut, self.sin, self.sout = roles["rs"], roles["sx"], lane, cut, sin, sout
        self.spv = sout if spv is None else spv          # att -> rs seam of the P.V output word alone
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
        t = self.share(s)[0] + pvs + self.cut[s] + self.spv[s]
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
             cite=cite(tree, r + "dsdv_svc_att.sv", r"jc == pvo \+ 16'\((pvs|`SVC_ATT_PVS)\)") + ", " + cite(tree, r + "dsdv_svc_rs.sv", r"two words in one cycle"),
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


START_MAX = 127                                          # 7 bits a slice in the boot CFG frame
PAD_MAX = 127                                            # 7 bits a slice in the same frame (dsdv_svc_att pvd_r)


def run(bind, tree, baseline="bound", e_off=None, use_go_file=True, start=None):
    """start: True = the slices have start offsets (default: the bind defines OT_SVC_GDX); the offsets are then derived here
    and reported (start_offsets, pv_pad), and the nodes are judged with them"""
    bind = Path(bind)
    src = Sources(bind, tree)
    roles = load_roles(src)
    types, links = die_slices(src)
    bg = json.loads((bind / "bus_groups.json").read_text())
    words, seams, other, mem = read_lanes(bg, links)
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
    for (s, pc), (st, members) in sorted(hbm_returns(bg).items()):
        judge(f"hbm_{s:02d}_pc{pc}", st, members)

    def lane(kind, a, b):
        need((kind, a, b) in words, f"no {kind} lane {a:02d}->{b:02d}")
        st = words[(kind, a, b)]
        return val(*max(st, key=st.get))            # a torn word is already an E1 error; majority bits for E2

    cores, cut, sin, sout, spv = {}, {}, {}, {}, {}
    for s in range(16):
        core, att, depth = cut_of(src, types[s])
        cores[s] = dict(type=types[s], core=core, att=att, cut_d=depth)
        cut[s] = depth
        for way, d in (("in", sin), ("out", sout), ("pv", spv)):
            st = seams.get((s, way))
            d[s] = val(*max(st, key=st.get)) if st else 0
        if (s, "out") in seams:                       # a cut slice whose P.V word is not found = cannot determine
            need(nbits_of(seams.get((s, "pv"), {})) == 514, f"slice {s:02d}: P.V output word is not 514 bits at the att seam")
        need(((s, "in") in seams) == ((s, "out") in seams), f"slice {s:02d}: one-way att seam in bus_groups")
        cores[s].update(seam_in=sin[s], seam_out=sout[s], seam_pv=spv[s])

    src_off = "--go-offset" if e_off is not None else None
    gof = bind / "svc_go_arrival.json"
    if use_go_file and e_off is None and gof.is_file():
        e_off, src_off = int(json.loads(gof.read_text())["e_minus_w"]), str(gof)
    m = Model(roles, lane, cut, sin, sout, e_off or 0, spv)
    start = "OT_SVC_GDX" in src.defines if start is None else start
    offs = m.solve_start(across=e_off is not None) if start else None
    offsets = offs and {f"{s:02d}": v for s, v in sorted(offs.items())}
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
    pv = {s: m.pv_at_entry(s, v) - m0.pv_at_entry(s, v) for s, v in sorted(roles["pvs"].items())}
    pv_lat, pad = {}, {}
    for half, own in (("W", [s for s in pv if s < 8]), ("E", [s for s in pv if s >= 8])):
        # the return tree merges without arbitration and the compiler books ONE P.V latency: every owner of a half
        # must arrive with the same delay (windows are back to back, and exchange words interleave in them)
        for s in own:                                    # stages to add on the slice's P.V output word to level the half
            pad[s] = max(pv[x] for x in own) - pv[s]
        if offs is not None:                             # -DOT_SVC_GDX: the slice drains its P.V words pad cycles later
            if own and max(pad[s] for s in own) > PAD_MAX:
                errors.append(dict(code="SVC_PV_PAD_RANGE", half=half, why=f"a P.V pad above {PAD_MAX} cycles is needed: "
                                   + ", ".join(f"{s:02d}={pad[s]}" for s in own if pad[s] > PAD_MAX)))
            pv.update({s: pv[s] + pad[s] for s in own})
        if len({pv[s] for s in own}) > 1:
            errors.append(dict(code="SVC_PV_UNEQUAL", half=half, drift={f"{s:02d}": pv[s] for s in own}))
        elif own:
            pv_lat[half] = pv[own[0]]
    # the SO gather dates: per-slice stretches from the same lanes, derived apart from pv_drift (layer_prog/svc_cycles.py, which
    # the compiler reads).  The derivation counts lanes on top of the RTL's own hop, so it holds for the hop ROM of that depth only
    lanes = {f"{k}_{a:02d}_{b:02d}": lane(k, a, b) for k, a, b in sorted(words)}
    slices = {f"{s:02d}": cores[s] for s in cores}
    so_paths = None
    if roles["hop"] == INTERNAL_HOP:
        try:
            so_paths = svc_cycles.paths_of(dict(lanes=lanes, slices=slices, start_offsets=offsets,
                                              pv_pad=offs is not None and {f"{s:02d}": v for s, v in pad.items()}))
            bad = svc_cycles.path_mismatches(so_paths, {f"{s:02d}": v for s, v in pv.items()})
        except (KeyError, ValueError) as e:
            bad = [f"{type(e).__name__}: {e}"]
        errors += [dict(code="SVC_SO_PATH", why=b) for b in bad]
    verdict = "FAIL" if errors else "UNDETERMINED" if undet else "PASS"
    # no authenticated producer receipt for the E/W GO offset exists: a given offset is a model, never a proof
    return dict(schema="opentallas.die_plan.svc_arrival.v1", verdict=verdict, baseline=baseline, bind=str(bind),
                adoption_ok=not errors and baseline == "bound", conditions=[ROOT], functional_signoff_ok=False,
                rom_sha256=roles["sha256"],
                tree=str(tree), rom_hop=roles["hop"], rom_files=roles["files"],
                e_minus_w=e_off, e_minus_w_source=src_off,
                misaligned_nodes=sum(n["status"] == "MISMATCH" for n in nodes), torn_words=len(torn),
                pv_drift={f"{s:02d}": v for s, v in pv.items()}, pv_lat_add=pv_lat,
                start_offsets=offsets,
                pv_pad={f"{s:02d}": v for s, v in sorted(pad.items())},
                errors=errors, undetermined=undet, nodes=nodes, torn=torn, other_unequal_svc_sinks=other,
                slices=slices, lanes=lanes, so_paths=so_paths,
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
    return (os.environ if env is None else env).get(OVERRIDE_ENV) == "1"


def stop_findings(rep):
    """(torn words, misaligned nodes) of a report: the findings that STOP the bind.  Torn = bits of ONE svc word with different
    stage counts (rep['torn'], code SVC_TORN_WORD).  Misaligned = a node whose two operands arrive in different cycles
    (rep['nodes'] status MISMATCH) or the no-single-GO-offset mismatch (code SVC_ARRIVAL_MISMATCH).  Same definitions as run()."""
    torn = list(rep.get("torn") or [])
    nodes = [n for n in rep.get("nodes") or [] if n.get("status") == "MISMATCH"]
    nodes += [e for e in rep.get("errors") or [] if e.get("code") == "SVC_ARRIVAL_MISMATCH" and e.get("a") is None]   # per-node errors repeat the MISMATCH nodes
    nodes += [e for e in rep.get("errors") or [] if e.get("code") == "SVC_PV_UNEQUAL"]      # unequal P.V delay of a half: words collide at a merge
    nodes += [e for e in rep.get("errors") or [] if e.get("code") == "SVC_SO_PATH"]         # a gather word beside its date: silent in hardware
    nodes += [e for e in rep.get("errors") or [] if e.get("code") in ("SVC_START_RANGE", "SVC_PV_PAD_RANGE")]     # the boot CFG frame cannot carry the value
    return torn, nodes


def stop_lines(torn, nodes):
    out = [f"SVC_TORN_WORD {t['word']}: stage counts {t['stages']}" for t in torn]
    for n in nodes:
        if n.get("code") == "SVC_PV_UNEQUAL":
            out.append(f"SVC_PV_UNEQUAL half {n['half']}: P.V arrival drift per owner {n['drift']} (must be equal)")
            continue
        if n.get("code") == "SVC_SO_PATH":
            out.append(f"SVC_SO_PATH {n['why']}")
            continue
        if n.get("code") in ("SVC_START_RANGE", "SVC_PV_PAD_RANGE"):
            out.append(f"{n['code']} {n['why']}")
            continue
        out.append(f"SVC_MISALIGNED_NODE sid {n.get('sid')} a {n.get('a')} b {n.get('b')} diff {n.get('diff')}"
                   + (f" required_e_minus_w {n['required_e_minus_w']}" if n.get("required_e_minus_w") else ""))
    return out


def bind_check(out, tree, plan_sha256, allow=None, scoped=False):
    """Check the exact plan being read by the native bind.  Torn words / misaligned nodes STOP the bind (default) unless
    allow (bind.py --allow-torn-words, or env OT_ALLOW_TORN_WORDS=1).  Returns the summary for bind_report plus
    'stop' (list of finding lines, [] = none) and 'override' (None, or the recorded override); bind.py enforces it.
    The full record bind_svc_arrival.json carries the same 'override' and 'stop' fields."""
    allow = allow_from_env() if allow is None else bool(allow)
    rep = report(out, tree, e_off=None, use_go_file=False)
    rep["bound_identity"] = {"plan_sha256": plan_sha256, "bus_groups_sha256": groups_sha256(out)}
    torn, nodes = stop_findings(rep)
    lines = stop_lines(torn, nodes)
    override = None
    if scoped:        # scoped unit bind (OT_BIND_ONLY_TYPES / --types): never stopped; the findings are an OPEN DIE OBLIGATION
        rep["open_die_obligation"] = dict(torn_words=len(torn), misaligned_nodes=len(nodes), findings=lines) if lines else None
    elif lines and allow:
        override = dict(flag="--allow-torn-words", env=OVERRIDE_ENV, torn_words=len(torn), misaligned_nodes=len(nodes), findings=lines)
    rep["override"] = override
    rep["stop"] = [] if override or scoped else lines
    # UNDETERMINED is never silent: 'reason' entries = the check could not read / recognise its input (stops a full bind);
    # the root GO offset (sid 9, no authenticated producer receipt) is a named, non-stopping reason.
    undet = rep.get("undetermined") or []
    rep["undetermined_reasons"] = [u.get("reason") or f"root GO offset unproven: sid {u.get('sid')} needs e_minus_w {u.get('required_e_minus_w')}"
                                   for u in undet]
    cannot = [u["reason"] for u in undet if u.get("reason")]
    if cannot and not scoped:
        rep["stop"] = rep["stop"] + [f"SVC_ARRIVAL_UNDETERMINED {r}" for r in cannot]
    path = Path(out) / "bind_svc_arrival.json"
    path.unlink(missing_ok=True)
    path.write_text(json.dumps(rep, indent=1) + "\n")
    # the compiler's cycles table of this plan; only from a bind without findings, never from an overridden or scoped one
    tpath = Path(out) / "svc_cycles.json"
    tpath.unlink(missing_ok=True)
    table = None if lines or cannot or scoped else svc_cycles.bind_table(rep, plan_sha256)
    if table is not None:
        tpath.write_text(json.dumps(table, indent=1) + "\n")
    res = {k: rep.get(k) for k in ("verdict", "adoption_ok", "conditions", "misaligned_nodes", "torn_words")}
    res.update(override=override, stop=rep["stop"], open_die_obligation=rep.get("open_die_obligation"),
               undetermined_reasons=rep["undetermined_reasons"])
    return res


def bind_decision(out, tree, plan_sha256, allow=None, scoped=False):
    """What bind.py does with the check (one place, testable): {'summary': for bind_report['svc_arrival'], 'logs': lines to print,
    'stop': lines that become bind errors + rc 1}.
    full bind: torn words / misaligned nodes / cannot-determine / a raised check STOP (override: torn words / nodes only);
    scoped bind: the same findings are recorded as summary['open_die_obligation'], rc unchanged.  Loud log lines in both modes."""
    try:
        res = bind_check(out, tree, plan_sha256, allow=allow, scoped=scoped)
    except Exception as exc:  # noqa: BLE001
        return raised_decision(exc, scoped)
    logs = [f"bind: SVC-ARRIVAL UNDETERMINED: {r}" for r in res["undetermined_reasons"]]
    if res.get("override"):
        ov = res["override"]
        logs.append(f"bind: OVERRIDE torn words allowed: {ov['torn_words']} words, {ov['misaligned_nodes']} nodes")
    ob = res.get("open_die_obligation")
    if ob:
        logs.append(f"bind: SVC-ARRIVAL OPEN DIE OBLIGATION (scoped bind, not stopped): {ob['torn_words']} words, {ob['misaligned_nodes']} nodes")
    return dict(summary=res, logs=logs, stop=list(res["stop"]))


def raised_decision(exc, scoped):
    msg = f"{type(exc).__name__}: {exc}"[:300]
    return dict(summary=dict(verdict="UNDETERMINED", error=msg, scoped=scoped),
                logs=[f"bind: SVC-ARRIVAL CHECK RAISED: {msg}"],
                stop=[] if scoped else [f"SVC_ARRIVAL_CHECK_RAISED {msg}"])


def enforce(res):
    """SystemExit naming the words / nodes with their counts when bind_check() found torn words / misaligned nodes and no override."""
    if res.get("stop"):
        raise SystemExit("svc_arrival_check: STOP torn words / misaligned nodes (override: --allow-torn-words or "
                         f"{OVERRIDE_ENV}=1):\n  " + "\n  ".join(res["stop"]))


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
    ap.add_argument("--allow-torn-words", action="store_true",
                    help=f"standalone: exit 0/2 instead of 1 on torn words / misaligned nodes (also env {OVERRIDE_ENV}=1); recorded in --json")
    a = ap.parse_args(argv)
    if a.event_base or a.event_plan:
        r = event_check(a.bind_dir, a.tree, a.event_base, a.event_plan)
        print("SVC_APPLY " + json.dumps(r))
        return 0 if r["admit"] else 1
    rep = report(a.bind_dir, a.tree, a.baseline, a.go_offset, start=a.start_offsets or None)
    torn, nodes = stop_findings(rep)
    allowed = bool(torn or nodes) and (a.allow_torn_words or allow_from_env())
    rep["override"] = dict(flag="--allow-torn-words", env=OVERRIDE_ENV, torn_words=len(torn), misaligned_nodes=len(nodes)) if allowed else None
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    if a.tsv:
        rows = ["sid\ta\tb\tdiff\tstatus\ta_path\tb_path"]
        rows += [f"{n['sid']:02d}\t{n['a']}\t{n['b']}\t{n['diff']}\t{n['status']}\t{' | '.join(n['a_terms'])}\t{' | '.join(n['b_terms'])}"
                 for n in rep.get("nodes", [])]
        Path(a.tsv).write_text("\n".join(rows) + "\n")
    print(f"svc_arrival_check: {rep['verdict']} baseline={a.baseline} misaligned_nodes={rep.get('misaligned_nodes')} "
          f"torn_words={rep.get('torn_words')}")
    if rep.get("start_offsets"):
        print("   start offsets:", " ".join(f"{s}={v}" for s, v in rep["start_offsets"].items()))
    if any((rep.get("pv_pad") or {}).values()):
        print("   P.V pads (cycles the drain starts later; stages on the output word without OT_SVC_GDX):", " ".join(f"{s}={v}" for s, v in rep["pv_pad"].items() if v))
    print("   conditions:", ", ".join(rep.get("conditions", [])), "(blocks svc functional sign-off / count only)")
    for u in rep.get("undetermined", []):
        print("  ", u["code"], u.get("reason") or f"sid {u['sid']} needs e_minus_w {u['required_e_minus_w']}")
    for e in rep.get("errors", []):
        print("  ", e["code"], f"sid {e['sid']:02d} a {e['a']} b {e['b']} diff {e['diff']}" if "sid" in e else
              e["why"] if "why" in e else f"half {e['half']} added delay per owner {e['drift']}" if "half" in e else f"{e['word']} {e['stages']}")
    if allowed:
        print(f"OVERRIDE torn words allowed: {len(torn)} words, {len(nodes)} nodes")
        return 0
    return {"PASS": 0, "FAIL": 1}.get(rep["verdict"], 2)


if __name__ == "__main__":
    sys.exit(main())
