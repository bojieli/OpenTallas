"""Run the t26 merged deck with only identified ROMs permitted to be empty."""
import argparse
import importlib.util
import json
import re
from pathlib import Path


def inventory(tool, kit, plan):
    core_paths = dict(plan["cores"])
    names = {tool.macro_name(lef) for lef in plan["lefs"]}
    used = set()
    if plan["parent_def"]:
        with open(plan["parent_def"]) as stream:
            components = False
            for line in stream:
                if not components:
                    components = line.startswith("COMPONENTS ")
                elif line.startswith("END COMPONENTS"):
                    break
                elif line.lstrip().startswith("- "):
                    fields = line.split()
                    if len(fields) >= 3 and fields[2] in names:
                        used.add(fields[2])
    missing = used.difference(core_paths)
    nested = set()
    for master in used.intersection(core_paths):
        meta = Path(core_paths[master] + ".json")
        if meta.exists():
            nested.update(json.loads(meta.read_text()).get("empty_cells", []))
    empty = (missing | nested).difference(core_paths)
    allowed = sorted(m for m in empty if re.match(r"^ot_(?:ds)?rom_", m))
    return {"parent_def": plan["parent_def"], "kit": str(kit), "used": sorted(used),
            "streamed": sorted(used.intersection(core_paths)), "allowed_rom": allowed,
            "missing_non_rom": sorted(empty.difference(allowed))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kit", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    a = parser.parse_args()
    path = a.kit / "merged_gds_drc.py"
    spec = importlib.util.spec_from_file_location("t26_merged_deck", path)
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    plan = tool.kit_plan(a.kit)
    if not plan["parent_def"] or not plan["design"]:
        raise SystemExit("Missing final DEF or design name")
    result = inventory(tool, a.kit, plan)
    a.out.mkdir(exist_ok=True, parents=True)
    (a.out / "rom_only_inventory.json").write_text(json.dumps(result, indent=2) + "\n")
    args = ["run", "--local", "--parent-def", plan["parent_def"], "--design", plan["design"],
            "--out", str(a.out), "--allow-empty", "|".join("^" + re.escape(n) + "$" for n in result["allowed_rom"])]
    for lef in plan["lefs"]:
        args.extend(["--lef", lef])
    for master, gds in plan["cores"]:
        args.extend(["--core", master + "=" + gds])
    rc = tool.main(args)
    if result["missing_non_rom"]:
        print("Missing non-ROM geometry", ", ".join(result["missing_non_rom"]))
        return 2
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
