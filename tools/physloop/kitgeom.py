"""kitgeom.py -- placed geometry of a kit from the kit's own files (stdlib only, read-only, no OpenROAD).

macros / outline, first source that exists:
  review/macros.tsv + review/layout.json      (dumped from the DB by the placement review)
  smell_review/*/geom*.tsv                    (tools/autopilot/geom_dump.tcl dump of a checkpoint)
  macro_place.tcl + macros/*.lef SIZE + instance->master from 1_synth_odb.v
pins: block pins pins.json / plan_pins.json / io.tcl; macro pin faces from macros/*.lef.
"""
import glob
import json
import os
import re

FACES = ("W", "E", "S", "N")


def _read(path):
    try:
        with open(path, errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def norm(name):
    return name.replace("\\", "").strip("{} ")


def config_die(kit):
    m = re.search(r"DIE_AREA\s*[:?]?=\s*([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)", _read(os.path.join(kit, "config.mk")))
    return tuple(map(float, m.groups())) if m else None


def parse_lef(text):
    """-> {master: {"size": (w, h), "pins": [(x, y, layer)]}} (signal / clock pins only)"""
    out = {}
    for m in re.finditer(r"(?ms)^\s*MACRO\s+(\S+)\s*$(.*?)^\s*END\s+\1\s*$", text):
        body = m.group(2)
        s = re.search(r"\bSIZE\s+([\d.]+)\s+BY\s+([\d.]+)", body)
        if not s:
            continue
        pins = []
        for p in re.finditer(r"(?ms)^\s*PIN\s+(\S+)\s*$(.*?)^\s*END\s+\1\s*$", body):
            pb = p.group(2)
            if re.search(r"USE\s+(POWER|GROUND)", pb) or p.group(1) in ("VDD", "VSS"):
                continue
            lay = re.search(r"LAYER\s+(\S+)", pb)
            r = re.search(r"RECT(?:\s+MASK\s+\d+)?\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)", pb)
            if r:
                x0, y0, x1, y1 = map(float, r.groups())
                pins.append(((x0 + x1) / 2, (y0 + y1) / 2, lay.group(1) if lay else ""))
        out[m.group(1)] = {"size": (float(s.group(1)), float(s.group(2))), "pins": pins}
    return out


def kit_lefs(kit):
    out = {}
    for p in sorted(glob.glob(os.path.join(kit, "macros", "*.lef"))) + sorted(glob.glob(os.path.join(kit, "macros", "*", "*.lef"))):
        for k, v in parse_lef(_read(p)).items():
            out.setdefault(k, v)
    return out


def placements(kit):
    """macro_place.tcl -> [(name, x, y, orient)]"""
    out = []
    for p in ("macro_place.tcl", "macro_placement.tcl"):
        for m in re.finditer(r"place_macro\s+-macro_name\s+(\{[^}]*\}|\S+)\s+-location\s+\{\s*([-\d.]+)\s+([-\d.]+)\s*\}(?:\s+-orientation\s+(\S+))?",
                             _read(os.path.join(kit, p))):
            out.append((norm(m.group(1)), float(m.group(2)), float(m.group(3)), m.group(4) or "R0"))
        if out:
            break
    return out


def instance_masters(kit, masters):
    """{instance: master} for the given masters, read from the kit's structural netlist"""
    out = {}
    if not masters:
        return out
    rx = re.compile(r"^\s*(%s)\s+(?:#\s*\([^;]*?\)\s*)?(\\\S+|[A-Za-z_]\S*?)\s*\(" % "|".join(map(re.escape, masters)))
    for p in ("1_synth_odb.v",):
        path = os.path.join(kit, p)
        if not os.path.isfile(path):
            continue
        with open(path, errors="replace") as f:
            for ln in f:
                m = rx.match(ln)
                if m:
                    out[norm(m.group(2))] = m.group(1)
    return out


def hard_instances(kit, names):
    """which of these instance names are hard macros / hardened children in the kit netlist (master is not a std cell)"""
    want = {norm(n) for n in names}
    out = set()
    if not want:
        return out
    rx = re.compile(r"^\s*([A-Za-z_]\w*)\s+(?:#\s*\([^;]*?\)\s*)?(\\\S+|[A-Za-z_][\w$]*)\s*\(")
    for p in ("1_synth_odb.v",):
        try:
            f = open(os.path.join(kit, p), errors="replace")
        except OSError:
            continue
        with f:
            for ln in f:
                m = rx.match(ln)
                if m and norm(m.group(2)) in want and "ASAP7" not in m.group(1):
                    out.add(norm(m.group(2)))
    return out


def macros_from_review(kit):
    rows = _read(os.path.join(kit, "review", "macros.tsv")).splitlines()
    out = []
    if len(rows) > 1 and rows[0].startswith("name\tmaster\tx0"):
        for r in rows[1:]:
            t = r.split("\t")
            if len(t) >= 6:
                out.append({"name": norm(t[0]), "master": t[1], "bbox": tuple(map(float, t[2:6])),
                            "halo": tuple(map(float, t[6:10])) if len(t) >= 10 else (0.0,) * 4})
    return out


def kit_bases(kit):
    """the kit directory and, for an ECO copy (.../eco*/x1), the kit it was copied from"""
    out = [kit.rstrip("/")]
    up = os.path.dirname(out[0])
    if re.fullmatch(r"x\d+", os.path.basename(out[0])) and os.path.basename(up).startswith("eco"):
        out.append(os.path.dirname(up))
    return out


def dump_die(path):
    with open(path, errors="replace") as f:
        for ln in f:
            if ln.startswith("D\t"):
                return tuple(map(float, ln.split("\t")[1:5]))
    return None


def macros_from_dump(kit):
    cands = sorted(glob.glob(os.path.join(kit, "smell_review", "*", "geom*.tsv")), key=os.path.getmtime, reverse=True)
    # the item's own dump of this type, when the run directory was pruned
    cands += glob.glob(os.path.join(kit, "..", "..", "geom", "geom.tsv"))
    for p in cands:
        out = []
        with open(p, errors="replace") as f:
            for ln in f:
                t = ln.rstrip("\n").split("\t")
                if t[0] == "C" and len(t) > 8 and t[2] == "M":
                    out.append({"name": norm(t[8]), "master": t[3], "bbox": tuple(map(float, t[4:8])), "halo": (0.0,) * 4})
        if out:
            return out, p
    return [], ""


def macros_from_place(kit, lefs):
    pl = placements(kit)
    if not pl:
        return []
    inst = instance_masters(kit, sorted(lefs))
    out = []
    for name, x, y, orient in pl:
        master = inst.get(name)
        if not master:
            continue
        w, h = lefs[master]["size"]
        if orient in ("R90", "R270", "MXR90", "MYR90"):
            w, h = h, w
        out.append({"name": name, "master": master, "bbox": (x, y, x + w, y + h), "halo": (0.0,) * 4, "orient": orient})
    return out


def die_pins(kit):
    """[(x, y, layer)] of the block's own signal pins"""
    for f in ("pins.json", "plan_pins.json"):
        try:
            d = json.loads(_read(os.path.join(kit, f)) or "null")
        except ValueError:
            continue
        pins = d.get("pins") if isinstance(d, dict) else d
        if isinstance(pins, list):
            out = [(float(p["x"]), float(p["y"]), p.get("layer", "")) for p in pins if isinstance(p, dict) and "x" in p and "y" in p]
            if out:
                return out
    return [(float(m.group(2)), float(m.group(3)), m.group(1)) for m in
            re.finditer(r"place_pin\b[^\n]*?-layer\s+(\S+)\s+-location\s+\{([-\d.]+)\s+([-\d.]+)\}", _read(os.path.join(kit, "io.tcl")))]


def face_of(x, y, box):
    d = {"W": abs(x - box[0]), "E": abs(box[2] - x), "S": abs(y - box[1]), "N": abs(box[3] - y)}
    return min(d, key=d.get)


def _mirror(x, y, w, h, orient):
    if orient in ("MY", "R180"):
        x = w - x
    if orient in ("MX", "R180"):
        y = h - y
    return x, y


def load(kit):
    """-> {"die", "macros", "source", "faces": [{"owner", "face", "line", "pins": [coord along face]}]}"""
    for base in kit_bases(kit):
        g = _load(base)
        if g["die"] or g["macros"]:
            return g
    return g


def _load(kit):
    die = config_die(kit)
    lefs = kit_lefs(kit)
    macros, source = macros_from_review(kit), "review/macros.tsv"
    if not macros:
        macros, source = macros_from_dump(kit)
    if not macros:
        macros, source = macros_from_place(kit, lefs), "macro_place.tcl+macros/*.lef"
    if not die and source.endswith(".tsv") and os.path.isfile(source):
        die = dump_die(source)
    if not die:
        m = re.search(r'"die"\s*:\s*\[([^\]]*)\]', _read(os.path.join(kit, "review", "layout.json"))[:4000])
        if m:
            die = tuple(float(x) for x in m.group(1).split(","))
    placed = {n: o for n, _, _, o in placements(kit)}
    faces = []

    def add(owner, box, pts):
        by = {f: [] for f in FACES}
        for x, y in pts:
            f = face_of(x, y, box)
            by[f].append(y if f in "WE" else x)
        for f, c in by.items():
            if c:
                line = {"W": box[0], "E": box[2], "S": box[1], "N": box[3]}[f]
                faces.append({"owner": owner, "face": f, "line": line, "pins": sorted(c)})
    if die:
        add("(block)", die, [(x, y) for x, y, _ in die_pins(kit)])
    for m in macros:
        lef = lefs.get(m["master"])
        if not lef or not lef["pins"]:
            continue
        w, h = lef["size"]
        o = m.get("orient") or placed.get(m["name"], "R0")
        pts = []
        for x, y, _ in lef["pins"]:
            x, y = _mirror(x, y, w, h, o)
            pts.append((m["bbox"][0] + x, m["bbox"][1] + y))
        add(m["name"], m["bbox"], pts)
    return {"die": die, "macros": macros, "source": source if macros else "none", "faces": faces}
