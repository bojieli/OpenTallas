"""Apply gate D1 ft6 bus sites to a private west-strip kit, retaining the column interface."""
import json
import re
import sys
from pathlib import Path

kit, sites = map(Path, sys.argv[1:])
rows = [r for r in json.loads(sites.read_text()) if r[0] == "ft6_i"]
pins = json.loads((kit / "pins.json").read_text())
inputs = {p["bit"]: p for p in pins if p["bus"] == "ft6_i_i"}
assert len(rows) == len(inputs) == 1057
assert {r[1] for r in rows} == set(inputs)
io = (kit / "io.tcl").read_text()
for _, bit, layer, x, y, face in rows:
    assert x == 0 and face == "W" and layer in ("M4", "M6")
    inputs[bit].update(layer=layer, y=y)
    height = 0.024 if layer == "M4" else 0.032
    prefix = f"place_pin -pin_name {{ft6_i_i[{bit}]}} "
    io, count = re.subn("^" + re.escape(prefix) + ".*$", prefix +
        f"-layer {layer} -location {{0.0960 {y:.4f}}} -pin_size {{0.1920 {height:.4f}}}", io, flags=re.M)
    assert count == 1
(kit / "io.tcl").write_text(io)
(kit / "pins.json").write_text(json.dumps(pins))
macro = kit / "macro_place.tcl"
original = macro.read_text()
assert original.count("1166.412") == 2
macro.write_text(original.replace("1166.412", "108.012"))
