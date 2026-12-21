"""Plan a private S81 selector relay redistribution with measured grid controls.

Use the unpacked BK267-BK7-redistributed evidence as input. The output is an
overlay for relay_sites, not a signed plan or a replacement for native DPL.
This utility never edits a kit or invokes the production flow.
"""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

TYPE = "bk_sel__t2"
PLAN = "inputs/plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json.gz.bk.json"
PINS = {
    PLAN: "0b1c9335a39695a029b2f69df43877447c0bd2db8abb084ff057847e5ef4db6c",
    "flops.tsv": "5753fc13c47a6b73ec70e0d53f00271a87cb0ee42230ebaf2a3926fcbad0f4a3",
    "inputs/face_flops.tcl": "8d0298e9f5831395514f6a0c19b7694a280544ddec30f831a853e9ce17811cb1",
    "inputs/istations.tcl": "010ec8b5bd5514b85a5f77b2eb282a36e5a8a367466f2ea05bd0fa884e7a563c",
    "inputs/station.json": "79f7e91bbf2bafb7bdefc5110b79d6145866c03fa020ee577263b70d4c1bbfb5",
    "expected/balanced.json": "8da2e324e49a450e6fab9255ad25712f178b91140eb7371856a0e8229e50b914",
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def pinned(root, name):
    data = (root / name).read_bytes()
    if digest(data) != PINS[name]:
        raise ValueError(f"selector relay input changed: {name}")
    return data.decode()


# Only the four search procedures from the pinned Tcl file run. A detached
# register supplies the measured 1080 x 270 nm master size. Replay the full
# occupancy sequence, including non-relay previously occupied grid sites.
ENVIRONMENT = """
unset -nocomplain ::env(OT_PG_PAIR_ROW_KEEPOUT)
set ff_x0 4320; set ff_y0 4320;set ff_x1 4384800; set ff_y1 1222560
set ff_rh 270; set ff_sw 54; set ff_cpitch 2160;set ff_grid_rs 2; set ff_grid_cs 1
set ff_orient {};set ff_dbu 1000;set ff_ns_stride 1;set ff_ns_inset 0
set ff_core_boxes {}; set ff_explicit_occ {};set ff_grid_fallback 0
proc cell {method args} {
 switch $method {
  getMaster {return cell}
  getWidth {return 1080}
  getHeight {return 270}
  getPlacementStatus {return PLACED}
  setLocation - setPlacementStatus {}
  default {error $method}
 }
}
"""
DRIVER = """
proc rs_place_all {sites} {
 global ff_gocc ff_grid_fallback
 set ff_gocc {}
 set fh [open seats.in r]
 while {[gets $fh line]>=0} {
  lassign $line k x y
  if {$k eq "-"} {
   dict set ff_gocc "$x,$y" 1
  } else {
   lassign [dict get $sites $k] u v
   set pos [ff_put_near cell [expr {round($u*1000)}] [expr {round($v*1000)}]]
   if {[llength $pos]!=2} {error "missing $k"}
   puts "$k $pos"
  }
 }
 close $fh
 if {$ff_grid_fallback} {error "fallback $ff_grid_fallback"}
}
"""


def harness(text, macros):
    procs = []
    for name in ("ff_hits_explicit", "ff_core_hit", "ff_pair_row_blocked", "ff_put_near"):
        section = re.search(r"^proc " + name + r" .*?^\}", text, re.M | re.S)
        if not section:
            raise ValueError("missing placement procedure " + name)
        procs.append(section.group())
    procs.append(ENVIRONMENT)
    for x, y, u, v, _ in macros:
        a, b, c, d = [round(i * 1000) for i in (x, y, u, v)]
        procs.append(f"lappend ff_core_boxes {{{a-1080} {b-1080} {c+1080} {d+1080}}}")
    return "\n".join(procs + [DRIVER])


def occupancy(text, keys, path):
    measured = {}
    fixed = []
    with path.open("x") as stream:
        for line in text.splitlines():
            name, _, x, y, *_ = line.split("\t")
            key = name.replace("\\", "").removeprefix("u_bound.").split("$")[0]
            x, y = round(float(x) * 1000), round(float(y) * 1000)
            if key in keys:
                if key in measured:
                    raise ValueError("duplicate relay " + key)
                measured[key] = (x, y)
                print(key, 0, 0, file=stream)
            else:
                fixed.append((x, y))
                if (x - 4320) % 2160 == 0 and (y - 4320) % 270 == 0:
                    print("-", (x - 4320) // 2160, (y - 4320) // 270, file=stream)
    return measured, fixed


def check_rectangles(fixed, moves):
    bins = defaultdict(list)
    for x, y in fixed:
        bins[x // 1080, y // 270].append((x, y))
    for name, (x, y) in moves.items():
        if x % 2160 or y % 540:
            raise ValueError("off-grid relay " + name)
        for i in range(x // 1080 - 1, x // 1080 + 2):
            for j in range(y // 270 - 1, y // 270 + 2):
                for u, v in bins.get((i, j), ()):
                    if abs(x - u) < 1080 and abs(y - v) < 270:
                        raise ValueError("overlapping relay " + name)
        bins[x // 1080, y // 270].append((x, y))


def station_line(plan, patches):
    import kit_istations
    adjusted = dict(plan, relay_sites=plan["relay_sites"] | patches)
    lines = kit_istations.relay_sites_lines(TYPE, adjusted)
    line, = [x for x in lines if x.startswith("rs_place_all [dict create ")]
    return line


def replay(folder, source, line):
    (folder / "probe.tcl").write_text(source + "\n" + line + "\n")
    output = subprocess.check_output(["tclsh", "probe.tcl"], text=True,
                                     cwd=folder, timeout=30)
    sites = {}
    for row in output.splitlines():
        name, x, y = row.split()
        if name in sites:
            raise ValueError("duplicate replay key " + name)
        sites[name] = (int(x), int(y))
    return sites


def stabilize(measured, moves, run):
    if not moves.keys() <= measured.keys():
        raise ValueError("unmatched relay")
    if run({}) != measured:
        raise ValueError("unreproduced original relay placement")
    changes = {n: [x / 1000, y / 1000] for n, (x, y) in moves.items()}
    first = run(changes)
    if first.keys() != measured.keys() or any(first[n] != pos for n, pos in moves.items()):
        raise ValueError("candidate seat drift")
    # Restoring the original grid bin of a follower keeps it from claiming a
    # newly vacated site. A 10 nm inset survives the generator's %g rounding.
    followers = sorted(n for n in measured if n not in moves and first[n] != measured[n])
    for name in followers:
        x, y = measured[name]
        changes[name] = [x / 1000 + 0.010, y / 1000 + 0.010]
    if run(changes) != measured | moves:
        raise ValueError("residual placement drift after follower correction")
    return changes, followers


def stage(root, out):
    plan = json.loads(pinned(root, PLAN))
    moves = {n: tuple(p) for n, p in
             json.loads(pinned(root, "expected/balanced.json"))["seats"].items()}
    generation = pinned(root, "inputs/istations.tcl")
    original = station_line(plan, {})
    if generation.count(original) != 1:
        raise ValueError("generator differs from measured station table")
    source = harness(pinned(root, "inputs/face_flops.tcl"),
                     json.loads(pinned(root, "inputs/station.json"))["macros"])
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        measured, fixed = occupancy(pinned(root, "flops.tsv"), plan["relay_sites"],
                                    folder / "seats.in")
        unmatched = sorted(set(plan["relay_sites"]) - set(measured))
        if (len(measured), len(fixed), len(moves), len(unmatched)) != (45386, 36467, 5520, 19):
            raise ValueError("unexpected relay population")
        fixed.extend(pos for n, pos in measured.items() if n not in moves)
        check_rectangles(fixed, moves)
        changes, followers = stabilize(
            measured, moves, lambda patch: replay(folder, source, station_line(plan, patch)))
    if len(followers) != 441:
        raise ValueError("unexpected follower count")
    overlay = dict(type=TYPE, replace_relay_sites=changes, DO_NOT_COUNT=True)
    data = (json.dumps(overlay, sort_keys=True, indent=1) + "\n").encode()
    projected = generation.replace(original, station_line(plan, changes))
    receipt = dict(inputs=PINS, moved=len(moves), preserved=len(measured)-len(moves),
                   unmatched=unmatched, followers=followers, overlay_sha256=digest(data),
                   projected_istations_sha256=digest(projected.encode()),
                   native_placement_verified=False)
    out.mkdir()
    (out / "DO_NOT_COUNT").touch()
    (out / "receipt.json").write_text(json.dumps(receipt, indent=1) + "\n")
    (out / "overlay.json").write_bytes(data)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    print(stage(args.evidence, args.out)["overlay_sha256"])
