"""Match the 48 per-input setup/hold checks in each Liberty against the ODB trace."""
import csv
import hashlib
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
for half in ("hw", "he"):
    trace = Path(__file__).with_name(half + ".tsv")
    with trace.open() as f:
        edges = {int(row["bit"]): row["edge"] for row in csv.DictReader(f, delimiter="\t")}
    assert len(edges) == 48
    for corner in ("tt", "ff"):
        path = root / f"ot_v41_rom_elem_q_qxpq_w10_gb_{half}_{corner}.lib"
        source = path.read_bytes()
        groups = re.findall(r'^    pin\("cfg_d\[(\d+)\]"\) \{\n(.*?)^    \}', source.decode(), re.M | re.S)
        assert len(groups) == 48 and {int(i) for i, _ in groups} == set(edges)
        for bit, body in groups:
            edge = {"fall": "falling", "rise": "rising"}[edges[int(bit)]]
            assert sorted(re.findall(r"timing_type\s*:\s*(\w+);", body)) == ["hold_" + edge, "setup_" + edge]
            assert re.findall(r'related_pin\s*:\s*"(.*?)";', body) == ["clk", "clk"]
        print(path.name, hashlib.sha256(source).hexdigest(), "48/48")
