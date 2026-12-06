"""Run a filled-core merged DRC only with explicit source-pinned layout mappings."""
import json
import os
from collections import Counter
import re
import subprocess
import sys
from pathlib import Path

kit, pack, out = map(Path, sys.argv[1:])
instances = json.loads((kit / "bound_macro_paths.json").read_text())["rows"]
masters = {i["physical_master"] for i in instances}
sram = "ot_sram_1r1w_512x128_m4_r0c0"
core_map = json.loads((pack / "core_map.json").read_text())
required = masters - {sram}
missing = sorted(required - set(core_map))
if missing:
    (out / "owner_status.json").write_text(json.dumps({"status":"UNVERIFIABLE", "missing_logic":missing}, indent=2))
    sys.exit(f"Missing routed logic GDS for {missing}")
if set(core_map) - masters:
    sys.exit("Core map contains unrelated masters")
args = [sys.executable, "-I", str(kit / "merged_gds_drc.py"), "run", "--local", "--parent-def",
        str(kit / "run/results/asap7/dp_ot_s81sl_leaf__t74/base/6_final.def"),
        "--design", "s81p_ot_s81sl_leaf__t74", "--deck", "beol", "--out", str(out / "merged")]
nested = {}
for m,path in sorted(core_map.items()):
    gds = (pack / path).resolve(strict=True)
    if not gds.is_relative_to(pack) or gds.suffix != ".gds":
        sys.exit(f"Expected private pack GDS for {m}: {gds}")
    meta = json.loads(Path(str(gds) + ".json").read_text())
    if meta["master"] != m:
        sys.exit(f"Pack metadata master mismatch for {m}")
    nested[m] = [n for n in meta["empty_cells"] if not n.startswith("VIA_") and not n.endswith("_DEF_FILL")]
    args.extend(["--core", f"{m}={gds}"])
for lef in sorted((kit / "macros").glob("*.lef")):
    args.extend(["--lef", str(lef)])
allowed_memory = ({sram} if sram not in core_map else set())
allowed_memory.update(n for names in nested.values() for n in names)
bad = sorted(n for n in allowed_memory if not re.fullmatch(r"ot_(?:sram_[0-9]r[0-9]w_|rom_)[0-9]+x[0-9]+(?:_[A-Za-z0-9_]+)?", n))
if bad:
    sys.exit(f"Missing nested non-memory geometry: {bad}")
# Use the native kit binding fingerprint so the fresh deck result can be rejudged.
sys.path.insert(0, str(kit))
import merged_gds_drc
os.environ["OT_CORE_GDS_PACK"] = str(pack / "verified")
native = merged_gds_drc.kit_plan(kit)
native_cores = {m: Path(g).resolve() for m, g in native["cores"]}
if native_cores != {m: (pack / path).resolve() for m, path in core_map.items()}:
    raise ValueError("The verified pack does not match exact kit LEF hashes")
if set(native["allow_empty"].split("|")) != {re.escape(n) for n in allowed_memory}:
    raise ValueError("Native empty-macro allowlist disagrees with the audited hierarchy")
if native["allow_empty"]:
    args.extend(["--allow-empty", native["allow_empty"]])
report = dict(merged_status="PENDING",
              strict_allowed_empty="ROM and generated SRAM in this kit", conditional_empty_memory=sorted(allowed_memory),
              top_empty_sram_instances=[i["physical_inst"] for i in instances if i["physical_master"] == sram and sram not in core_map],
              empty_nested_leaf_names={m:n for m,n in nested.items() if n}, logic_masters=sorted(required))
status = out / "owner_status.json"
status.write_text(json.dumps(report, indent=2))
witness_file = pack / "witness_map.json"
if witness_file.exists():
    db_map = {}
    for m, file in json.loads(witness_file.read_text()).items():
        db = (pack / file).resolve(strict=True)
        if not db.is_relative_to(pack) or db.suffix != ".odb" or m not in core_map:
            sys.exit(f"Invalid private witness mapping for {m}")
        db_map[m] = str(db)
    bound_map = out / "witness_map.json"
    bound_map.write_text(json.dumps(db_map, indent=2))
    os.environ["OT_MDRC_CORE_ODB_MAP"] = str(bound_map)
rc = subprocess.call(args)
record = json.loads((out / "merged/verdict.json").read_text())
gds = out / "merged/merged.gds"
if gds.is_file():
    inv = out / "empty_hierarchy.json"
    subprocess.run(["klayout", "-b", "-r", "/audit/inventory_pya.py", "-rd", f"gds_path={gds}",
                    "-rd", "design_name=s81p_ot_s81sl_leaf__t74", "-rd", f"policy_path={status}",
                    "-rd", f"count_path={inv}"], check=True)
    report["streamed_empty_inventory"] = json.loads(inv.read_text())
    if report["streamed_empty_inventory"]["unmodelled_nonmemory"]:
        rc = 1
    if (out / "merged/compare_windows.json").exists():
        cmp = json.loads((out / "merged/compare_windows.json").read_text())
        report["raw_geometry"] = {k:cmp.get(k) for k in ("merged_markers", "new_hardcore", "new_parent", "new_unchecked", "per_category", "parent_only_markers", "macros_only_markers", "windows")}
markers = out / "merged/new_markers.jsonl"
if markers.exists():
    by_zone, by_category = Counter(), Counter()
    with markers.open() as f:
        for line in f:
            m = json.loads(line)
            by_zone[m["zone"]] += m["count"]
            by_category[m["category"]] += m["count"]
    report["new_markers_before_witness"] = {"by_zone":dict(by_zone), "by_category":dict(by_category)}
cells = out / "merged/parent_cells.json"
if cells.exists():
    footprint_tool = Path("/audit/footprints/footprints.py")
    nested_source = Path("/audit/footprints/child_boxes/nested.json")
    boxes = json.loads(nested_source.read_text())
    receipts = json.loads((pack / "core_receipts.json").read_text())
    sources = {r["master"]:r["source_odb_sha256"] for r in receipts if any(n.startswith("ot_sram_") for n in r["nested_empty"])}
    if {m:v["odb_sha256"] for m,v in boxes.items()} != sources:
        raise ValueError("nested SRAM footprints not bound to selected logic layouts")
    footprints_dir = out / "sram_footprints"
    cmd = [sys.executable, "-B", str(footprint_tool), "--kit", str(kit), "--def",
           str(kit / "run/results/asap7/dp_ot_s81sl_leaf__t74/base/6_final.def"), "--cells", str(cells),
           "--nested", str(nested_source), "--out", str(footprints_dir)]
    if markers.exists():
        cmd += ["--markers", str(markers)]
    subprocess.run(cmd, check=True)
    fp = json.loads((footprints_dir / "summary.json").read_text())
    report["sram_footprint_audit"] = {k:fp.get(k) for k in ("by_master", "invalid_native_bboxes", "examined_markers",
                                                              "markers_overlapping_sram", "zone_transitions")}
report.update(tool_verdict=record.get("verdict"), problems=record.get("problems"),
              new_hardcore=record.get("new_hardcore"), new_parent=record.get("new_parent"),
              new_unchecked=record.get("new_unchecked"))
if rc or record.get("verdict") != "PASS":
    report["merged_status"] = "FAILED_OR_INCOMPLETE"
else:
    report["merged_status"] = "PASS"
status.write_text(json.dumps(report, indent=2) + "\n")
sys.exit(rc)
