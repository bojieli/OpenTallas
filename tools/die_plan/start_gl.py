#!/usr/bin/env python3
"""start_gl.py : REAL gate-level START stages for the die (replaces the NOT-REAL anchors of start_clk_anchor.py; same hand-over to mk_combo_kv.py: env OT_START_GL=OUT).

Input: the e3b real_start directory (HEAD-START-SOLVE): start_cells_gl.v (the twin modules of start_cells.py), start_stages_gl_rootfixed.sv (the provider text retargeted to the twins,
the root instance without #(.SETTLE)), root_gl.v (yosys/abc map of ot_dp_landing_root), start_stages.json (ot_start_stages/1: per stage the flop rectangles and the clock bay) and
MANIFEST.sha256.  Every REQUIRED file must be listed and match its sha256, and so must every other listed file that is present (the manifest's own line is skipped; absent bench files are fine).

Placement (nothing is invented): a flop (DFF*) takes the stage's flop rectangle i; the NOR2 cells go into the 4 spare sites of the flop rows, the INVx1 cells into the stage's
clock bay (one row, 30 sites), then into the remaining spare sites; a stage whose cells do not fit is refused by name.  The root b0 (8 flops + 25 gates, yosys names _NN_) is placed ONLY
from --root-rects (JSON: [[name, x0, y0, x1, y1], ...] or {name: [x0, y0, x1, y1]}, um, name = the cell instance in root_gl.v); a root cell with no rectangle refuses the build.

OUT/start_gl.v       the twin / root modules and `ot_die_start_stages`' body (instances + wires, ports become wires) to be spliced into die_combo; clock nets t_st_<id>__clk are the die tap ports
OUT/start_gl.tcl     place_inst -name <u_st_x>/<leaf> -location {x y} -orient R0|MX -status FIRM for every leaf cell (die frame, um)
OUT/start_gl.json    input shas, counts, countable true only when every cell is real and placed
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

SITE, ROW = 0.054, 0.27
WIDTH = {"DFFHQNx1": 20, "DFFLQNx1": 20, "NOR2xp33": 4, "INVx1": 3}          # sites (LEF asap7sc7p5t_28_R_1x)
REQUIRED = ("start_cells_gl.v", "start_stages_gl_rootfixed.sv", "root_gl.v", "start_stages.json", "taps.tsv", "asap7_sim_models.v")
CELL = re.compile(r"^\s*(\w+?)_ASAP7_75t_R\s+(\w+)\s*\(", re.M)
INST = re.compile(r"^\s*(\w+)\s+(u_\w+)\s*\((.*?)\);\s*$", re.M | re.S)


class StartGlError(ValueError):
    pass


def sha(b):
    return hashlib.sha256(b).hexdigest()


def verify_dir(d):
    """-> {file: sha256} of the manifest entries; refuses a missing manifest, a missing / changed file, a missing required file"""
    d = Path(d)
    m = d / "MANIFEST.sha256"
    if not m.is_file():
        raise StartGlError(f"{d}: no MANIFEST.sha256")
    got = {}
    for n, ln in enumerate(m.read_text().splitlines(), 1):
        if not ln.strip():
            continue
        mm = re.fullmatch(r"([0-9a-f]{64})\s+\*?(\S+)", ln.strip())
        if not mm:
            raise StartGlError(f"MANIFEST.sha256:{n}: unparsed line")
        h, name = mm.groups()
        if name == "MANIFEST.sha256" or "/" in name:
            continue                                              # the manifest cannot hold its own hash
        f = d / name
        if not f.is_file():
            if name in REQUIRED:
                raise StartGlError(f"{name} is listed in the manifest but missing")
            continue                                              # a bench / log file the build does not read may be absent from a copy
        if sha(f.read_bytes()) != h:
            raise StartGlError(f"{name}: sha256 differs from MANIFEST.sha256")
        got[name] = h
    miss = [r for r in REQUIRED if r not in got]
    if miss:
        raise StartGlError(f"required files not in the manifest: {', '.join(miss)}")
    return got


def twin_cells(text):
    """{module: [(instance, master), ...]} of the leaf cells of every module of a gate-level text"""
    out = {}
    for m in re.finditer(r"^module\s+(\w+)\b.*?^endmodule", text, re.M | re.S):
        out[m.group(1)] = [(i, c) for c, i in CELL.findall(m.group(0))]
    return out


def read_root_rects(path):
    d = json.loads(Path(path).read_text())
    if isinstance(d, dict):
        d = [[k, *v] for k, v in d.items()]
    out = {}
    for r in d:
        if len(r) != 5:
            raise StartGlError(f"root rects: {r!r} is not [name, x0, y0, x1, y1]")
        out[str(r[0])] = tuple(float(x) for x in r[1:])
    return out


def orient(y):
    return "R0" if round(y / ROW) % 2 == 0 else "MX"


def place_group(gid, cells, flop_rects, bay):
    """-> [(leaf name, master, x, y, orient)] of one clock group (a stage with its negq flops, or a relay).  cells: [(leaf, master)]"""
    flops = [c for c in cells if c[1].startswith("DFF")]
    if len(flops) != len(flop_rects):
        raise StartGlError(f"{gid}: {len(flops)} flops in the netlist but {len(flop_rects)} flop rectangles")
    slots = []                                                    # [x_next, x_end, y]
    out = []
    for (leaf, ms), r in zip(flops, flop_rects):
        x0, y0, x1, y1 = r
        if abs((y1 - y0) - ROW) > 1e-6 or abs((x1 - x0) / SITE - round((x1 - x0) / SITE)) > 1e-6:
            raise StartGlError(f"{gid}: flop rectangle {r} is not one row of whole sites")
        w = WIDTH[ms] * SITE
        if w > x1 - x0 + 1e-6:
            raise StartGlError(f"{gid}: {ms} is wider than its rectangle {r}")
        out.append((leaf, ms, x0, y0, orient(y0)))
        slots.append([x0 + w, x1, y0])
    bay_slots = [[bay[0], bay[2], bay[1]]] if bay and abs((bay[3] - bay[1]) - ROW) < 1e-6 else []
    for kind in ("NOR2xp33", "INVx1"):
        for leaf, ms in [c for c in cells if c[1] == kind]:
            w = WIDTH[kind] * SITE
            for s in (slots if kind == "NOR2xp33" else bay_slots + slots):
                if s[1] - s[0] >= w - 1e-6:
                    out.append((leaf, ms, round(s[0], 4), s[2], orient(s[2])))
                    s[0] += w
                    break
            else:
                raise StartGlError(f"{gid}: no room for {leaf} ({kind}) in the flop rows and the clock bay")
    rest = [c for c in cells if c[1] not in WIDTH]
    if rest:
        raise StartGlError(f"{gid}: cell {rest[0][1]} has no known width")
    return out


def build(d, out, root_rects=None):
    d = Path(d)
    shas = verify_dir(d)
    st = json.loads((d / "start_stages.json").read_bytes())
    twins = twin_cells((d / "start_cells_gl.v").read_text())
    root_text = (d / "root_gl.v").read_text()
    root_leaf = [(i, c) for c, i in CELL.findall(root_text)]
    prov = (d / "start_stages_gl_rootfixed.sv").read_text()
    body = prov[prov.index(");", prov.index("module ot_die_start_stages")) + 2:prov.rindex("endmodule")]
    ports = re.findall(r"^\s*(input|output)\s+wire\s+(\w+)", prov[:prov.index(");", prov.index("module ot_die_start_stages"))], re.M)
    insts = [(m.group(1), m.group(2), m.group(3)) for m in INST.finditer(body)]
    by_clk = {}
    for mod, inst, conn in insts:
        c = re.search(r"\.clk\(t_st_(\w+?)__clk\)", conn)
        if not c:
            raise StartGlError(f"{inst}: no .clk(t_st_<id>__clk) connection")
        by_clk.setdefault(c.group(1), []).append((mod, inst))
    stages = {s["id"]: s for s in st["stages"]}
    relays = {q["id"]: q for s in st["stages"] for q in s.get("reset_relays", ())}
    if isinstance(st.get("reset_relays"), list):
        relays.update({str(q["id"]): q for q in st["reset_relays"] if "rect_um" in q})
    placed, missing = [], []
    for gid, members in sorted(by_clk.items()):
        s = stages.get(gid) or relays.get(gid)
        if s is None:
            raise StartGlError(f"{gid}: not in start_stages.json")
        cells, root = [], False
        for mod, inst in members:
            if mod == st["root_module"]:
                root = True
                continue
            if mod not in twins:
                raise StartGlError(f"{inst}: module {mod} is not in start_cells_gl.v")
            cells += [(f"{inst}/{leaf}", m) for leaf, m in twins[mod]]
        if root:
            for leaf, m in root_leaf:
                name = f"u_st_{gid}/{leaf}"
                r = (root_rects or {}).get(leaf) or (root_rects or {}).get(name)
                if r is None:
                    missing.append(name)
                    continue
                placed.append((name, m, r[0], r[1], orient(r[1])))
            if cells:
                raise StartGlError(f"{gid}: the root stage also holds other cells")
            continue
        fr = s.get("flop_rects_um") or ([s["rect_um"]] if "rect_um" in s else [])
        placed += place_group(gid, cells, fr, s.get("clock_bay_um"))
    if missing:
        raise StartGlError(f"root cells without a rectangle (--root-rects): {len(missing)}, e.g. {', '.join(missing[:4])}")
    n_stage = len([g for g in by_clk if g in stages])
    names = [p[0] for p in placed]
    if len(set(names)) != len(names):
        raise StartGlError("duplicate leaf placement")
    clk_ports = {f"t_st_{g}__clk" for g in by_clk}
    wires = "".join(f"  wire {n};\n" for k, n in ports if n not in clk_ports)
    mods = "".join(re.search(rf"^module\s+{re.escape(m)}\b.*?^endmodule\n", t, re.M | re.S).group(0) + "\n"
                   for m, t in ((m, (d / "start_cells_gl.v").read_text()) for m in sorted(twins)))
    body = re.sub(r"^\s*(?:wire|input|output)\s+(?:wire\s+)?t_st_\w+__clk\s*;?\s*$", "", body, flags=re.M)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "start_gl.v").write_text(wires + body + "\n" + "// ---- modules\n" + mods + root_text.strip() + "\n")
    (out / "start_gl.tcl").write_text("".join(f"place_inst -name {{{n}}} -location {{{x:.4f} {y:.4f}}} -orient {o} -status FIRM\n" for n, _, x, y, o in placed))
    rep = dict(schema="ot_start_gl/1", input_files=shas, stages=n_stage, groups=len(by_clk), leaf_cells=len(placed),
               root_rects_used=bool(root_rects), countable=True, real_cells=True)
    (out / "start_gl.json").write_text(json.dumps(rep, indent=1) + "\n")
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--root-rects")
    a = ap.parse_args(argv)
    try:
        rep = build(a.dir, a.out, read_root_rects(a.root_rects) if a.root_rects else None)
    except (StartGlError, OSError, ValueError, KeyError) as e:
        print("START_GL FAIL", e)
        return 1
    print("START_GL", json.dumps(rep, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
