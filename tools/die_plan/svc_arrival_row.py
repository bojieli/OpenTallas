#!/usr/bin/env python3
"""S81 svc arrival: static planner for the registered arrival stage (SVC-ARRIVAL, 2026-12-06).

usage: svc_arrival_row.py BIND_DIR --tree TREE [--go-offset N] [--max-depth D] [--json OUT]
exit: 0 every same-half node aligned by the solved stage depths (and the root, when --go-offset is given),
      1 not alignable within --max-depth or a torn word remains, 2 cannot determine.

Reads the same inputs as svc_arrival_check.py and uses its arrival law unchanged (class Model).  It answers, for one
die bind, what a REGISTERED ARRIVAL STAGE would cost: a delay register of strap-selected depth k on the early operand
of each score-exchange adder node (dsdv_svc_sx_hrow gather operands a / b), so that operand a and operand b meet on
the same edge without changing the role ROM (gd) of any slice.

 * depth k(node, operand) is solved bottom-up: the node with the earliest later-operand first; the early operand gets
   k = |a - b|; the node output moves to max(a, b) + FX and the parents are re-evaluated.  The result is checked by
   re-running the unchanged law with the depths applied (0 mismatches required).
 * torn words (bits of one word landed on different edges) cannot be repaired by a per-word stage: they need lane pads
   on the short bits.  Reported with the pad flops; exit 1 while any remains in the bind.
 * cost: flops = sum k x operand word bits (sg word of that link, or the leaf score word for a leaf operand: widest sg
   word of the die is used as the bound); cycles = root operand date with the stage minus the latest root operand
   date of the bind as it is (a schedule can never be earlier than its latest operand).
 * root: without --go-offset the E/W GO emission offset is not known; the root depth is then reported for offset 0
   and for the required offset, never claimed.

Compare (printed, not decided here): the ROM alternative (svc_sched_from_bind.py) aligns the same nodes with 0 flops by
moving each leaf gd, but the role function is inside every slice netlist, so a lane count change re-elaborates and
re-hardens all 16 slices; the stage keeps the slice netlists fixed and moves only strap values tied at the parent."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svc_arrival_check as SAC   # noqa: E402

FX = SAC.FX


class Staged(SAC.Model):
    """the law of svc_arrival_check.Model plus a delay k[(node, "a"|"b")] in front of the adder operands"""

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.k = {}

    def gather(self, s, which, depth=0):
        code = self.sx[s] & 7 if which == "a" else (self.sx[s] >> 3) & 7
        t, terms, e = self.operand(s, code, depth)
        k = self.k.get((s, which), 0)
        return (t + k, terms + [f"stage@{s:02d}.{which} {k}"], e) if k else (t, terms, e)

    def out(self, n, c, depth):
        if c == 6:
            t, terms, e = self.gather(n, "a", depth)
            _, _, eb = self.gather(n, "b", depth)
            return t + FX, terms + [f"add@{n:02d} {FX}"], e | eb
        return self.operand(n, c, depth)

    def node_lane(self, s, depth=0):
        if (self.sx[s] >> 19) & 7 == 7:
            return self.gather(s, "a")[0] + FX
        return super().node_lane(s, depth)

    def nodes(self):
        res = []
        for s in range(16):
            if self.sx[s] & 7:
                ta, a, ea = self.gather(s, "a")
                tb, b, eb = self.gather(s, "b")
                res.append(dict(sid=s, a=ta, b=tb, diff=ta - tb, a_terms=a, b_terms=b,
                                cross=(max(ea) >= 8) != (max(eb) >= 8)))
        return res


def inputs(bind, tree):
    bind = Path(bind)
    src = SAC.Sources(bind, tree)
    roles = SAC.load_roles(src)
    types, links = SAC.die_slices(src)
    words, seams, *_ = SAC.read_lanes(json.loads((bind / "bus_groups.json").read_text()), links, src.defines)
    torn = {f"{k}_{a:02d}_{b:02d}": {l: n for (_, l), n in st.items()} for (k, a, b), st in sorted(words.items())
            if len({l for _, l in st}) > 1}

    def lane(kind, a, b):
        SAC.need((kind, a, b) in words, f"no {kind} lane {a:02d}->{b:02d}")
        st = words[(kind, a, b)]
        return max(st, key=st.get)[1]

    cut, sin, sout = {}, {}, {}
    for s in range(16):
        cut[s] = SAC.cut_of(src, types[s])[2]
        for way, d in (("in", sin), ("out", sout)):
            st = seams.get((s, way))
            d[s] = max(st, key=st.get)[1] if st else 0
    bits = {(k, a, b): sum(st.values()) for (k, a, b), st in words.items()}
    return roles, lane, cut, sin, sout, bits, torn


def solve(mk, e_off, max_depth):
    """mk() -> fresh Staged; returns (model, nodes, unsolved)"""
    m = mk(e_off or 0)
    for _ in range(64):
        m._cs = {}
        ns = [n for n in m.nodes() if n["diff"] and not (n["cross"] and e_off is None)]
        if not ns:
            break
        n = min(ns, key=lambda n: (max(n["a"], n["b"]), n["sid"]))
        w = "a" if n["diff"] < 0 else "b"
        m.k[(n["sid"], w)] = m.k.get((n["sid"], w), 0) + abs(n["diff"])
    m._cs = {}
    nodes = m.nodes()
    bad = [n["sid"] for n in nodes if n["diff"] and not (n["cross"] and e_off is None)]
    deep = sorted(f"{s:02d}.{w}={k}" for (s, w), k in m.k.items() if k > max_depth)
    return m, nodes, bad, deep


def plan(bind, tree, e_off=None, max_depth=15):
    roles, lane, cut, sin, sout, bits, torn = inputs(bind, tree)
    base = SAC.Model(roles, lane, cut, sin, sout, e_off or 0).nodes()
    sgw = max((n for (k, _, _), n in bits.items() if k == "sg"), default=0)
    out = dict(schema="opentallas.die_plan.svc_arrival_row.v1", bind=str(bind), tree=str(tree), rom=roles["sha256"],
               grade="STATIC (law of svc_arrival_check.py; no simulation, no timing)", e_minus_w=e_off,
               base=dict(misaligned=sum(bool(n["diff"]) and not n["cross"] for n in base),
                         diffs={f"{n['sid']:02d}": n["diff"] for n in base},
                         root=[dict(sid=n["sid"], a=n["a"], b=n["b"]) for n in base if n["cross"]]),
               torn={w: dict(landed_bits=st, pad_flops=sum(n * (max(st) - l) for l, n in st.items())) for w, st in torn.items()},
               sg_word_bits=sgw)
    variants = {}
    offs = [("given", e_off)] if e_off is not None else [("root_open", None), ("equal_go_model", 0)]
    for name, off in offs:
        m, nodes, bad, deep = solve(lambda o: Staged(roles, lane, cut, sin, sout, o), off, max_depth)
        root = [n for n in nodes if n["cross"]]
        b_root = [n for n in SAC.Model(roles, lane, cut, sin, sout, off or 0).nodes() if n["cross"]]
        variants[name] = dict(
            depths={f"{s:02d}.{w}": k for (s, w), k in sorted(m.k.items())}, max_depth=max(m.k.values(), default=0),
            stage_flops=sum(m.k.values()) * sgw, unsolved=bad, over_max_depth=deep,
            root=[dict(sid=n["sid"], a=n["a"], b=n["b"], diff=n["diff"]) for n in root],
            cycles_added_at_root=(max(max(n["a"], n["b"]) for n in root) - max(max(n["a"], n["b"]) for n in b_root)) if root else None,
            required_e_minus_w=[(1 if n["a_terms"][0].startswith("GO@05") else -1) * n["diff"] for n in root] if off is None else None)
    out["stage"] = variants
    ok = not torn and all(not v["unsolved"] and not v["over_max_depth"] for v in variants.values())
    out["verdict"] = "PASS" if ok else "FAIL"
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("bind")
    ap.add_argument("--tree", required=True)
    ap.add_argument("--go-offset", type=int)
    ap.add_argument("--max-depth", type=int, default=15)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    try:
        r = plan(a.bind, a.tree, a.go_offset, a.max_depth)
    except SAC.Undetermined as e:
        print(f"SVC_ARRIVAL_ROW cannot determine: {e}")
        return 2
    if a.json:
        Path(a.json).write_text(json.dumps(r, indent=1) + "\n")
    print(f"SVC_ARRIVAL_ROW {r['verdict']} base misaligned {r['base']['misaligned']} torn {len(r['torn'])} "
          f"(pad flops {sum(t['pad_flops'] for t in r['torn'].values())}) sg word {r['sg_word_bits']} b")
    for name, v in r["stage"].items():
        print(f"  stage[{name}] depths {v['depths']} max {v['max_depth']} flops {v['stage_flops']} unsolved {v['unsolved']} "
              f"over {v['over_max_depth']} root {v['root']} cycles_added_at_root {v['cycles_added_at_root']} "
              f"required_e_minus_w {v['required_e_minus_w']}")
    return 0 if r["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
