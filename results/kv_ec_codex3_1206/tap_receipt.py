"""Bind native signoff pin-flop arrival rows to the exact routed inputs."""
import argparse
from collections import defaultdict
import hashlib
import json
import math
from pathlib import Path
import re


def sha256(path):
    with Path(path).open("rb") as stream:
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            digest.update(chunk)
        return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("signoff_dir", type=Path)
    args = parser.parse_args()
    directory = args.signoff_dir
    record_path = directory / "signoff.json"
    record = json.loads(record_path.read_text())
    inputs = record["inputs"]
    odb_sha = sha256(inputs["odb"])
    if odb_sha != inputs["odb_sha256"]:
        raise ValueError("Signoff routed ODB hash differs from the current ODB")
    sdc = Path(inputs["sdc"]).read_text()
    source_match = re.search(r"^create_clock -name clk .*?\[get_ports \{([^}]+)\}\]", sdc, re.M)
    if source_match is None:
        raise ValueError("Cannot find the real clock source ports in the signoff SDC")
    ports = set(source_match[1].split())
    report = {
        "source": "EXTRACTED, native signoff SO_CKP rows by routed clock source port",
        "signoff_sha256": sha256(record_path),
        "odb_sha256": odb_sha,
        "spef_sha256": sha256(inputs["spef"]),
        "sdc_sha256": sha256(inputs["sdc"]),
        "corners": {},
    }
    for corner in ("tt", "ff"):
        corner_record = json.loads((directory / corner / "corner.json").read_text())
        if corner_record["rc"] != 0 or not corner_record["done"] or corner_record["parasitics"] != "spef":
            raise ValueError(f"{corner} native signoff did not complete with SPEF")
        if set(corner_record["clock_ports"]) != ports:
            raise ValueError(f"{corner} native signoff clock port keys differ from the SDC")
        sta_log = directory / corner / "sta.log"
        log = sta_log.read_text()
        if not re.search(r"^SO CK_ERRORS 0$", log, re.M) or not re.search(r"^SO DONE 1$", log, re.M):
            raise ValueError(f"{corner} timing session incomplete or with clock errors")
        expected = f"read_spef /base/{Path(inputs['spef']).name}"
        session = directory / corner / "session.tcl"
        if expected not in session.read_text() or "set_propagated_clock" not in session.read_text():
            raise ValueError(f"{corner} does not read routed parasitics and propagate clocks")
        arrivals = defaultdict(list)
        rows = []
        for line in log.splitlines():
            if not line.startswith("SO_CKP "):
                continue
            _, pin_input, pin_output, late_ps, early_ps, source = line.split()
            late = float(late_ps)
            early = float(early_ps)
            if source not in ports or not all(map(math.isfinite, (late, early))):
                raise ValueError(f"{corner}: invalid tap row {line}")
            arrivals[source].append((late, early))
            rows.append(f"{source}\t{pin_input}\t{pin_output}\t{late_ps}\t{early_ps}\n")
        if set(arrivals) != ports:
            raise ValueError(f"{corner} tap keys differ: {set(arrivals) ^ ports}")
        if sum(map(len, arrivals.values())) != corner_record["insertion_pinflops"]["n"]:
            raise ValueError(f"{corner} tap row count differs from native signoff pin-flop census")
        rows_path = directory / corner / "measured_tap_rows.tsv"
        rows_path.write_text("tap_port\tboundary_input\tboundary_output\tlate_ps\tearly_ps\n" + "".join(rows))
        report["corners"][corner] = {
            "sta_log_sha256": sha256(sta_log),
            "sta_session_sha256": sha256(session),
            "libraries_sha256": sha256(directory / corner / "libraries.json"),
            "tap_rows_sha256": sha256(rows_path),
            "taps": {
                source: {
                    "samples": len(samples),
                    "late_max_ps": max(late for late, _ in samples),
                    "early_min_ps": min(early for _, early in samples),
                }
                for source, samples in sorted(arrivals.items())
            },
        }
    (directory / "measured_taps.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
