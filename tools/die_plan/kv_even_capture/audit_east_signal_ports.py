"""Compare ea logical connectivity while accounting for regenerated PDN ports."""
import json
from pathlib import Path
import re

POWER_PORTS = {"VDD", "VSS"}
NETLISTS = ("pre-move.v", "post-move.v")

def split_interface(path):
    text = Path(path).read_text()
    header, marker, body = text.partition(");")
    assert marker and text.count("\nendmodule") == 1, path
    name, ports = header.split("(", 1)
    assert name.strip() == "module kv3_hgcol_ea", path
    ports = [port.strip() for port in ports.split(",")]
    declared = set(re.findall(r"^\s*inout (VDD|VSS);\s*$", body, re.M))
    assert declared == POWER_PORTS.intersection(ports), (path, declared)
    signals = [port for port in ports if port not in declared]
    lines = body.splitlines(keepends=True)
    circuit = "".join(line for line in lines if not re.fullmatch(r"\s*inout (VDD|VSS);\s*", line))
    return signals, circuit, declared

before_ports, before_circuit, before_power = split_interface(NETLISTS[0])
after_ports, after_circuit, after_power = split_interface(NETLISTS[1])
assert before_ports == after_ports, "east-channel signal interface changed"
assert before_circuit == after_circuit, "east-channel signal connectivity changed"
result = {
    "verdict": "SIGNAL_NETLIST_IDENTICAL",
    "signal_port_groups": len(before_ports),
    "old_explicit_supply_ports": sorted(before_power),
    "new_explicit_supply_ports": sorted(after_power),
}
Path("signal-netlist-audit.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result))
