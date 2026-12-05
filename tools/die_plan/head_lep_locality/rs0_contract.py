"""Apply the verified rs0 site table and common clock cost to a private hl1 kit."""
import json
from pathlib import Path
import re
import sys

from rs0_rate import model

def main(kit, moves):
    sites = {}
    for line in moves.read_text().splitlines():
        parts = line.split()
        sites[parts[1][1:-1]] = (parts[3], float(parts[4]), float(parts[5]))
    def update_io(match):
        name, layer, x, y = match.groups()
        if name not in sites:
            return match[0]
        new_layer, new_x, new_y = sites[name]
        assert (layer, float(x)) == (new_layer, new_x)
        return match[0].replace(f"{x} {y}", f"{x} {new_y:.4f}")
    io = kit / "io.tcl"
    io.write_text(re.sub(r"place_pin -pin_name \{([^}]+)\} -layer (\w+) -location \{(\S+) (\S+)\}", update_io, io.read_text()))
    for filename in ("pins.json", "plan_pins.json"):
        source = kit / filename
        value = json.loads(source.read_text())
        for row in value if isinstance(value, list) else value["pins"]:
            name = row.get("name") or f"{row['bus']}[{row['bit']}]"
            if name in sites:
                row["y"] = sites[name][2]
        source.write_text(json.dumps(value) + "\n")
    budget = kit / "budget.json"
    record = json.loads(budget.read_text())
    assert record["period_ps"] == 833
    record["period_ps"] = 6000
    budget.write_text(json.dumps(record) + "\n")
    sdc = kit / "constraint.sdc"
    sdc.write_text(model(sdc.read_text()))

if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
