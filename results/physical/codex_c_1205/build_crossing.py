"""Build a full-width tN crossing pilot in a fresh copy of the east kit inputs."""
import json
import re
import subprocess
import sys
from pathlib import Path

repo, kit, sites = (Path(x).resolve() for x in sys.argv[1:])
width = 112.32 + 4 * 319.68
def change(file, old, new):
    s = file.read_text()
    assert old in s, old
    file.write_text(s.replace(old, new))

change(kit / "config.mk", "103.68 1520.64", f"{width:.2f} 1520.64")
change(kit / "config.mk", "99.36 1516.32", f"{width - 4.32:.2f} 1516.32")
change(kit / "rtl/kv3_hgland_e.sv", ".D(1)", ".D(5)")
macro = kit / "macro_place.tcl"
change(macro, "setOrient MY", "setOrient R0")
change(macro, " MY at ", " R0 at ")
change(macro, "51.84", "34.56")
change(macro, "1166.412", "1105.932")
t = repo / "physical/die_plan/qwen_kvsys/tiles"
for col, name in enumerate(("kv3_hgcol_ea", "hgcol_o", "kv3_hgcol_ec", "hgcol_o")):
    spec = json.loads(next((t/name).glob("hard_children*.json")).read_text())
    for child in spec["blocks"]:
        master = child["master"]
        dest = kit / "macros" / (master + ".lef")
        if not dest.exists():
            src = spec["children"][master] + "/" + dest.name
            dest.write_bytes(subprocess.check_output(["git", "-C", str(repo), "show", "HEAD:"+src]))
            with (kit / "config.mk").open("a") as f:
                f.write(f"\noverride export ADDITIONAL_LEFS += /work/macros/{dest.name}\n")
        # Use the master LEF's real routing obstructions. These instances model only obstacles.
        x = 112.32 + col * 319.68 + child["x"]
        y = child["y"]
        with macro.open("a") as f:
            f.write(f'\nset m [[ord::get_db] findMaster {master}]\n'
                    f'set inst [odb::dbInst_create $blk $m obs_{col}_{child["inst"]}]\n'
                    f'$inst setOrient {child["orient"]}\n$inst setLocation 0 0\n'
                    f'set box [$inst getBBox]\n'
                    f'$inst setLocation [expr {{round({x:.2f}*$dbu)-[$box xMin]}}] '
                    f'[expr {{round({y:.2f}*$dbu)-[$box yMin]}}]\n$inst setPlacementStatus FIRM\n')
rows = {r[1]:r for r in json.loads(sites.read_text()) if r[0] == "i_ectl_Q_N_tN"}
assert set(rows) == set(range(1560))
pins = json.loads((kit/"pins.json").read_text())
lines = []
for p in pins:
    bus = p["bus"]
    if bus == "i_ectl_tN_i":
        _, _, p["layer"], p["x"], p["y"], p["face"] = rows[p["bit"]]
    elif bus == "a_bt_o":
        p.update(x=round(width, 4), face="E")
    elif bus != "clk":
        p.update(x=0.0, face="W")
        # Keep pilot-only controls clear of the D1 payload window.
        p["y"] = round(p["y"] - 302.4, 4)
    layer = p["layer"]
    name = bus if p["bit"] is None else f"{bus}[{p['bit']}]"
    if bus == "clk":
        old = (kit/"io.tcl").read_text()
        lines.append(next(l for l in old.splitlines() if "-pin_name {clk}" in l))
        continue
    x = 0.096 if p["face"] == "W" else width - 0.096
    lines.append(f"place_pin -pin_name {{{name}}} -layer {layer} -location {{{x:.4f} {p['y']:.4f}}} "
                 f"-pin_size {{0.1920 {0.032 if layer=='M6' else 0.024:.4f}}}")
(kit/"pins.json").write_text(json.dumps(pins))
(kit/"io.tcl").write_text("\n".join(lines)+"\n")
