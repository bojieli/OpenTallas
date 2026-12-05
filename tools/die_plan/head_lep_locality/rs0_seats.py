"""Generate matching rs0 face locations and register moves from two hl1 scans."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from rs0_translation import collect, solve

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import schema

PIN = re.compile(r"place_pin -pin_name \{([^}]+)\} -layer (\w+) -location \{(\S+) (\S+)\}")
BIT = re.compile(r"rs0_p\[(\d+)\]")


def main(root):
    raw = json.loads((root / 'kit_plan.json').read_text())
    plan = schema.Plan(raw)
    origin_y = plan.parts['lep0N']['origin_um'][1]
    assert origin_y == plan.parts['lep0N_h']['origin_um'][1]
    occupied = defaultdict(set)
    targets = defaultdict(list)
    sides = {}
    for side, suffix, boundary in (("R", "1204213520", "u_bin_i_rs0_p"),
                                   ("H", "1204213514", "u_bout_o_rs0_p")):
        geom, = root.glob(f"*{suffix}.tsv")
        cells = {}
        arcs = collect(geom, boundary, side)
        for arc in arcs:
            name = arc[3].replace("\\", "")
            bit = int(re.search(r"/q\[(\d+)\]", name)[1])
            targets[bit].append(arc)
            cells[bit] = arc[3]
        pins = {}
        for line in (root / side / "io.tcl").read_text().splitlines():
            match = PIN.match(line)
            if not match:
                continue
            name, layer, x, y = match.groups()
            if abs(float(x) - (855.264 if side == "R" else 0.096)) > .001:
                continue
            y = round(float(y) * 1000)
            bit = BIT.search(name)
            if bit:
                pins[int(bit[1])] = (name, layer, x, y)
            occupied[layer].add(y)
        sides[side] = (pins, cells)
    assert len(sides["R"][0]) == len(sides["H"][0]) == 124
    moves = defaultdict(list)
    for bit, arcs in sorted(targets.items()):
        _, layer, _, old = sides["R"][0][bit]
        assert sides["H"][0][bit][1::2] == (layer, old)
        pitch = {"M4": 48, "M6": 64}[layer]
        ideal = round(solve(arcs)["minimax_offset_um"] * 1000)
        if abs(ideal) < pitch:
            continue
        step = round(ideal / pitch)
        for delta in sorted(range(-3000, 3001), key=abs):
            shift = (step + delta) * pitch
            y = old + shift
            if schema.pg_blocked_any(plan.layers[layer], layer, origin_y + y / 1000):
                continue
            if 5000 < y < 1403000 and all(abs(y - v) >= 3 * pitch for v in occupied[layer]):
                break
        else:
            raise ValueError(f"No track for bit {bit}")
        occupied[layer].add(y)
        for side, (pins, cells) in sides.items():
            name, _, x, _ = pins[bit]
            cell = cells.get(bit, "")
            # A boundary flop may have no direct arc in the scan on one side.
            if not cell:
                stem = "u_bin_i" if side == "R" else "u_bout_o"
                cell = f"{stem}_rs0_p/q\\[{bit}\\]$_DFF_P_"
            moves[side].append(f"move_bit {{{name}}} {{{cell}}} {layer} {x} {y/1000:.3f} {shift/1000:.3f}")
    actual = {bit: y for bit, (_, _, _, y) in sides['R'][0].items()}
    for line in moves['R']:
        bit = int(BIT.search(line)[1])
        actual[bit] = round(float(line.split()[-2]) * 1000)
    port = next(port for port in raw['ports'] if port['id'] == 'L13_0')
    port['segments'] = [dict(pins=1, window_um=[round(origin_y + actual[i] / 1000 + d, 6) for d in (-0.002, 0.002)]) for i in range(124)]
    port['window_um'] = [min(v['window_um'][0] for v in port['segments']), max(v['window_um'][1] for v in port['segments'])]
    for endpoint in ("src", "dst"):
        part = plan.parts[port[endpoint]["part"]]
        bus = next(b for b in raw["partition_types"][part["type"]]["buses"] if b["name"] == port[endpoint]["bus"])
        assert part["orient"] == "R0"
        bus["window_um"] = [round(v - origin_y, 6) for v in port["window_um"]]
    raw['die']['period_ps'] = 6000
    # The SerDes TX pad is a wire copy of the die clock.
    for part in raw["partition_types"].values():
        for pin in part.get("clock", {}).get("pad_clock", {}).get("pins", []):
            if pin.get("dir") == "out" and pin.get("source_clock_port") == "clk":
                assert pin["period_ps"] == 833
                pin["period_ps"] = raw["die"]["period_ps"]
    checked = schema.Plan(raw).port_pins('L13_0')
    assert len(checked) == len(actual)
    for i, layer, ordinate in checked:
        assert (sides['R'][0][i][1], actual[i]) == (layer, round((ordinate-origin_y)*1000))
    (root / 'seated_plan.json').write_text(json.dumps(raw) + '\n')
    for side, lines in moves.items():
        (root / side / "moves.tcl").write_text("\n".join(lines) + "\n")
    print(f"{len(moves['R'])} paired moves; {sum(map(len,targets.values()))} witnesses")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
