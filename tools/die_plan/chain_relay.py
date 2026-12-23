#!/usr/bin/env python3
"""CHAIN-RELAY-1 (DIE-KV 12-23, COORD ask): opt-in plan key `clock.landing_chain_relay_um` = the DESIGN TARGET hop (um,
Manhattan, 50..405) of the START chains of a type; the HARD BOUND is 405 um (reach_rules.REACH_UM; --max-um may lower it).
Rewrites clock.landing_reader_start / clock.landing_writer_start so that

  * a hop origin -> stage 0 -> ... -> last stage -> end (ring band / FSTART pin) that is LONGER THAN THE HARD BOUND is
    split into ceil(hop / target) - 1 new stages on the L-route (x first), cleared of the macros by
    reach_rules._free_in (that nudge may leave a new hop above the target, never above the hard bound: the rewrite fails
    closed then).  A hop at or under the hard bound is never touched, even when it is over the target;
  * every bus of one key has the SAME stage count N (the longest chain; shorter ones split their last hop): the plan form
    needs len(stages) == depth on every branch;
  * `depth` of the key is set to N (+1 for a writer with reuse_relay_origin: its first stage is the existing relay);
  * every new stage carries its own raw_reset = the nearest reset-tree tap (the stage's relay is cleared by it, not
    resetless); stages that exist keep their xy_um and raw_reset.

K needs no table: the strap K of a crossing is K_bind - reader_depth(dst) + writer_depth(src, bus) + ... (clock_landing_verify.strap_k),
so the new depth is absorbed by the count-aligned bind; a start chain only adds boot cycles (boot_extra_cycles = reader + writer
depth, steady_data_cycles_added = 0).  Measured on the real RTL: bench/landing_depth (data side: run_depth.sh, reset side:
run_reset.sh).

Absent key = nothing is changed (the output type dict equals the input, byte for byte).  Idempotent: a second run on the
output changes nothing (every hop of the output is <= the hard bound, so no chain is rebuilt; the bus stage counts are equal).
Only types that carry the key are touched; the CLI sets the key itself with --set-um on the types it is asked to rebuild
(signed types that pass timing stay as they are: do not pass them).  Branches of a share_trunk reader keep equal prefixes (the
inserted sites are a function of the hop ends only).  Never edits a plan in place: OUT must not exist.

    python3 -I chain_relay.py PLAN OUT [--types RX] [--set-um 340] [--max-um 405] [--report R.json]
Exit 0 = every selected type is clean after the rewrite; 1 = a type could not be rewritten (listed; OUT still written for the
others); 2 = usage / unreadable input.
"""
import argparse
import copy
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

KEY = "landing_chain_relay_um"
REACH_UM = 405.0
KEYS = (("landing_reader_start", "reader"), ("landing_writer_start", "writer"))


def man(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def l_point(a, b, d):
    """the point at Manhattan distance d from a on the L route a -> b (x first, then y)"""
    dx = abs(b[0] - a[0])
    if d <= dx:
        return [a[0] + math.copysign(d, b[0] - a[0]) if dx else a[0], a[1]]
    r = d - dx
    return [b[0], a[1] + math.copysign(r, b[1] - a[1])]


def hops(pts):
    return [man(a, b) for a, b in zip(pts, pts[1:])]


def insert_points(a, b, relay_um, max_um=REACH_UM):
    """new sites between a and b so that every hop is about <= relay_um (the target); [] when a -> b is <= max_um (the hard bound)"""
    d = man(a, b)
    if d <= max_um + 1e-9:
        return []
    k = max(0, math.ceil(d / relay_um - 1e-9) - 1)
    return [l_point(a, b, d * (j + 1) / (k + 1)) for j in range(k)]


def refine_chain(origin, stages, end, relay_um, free, max_um=REACH_UM):
    """stages: [(xy, raw|None)].  -> new list of (xy, raw|None) (raw None = new stage, to be given its tap)."""
    out = []
    prev = tuple(origin) if origin is not None else None
    for xy, raw in stages:
        if prev is not None:
            out += [(tuple(free(p)), None) for p in insert_points(prev, xy, relay_um, max_um)]
        out.append((tuple(xy), raw))
        prev = tuple(xy)
    if end is not None and prev is not None:
        out += [(tuple(free(p)), None) for p in insert_points(prev, end, relay_um, max_um)]
    return out


def pad_to(chain, n, end, free, relay_um, origin=None):
    """split the last hop (the hop into the last stage) in half until the chain has n stages (new stages: raw None).
    A one-stage chain splits origin -> stage; without an origin, or when the hop has no length, it cannot be padded
    (two relays on one site) and raises ValueError."""
    chain = list(chain)
    if not chain:
        raise ValueError("cannot pad a chain with no stages (empty stages list)")
    while len(chain) < n:
        a = chain[-2][0] if len(chain) > 1 else (tuple(origin) if origin is not None else None)
        b = chain[-1][0]
        if a is None:
            raise ValueError("cannot pad a one-stage chain without an origin (the new stage would sit on the existing one)")
        d = man(a, b)
        if d <= 0:
            raise ValueError(f"cannot pad: hop {tuple(a)} -> {tuple(b)} has no length (two relays on one site)")
        p = free(tuple(l_point(a, b, d / 2.0)))
        if tuple(p) == tuple(b) or tuple(p) == tuple(a):
            raise ValueError(f"cannot pad: the split site {tuple(p)} equals a neighbouring stage")
        chain.insert(len(chain) - 1, (tuple(p), None))
    return chain


def chain_hops(origin, chain, end):
    pts = ([tuple(origin)] if origin is not None else []) + [c[0] for c in chain] + ([tuple(end)] if end is not None else [])
    return hops(pts)


def rewrite_key(cfg, kind, origin, ends, relay_um, free, raw_of, max_um=REACH_UM):
    """cfg = clock.landing_<kind>_start dict (copied).  ends: {bus: end point}.  -> (new cfg, report) or raises ValueError"""
    new = copy.deepcopy(cfg)
    br = new.get("branches") or {}
    chains = {}
    for b in sorted(br):
        if not br[b].get("stages"):
            raise ValueError(f"{kind}.{b}: empty stages list")
        st = [(tuple(s["xy_um"]), s.get("raw_reset")) for s in br[b]["stages"]]
        chains[b] = refine_chain(origin, st, ends.get(b), relay_um, free, max_um)
    n = max(len(c) for c in chains.values()) if chains else 0
    for b in chains:
        chains[b] = pad_to(chains[b], n, ends.get(b), free, relay_um, origin)
    changed = False
    for b, ch in chains.items():
        old = br[b]["stages"]
        stages = []
        for i, (xy, raw) in enumerate(ch):
            if raw is None:
                stages.append({"xy_um": [round(xy[0], 3), round(xy[1], 3)], "raw_reset": raw_of(xy)})
            else:
                stages.append(next(copy.deepcopy(s) for s in old if tuple(s["xy_um"]) == tuple(xy) and s.get("raw_reset") == raw))
        if [(tuple(s["xy_um"]), s["raw_reset"]) for s in stages] != [(tuple(s["xy_um"]), s["raw_reset"]) for s in old]:
            changed = True
        br[b]["stages"] = stages
        worst = max(chain_hops(origin, ch, ends.get(b)) or [0.0])
        if worst > max_um + 1e-6:
            raise ValueError(f"{kind}.{b}: hop {worst:.0f} um > {max_um:g} after the rewrite (no legal site on the route)")
    if chains and not changed:
        return cfg, dict(kind=kind, changed=False, depth=cfg.get("depth"), stages=n)
    reuse = 1 if (kind == "writer" and cfg.get("reuse_relay_origin")) else 0
    old_depth = cfg.get("depth")
    new["depth"] = n + reuse
    return new, dict(kind=kind, changed=True, old_depth=old_depth, depth=n + reuse, stages=n, buses=len(chains),
                     worst_hop_um=round(max(max(chain_hops(origin, ch, ends.get(b)) or [0.0]) for b, ch in chains.items()), 1))


def apply_type(t, tn, origin, ends_by_kind, free, raw_of, max_um=REACH_UM):
    """t = type dict, edited in place only when clock.landing_chain_relay_um is set.  -> report (changed False without the key)"""
    ck = t.get("clock") or {}
    um = ck.get(KEY)
    rep = dict(type=tn, changed=False, keys=[])
    if um is None:
        return rep
    if isinstance(um, bool):
        raise ValueError(f"{tn}: clock.{KEY} must be a number, not a bool")
    if not (isinstance(um, (int, float)) and 50.0 <= um <= REACH_UM):
        raise ValueError(f"{tn}: clock.{KEY} must be a number in 50..{REACH_UM:g}")
    if not (isinstance(max_um, (int, float)) and not isinstance(max_um, bool) and um <= max_um <= REACH_UM):
        raise ValueError(f"{tn}: the hard bound {max_um!r} must be a number in {um:g}..{REACH_UM:g} (target..405)")
    for key, kind in KEYS:
        cfg = ck.get(key)
        if not cfg or not cfg.get("branches"):
            continue
        new, r = rewrite_key(cfg, kind, origin, ends_by_kind.get(kind) or {}, float(um), free, raw_of, float(max_um))
        r["key"] = key
        rep["keys"].append(r)
        if r["changed"]:
            ck[key] = new
            rep["changed"] = True
    return rep


# ------------------------------------------------------------------------------------------------ CLI (needs the plan loader)
def _ends(si, t):
    ins = {}
    for b in si["ins"]:
        r = si["bands"][b]["rect_um"]
        ins[b] = r
    outs = {b: tuple(si["pins"]["cland_fstart_out_" + b]) for b in si["outs"]}
    return ins, outs


def nearest_tap(taps, prefix, xy):
    """raw reset net of the tap nearest to xy (Manhattan; lowest index on a tie): taps = [(name, x, y)]"""
    return f"{prefix}{min(range(len(taps)), key=lambda j: (man(xy, taps[j][1:]), j))}"


def reader_ends(branches, ins):
    """{bus: nearest point of the bus ring band to the bus's last stage} of a landing_reader_start branches dict"""
    return {b: _near_rect(branches[b]["stages"][-1]["xy_um"], ins[b]) for b in branches if b in ins}


def _near_rect(p, r):
    return (min(max(p[0], r[0]), r[2]), min(max(p[1], r[1]), r[3]))


def rewrite_wanted(raw, set_um):
    """False = no type carries the key and --set-um is not given: the plan is copied as it is (byte for byte)"""
    return set_um is not None or any(KEY in (t.get("clock") or {}) for t in raw.get("partition_types", {}).values())


def dump_like(raw, text):
    """json text of raw in the input text's own indent (a compact input stays compact)"""
    second = text.split("\n", 2)[1] if text.count("\n") > 1 else ""
    indent = len(second) - len(second.lstrip(" ")) or None
    return json.dumps(raw, indent=indent, sort_keys=False) + "\n"


def run(plan_path, out_path, rx=None, set_um=None, max_um=REACH_UM):
    if Path(out_path).exists():
        raise SystemExit(f"{out_path} exists: a plan edit is a NEW file")
    import schema
    import reach_rules as RR
    import reset_tree as RT
    text = Path(plan_path).read_text()
    raw = json.loads(text)
    if not rewrite_wanted(raw, set_um):
        Path(out_path).write_bytes(Path(plan_path).read_bytes())     # no type carries the key: the plan is copied as it is
        return [], []
    P = schema.Plan(copy.deepcopy(raw), Path(plan_path))
    reports, bad = [], []
    for tn in RR.used_types(raw, rx):
        t = raw["partition_types"][tn]
        if set_um is not None:
            t.setdefault("clock", {})[KEY] = set_um
        if KEY not in (t.get("clock") or {}):
            continue
        si = RR.start_info(t)
        if si is None:
            bad.append(dict(type=tn, error="no START origin (no cland_tstart_in/cland_rstart_in pin)"))
            continue
        W, H = t["outline_um"]
        obs = [list(b) for b in RR.macro_boxes(t).values()]
        taps = RT.consumer_taps(P, tn)
        prefix = RR._raw_prefix(P, t)

        def raw_of(xy, taps=taps, prefix=prefix):
            return nearest_tap(taps, prefix, xy)

        def free(p, obs=obs, W=W, H=H):
            return RR._free_in(p, obs, W, H)
        ins, outs = _ends(si, t)
        try:
            # reader ends: the ring band, approached from the last stage -> nearest rect point (a point per bus)
            rd = (t["clock"].get("landing_reader_start") or {}).get("branches") or {}
            ends_r = reader_ends(rd, ins)
            rep = apply_type(t, tn, si["origin"], {"reader": ends_r, "writer": outs}, free, raw_of, max_um)
        except ValueError as ex:
            bad.append(dict(type=tn, error=str(ex)))
            continue
        reports.append(rep)
    Path(out_path).write_text(dump_like(raw, text))
    return reports, bad


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("out")
    ap.add_argument("--types")
    ap.add_argument("--set-um", type=float)
    ap.add_argument("--max-um", type=float, default=REACH_UM, help="hard bound: only hops longer than this are rebuilt (default 405)")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    try:
        reports, bad = run(a.plan, a.out, a.types, a.set_um, a.max_um)
    except (OSError, ValueError, KeyError) as ex:
        print(f"chain_relay: {ex}", file=sys.stderr)
        return 2
    doc = dict(schema="opentallas.chain_relay.v1", plan=str(a.plan), out=str(a.out), types=reports, unfixed=bad)
    if a.report:
        Path(a.report).write_text(json.dumps(doc, indent=1) + "\n")
    for r in reports:
        for k in r["keys"]:
            print(f"{r['type']} {k['key']} changed={k['changed']} depth {k.get('old_depth', k.get('depth'))} -> {k['depth']}")
    for b in bad:
        print(f"UNFIXED {b['type']}: {b['error']}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
