"""Validate routed tap measurements against each corner's actual inputs."""

from collections import Counter
import csv
import hashlib
import json
import math
import re

PORT = r"clk(?:_t[0-9]+|_c[0-9]+)?"
FIELDS = ["source_port", "sink_pin", "clock", "active_arrival_ps"]


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def record(out, corner_dir, measured_ports, tap_sites):
    """Return pin/port counts and file identities, or an explicit rejection."""
    witness = corner_dir / "svcrt_tap_sinks.tsv"
    golden = corner_dir / "sdcdir/golden.sdc"
    clock_contract = out / "provenance/clock-window.json"
    if not all(path.is_file() for path in (witness, golden, clock_contract)):
        return {"valid": False, "reason": "missing sink TSV, loaded golden SDC or flat-window receipt"}
    contract = json.loads(clock_contract.read_text())
    expected_hash = contract.get("files", {}).get("constraint.sdc")
    golden_hash = digest(golden)
    if golden_hash != expected_hash:
        return {"valid": False, "reason": "loaded golden SDC differs from the pinned unkeyed SDC"}
    session = (corner_dir / "session.tcl").read_text()
    if re.findall(r"^\s*read_sdc\s+(\S+)", session, re.M) != ["/sdc/golden.sdc"]:
        return {"valid": False, "reason": "session has an additional or different SDC"}
    if witness.stat().st_mtime_ns < (corner_dir / "session.tcl").stat().st_mtime_ns:
        return {"valid": False, "reason": "sink TSV predates the current corner session"}
    pins = set()
    counts = Counter()
    with witness.open(newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t")
        if rows.fieldnames != FIELDS:
            return {"valid": False, "reason": "unexpected sink TSV header"}
        for row in rows:
            port, pin, clock, arrival = (row[key] for key in FIELDS)
            try:
                delay = float(arrival)
            except (TypeError, ValueError):
                return {"valid": False, "reason": "invalid arrival in sink TSV"}
            if (not re.fullmatch(PORT, port or "") or port not in tap_sites
                    or not pin or pin in pins or clock != "clk" or not math.isfinite(delay)):
                return {"valid": False, "reason": "invalid or duplicate sink row"}
            pins.add(pin)
            counts[port] += 1
    if not pins or set(counts) != set(measured_ports):
        return {"valid": False, "reason": "sink TSV and native tap summary cover different ports"}
    return {
        "valid": True,
        "sink_rows": len(pins),
        "port_counts": dict(sorted(counts.items())),
        "sink_sha256": digest(witness),
        "loaded_golden_sdc_sha256": golden_hash,
        "flat_type_window_ps": contract["width_ps"],
        "parent_keyed_window_rows_consumed": 0,
    }
