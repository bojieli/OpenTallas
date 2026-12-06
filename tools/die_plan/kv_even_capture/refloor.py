"""Choose a private ea floor by the exact Manhattan envelopes of front and fk buses."""
import itertools
import json
from pathlib import Path
import re

PITCH = 4.32
SIZE = 216.0
HEIGHT = 1520.64
INITIAL_WIDTH = 319.68
HEADS = (0, 2, 4, 6)
SIGNS = tuple(itertools.product((-1, 1), repeat=2))
PIN = re.compile(r"place_pin -pin_name \{([^}]+)\} .*? -location \{([\d.]+) ([\d.]+)\}")


def geometry():
    io = {n: (float(x), float(y)) for n, x, y in PIN.findall(Path("io.tcl").read_text())}
    rtl = Path("rtl/kv3_hgcol_ea.sv").read_text()
    pairs = {}
    for head in HEADS:
        master = 6 if head == 4 else head
        lef = Path(f"macros/kv3_head_eighth_e{master}.lef").read_text()
        pins = {}
        for name, rect in re.findall(r"^  PIN (\S+)\s+.*?\bRECT\s+([\d. ]+?)\s*;", lef, re.M | re.S):
            x1, y1, x2, y2 = map(float, rect.split())
            pins[name] = ((x1+x2)/2, (y1+y2)/2)
        inputs = []
        front = None
        pattern = rf"lkf_nk_head2_e{head}_(g_front_\d+_u_front)_(\w+) <= (a_\w+)_i\[(\d+)(?::(\d+))?\];"
        for front, field, bus, high, low in re.findall(pattern, rtl):
            low = int(low or high)
            for bit in range(int(high)-low+1):
                inputs.append((io[f"{bus}_i[{low+bit}]"], pins[f"{front}__{field}[{bit}]"]))
        if len(inputs) < 800:
            raise ValueError(f"incomplete front interface for e{head}: {len(inputs)}")
        outputs = [(io[f"fk_e{head+1}_{lane}_o[{bit}]"], pins[f"{front}__f_t{lane+2}[{bit}]"])
                   for lane in (0, 1) for bit in range(233)]
        pairs[head] = inputs, outputs
    return io, pairs


def envelope(pairs, growth, mx):
    # The max over pins and over the four signs commutes.
    result = []
    for sx, sy in SIGNS:
        result.append(max(sx * (dx - px - (growth if px > INITIAL_WIDTH-1 else 0)) +
                          sy * ((SIZE-dy if mx else dy)-py)
                          for (px, py), (dx, dy) in pairs))
    return result


def span(bounds, x, y):
    return max(sx*x+sy*y+b for (sx, sy), b in zip(SIGNS, bounds))


def solve_column(heads, options):
    states = [(-1000, 0., 0., [])]
    for h in heads:
        nxt = []
        prev = sorted(states)
        pos = 0
        best = None
        for y, score, pin, out, ori, x in options[h]:
            while pos < len(prev) and prev[pos][0]+SIZE+34.56 <= y+1e-6:
                _, cost, total, history = prev[pos]
                val = (cost, total, history)
                if best is None or val < best:
                    best = val
                pos += 1
            if best:
                worst, total, history = best
                nxt.append((y, max(worst, score), total+score,
                            history+[(h, x, y, ori, pin, out)]))
        states = nxt
    if states:
        return min(states, key=lambda v: (v[1], v[2]))[3]
    return None


def main():
    io, pairs = geometry()
    clocks = [xy for name, xy in io.items() if name.startswith("clk")]
    trials = []
    for growth, cols in [(0., (73.44,)), (103.68, (177.12,)),
                         (259.2, (73.44, 332.64))]:
        choices = {}
        for x in cols:
            opts = {}
            for h in HEADS:
                rows = []
                for mx in (False, True):
                    ib, ob = [envelope(group, growth, mx) for group in pairs[h]]
                    for idx in range(4, 298):
                        y = round(idx*PITCH, 2)
                        if any(x-8.64<cx<x+SIZE+8.64 and y-8.64<cy<y+SIZE+8.64
                               for cx, cy in clocks):
                            continue
                        pi, po = span(ib,x,y), span(ob,x,y)
                        # A front input has its existing capture rank; fk goes directly to the seam.
                        score = max(pi/850., po/430.)
                        rows.append((y, score, pi, po, "MX" if mx else "R0", x))
                opts[h] = sorted(rows)
            choices[x] = opts
        best = None
        for assignment in itertools.product(cols, repeat=4):
            if len(set(assignment)) != len(cols):
                continue
            left = []
            for col in cols:
                group = [h for h, c in zip(HEADS, assignment) if c == col]
                sol = solve_column(group, choices[col])
                if not sol:
                    break
                left.extend(sol)
            if len(left) != 4:
                continue
            cost = max(max(r[4]/850., r[5]/430.) for r in left)
            value = (cost, sum(r[4]/850.+r[5]/430. for r in left), sorted(left))
            if best is None or value < best:
                best = value
        if best:
            trials.append({"growth": growth, "score": best[0], "placements": best[2]})
    baseline = []
    for h,y in zip(HEADS,(17.28,388.8,656.64,941.76)):
        baseline.append([h, *[span(envelope(p,0,h==0),73.44,y) for p in pairs[h]]])
    # Prefer a smaller footprint when within 2 percent of the best envelope.
    minimum = min(t["score"] for t in trials)
    winner = min((t for t in trials if t["score"] <= 1.02*minimum), key=lambda t:t["growth"])
    Path("geometry.json").write_text(json.dumps({"baseline":baseline, "trials":trials, "chosen":winner,
        "pairs_per_child":{h:[len(g) for g in pairs[h]] for h in HEADS}},indent=2)+"\n")
    print("FLOOR",json.dumps(winner))
    growth = winner["growth"]
    cfg = Path("config.mk")
    cfg.write_text(cfg.read_text().replace("DIE_AREA = 0 0 319.68",f"DIE_AREA = 0 0 {INITIAL_WIDTH+growth:.2f}")
                   .replace("CORE_AREA = 4.32 4.32 315.36",f"CORE_AREA = 4.32 4.32 {315.36+growth:.2f}"))
    io_file = Path("io.tcl")
    def shift(match):
        if float(match[2]) <= INITIAL_WIDTH-1:
            return match[0]
        return match[0].replace("-location {"+match[2]+" ",f"-location {{{float(match[2])+growth:.4f} ")
    io_file.write_text(PIN.sub(shift,io_file.read_text()))
    lines = ["set b [ord::get_db_block]", "set u [$b getDbUnitsPerMicron]"]
    for h,x,y,orient,*_ in winner["placements"]:
        lines.extend([f"set i [$b findInst u_head2_e{h}]",'if {$i eq "NULL"} {error "missing hard child"}',
                      f"$i setOrient {orient}",f"$i setLocation [expr {{round({x}*$u)}}] [expr {{round({y}*$u)}}]",
                      "$i setPlacementStatus FIRM", "set bb [$i getBBox]",
                      f'if {{[$bb xMin]!=round({x}*$u) || [$bb yMin]!=round({y}*$u)}} {{error "bad child origin"}}'])
    Path("macro_place.tcl").write_text("\n".join(lines)+"\n")


if __name__ == "__main__":
    main()
