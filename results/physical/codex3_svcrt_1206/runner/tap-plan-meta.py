"""Identify the clock window basis of the corrected t4 physical inputs."""
import json
from pathlib import Path

kind = "svc_hi_dsdv_svc_rs__t4"
plan = json.loads(Path("inputs/candidate-plan.json").read_bytes())
clock = plan["clock"]
typ = plan["partition_types"][kind]["clock"]
record = {"type": kind, "global_clock_keys": sorted(clock), "type_clock_keys": sorted(typ)}
for key in ("tap_window", "tap_offset", "tap_sites_um"):
    section = clock.get(key) or {}
    if not isinstance(section, dict):
        record[key] = section
        continue
    record[key] = {}
    for field, value in section.items():
        if isinstance(value, dict):
            if kind in value:
                record[key][field] = value[kind]
            else:
                record[key][field] = {"entries": len(value), "includes_type": False}
        elif not isinstance(value, list) or len(value) <= 100:
            record[key][field] = value
    if typ.get(key):
        record[key]["type_value"] = typ[key]
Path("tap-plan-meta.json").write_text(json.dumps(record, indent=2) + "\n")
for key in ("tap_window", "tap_offset", "tap_sites_um"):
    for field,value in record[key].items():
        print(key,field,len(value) if isinstance(value,(dict,list)) else value)
