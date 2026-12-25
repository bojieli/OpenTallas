#!/usr/bin/env python3
"""raw_fstart_gen.py (KV-LANDREACH 11-29, FABLE-KV-PV-CLKRST Row C CLAND-RAW-FSTART): stock qc_raw_branches_gen.gen_type on
types whose count-origin raw reset is itself a landing raw-branch stage (kv3_pv: cland_start_raw = cland_raw_o_5).

The stock generator needs every relay of the raw chain sited by an '@ (x, y)' comment in the bound RTL.  On KV native binds
the tree relays live in <type>_part.reset_tree.json (tree.relays: q, d, xy) and the branch stages u_cland_raw_<br>_<i> carry
no comment (their sites are the plan's landing_raw_branches[].stages[i].xy_um).  This wrapper only supplies those sites to
gen_type (same chain walk, same base pick, same L-path copies, 0 added cycles) and then:
  * keeps every existing landing_raw_branches branch; emits a generated branch only for an FSTART consumer that no existing
    branch serves (the stock delta tool refuses or replaces a type that already has branches);
  * folds a branch gen_type based on an existing branch's generated Q back onto that branch's original base (fold_back);
  * appends the branches (plan_ops.v1 'add .../landing_raw_branches/-').
  raw_fstart_gen.py PLAN BIND_RTL_DIR --rt RT --types RE --out-dir DIR --tag TAG [--hop H] [--need 300] [--base-plan PLAN]
(--base-plan: the plan whose sites the bound RTL was built from, default PLAN; the delta is applied to PLAN)."""
import argparse
import copy
import json
import re
import sys
from pathlib import Path


def ptr(*parts):
    return "/" + "/".join(str(p).replace("~", "~0").replace("/", "~1") for p in parts)


GEN = re.compile(r"^cland_raw_(\w+)_(\d+)$")


def fold_back(b, existing):
    """C0 bind EMIT 11-29 ('raw Q cland_raw_o_2: exactly one same-clk plain relay required' / 'cland_raw_o_0 is a generated raw
    branch net, not an original chain node'): the bound RTL already holds the existing branches, so gen_type can pick a
    generated branch Q as base / stage original, and the bind resolves raw nodes in the ORIGINAL body only.  Rebase such a
    branch on the existing branch's own base with a copy of that branch's stages 0..i in front (same relay count from the
    original chain node = same release cycle), and map every generated stage original back to its original."""
    def orig(net, seen=()):
        m = GEN.match(net)
        while m and m.group(1) in existing and net not in seen:
            seen += (net,)
            net = existing[m.group(1)]["stages"][int(m.group(2))]["original"]
            m = GEN.match(net)
        return net
    b = copy.deepcopy(b)
    for _ in range(8):
        m = GEN.match(b["base"])
        if not (m and m.group(1) in existing):
            break
        br, i = existing[m.group(1)], int(m.group(2))
        b["stages"] = copy.deepcopy(br["stages"][: i + 1]) + b["stages"]
        b["base"] = br["base"]
    else:
        raise SystemExit(f"{b['name']}: base fold-back did not terminate")
    for st in b["stages"]:
        st["original"] = orig(st["original"])
    left = [x for x in [b["base"]] + [st["original"] for st in b["stages"]] if GEN.match(x) and GEN.match(x).group(1) in existing]
    if left:
        raise SystemExit(f"{b['name']}: generated nets left after fold-back: {left}")
    return b


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("rtl_dir")
    for k in ("--rt", "--types", "--out-dir", "--tag"):
        ap.add_argument(k, required=True)
    ap.add_argument("--hop", type=float)
    ap.add_argument("--need", type=float, default=300.0)
    ap.add_argument("--base-plan")
    a = ap.parse_args(argv)
    sys.path.insert(0, str(Path(a.rt) / "tools" / "die_plan"))
    import qc_raw_branches_gen as G     # noqa: E402

    raw = json.loads(Path(a.plan).read_text())
    base = json.loads(Path(a.base_plan or a.plan).read_text())
    new = copy.deepcopy(raw)
    used = {r["type"] for r in raw["partitions"]}
    hop = a.hop if a.hop is not None else G._reset_hop_default()
    stock_relays = G.relays
    ops, rep, bad = [], {}, []
    rx = re.compile(a.types)
    for tn in sorted(t for t in raw["partition_types"] if rx.search(t) and t in used):
        bt = base["partition_types"][tn]
        brs = (bt.get("clock") or {}).get("landing_raw_branches") or []
        stage_xy = {f"cland_raw_{b['name']}_{i}": tuple(s["xy_um"]) for b in brs for i, s in enumerate(b.get("stages") or []) if s.get("xy_um")}
        try:
            f = Path(G.type_rtl(a.rtl_dir, tn))
        except G.GenError as e:
            rep[tn] = dict(error=str(e))
            continue
        rt_json = f.with_name(f.stem + ".reset_tree.json")
        tree = json.loads(rt_json.read_text())["tree"]["relays"] if rt_json.is_file() else []

        def relays(text, pins, _tree=tree, _stage=stage_xy):
            by_q = stock_relays(text, pins)
            for q, v in by_q.items():
                if v["xy"] is None and q in _stage:
                    v["xy"] = _stage[q]
            for r in _tree:
                if r["q"] not in by_q:
                    by_q[r["q"]] = dict(inst=r["name"], d=r["d"], xy=tuple(r["xy"]), module="ot_dp_rrelay")
            return by_q
        G.relays = relays
        try:
            res = G.gen_type(base, a.rtl_dir, tn, hop, a.need)
        except G.GenError as e:
            rep[tn] = dict(error=str(e))
            continue
        finally:
            G.relays = stock_relays
        nt = new["partition_types"][tn]
        cur = (nt.get("clock") or {}).get("landing_raw_branches") or []
        served = {c for b in cur for c in b.get("consumers") or []}
        names = {b["name"] for b in cur}
        existing = {b["name"]: b for b in cur}
        add = [fold_back(b, existing) for b in res["branches"] if not set(b["consumers"]) & served]
        for b in add:
            if b["name"] in names:
                bad.append(f"{tn}: branch name {b['name']} exists")
                continue
            if "landing_raw_branches" not in nt.setdefault("clock", {}):
                ops.append(dict(op="add", path=ptr("partition_types", tn, "clock", "landing_raw_branches"), value=[]))
                nt["clock"]["landing_raw_branches"] = []
            ops.append(dict(op="add", path=ptr("partition_types", tn, "clock", "landing_raw_branches", "-"), value=b))
            nt["clock"]["landing_raw_branches"].append(b)
        rep[tn] = dict(raw=res["raw"], raw_xy=res["raw_xy"], added=[dict(name=b["name"], base=b["base"], copies=len(b["stages"]),
                                                                        **{k: res["report"][b["consumers"][0]].get(k) for k in ("direct_um", "max_hop_um", "added_flops")})
                                                                   for b in add],
                       already_served=sorted(c for b in res["branches"] for c in b["consumers"] if c in served),
                       within_need=sorted(k for k, v in res["report"].items() if v.get("branch") is None and "base" not in v))
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"ops_{a.tag}.json").write_text(json.dumps(ops, indent=1) + "\n")
    (out / f"rep_{a.tag}.json").write_text(json.dumps(dict(rep=rep, refused=bad), indent=1) + "\n")
    n = sum(len(v.get("added", [])) for v in rep.values())
    print(f"raw_fstart_gen {a.tag}: {len(rep)} types, {n} branches, {len(ops)} ops, refused {len(bad)}")
    for tn, v in rep.items():
        if "error" in v:
            print(f"  {tn:26s} ERROR {v['error'][:200]}")
            continue
        if v["added"]:
            print(f"  {tn:26s} raw {v['raw']} @ {v['raw_xy']}: +{len(v['added'])} branches, worst direct "
                  f"{max(x['direct_um'] for x in v['added'])} um -> max hop {max(x['max_hop_um'] for x in v['added'])} um, "
                  f"+{sum(x['added_flops'] for x in v['added'])} flops; bases {sorted({x['base'] for x in v['added']})}; already served {len(v['already_served'])}")
    for b in bad:
        print("   REFUSE", b)
    if bad:
        return 2
    (out / f"plan_{a.tag}.json").write_text(json.dumps(new, indent=1) + "\n")
    print("wrote", out / f"plan_{a.tag}.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
