"""Extract typed macro clock tree scalar arcs from W14a-bind-compatible archived libraries."""
import hashlib
import json
from pathlib import Path
import re
import sys

RECORDS = {
    "hd_ctl_e": "a350408a", "hd_ctl_n": "98ab6a16", "hd_host_n": "e028b95d", "hd_spn_end": "97f5279c",
    "hd_spn_eshim_rx": "37a20c4f", "hd_spn_eshim_tx": "e430faed", "hd_spn_wshim_rx": "a5ea4f0e",
    "hd_spn_wshim_tx": "6123686a", "hd_st_k5": "db22e890", "hd_st_m": "39faa3b0", "hd_st_turn": "03e3f573",
    "hd_st_n3_transit": "1835e54c", "hd_st_n3_turn": "ec0e39f3", "hd_st_n4": "112bac37", "hd_st_str": "1ca61e99",
    "hd_turn_a": "d1ad2183", "hd_turn_b": "4acee67e",
}
PIN = re.compile(r'^\s*pin\s*\(\s*"?([^"()]+)"?\s*\)')
TREE = re.compile(r'timing_type\s*:\s*(min|max)_clock_tree_path;')
EDGE = re.compile(r'cell_(rise|fall)\s*\(scalar\)')
VALUE = re.compile(r'values\("(-?[0-9.]+)"\)')
TIME_UNIT = re.compile(r'time_unit\s*:\s*"([0-9.]+)(ps|ns)"')

def extract(path):
    """Only aggregate min/max tree arcs within top-level clock pins are comparable."""
    pin = kind = edge = None
    unit = None
    info = {}
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for raw in stream:
            checksum.update(raw)
            if b'pin' not in raw and b'tree_path' not in raw and b'cell_' not in raw and b'values(' not in raw and b'time_unit' not in raw:
                continue
            line = raw.decode("ascii")
            if m := TIME_UNIT.search(line):
                unit = float(m[1]) * (1000 if m[2] == "ns" else 1)
            if m := PIN.match(line):
                pin, kind, edge = m[1], None, None
            if m := TREE.search(line):
                kind = m[1]
            if kind and (m := EDGE.search(line)):
                edge = m[1]
            if pin and kind and edge and (m := VALUE.search(line)):
                key = kind + "_" + edge
                row = info.setdefault(pin, {})
                if key in row:
                    raise RuntimeError(f"{path}: duplicate {pin} {key}")
                row[key] = float(m[1]) * unit
                if edge == "fall":
                    kind = None
                edge = None
    return {"path": str(path), "sha256": checksum.hexdigest(), "pins": info}

def main():
    root, out = map(Path, sys.argv[1:3])
    result = {}
    for part, prefix in RECORDS.items():
        matches = list(root.glob(f"{part}__ax_{prefix}*"))
        if len(matches) != 1:
            raise RuntimeError(f"{part}: expected one selected archive record, got {matches}")
        row = {"odb_prefix": prefix}
        for corner in ("tt", "ff"):
            libraries = list(matches[0].glob(f"*_{corner}.lib"))
            if len(libraries) != 1:
                raise RuntimeError(f"{part}: expected one {corner} library, got {libraries}")
            row[corner] = extract(libraries[0])
        result[part] = row
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    for part, row in result.items():
        print(part, row["tt"]["pins"].get("clk"), row["ff"]["pins"].get("clk"))

if __name__ == "__main__":
    main()
