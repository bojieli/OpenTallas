import collections
import hashlib
import json
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent
source = root / "head-w14a.json"
plan = json.loads(source.read_bytes())
parts = {p["name"]: p for p in plan["partitions"]}
types = plan["partition_types"]
archives = pathlib.Path("/home/ubuntu/signed-export-1114/s81_head")

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def declarations(def_file):
    found = False
    lines = []
    with def_file.open() as handle:
        for line in handle:
            if line.startswith("PINS ") or line.startswith("PINS\t"):
                found = True
            elif line.startswith("END PINS"):
                break
            elif found:
                lines.append(line)
    if not lines:
        raise ValueError(f"{def_file}: no DEF pins")
    return "".join(lines)

def read_endpoint(name, variant, port, clock, direction, def_override=None):
    physical = def_override or archives / variant / "6_final.def"
    part = parts[name]
    spec = types[part["type"]]
    src = declarations(physical)
    pins = {}
    for m in re.finditer(r"(?m)^\s*- (.+?);", src, re.S):
        fields = m.group(1)
        pin = fields.split()[0]
        if not re.fullmatch(rf"{port}\[\d+\]|{clock}|clk(_t\d+)?", pin):
            continue
        layer = re.search(r"\+ LAYER (\w+)", fields).group(1)
        actual_direction = re.search(r"\+ DIRECTION (\w+)", fields).group(1)
        xy = [int(x) / 1000 for x in re.search(r"\+ (?:FIXED|PLACED) \(\s*(-?\d+)\s+(-?\d+)\s*\)", fields).groups()]
        pins[pin] = (layer, xy, actual_direction)
    landing = next(p for p in spec["clock"]["landing_contract"]["pins"] if p["name"] == clock)
    assert pins[clock] == (landing["layer"], landing["xy_um"], direction)
    assert part["orient"] == "R0"
    assert all(pins[f"{port}[{i}]"][2] == direction for i in range(566))
    return {
        "partition": name, "type": part["type"], "def": str(physical), "def_sha256": sha(physical),
        "local_clock_xy_um": pins[clock][1], "clock_layer": pins[clock][0], "clock_name": clock,
        "archived_root_taps": sorted(p for p in pins if re.fullmatch(r"clk(_t\d+)?", p))
    }, part["origin_um"], pins

launch, ax, a = read_endpoint("turnE0a", "hd_turn_a__ax_d1ad218386", "t_o", "fclk_out_t_o", "OUTPUT", pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else None)
capture, bx, b = read_endpoint("turnE0b", "hd_turn_b__ax_4acee67e55", "t_i", "fclk_in_t_i", "INPUT")
port = next(port for port in plan["ports"] if port["id"] == "chE0_t__1")

if len(sys.argv)>1:
    ctree = pathlib.Path(sys.argv[1])
    txt = ctree.read_text()
    for end in (launch,capture):
        taps = re.findall(r"(?m)^\s*output t_" + end["partition"] + r"__(clk(?:_t\d+)?);",txt)
        end["current_root_taps"] = sorted(taps)
        end["current_root_taps_match"] = sorted(taps) == end["archived_root_taps"]

def delta(lhs, rhs, lhs_origin, rhs_origin):
    return [round(abs(l+r0-r-l0), 3) for l,r,r0,l0 in zip(lhs,rhs,lhs_origin,rhs_origin)]

payload = [(a[f"t_o[{i}]"], b[f"t_i[{i}]"]) for i in range(port["width"])]
diff = [delta(la[1], ca[1], ax,bx) for la,ca in payload]
result = {
    "plan_sha256": sha(source), "port": port, "launch": launch, "capture": capture,
    "physical_payload_pins": len(payload), "physical_endpoint_bus_bits": 566,
    "max_payload_along_seam_center_mismatch_um": max(v[0] for v in diff),
    "max_payload_across_seam_center_gap_um": max(v[1] for v in diff),
    "same_layer_payload_bits": sum(la[0]==ca[0] for la,ca in payload),
    "payload_layers_by_pair": sorted([list(k)+[n] for k,n in collections.Counter((la[0],ca[0]) for la,ca in payload).items()]),
    "clock_center_deltas_um": delta(launch["local_clock_xy_um"],capture["local_clock_xy_um"],ax,bx),
    "scope": "Static archived DEF pin checks and current clock tap name census. Parent route/extraction, boundary timing, companion width and pin load/slew compatibility remain independent checks."
}
if len(sys.argv)>1:
    result["current_ctree_sha256"] = sha(ctree)
print(json.dumps(result,indent=2))
