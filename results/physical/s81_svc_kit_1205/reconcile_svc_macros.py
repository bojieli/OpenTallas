"""Check/repair literal macro placement names in a private archived S81 lo t3 kit.

Reads the kit's OpenROAD write_verilog export (1_synth_odb.v), all macro LEFs,
plan and bound-path receipt. Changes only macro names, after verifying a
bijection including the expected master. No netlist or plan changes.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

PLACEMENT = re.compile(r"(?m)^place_macro[ \t]+-macro_name[ \t]+\{([^}\n]+)\}")
INSTANCE = re.compile(r"^\s*(\w+)\s+\\?(\S+)\s+\(")
GENERATED_SCOPE = re.compile(r"\.genblk\d+(?=\.)")


def planned_masters(plan, bindings):
    rows = {}
    for entry in plan["contents"] + plan["hard_cores"]:
        if not entry.get("lef"):
            continue
        name = entry.get("physical_inst", entry["inst"])
        master = entry.get("physical_master", entry["module"])
        if name in rows and rows[name] != master:
            raise ValueError(f"conflicting plan masters for {name}")
        rows[name] = master
    for entry in bindings:
        name, master = entry["physical_inst"], entry["physical_master"]
        original = entry["inst"]
        key = original if original in rows else name
        if rows.get(key) != master or (name in rows and rows[name] != master):
            raise ValueError(f"bound-path receipt and plan disagree on {original}")
        del rows[key]
        rows[name] = master
    return rows


def bound_masters(netlist, masters):
    rows = {}
    for line in netlist:
        match = INSTANCE.match(line)
        if match and match[1] in masters:
            master, name = match.groups()
            if name in rows:
                raise ValueError(f"duplicate bound instance {name}")
            rows[name] = master
    return rows


def macro_mapping(planned, bound):
    aliases = defaultdict(list)
    for name, master in bound.items():
        aliases[GENERATED_SCOPE.sub("", name), master].append(name)
    mapping = {}
    for name, master in planned.items():
        candidates = [name] if bound.get(name) == master else aliases[name, master]
        if len(candidates) != 1:
            raise ValueError(f"{name} ({master}) has {len(candidates)} matching bound instances")
        mapping[name] = candidates[0]
    if set(mapping.values()) != set(bound) or len(mapping) != len(bound):
        raise ValueError("plan and bound macro inventory differ")
    return mapping


def reconcile(source, planned, bound):
    mapping = macro_mapping(planned, bound)
    prior = {actual: planned_name for planned_name, actual in mapping.items()}
    seen = set()
    changes = []

    def replace(match):
        name = match[1].replace(r"\[", "[").replace(r"\]", "]")
        key = name if name in mapping else prior.get(name)
        if key is None or key in seen:
            raise ValueError(f"unknown or duplicate placement {name}")
        seen.add(key)
        new = mapping[key]
        if name == new:
            return match[0]
        changes.append(dict(old=name, new=new, master=planned[key]))
        escaped = new.replace("[", r"\[").replace("]", r"\]")
        return match[0][:match.start(1) - match.start()] + escaped + "}"

    fixed = PLACEMENT.sub(replace, source)
    if seen != set(planned):
        raise ValueError(f"missing placements: {sorted(set(planned) - seen)}")
    return fixed, changes


def reconcile_pdn(source, mapping):
    """Rewrite complete anchored instance selectors, preserving grid membership."""
    def selector(name):
        return "{^" + re.escape(name) + "$}"

    fixed = source
    changes = []
    for old, new in mapping.items():
        if old == new:
            continue
        before, after = selector(old), selector(new)
        if fixed.count(before) + fixed.count(after) != 1:
            raise ValueError(f"missing or duplicate PDN selector for {old}")
        if before in fixed:
            fixed = fixed.replace(before, after)
            changes.append(dict(old=old, new=new))
    return fixed, changes


def replace_file(path, content):
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as tmp:
        tmp.write(content)
    replacement = Path(tmp.name)
    replacement.chmod(path.stat().st_mode)
    replacement.replace(path)


def write_projection(path, document):
    if path.exists():
        if json.loads(path.read_text()) != document:
            raise ValueError(f"existing projection differs: {path}")
        return
    with path.open("x") as outfile:
        json.dump(document, outfile, separators=(",", ":"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kit", type=Path)
    parser.add_argument("--write", action="store_true", help="apply verified corrections to this private kit")
    parser.add_argument("--project-plan", type=Path, help="write a derived full plan for --plan preflight")
    args = parser.parse_args()
    kit = args.kit
    if kit.name != "svc_lo_dsdv_svc_rs__t3":
        parser.error("this repair targets svc_lo_dsdv_svc_rs__t3")
    plan_file = kit / "kit_plan.json"
    document = json.loads(plan_file.read_text())
    plan = document["partition_types"][kit.name]
    bindings = json.loads((kit / "bound_macro_paths.json").read_text())["rows"]
    planned = planned_masters(plan, bindings)
    masters = set()
    for path in (kit / "macros").glob("*.lef"):
        with path.open() as lef:
            masters.update(line.split()[1] for line in lef if line.startswith("MACRO "))
    if not set(planned.values()) <= masters:
        raise ValueError("a planned master lacks its staged LEF")
    with (kit / "1_synth_odb.v").open() as netlist:
        bound = bound_masters(netlist, masters)
    script = kit / "macro_place.tcl"
    source = script.read_text()
    fixed, changes = reconcile(source, planned, bound)
    mapping = macro_mapping(planned, bound)
    pdn = kit / "pdn.tcl"
    pdn_source = pdn.read_text()
    pdn_fixed, pdn_changes = reconcile_pdn(pdn_source, mapping)
    if args.project_plan:
        if args.project_plan.resolve() == plan_file.resolve():
            parser.error("choose a new output path for the projected plan")
        for entry in plan["contents"] + plan["hard_cores"]:
            name = entry.get("physical_inst", entry["inst"])
            if name in mapping and mapping[name] != name:
                entry.update(physical_inst=mapping[name], physical_master=planned[name])
        write_projection(args.project_plan, document)
    if args.write:
        if fixed != source:
            replace_file(script, fixed)
        if pdn_fixed != pdn_source:
            replace_file(pdn, pdn_fixed)
    print(json.dumps(dict(kit=kit.name, planned=len(planned), bound=len(bound),
                          changes=changes, pdn_changes=pdn_changes,
                          pdn_source_sha256=hashlib.sha256(pdn_source.encode()).hexdigest(),
                          pdn_output_sha256=hashlib.sha256(pdn_fixed.encode()).hexdigest(),
                          source_sha256=hashlib.sha256(source.encode()).hexdigest(),
                          output_sha256=hashlib.sha256(fixed.encode()).hexdigest()), indent=2))


if __name__ == "__main__":
    main()
