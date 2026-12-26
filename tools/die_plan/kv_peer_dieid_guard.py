#!/usr/bin/env python3
"""KV-PEER 12-26: refuse a kv3_hub_Wi / qkd_hr_core_peer build in which only one side has die_id.

qkd_hr_core_peer with rank fixed at 0 makes every one of the eight KV dies act as die 0.  The repair is an option,
OT_KV_PEER_DIEID: the core then has a die_id[2:0] port and the hub parent connects the hub's die_id to it.  One side
alone elaborates quietly (the core pins stay open, or the parent connects nothing), so both builds stop here:

  hub   every plan hard_cores row of module qkd_hr_core_peer: asbuilt.defines has the define <=> the row's pins_file
        (and LEF, when it exists) has die_id[0..2]
  core  core json port die_id <=> recipe define <=> the plan row's pins_file pins <=> (plan with asbuilt) the hub
        define; with the port, bind/kv_host_wi/parent.sv must connect .die_id(die_id) under the define

A build in which NEITHER side has die_id (the old core in the old plan) passes: this guard cannot see that.
"""
import json
import re
from pathlib import Path

DEFINE = "OT_KV_PEER_DIEID"
MODULE = "qkd_hr_core_peer"
BITS = {"die_id[0]", "die_id[1]", "die_id[2]"}
PARENT = "physical/die_plan/qwen_kvsys/bind/kv_host_wi/parent.sv"
CONNECT = re.compile(r"\b" + MODULE + r"\s+host__" + MODULE + r"\s*\(\s*`ifdef\s+" + DEFINE +
                     r"\s+\.die_id\(die_id\),\s*`endif")
INSTANCE = re.compile(r"\b" + MODULE + r"\s+host__" + MODULE + r"\s*\((.*?)\);", re.S)


def connected(parent_text):
    """the hub's die_id[2:0] reaches the core: exactly `.die_id(die_id)` (not open, not tied, not another net)"""
    body = INSTANCE.search(parent_text)
    return bool(body) and re.findall(r"\.die_id\s*\(\s*([^()]*?)\s*\)", body[1]) == ["die_id"]


class PeerDieIdError(ValueError):
    pass


def defined(defines):
    return any(str(d).removeprefix("-D").split("=")[0] == DEFINE for d in defines or [])


def has_die_id(names, where):
    got = {n for n in names if n.split("[")[0] == "die_id"}
    if got and got != BITS:
        raise PeerDieIdError(f"{where}: die_id pins are {sorted(got)}, expected {sorted(BITS)}")
    return bool(got)


def pins_file_has(path):
    return has_die_id((p["name"] for p in json.loads(Path(path).read_text())["pins"]), path)


def lef_has(path):
    return has_die_id((s[1] for s in map(str.split, Path(path).read_text().splitlines())
                       if len(s) >= 2 and s[0] == "PIN"), path)


def row_errors(row, hub_on, plan_dir, lef=None):
    """-> list of one-sided findings of one hub hard_cores row"""
    errs, views = [], []
    pf = row.get("pins_file")
    if pf and (Path(plan_dir) / pf).is_file():
        views.append((f"pins_file {pf}", pins_file_has(Path(plan_dir) / pf)))
    if lef and Path(lef).is_file():
        views.append((f"LEF {lef}", lef_has(lef)))
    if hub_on and not views:
        errs.append(f"{row['inst']}: {DEFINE} is set but neither pins_file nor LEF can be read")
    for what, core_on in views:
        if core_on != hub_on:
            errs.append(f"{row['inst']}: {what} {'has' if core_on else 'lacks'} die_id[2:0] but asbuilt.defines "
                        f"{'has' if hub_on else 'lacks'} {DEFINE}")
    return errs


def check_hub(plan, asbuilt, plan_dir, base):
    """raises PeerDieIdError when a plan row of the core and the hub defines disagree, or the define is set and the
    hub parent leaves die_id open or tied; no such row = nothing to check"""
    errs = []
    on = defined(asbuilt.get("defines"))
    for tname, t in (plan.get("partition_types") or {}).items():
        for row in t.get("hard_cores") or []:
            if row.get("module") != MODULE:
                continue
            lef = row.get("lef")
            if lef and not Path(lef).is_absolute():
                lef = Path(base) / lef
            errs += [f"{tname} {e}" for e in row_errors(row, on, plan_dir, lef)]
            if on:
                listed = [f for f in asbuilt.get("files") or [] if str(f).endswith("bind/kv_host_wi/parent.sv")]
                for f in listed or [PARENT]:
                    path = Path(f) if Path(f).is_absolute() else Path(base) / f
                    if not path.is_file() or not connected(path.read_text()):
                        errs.append(f"{tname} {row['inst']}: {f} does not connect .die_id(die_id) "
                                    "(missing, open or tied)")
    if errs:
        raise PeerDieIdError("KV-PEER die_id one-sided: " + "; ".join(errs))


def check_core(cj, rec, plan, row, plan_dir, repo):
    """qkd_hr_core_peer core kit: raises PeerDieIdError unless core json, recipe, plan pins and hub agree"""
    if cj["module"] != MODULE:
        return
    sides = {"core json port die_id": "die_id" in cj["port_decl"],
             f"recipe define {DEFINE}": defined(rec.get("defines")),
             f"plan pins_file {row.get('pins_file')} die_id pins": pins_file_has(Path(plan_dir) / row["pins_file"])}
    if "asbuilt" in plan:
        sides[f"plan asbuilt.defines {DEFINE}"] = defined(plan["asbuilt"].get("defines"))
    if len(set(sides.values())) != 1:
        raise PeerDieIdError("KV-PEER die_id one-sided: " +
                             ", ".join(f"{k}={'yes' if v else 'NO'}" for k, v in sides.items()))
    if "die_id" in cj["port_decl"] and not CONNECT.search((Path(repo) / PARENT).read_text()):
        raise PeerDieIdError(f"KV-PEER die_id one-sided: {PARENT} does not connect .die_id(die_id) to the core "
                             f"under `ifdef {DEFINE}")
