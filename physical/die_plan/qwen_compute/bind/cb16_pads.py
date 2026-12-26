"""QC-TOK 10-24: CB16 reduction-tree alignment pads for a bound QC top (cause B of STEWARD-TOKj, re-derived).

Each CB16 node tile adds n_a + n_b on one cycle (qfd_tile_nk_rp2_45: sticky mis_q when the two leg valids differ).  The
arrival shift of a leg = (landed - as-built) accumulated along its path: the fabric x/go delivery to the producing tile
(u_fab.u_x_c_r -> tile.tap) gives the tile's t_out shift; a node's n_y carries the later of its legs.  The earlier side
of every skewed node gets the MINIMUM pad (its r8 member pad + skew), nothing else.  Output = r8-member-schema table for
asbuilt.land_r8_extra (authoritative for the ids it lists).
TOK-QC-2 10-28 (COORD 20:49 item 1): an early leg that is an INTRA-partition edge (both tiles in one partition, e.g. a
node fed by its own t_out under the count-aligned landing) has no crossing member; it gets an INNER:<part>:<sink>.<port>
<-<source leaf>@<as-built> member (bind.py _apply_inner: the intra ot_dp_dly re-sized to landed = as-built + skew).

QC-CB16 12-03: an x head (qfd_dv_s5_xhead3) output is NOT time zero.  The bind gives each head N_PAD / S_PAD extra edges
on its n_d / s_d word (qc_fabric_transport.py); that pad is the source offset of the leg, read from the head instance of the
BOUND RTL (BIND_DIR/rtl).  A head whose instance is missing or carries neither parameter stops the run (never taken as 0);
a head that carries one of them has the module default (0 extra edges) on the other word.

    cb16_pads.py BIND_DIR R8_TABLE OUT.json
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'tools/die_plan'))
import bind_files as BF  # noqa: E402  (plain, .zst or .gz)
bdir, table, outp = sys.argv[1:4]
sinks = BF.load(bdir + "/bind_sinks.json")
bg = json.load(open(bdir + "/bus_groups.json"))
names = json.load(open(bdir + "/bind_names.json"))
part_of = {leaf: k.split(".", 1)[0] for k, leaf in names.items()}
inst_of = {leaf: k for k, leaf in names.items()}
HEAD = re.compile(r"\.u_xh\d+$")
heads, rtl = {}, {}


def read_rtl(name):
    if name not in rtl:
        rtl[name] = open(f"{bdir}/rtl/{name}.sv").read()
    return rtl[name]


def head_pad(leaf, port):
    """extra edges of the bound x head `leaf` on its output word `port`"""
    if port not in ("n_d", "s_d"):
        sys.exit(f"{leaf}.{port}: x head output with no known pad parameter")
    if leaf not in heads:
        if leaf not in inst_of:
            sys.exit(f"{leaf}: x head not in bind_names.json, no pad record")
        part, inst = inst_of[leaf].split(".", 1)
        m = re.search(rf"^\s*(\w+)\s+(?:#\(.*?\)\s*)?{re.escape(part)}\s*\(", read_rtl("qwen_compute_bound_top"), re.M)
        if not m:
            sys.exit(f"{leaf}: partition {part} not in the bound top, no pad record")
        x = re.search(rf"\bqfd_dv_s5_xhead3\s*(?:#\(((?:[^()]|\([^()]*\))*)\)\s*)?{re.escape(inst)}\s*\(", read_rtl(m.group(1)))
        if not x:
            sys.exit(f"{leaf}: no qfd_dv_s5_xhead3 instance {inst} in {m.group(1)}.sv, no pad record")
        par = dict(re.findall(r"\.([NS]_PAD)\s*\(\s*([^()]*?)\s*\)", x.group(1) or ""))
        if not par or not all(v.isdigit() for v in par.values()):
            sys.exit(f"{leaf}: bound instance {inst} has no readable N_PAD / S_PAD record ({par})")
        heads[leaf] = {k: int(v) for k, v in par.items()}
    return heads[leaf].get("N_PAD" if port == "n_d" else "S_PAD", 0)


intra = {}    # (sink leaf, port) -> {source leaf: set(stages)} for intra-partition legs (no crossing member)
r8 = {m["id"]: m for m in json.load(open(table))["members"]}
asb, gid = {}, {}
for g in bg["landing"]:
    if not g["sink"].startswith("c16_"):
        continue
    for m in g["members"]:
        sb = ",".join(f"{a}:{b}" for a, b in m["sink_bits"])
        mid = f"{g['sink']}.{m['sink_port']}[{sb}]<-{m['source']}@{m['asbuilt_stages']}"
        for i in [i for a, b in m["sink_bits"] for i in range(a, b + 1)]:
            asb[(g["sink"], m["sink_port"], i)] = m["asbuilt_stages"]
            gid.setdefault((g["sink"], m["sink_port"]), set()).add(mid)
inp = defaultdict(dict)
for k, v in sinks.items():
    if not k.startswith("c16_") or v[0] != "pin":
        continue
    lp, bit = k.rsplit("[", 1)
    leaf, port = lp.rsplit(".", 1)
    if port in ("tile_id", "rst_n", "sidx") or "tie" in v[1]:
        continue
    b = int(bit[:-1])
    sl, sp = v[1].rsplit("[", 1)[0].rsplit(".", 1)
    a = asb.get((leaf, port, b))
    off = 0 if a is None else v[2] - a
    if a is None:
        intra.setdefault((leaf, port), {}).setdefault(sl, set()).add(v[2])
    cur = inp[leaf].get(port)
    if cur is None or off > cur[2]:
        inp[leaf][port] = (sl, sp, off)
memo = {}
def sig(leaf, po, d=0):
    if (leaf, po) in memo:
        return memo[(leaf, po)]
    if leaf not in inp and HEAD.search(leaf):
        return head_pad(leaf, po)
    if d > 80 or leaf not in inp:
        return 0
    memo[(leaf, po)] = 0
    ins = inp[leaf]
    if re.search(r"\.u_t_\d_\d$", leaf):
        if po == "t_out":
            s = ins.get("tap")
            r = sig(s[0], s[1], d + 1) + s[2] if s else 0
        else:
            xs = [sig(s[0], s[1], d + 1) + s[2] for p, s in ins.items() if p in ("n_a", "n_b")]
            r = max(xs) if xs else 0
    else:
        xs = [sig(s[0], s[1], d + 1) + s[2] for s in ins.values()]
        r = max(xs) if xs else 0
    memo[(leaf, po)] = r
    return r
mem, sites, bad = [], defaultdict(set), []
for leaf in sorted(inp):
    if not re.search(r"\.u_t_\d_\d$", leaf) or "n_a" not in inp[leaf] or "n_b" not in inp[leaf]:
        continue
    arr = {s: sig(inp[leaf][s][0], inp[leaf][s][1]) + inp[leaf][s][2] for s in ("n_a", "n_b")}
    hi = max(arr.values())
    for side, x in arr.items():
        if x == hi:
            continue
        ids = gid.get((leaf, side), set())
        if not ids:
            srcs = intra.get((leaf, side), {})
            pt, ps = part_of.get(leaf), {part_of.get(x) for x in srcs}
            if len(srcs) != 1 or ps != {pt} or pt is None or len(next(iter(srcs.values()))) != 1:
                bad.append(f"{leaf}.{side}: early leg is neither a crossing member nor one intra-partition edge "
                           f"({pt} <- {sorted(srcs)} parts {sorted(map(str, ps))})")
                continue
            (sl, st), = srcs.items()
            a = next(iter(st))
            mem.append(dict(id=f"INNER:{pt}:{leaf}.{side}<-{sl}@{a}", sink=leaf, sink_part=pt, src_part=pt,
                            sink_port=side, sink_bits=[], source=sl, asbuilt=a, bound=a, pad=hi - x, landed=a + hi - x,
                            lane=None, tree_align=hi - x,
                            why=f"CB16 node {leaf.split('.')[-1]}: intra-partition {side} lands {hi - x} cycle(s) early"))
            sites[f"{leaf.split('.')[-1]}.{side}"].add(hi - x)
            continue
        for mid in sorted(ids):
            t = r8.get(mid)
            if t is None:
                bad.append(f"{mid}: not in the r8 table")
                continue
            mem.append(dict(t, pad=t["pad"] + hi - x, landed=t["landed"] + hi - x, tree_align=hi - x,
                            why=f"CB16 node {leaf.split('.')[-1]}: {side} lands {hi - x} cycle(s) before the other leg"))
        sites[f"{leaf.split('.')[-1]}.{side}"].add(hi - x)
if bad:
    sys.exit("\n".join(bad[:20]))
W_INNER = defaultdict(int)
for k in sinks:
    if k.startswith("c16_"):
        lp = k.rsplit("[", 1)[0]
        for m in mem:
            if m["id"].startswith("INNER:") and lp == f"{m['sink']}.{m['sink_port']}":
                W_INNER[m["id"]] += 1
bits = lambda m: sum(b - a + 1 for a, b in m["sink_bits"]) if m["sink_bits"] else W_INNER[m["id"]]
summ = dict(members=len(mem), inner=sum(m["id"].startswith("INNER:") for m in mem), clusters=len({m["sink"].split(".")[0] for m in mem}),
            pad_flops=sum(m["tree_align"] * bits(m) for m in mem), sites={k: sorted(v) for k, v in sorted(sites.items())})
json.dump(dict(schema="opentallas.die_plan.r8_landing.v1", die=bg["die"], kind="cb16_tree_align_pads", note=__doc__,
               r8_table=str(table), summary=summ, members=mem), open(outp, "w"), indent=1)
print(json.dumps(summ))
