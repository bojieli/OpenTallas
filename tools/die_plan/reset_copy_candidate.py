#!/usr/bin/env python3
"""Review reset-spread rows for zero-cycle copies of an existing placed reset relay.

The stock spread report suggests a new stage. This converter independently
checks whether its regions can use copies of the existing driver instead.
Its guarded plan operations are private candidates for the normal plan gates
and a measured placement comparison. It only reads the baseline checkpoint.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
from reset_leg_plan import l1  # noqa: E402
import rst_spread_placed as spread  # noqa: E402

SAFE_TYPE = re.compile(r"[A-Za-z0-9_]+")
SAFE_KEY = re.compile(r"[A-Za-z0-9_./$\[\]:]+")
SYNC_NAME = re.compile(r"(?:rst|reset|arst|local_r|u_xrl|u_rr|u_crr)", re.I)
SHA = re.compile(r"[0-9a-f]{40}")


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def readback(odb, geom_sha, names, openroad, expected_module, sync_stages):
    with tempfile.TemporaryDirectory(prefix="ot-reset-copy-") as work:
        work = Path(work)
        (work / "names").write_text("".join(name + "\n" for name in sorted(names)))
        env = dict(os.environ, OT_RESET_COPY_ODB=str(odb.resolve()), OT_RESET_COPY_NAMES=str(work / "names"),
                   OT_RESET_COPY_READBACK=str(work / "readback"), OT_RESET_COPY_GEOM=str(work / "geom"),
                   OT_RST_TREE_SYNC_STAGES=str(sync_stages))
        result = subprocess.run([openroad, "-no_init", "-exit", str(HERE / "reset_copy_probe.tcl")],
                                env=env, capture_output=True, text=True)
        if result.returncode or not (work / "readback").is_file() or re.search(r"^Error:", result.stdout + "\n" + result.stderr, re.M):
            raise ValueError("OpenROAD reset readback failed: " + (result.stderr or result.stdout)[-2000:])
        if sha256(work / "geom") != geom_sha:
            raise ValueError("placed geometry differs from the exact checkpoint readback")
        checked = defaultdict(lambda: {"inputs": {}, "loads": []})
        records = (work / "readback").read_text().splitlines()
        if not records or records[0] != "B\t" + expected_module:
            actual = records[0].removeprefix("B\t") if records else "(unknown)"
            raise ValueError(f"checkpoint top {actual!r} differs from frozen module {expected_module!r}")
        for line in records[1:]:
            code, name, *values = line.split("\t")
            record = checked[name]
            if code == "R":
                record["reason"] = values[0]
            elif code == "A":
                master, parity, chain, x, y = values
                record.update(master=master, inversion=int(parity), chain=chain.split(",") if chain else [],
                              data_source_xy=[float(x), float(y)])
            elif code == "I":
                record["inputs"][values[0]] = values[1]
            elif code == "L":
                record["loads"].append(tuple(values))
        if set(checked) != names:
            raise ValueError("incomplete OpenROAD reset readback")
    return checked


def score_regions(row, by_name, grid, loads):
    relays = row.get("relays", [])
    expected = set(loads)
    proposal = {(r["sink"], r["pin"]): (r["from_net"], r["to_relay"]) for r in row.get("rehome", [])}
    if len(expected) != len(loads) or len({n for n, _ in loads}) != len(loads):
        raise ValueError("multiple input pins share a sink instance")
    if set(proposal) != expected or len(proposal) != len(row.get("rehome", [])):
        raise ValueError("proposal does not match the exact reset load set")
    names = {r["name"] for r in relays}
    if len(names) < 2 or len(names) != len(relays):
        raise ValueError("need unique relay regions for a split")
    groups = []
    seen = set()
    for relay in relays:
        sinks = relay["sinks"]
        if not sinks or len(sinks) != len(set(sinks)) or seen.intersection(sinks):
            raise ValueError("ambiguous relay region sink assignment")
        actual = {name for (name, _), route in proposal.items() if route == (row["net"], relay["name"])}
        if set(sinks) != actual:
            raise ValueError("relay region differs from the proposed sink assignment")
        seen.update(sinks)
        points = [(name, ((by_name[name][2] + by_name[name][4]) / 2, (by_name[name][3] + by_name[name][5]) / 2))
                  for name in sinks]
        x, y, r = (relay.get(k) for k in ("x", "y", "row"))
        valid = all(type(v) in (float, int) and math.isfinite(v) for v in (x, y)) and type(r) is int
        valid = valid and abs(y - grid.y0 - r * spread.ROW_H) <= 0.0001
        valid = valid and abs((x - grid.x0) / spread.SITE_W - round((x - grid.x0) / spread.SITE_W)) <= 0.002
        site = (x, y) if valid and grid._free(r, x, spread.RELAY_W) else None
        groups.append((relay["name"], points, site))
    return groups


def split_aliases(name):
    # rs_split_all indexes both full and one-prefix-short names.
    name = re.sub(r"\$_[A-Za-z0-9_]*$", "", name.replace("\\", ""))
    name = re.sub(r"^(u_(?:y|lk)_xd_.*)_k([0-9]+)_([0-9]+)([.]|$)", r"\1_\2_\3\4", name)
    full = name.replace("/", ".")
    short = re.sub(r"^[^./]*[./]", "", name).replace("/", ".")
    return full, short


def split_key(name):
    full, short = split_aliases(name)
    return short if full.startswith("u_bound.") else full


def row_gate_ops(typ, type_name, split, sites):
    path = "/partition_types/" + type_name.replace("~", "~0").replace("/", "~1")
    updates = {"relay_split": split, "relay_sites": sites}
    if updates.keys() <= typ.keys():
        return [dict(op="replace", path=f"{path}/{name}", old=typ[name], value=value)
                for name, value in updates.items()]
    # Stock row_gate has replacement semantics. Guard the existing type when
    # adding optional keys so a stale row cannot insert them into a changed type.
    return [dict(op="replace", path=path, old=typ, value={**typ, **updates})]


def guarded_copy(row, source, probe, by_name, grid, typ, type_name, root_counts, reach):
    if "reason" in probe:
        raise ValueError(probe["reason"])
    raw = source[6]
    flop = split_key(raw)
    if not SAFE_KEY.fullmatch(flop) or root_counts[flop] != 1:
        raise ValueError("ambiguous plan key for the original relay")
    if any(split_key(r["flop"]) == flop for r in typ.get("relay_split") or []):
        raise ValueError("an existing split already owns the source")
    groups = score_regions(row, by_name, grid, probe["loads"])
    at = ((source[2] + source[4]) / 2, (source[3] + source[5]) / 2)
    ranked = sorted(groups, key=lambda g: (max(l1(at, xy) for _, xy in g[1]), g[0]))
    retained, *copied = ranked
    before = max(l1(at, xy) for _, points, _ in groups for _, xy in points)
    after = max(l1(at, xy) for _, xy in retained[1])
    old_sites = typ.get("relay_sites")
    new_sites = dict(old_sites or {})
    planned = {split_key(n) for n in new_sites}
    source_input = probe["data_source_xy"]
    copy_sites = []
    clones = []
    evidence = []
    for index, (_, points, site) in enumerate(copied, 1):
        if site is None:
            raise ValueError("copy region has no verified free site")
        if any(abs(site[0] - x) < spread.RELAY_W and abs(site[1] - y) < spread.ROW_H for x, y in copy_sites):
            raise ValueError("proposed copy sites overlap")
        copy_sites.append(site)
        name = f"{flop}__rs{index}"
        sinks = sorted(split_key(n) for n, _ in points)
        if name in planned or root_counts[name] or any(not SAFE_KEY.fullmatch(k) or root_counts[k] != 1 for k in sinks):
            raise ValueError("source or sink aliases collide with an existing instance or seat")
        output_leg = max(l1(site, xy) for _, xy in points)
        input_leg = l1(source_input, site)
        after = max(after, output_leg, input_leg)
        clones.append({"name": name, "sinks": sinks})
        new_sites[name] = list(site)
        evidence.append(dict(copy=name, output_reach_um=round(output_leg, 2), estimated_d_reach_um=round(input_leg, 2)))
    if after > reach or after >= before:
        raise ValueError(f"copy does not fit reach budget ({before:.2f} -> {after:.2f} um)")
    retained_sinks = {name for name, _ in retained[1]}
    old_split = typ.get("relay_split")
    return dict(
        kind="reset-copy", identifier=row["net"], cycles_added=0, storage_added=len(clones),
        automatic_launch=False,
        ops=row_gate_ops(typ, type_name, [*(old_split or []), {"flop": flop, "clones": clones}],
                         dict(sorted(new_sites.items()))),
        evidence=dict(original=raw, original_site=list(at), worst_reset_before_um=round(before, 2),
                      worst_new_leg_um=round(after, 2), reach_um=reach, copies=evidence,
                      clone_input_signature=probe["inputs"], clone_master=probe["master"],
                      output_inversion=probe["inversion"], output_chain=probe["chain"],
                      retained_sinks=sorted(retained_sinks),
                      moved_reset_pins=sorted([name, pin] for name, pin in probe["loads"]
                                              if name not in retained_sinks)),
        required_physical_proof=["rs_lockstep.py PASS on candidate and baseline", "scoped placement and CTS reset timing"],
    )


def evaluate(plan, type_name, geom, rows, odb_probe, reach=spread.REACH_UM):
    typ = plan["partition_types"][type_name]
    grid = spread.Grid(geom)
    outcomes, candidates = [], []
    by_name = {x[6]: x for x in geom["cells"].values()}
    root_counts = Counter(k for n in by_name for k in set(split_aliases(n)))
    reset_roots = {(net, driver) for net, driver, *_ in spread.reset_nets(geom)}
    sources = Counter(row["driver"] for row in rows)
    for row in rows:
        driver = row["driver"]
        source = geom["cells"].get(int(driver[1:])) if re.fullmatch(r"i[0-9]+", driver) else None
        why = "proposal would require a new stage or lacks a qualified existing reset driver"
        if source and source[6] in odb_probe and SYNC_NAME.search(source[6]):
            try:
                if (row["net"], driver) not in reset_roots:
                    raise ValueError("proposal reset root differs from the placed geometry")
                if sources[driver] != 1:
                    raise ValueError("driver appears in multiple proposal rows")
                candidate = guarded_copy(row, source, odb_probe[source[6]], by_name, grid, typ, type_name,
                                         root_counts, reach)
            except (KeyError, TypeError, ValueError) as error:
                why = str(error)
            else:
                candidates.append(candidate)
                outcomes.append(dict(identifier=row["net"], status="candidate"))
                continue
        outcomes.append(dict(identifier=row["net"], status="report-only", reason=why))
    return outcomes, candidates


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    for key in ("plan", "geom", "rows", "odb", "freeze", "out"):
        ap.add_argument(f"--{key}", type=Path, required=True)
    ap.add_argument("--type", required=True)
    ap.add_argument("--source-commit", required=True)
    ap.add_argument("--runtime-commit", required=True, help="full SHA of the promoted runtime")
    ap.add_argument("--runtime-pin", type=Path, required=True, help="ordinary KIT/.rt_pin_run.json receipt")
    ap.add_argument("--openroad", default="openroad")
    args = ap.parse_args(argv)
    try:
        if not all(SHA.fullmatch(c) for c in (args.source_commit, args.runtime_commit)) or not SAFE_TYPE.fullmatch(args.type):
            raise ValueError("use full source and runtime commits and a valid partition type")
        kit = args.runtime_pin.resolve().parent
        if (args.runtime_pin.name != ".rt_pin_run.json" or args.freeze.resolve() != kit / "freeze.json"
                or args.odb.name != "3_place.odb" or not args.odb.resolve().is_relative_to(kit / "run" / "results")):
            raise ValueError("runtime pin, partition freeze and 3_place.odb must belong to the same kit")
        paths = {k: getattr(args, k) for k in ("plan", "geom", "rows", "odb", "freeze", "runtime_pin")}
        paths["kit_plan"] = kit / "kit_plan.json"
        if args.out.resolve() in {p.resolve() for p in paths.values()}:
            raise ValueError("output must differ from all inputs")
        hashes = {k: sha256(p) for k, p in paths.items()}
        if hashes["plan"] != hashes["kit_plan"]:
            raise ValueError("generated kit plan differs from the requested live plan")
        runtime_pin = json.loads(args.runtime_pin.read_bytes())
        if runtime_pin.get("sha") != args.runtime_commit or runtime_pin.get("sha12") != args.runtime_commit[:12]:
            raise ValueError("placed kit runtime differs from the promoted runtime")
        plan = json.loads(args.plan.read_bytes())
        freeze = json.loads(args.freeze.read_bytes())
        if freeze.get("schema") != "opentallas.partition_freeze.v1" or freeze.get("type") != args.type:
            raise ValueError("frozen partition type differs from the requested type")
        die, typ = plan["die"], plan["partition_types"][args.type]
        module = freeze["reset_contract"]["module"]
        if not module or (freeze["die"], freeze["outline_um"], module) != (die["name"], typ["outline_um"], typ["module"]):
            raise ValueError("freeze receipt does not match the plan die, module and outline")
        reach = min(die["reach_um"], spread.REACH_UM)
        if not math.isfinite(reach) or reach <= 0:
            raise ValueError("invalid plan reach")
        sync_stages = max(plan.get("reset", {}).get("sync_stages", 2), (typ.get("reset") or {}).get("sync_stages", 2))
        proposal = json.loads(args.rows.read_bytes())
        if proposal.get("schema") != 1 or proposal.get("check") != spread.CHECK:
            raise ValueError("expected a stock rst_spread_proposal.json")
        rows = proposal["nets"]
        if any(r.get("kind") != "ot_rst_relay" or r.get("depth") != 1 or r.get("equal_depth") is not True for r in rows):
            raise ValueError("unexpected reset-spread proposal shape")
        geom = spread.parse_geom(args.geom)
        names = {geom["cells"][int(r["driver"][1:])][6] for r in rows
                 if re.fullmatch(r"i[0-9]+", r["driver"]) and int(r["driver"][1:]) in geom["cells"]}
        if any("\n" in n or "\t" in n for n in names):
            raise ValueError("invalid instance name in placement evidence")
        openroad = shutil.which(args.openroad)
        if not openroad:
            raise ValueError(f"OpenROAD not found: {args.openroad}")
        probe = readback(args.odb, hashes["geom"], names, openroad, module, sync_stages)
        outcomes, candidates = evaluate(plan, args.type, geom, rows, probe, reach)
        if any(sha256(p) != hashes[k] for k, p in paths.items()):
            raise ValueError("input changed during review")
        hashes.update(openroad=sha256(Path(openroad)), guard=sha256(HERE / "rst_tree.tcl"),
                      reset_copy_probe=sha256(HERE / "reset_copy_probe.tcl"),
                      producer=sha256(Path(__file__)), readback=hashlib.sha256(json.dumps(probe, sort_keys=True).encode()).hexdigest())
        report = dict(schema_version=1, die=die["name"], type=args.type, source_commit=args.source_commit,
                      runtime_commit=args.runtime_commit, inputs=hashes, rows=outcomes, candidates=candidates)
        with args.out.open("x") as out:
            out.write(json.dumps(report, indent=2, sort_keys=True) + "\n")
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as error:
        ap.exit(2, f"reset_copy_candidate: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
