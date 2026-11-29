"""reset_reach.py -- ONE reach model for the raw reset -> FSTART flop hop (C-RST-REACH-TWO-MODELS, TOOL-RESET 11-29).

kv_start_corridor_event.py raw (the tool that writes clock.landing_raw_branches) and derived_drop.py RSTREACH (the PRE check of
the same branches) both measure "can the one cland_start_raw relay reach this FSTART flop in one hop".  They used to disagree
(KV pv_v2 q6 on 5bee: the tool said 'direct' at 115-226 um, PRE said 409 / 535 um), because they measured from DIFFERENT SOURCES:
  - the tool measured un-branched consumers from the site of the origin-branch COPY the INPUT bind had wired as cland_start_raw
    (cland_raw_o_5), while it was itself deciding that origin needs no branch, i.e. dropping that copy;
  - PRE measured from the relay the bind of the OUTPUT plan wires (rst_n_t84 at (67.5, 8.6)).
So every re-derive flipped which consumers got branches.  Both now call unbranched_source(): the site an un-branched consumer is
wired to is decided by the plan being written / checked -- the final stage of its origin branch when it has one, else the
original relay -- with relay sites from relay_table() (exact reset_tree.json sites over the 0.1 um .sv comments), and the hop
is hop_um() from that site to the landing_contract FSTART PIN (never a moved free point).
"""
import json
import re
from pathlib import Path

FS = "cland_fstart_out_"
REL = re.compile(r"ot_dp_rrelay\s+(\w+)\s*\(\.clk\(clk\),\s*\.d\((\w+)\),\s*\.q\((\w+)\)\);\s*//[^\n]*?depth (\d+) "
                 r"@ \(([-\d.]+), ([-\d.]+)\)")
BRANCH_NET = re.compile(r"cland_raw_(\w+)_(\d+)")


def hop_um(a, b):
    """the reach metric of a reset hop: Manhattan, cell site -> pin, um"""
    return abs(float(a[0]) - float(b[0])) + abs(float(a[1]) - float(b[1]))


def fstart_pins(t):
    """{bus: (x, y)} landing_contract FSTART pins cland_fstart_out_<bus>"""
    lc = ((t.get("clock") or {}).get("landing_contract") or {})
    return {p["name"][len(FS):]: tuple(p["xy_um"]) for p in lc.get("pins") or []
            if isinstance(p, dict) and str(p.get("name", "")).startswith(FS) and isinstance(p.get("xy_um"), list)}


def relay_table(text, rtl_dir=None, tn=None):
    """{q: dict(d, depth, xy)} of the bound reset tree: d / depth from the emitted .sv relay comments, xy overlaid with the exact
    site of <tn>[_part].reset_tree.json when the bind wrote it (the comment rounds to 0.1 um)."""
    by_q = {q: dict(d=d, depth=int(dep), xy=(float(x), float(y))) for _, d, q, dep, x, y in REL.findall(text or "")}
    if rtl_dir is None or tn is None:
        return by_q
    j = next((q for q in (Path(rtl_dir) / f"{tn}_part.reset_tree.json", Path(rtl_dir) / f"{tn}.reset_tree.json") if q.exists()), None)
    if j is not None:
        tree = (json.loads(j.read_text()) or {}).get("tree") or {}
        rel = tree.get("relays") or []
        for r in rel:
            if r["q"] in by_q:
                by_q[r["q"]]["xy"] = (float(r["xy"][0]), float(r["xy"][1]))
        if not by_q:
            by_q = {r["q"]: dict(d=r["d"], depth=int(r["depth"]), xy=(float(r["xy"][0]), float(r["xy"][1]))) for r in rel}
    return by_q


def branch_stage(t, net):
    """(branch dict, stage index) of a cland_raw_<branch>_<i> net in the plan, else None"""
    m = BRANCH_NET.fullmatch(str(net))
    if not m:
        return None
    br = next((b for b in (t.get("clock") or {}).get("landing_raw_branches") or []
               if isinstance(b, dict) and b.get("name") == m.group(1)), None)
    if br is None or int(m.group(2)) >= len(br.get("stages") or []):
        return None
    return br, int(m.group(2))


def original_raw(t, bound_net):
    """the original chain relay a bound cland_start_raw net stands for (a branch copy net -> its stage's original); None when the
    net is a branch the plan no longer has (the bind is of another plan)"""
    if BRANCH_NET.fullmatch(str(bound_net)):
        bs = branch_stage(t, bound_net)
        return bs[0]["stages"][bs[1]]["original"] if bs else None
    return bound_net


def origin_branch(branches):
    """the branch that serves the 'origin' consumer (it is what cland_start_raw is bound to), else None"""
    return next((b for b in branches or [] if isinstance(b, dict) and "origin" in (b.get("consumers") or [])
                 and b.get("stages")), None)


def unbranched_source(branches, by_q, raw):
    """(name, (x, y)) of what every consumer WITHOUT its own branch is wired to under these branches: the last copy of the origin
    branch when there is one (the bind binds cland_start_raw to it), else the original relay raw; None if raw has no site"""
    ob = origin_branch(branches)
    if ob is not None and isinstance(ob["stages"][-1].get("xy_um"), (list, tuple)):
        return f"cland_raw_{ob['name']}_{len(ob['stages']) - 1}", tuple(float(v) for v in ob["stages"][-1]["xy_um"])
    if raw in by_q:
        return raw, tuple(by_q[raw]["xy"])
    return None
