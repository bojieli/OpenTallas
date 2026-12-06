"""Check the reconstructed physical clock connectivity in each regenerated ILM."""
import argparse
import json
from pathlib import Path
import re


def verify(root, audit, view):
    normalized = json.loads((root / "normalization.json").read_text())
    renamed = normalized["renamed"]
    missing = {
        row["port"] + "[0]": row["missing_cell"]
        for row in audit["drivers"] if row["master"] == normalized["master"]
    }
    verilog = (root / view / "6_final.v").read_text()
    spef = (root / view / "6_final.spef").read_text()
    labels = dict(re.findall(r"(?m)^(\*\d+) (\S+)$", spef))
    net_by_name = {v: k for k, v in labels.items()}
    result = {}
    for pin, internal in renamed.items():
        pattern = rf"(?m)^\s*\w+ {re.escape(missing[pin])} \(\.A\(([^)]+)\), \.Y\({internal}\)\);"
        match = re.search(pattern, verilog)
        if match is None or match[1] in {pin, internal}:
            raise ValueError(f"Missing correctly bound clock-driver pair at {pin}")
        if not re.search(rf"(?m)^\s*assign {re.escape(pin)} = {normalized['port_nets'][pin]};$", verilog):
            raise ValueError(f"Lost public output alias {pin}")
        block = re.search(
            rf"(?ms)^\*D_NET {re.escape(net_by_name[internal])} [^\n]+\n(.*?)^\*END$",
            spef,
        )
        if block is None or "*RES\n" not in block[1] or "*CAP\n" not in block[1]:
            raise ValueError(f"Missing routed RC on {internal}")
        result[pin] = {"driver": missing[pin], "driver_input": match[1],
                       "internal_wire": internal, "port_wire": normalized["port_nets"][pin]}
    return {"master": normalized["master"], "recovered": len(result), "pins": result}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("audit", type=Path)
    parser.add_argument("--view", default="ilm")
    args=parser.parse_args()
    print(json.dumps(verify(args.root, json.loads(args.audit.read_text()), args.view), indent=2))


if __name__ == "__main__":
    main()
