#!/usr/bin/env python3
"""route_digest: canonical routed-geometry digest of two OpenROAD databases (SIGNOFF-INTEG A 12-03), run inside the ORFS image:

  openroad -python -no_init -exit route_digest.py     env OT_RD_SEED, OT_RD_FINAL (ODB paths), OT_RD_OUT (json), OT_RD_TMP (scratch dir)

Each database is serialised by OpenROAD itself (write_def, write_lef, write_tech_lef: wire paths, vias and patch RECTs included),
and the text is reduced to sorted lines, so neither object order nor wire path order matters.  Covered: die area, tracks, tech LEF
(layers, rules, vias), every used master, every instance (name, master, location, orientation, placement status), every net and
special net (terminals, wiring, non-default rule), block pins, via and rule definitions, blockages, fills and any other DEF section.
Left out: PROPERTY / SOURCE / WEIGHT and similar annotations, ROW and GCELLGRID statements (no router DRC reads them).

One legitimate post-route step adds objects: filler placement (5_3_fillcell).  An instance that is only in the FINAL database is
left out of its digest only when its master is CLASS CORE SPACER with supply pins only and no routing / cut shape above the lowest
routing layer, no signal net names it, and its lowest-layer shapes touch no signal wire, via or patch.  Each such instance is
counted in the result.  Every other added, removed or changed object is a difference; nothing else is ignored."""
import collections
import hashlib
import json
import os
import re
import sys

SCHEMA = "opentallas.route_digest.v1"
DROP_ATTRS = ("PROPERTY", "SOURCE", "WEIGHT", "ORIGINAL", "ESTCAP", "FREQUENCY")
SKIP_STATEMENTS = ("ROW", "GCELLGRID")
SUPPLY = ("POWER", "GROUND")
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|\S+')


def digest(lines):
    h = hashlib.sha256()
    for x in sorted(lines):
        h.update(x.encode())
        h.update(b"\n")
    return h.hexdigest()


# ---- DEF ------------------------------------------------------------------------------------------------------------
def def_items(lines):
    """-> (section or None, tokens) for every header statement (section None) and every section entry ('- ... ;')"""
    section, buf = None, []
    for line in lines:
        toks = TOKEN.findall(line)
        if not toks or toks[0].startswith("#"):
            continue
        if not buf:
            if toks[0] == "END":
                section = None
                continue
            if section is None and len(toks) >= 2 and (toks[0] == "PROPERTYDEFINITIONS" or (len(toks) == 3 and toks[2] == ";"
                                                       and toks[1].isdigit()) or toks[0] == "BEGINEXT"):
                section = toks[0]
                continue
            if toks[0] == "PROPERTYDEFINITIONS" and section is None:
                section = toks[0]
                continue
        if section in ("PROPERTYDEFINITIONS",):
            continue
        for t in toks:
            if t == ";":
                if buf:
                    yield section, buf
                buf = []
            else:
                buf.append(t)
    if buf:
        yield section, buf


def options(tokens):
    """split an entry at '+' -> (head tokens, [option tokens])"""
    parts = [[]]
    for t in tokens:
        if t == "+":
            parts.append([])
        else:
            parts[-1].append(t)
    return parts[0], [p for p in parts[1:] if p]


def component(tokens):
    head, opts = options(tokens[1:])
    kept = [" ".join(o) for o in opts if o[0] not in DROP_ATTRS]
    place = next((o for o in opts if o[0] in ("PLACED", "FIXED", "COVER") and len(o) >= 6), None)
    xy = (int(place[2]), int(place[3]), place[5]) if place else None
    return head[0], head[1], " ".join([head[0], head[1]] + sorted(kept)), xy


def path(tokens):
    """one wiring statement with every '*' coordinate resolved; -> (canonical text, layer, [(x, y, (dx1, dy1, dx2, dy2))] patches)"""
    out, patches, last, i = [], [], [None, None], 0
    layer = tokens[0] if tokens else ""
    while i < len(tokens):
        t = tokens[i]
        if t == "RECT" and i + 6 <= len(tokens) and tokens[i + 1] == "(":
            j = tokens.index(")", i + 2)
            d = tuple(int(v) for v in tokens[i + 2:j])
            patches.append((int(last[0]), int(last[1]), d))
            out.append("RECT ( %s )" % " ".join(map(str, d)))
            i = j + 1
        elif t == "(":
            j = tokens.index(")", i + 1)
            pt = tokens[i + 1:j]
            for k in (0, 1):
                if pt[k] == "*":
                    pt[k] = last[k]
                last[k] = pt[k]
            out.append("( %s )" % " ".join(map(str, pt)))
            i = j + 1
        else:
            out.append(t)
            i += 1
    return " ".join(out), layer, patches


def net(tokens):
    """a NETS / SPECIALNETS entry -> (name, [terminals], [attributes], [wiring paths as token lists])"""
    name, i, terms = tokens[1], 2, []
    while i < len(tokens) and tokens[i] == "(":
        j = tokens.index(")", i + 1)
        terms.append(tuple(tokens[i + 1:j]))
        i = j + 1
    attrs, paths, cur, wiring = [], [], None, False
    while i < len(tokens):
        t = tokens[i]
        if t == "+":
            key = tokens[i + 1]
            if key in ("ROUTED", "FIXED", "COVER", "NOSHIELD"):
                cur, wiring, i = (["NOSHIELD"] if key == "NOSHIELD" else []), True, i + 2
                paths.append(cur)
                continue
            if key == "SHIELD":
                cur, wiring, i = [], True, i + 3
                paths.append(cur)
                cur.append("SHIELD=" + tokens[i - 1])
                continue
            if wiring and key in ("SHAPE", "STYLE", "MASK"):
                cur.extend((key, tokens[i + 2]))
                i += 3
                continue
            wiring = False
            attrs.append([])
            i += 1
            continue
        if wiring:
            if t == "NEW":
                cur = []
                paths.append(cur)
            else:
                cur.append(t)
        elif attrs:
            attrs[-1].append(t)
        else:
            attrs.append([t])
        i += 1
    return name, terms, [" ".join(a) for a in attrs if a and a[0] not in DROP_ATTRS], paths


def read_def(lines):
    """-> dict(components={name: (master, line, (x, y, orient))}, nets={(section, name): [terms, attrs, paths]}, other={category: [lines]})"""
    d = dict(components={}, nets={}, other=collections.defaultdict(list))
    for section, tok in def_items(lines):
        if section is None:
            if tok[0] not in SKIP_STATEMENTS:
                d["other"]["header"].append(" ".join(tok))
        elif section == "COMPONENTS":
            name, master, line, xy = component(tok)
            d["components"][name] = (master, line, xy)
        elif section in ("NETS", "SPECIALNETS"):
            name, terms, attrs, paths = net(tok)
            n = d["nets"].setdefault((section, name), [[], [], []])
            n[0] += terms
            n[1] += attrs
            n[2] += [path(p) for p in paths if p]
        elif section == "PINS":
            head, opts = options(tok[1:])
            ports = [[]]
            for o in opts:
                if o[0] == "PORT":
                    ports.append([])
                elif o[0] not in DROP_ATTRS:
                    ports[-1].append(" ".join(o))
            d["other"]["pins"].append("%s %s" % (" ".join(head), " | ".join(sorted(" + ".join(p) for p in ports))))
        else:
            head, opts = options(tok[1:])
            d["other"][section.lower()].append(" + ".join([" ".join(head)] + sorted(" ".join(o) for o in opts if o[0] not in DROP_ATTRS)))
    return d


# ---- LEF ------------------------------------------------------------------------------------------------------------
def tech_layers(text):
    """-> {layer name: TYPE} in file order"""
    return collections.OrderedDict((m.group(1), m.group(2)) for m in re.finditer(r"^LAYER\s+(\S+)\s*$\s+TYPE\s+(\S+)", text, re.M))


def macros(text):
    """-> {name: dict(digest, spacer, size, origin, pin_uses, layers=[(layer, rects um)], via)}"""
    out = {}
    for m in re.finditer(r"^MACRO\s+(\S+)\s*$(.*?)^END\s+\1\s*$", text, re.M | re.S):
        name, body = m.group(1), m.group(2)
        size = re.search(r"^\s*SIZE\s+([\d.]+)\s+BY\s+([\d.]+)", body, re.M)
        org = re.search(r"^\s*ORIGIN\s+(-?[\d.]+)\s+(-?[\d.]+)", body, re.M)
        layers, cur = [], None
        for line in body.splitlines():
            t = line.split()
            if not t:
                continue
            if t[0] == "LAYER":
                cur = (t[1], [])
                layers.append(cur)
            elif t[0] == "RECT" and cur is not None:
                v = [x for x in t[1:] if x != ";"]
                cur[1].append(tuple(map(float, v[-4:])))
            elif t[0] in ("POLYGON", "PATH") and cur is not None:
                cur[1].append(None)
        n_pins = len(re.findall(r"^\s*PIN\s+\S+", body, re.M))
        uses = re.findall(r"^\s*USE\s+(\S+)", body, re.M)
        out[name] = dict(digest=digest([" ".join(body.split())]), spacer=bool(re.search(r"^\s*CLASS\s+CORE\s+SPACER\b", body, re.M)),
                         size=(float(size.group(1)), float(size.group(2))) if size else None,
                         origin=(float(org.group(1)), float(org.group(2))) if org else (0.0, 0.0),
                         supply_only=len(uses) == n_pins and all(u in SUPPLY for u in uses),
                         layers=layers, via=bool(re.search(r"^\s*VIA\s", body, re.M)))
    return out


def filler_shapes(m, layers, low, xy, dbu):
    """lowest-routing-layer rectangles (dbu) of a placed filler candidate, or None when it cannot be judged benign"""
    if not (m and m["spacer"] and m["supply_only"] and m["size"] and not m["via"] and xy):
        return None
    w, h = m["size"]
    x, y, orient = xy
    out = []
    for layer, rects in m["layers"]:
        kind = layers.get(layer)
        if kind == "CUT" or (kind == "ROUTING" and layer != low) or kind is None:
            return None
        if layer != low:
            continue
        for r in rects:
            if r is None:
                return None
            x0, y0, x1, y1 = r[0] + m["origin"][0], r[1] + m["origin"][1], r[2] + m["origin"][0], r[3] + m["origin"][1]
            if orient in ("S", "FN"):
                x0, x1 = w - x1, w - x0
            if orient in ("S", "FS"):
                y0, y1 = h - y1, h - y0
            if orient not in ("N", "S", "FN", "FS"):
                return None
            out.append((x + int(round(x0 * dbu)), y + int(round(y0 * dbu)), x + int(round(x1 * dbu)), y + int(round(y1 * dbu))))
    return out


def touching(shapes, others, cell=1000):
    """names (keys of `others`: {name: [rects]}) whose rectangles touch or overlap any rectangle of `shapes`"""
    grid = collections.defaultdict(list)
    for r in shapes:
        for i in range(r[0] // cell, r[2] // cell + 1):
            for j in range(r[1] // cell, r[3] // cell + 1):
                grid[i, j].append(r)
    hit = set()
    for name, rects in others.items():
        for a in rects:
            if any(a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]
                   for i in range(a[0] // cell, a[2] // cell + 1) for j in range(a[1] // cell, a[3] // cell + 1)
                   for b in grid.get((i, j), ())):
                hit.add(name)
                break
    return hit


def benign_fillers(seed, final, lib_text, tech_text, low_signal=()):
    """names of the instances only in `final` that are benign post-route fillers (module doc); low_signal = lowest-layer
    signal wire / via rectangles of the final database (dbu; patch RECTs are added here from its DEF)"""
    layers = tech_layers(tech_text)
    low = next((n for n, t in layers.items() if t == "ROUTING"), None)
    lib = macros(lib_text)
    units = next((x.split() for x in final["other"].get("header", []) if x.startswith("UNITS ")), None)
    if not units or low is None:
        return set()
    dbu = int(units[-1])
    signal_terms, shapes = set(), list(low_signal)
    for (section, name), (terms, attrs, paths) in final["nets"].items():
        if section == "SPECIALNETS" and any(a.split()[:1] == ["USE"] and a.split()[1] in SUPPLY for a in attrs):
            continue
        if any(a.split()[:1] == ["USE"] and a.split()[1] in SUPPLY for a in attrs):
            continue
        signal_terms.update(t[0] for t in terms)
        for _text, layer, patches in paths:
            if layer == low:
                shapes.extend((x + a, y + b, x + c, y + d) for x, y, (a, b, c, d) in patches)
    cand = {}
    for name, (master, _line, xy) in final["components"].items():
        if name in seed["components"] or name in signal_terms:
            continue
        r = filler_shapes(lib.get(master), layers, low, xy, dbu)
        if r is not None:
            cand[name] = r
    return set(cand) - touching(shapes, cand)


def categories(d, lib_text, tech_text, skip=frozenset()):
    """-> {category: [canonical lines]} of one database, the instances in `skip` (and their terminals) left out"""
    c = {k: list(v) for k, v in d["other"].items()}
    c["instances"] = [line for n, (_m, line, _xy) in d["components"].items() if n not in skip]
    lib = macros(lib_text)
    used = {m for n, (m, _l, _xy) in d["components"].items() if n not in skip}
    c["masters"] = ["%s %s" % (m, lib[m]["digest"] if m in lib else "MISSING") for m in used]
    c["tech"] = [" ".join(tech_text.split())]
    nets, special = [], []
    for (section, name), (terms, attrs, paths) in d["nets"].items():
        t = [" ".join(x) for x in terms if x[0] not in skip]
        line = "%s terms=%d:%s attrs=%s wires=%d:%s" % (name, len(t), digest(t), "; ".join(sorted(attrs)), len(paths),
                                                       digest([p[0] for p in paths]))
        (special if section == "SPECIALNETS" else nets).append(line)
    c["nets"], c["specialnets"] = nets, special
    return c


def combined(cats):
    return digest(["%s %s" % (k, digest(v)) for k, v in cats.items() if v])


def compare(seed, final):
    """per-category comparison of two {category: [lines]} -> (equal, {category: {removed, added, first_removed, first_added}})"""
    diff = {}
    for k in sorted(set(seed) | set(final)):
        a, b = collections.Counter(seed.get(k, [])), collections.Counter(final.get(k, []))
        r, ad = a - b, b - a
        if r or ad:
            diff[k] = dict(removed=sum(r.values()), added=sum(ad.values()),
                           first_removed=[x[:200] for x in sorted(r)[:3]], first_added=[x[:200] for x in sorted(ad)[:3]])
    return not diff, diff


def result(seed, final, low_signal=()):
    """seed / final = (def lines, library LEF text, tech LEF text) -> the digest record"""
    a, b = read_def(seed[0]), read_def(final[0])
    skip = benign_fillers(a, b, final[1], final[2], low_signal)
    ca, cb = categories(a, seed[1], seed[2]), categories(b, final[1], final[2], skip)
    equal, diff = compare(ca, cb)
    fill = collections.Counter(b["components"][n][0] for n in skip)
    return dict(schema=SCHEMA, seed_digest=combined(ca), final_digest=combined(cb), equal=equal, difference=diff,
                added_fillers=sum(fill.values()), added_filler_masters=dict(sorted(fill.items())),
                counts={k: len(v) for k, v in sorted(cb.items())})


# ---- OpenROAD side ----------------------------------------------------------------------------------------------------
def low_signal_rects(block):
    """lowest-routing-layer rectangles of every signal wire segment and via (patch RECTs come from the DEF)"""
    import odb
    tech = block.getDataBase().getTech()
    low = next(ly.getName() for ly in tech.getLayers() if ly.getRoutingLevel() == 1)
    vias, out = {}, []
    it, p, ps = odb.dbWirePathItr(), odb.dbWirePath(), odb.dbWirePathShape()
    for n in block.getNets():
        w = n.getWire()
        if w is None or str(n.getSigType()) in SUPPLY:
            continue
        it.begin(w)
        while it.getNextPath(p):
            while it.getNextShape(ps):
                s = ps.shape
                if s.isVia():
                    v = s.getTechVia() or s.getVia()
                    k = v.getName()
                    if k not in vias:
                        vias[k] = [(b.xMin(), b.yMin(), b.xMax(), b.yMax()) for b in v.getBoxes() if b.getTechLayer().getName() == low]
                    x, y = s.getViaXY()
                    out.extend((x + a, y + b, x + c, y + d) for a, b, c, d in vias[k])
                elif s.getTechLayer().getName() == low:
                    out.append((s.xMin(), s.yMin(), s.xMax(), s.yMax()))
    return out


def dump(path_, tmp, tag):
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, path_)
    block = db.getChip().getBlock()
    f = os.path.join(tmp, tag)
    odb.write_def(block, f + ".def")
    odb.write_tech_lef(db.getTech(), f + ".tech.lef")
    lib = []
    for i, l in enumerate(db.getLibs()):
        odb.write_lef(l, "%s.lib%d.lef" % (f, i))
        lib.append(open("%s.lib%d.lef" % (f, i), errors="replace").read())
    return db, block, (f + ".def", "\n".join(lib), open(f + ".tech.lef", errors="replace").read())


def main():
    seed, final, out, tmp = (os.environ[k] for k in ("OT_RD_SEED", "OT_RD_FINAL", "OT_RD_OUT", "OT_RD_TMP"))
    os.makedirs(tmp, exist_ok=True)
    db, _block, s = dump(seed, tmp, "seed")
    odb_destroy(db)
    db, block, f = dump(final, tmp, "final")
    low = low_signal_rects(block)
    with open(s[0], errors="replace") as a, open(f[0], errors="replace") as b:
        res = result((a, s[1], s[2]), (b, f[1], f[2]), low)
    for n in os.listdir(tmp):
        os.unlink(os.path.join(tmp, n))
    os.rmdir(tmp)
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    print("ROUTE_DIGEST equal=%d fillers=%d differing=%s" % (res["equal"], res["added_fillers"], ",".join(sorted(res["difference"])) or "-"))


def odb_destroy(db):
    import odb
    odb.dbDatabase.destroy(db)


if __name__ == "__main__":
    main()
