"""Apply a hand-authored "option rows" file (HEAD-FULL-DIE/EAST: c0hoist_optA_rows.json) to an UNSPLIT plan before the
split.  Every key it knows is applied and counted; a key it does not know is reported as not consumed, never ignored.

    apply_rows(plan, rows) -> (plan, report)

Keys: sources_add {type: [file]}, hd_lep0N_contents {inst: {module, params, bind}} (replace or add), bus_leaf {bus: leaf},
native_stage_groups_rename {literal leading text: replacement} (on group prefixes; a pattern that matches nothing is an error),
hd_lep0N_w_params {inst: {param: value}} (merged), type_split_contents / type_split_net_drivers (read by refloor.py)."""
import copy
import re

CONSUMED_HERE = ("sources_add", "hd_lep0N_contents", "bus_leaf", "native_stage_groups_rename", "hd_lep0N_w_params")
CONSUMED_ELSEWHERE = ("type_split_contents", "type_split_net_drivers", "event", "note")


class RowsError(ValueError):
    pass


def sync_native_heads(t, insts):
    """native_stage_groups.contents[] must equal the plan contents' module + params (landing_place requires it)"""
    ng = t.get("clock", {}).get("landing_contract", {}).get("native_stage_groups")
    if not ng:
        return 0
    heads = ng.setdefault("contents", [])
    by = {h["content"]: h for h in heads}
    n = 0
    for c in t["contents"]:
        if c["inst"] not in insts:
            continue
        head = dict(content=c["inst"], module=c["module"], params=copy.deepcopy(c.get("params", {})))
        if c["inst"] in by:
            by[c["inst"]].update(head)
        else:
            heads.append(head)
        n += 1
    return n


def apply_rows(plan, rows, type_name="hd_lep0N", west="hd_lep0N_w"):
    new = copy.deepcopy(plan)
    t = new["partition_types"][type_name]
    rep = dict(not_consumed=sorted(k for k in rows if k not in CONSUMED_HERE + CONSUMED_ELSEWHERE))
    for tn, files in rows.get("sources_add", {}).items():
        if tn == type_name:
            t["sources"] = list(t["sources"]) + [f for f in files if f not in t["sources"]]
    touched = set()
    for inst, row in rows.get("hd_lep0N_contents", {}).items():
        hit = [c for c in t["contents"] if c["inst"] == inst]
        if hit:
            hit[0].update(module=row["module"], params=copy.deepcopy(row["params"]), bind=copy.deepcopy(row["bind"]))
        else:
            t["contents"].append(dict(inst=inst, module=row["module"], status="new", bind=copy.deepcopy(row["bind"]),
                                      params=copy.deepcopy(row["params"])))
        touched.add(inst)
    buses = {b["name"]: b for b in t["buses"]}
    for bus, leaf in rows.get("bus_leaf", {}).items():
        if bus not in buses:
            raise RowsError(f"bus_leaf: {type_name} has no bus {bus}")
        buses[bus]["leaf"] = leaf
    groups = t.get("clock", {}).get("landing_contract", {}).get("native_stage_groups", {}).get("groups", [])
    renamed = {}
    for pat, repl in rows.get("native_stage_groups_rename", {}).items():
        n = 0                       # LITERAL: the keys are the escaped prefix text itself (u_core\\.u\\.g_c0i\\.), not a regex over it
        for g in groups:
            if g["prefix"].startswith(pat):
                g["prefix"] = repl + g["prefix"][len(pat):]
                n += 1
        if not n:
            raise RowsError(f"native_stage_groups_rename {pat!r} matches no group of {type_name}")
        renamed[pat] = n
    rep["groups_renamed"] = renamed
    rep["native_heads_synced"] = sync_native_heads(t, touched)
    tw = new["partition_types"][west]
    wt = set()
    for inst, params in rows.get("hd_lep0N_w_params", {}).items():
        hit = [c for c in tw["contents"] if c["inst"] == inst]
        if len(hit) != 1:
            raise RowsError(f"hd_lep0N_w_params: {west} has no content {inst}")
        hit[0]["params"].update(copy.deepcopy(params))
        wt.add(inst)
    rep["west_heads_synced"] = sync_native_heads(tw, wt)
    rep["contents_set"] = sorted(touched)
    rep["west_params_set"] = sorted(wt)
    return new, rep
