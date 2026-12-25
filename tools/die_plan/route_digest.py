#!/usr/bin/env python3
"""route_digest: canonical routed-geometry digest of two OpenROAD databases (SIGNOFF-INTEG A 12-03), run inside the ORFS image:

  openroad -python -no_init -exit route_digest.py     env OT_RD_SEED, OT_RD_FINAL (ODB paths), OT_RD_OUT (json), OT_RD_TMP (scratch),
                                                      OT_RD_OPENS=always|differ, OT_RD_MARKERS (json list of router markers to measure on the
                                                      seed), OT_RD_CACHE (dir, seed half), OT_RD_SEED_SHA

Each database is serialised by OpenROAD itself (write_def, write_lef, write_tech_lef: wire paths, vias and patch RECTs included).
Every entry becomes one canonical line; a category's digest is the SUM of the line sha256s (order independent, streamed) plus the
line count.  Covered: die area, tracks, tech LEF, every used master, every instance (name, master, location, orientation,
placement status), every net and special net (terminals, wiring, non-default rule), block pins, via and rule definitions,
blockages, fills and any other DEF section.  Left out: PROPERTY / SOURCE / WEIGHT annotations, ROW and GCELLGRID statements.

One legitimate post-route step adds objects: filler placement.  An instance only in the FINAL database is left out of its digest
only when route_geom.Fillers finds it benign; every such instance is counted.  Everything else is a difference.
When the digests differ (or on request) the signal nets of the final database are also checked for opens (route_geom)."""
import collections
import gzip
import hashlib
import json
import os
import shutil
import sys

try:
    import route_geom as G
    import wire_form
except ImportError:                                      # run as a script inside the container
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import route_geom as G
    import wire_form

SCHEMA = "opentallas.route_digest.v2"
DROP_ATTRS = ("PROPERTY", "SOURCE", "WEIGHT", "ORIGINAL", "ESTCAP", "FREQUENCY")
SKIP_STATEMENTS = ("ROW", "GCELLGRID")
MOD = 1 << 256


def h(line):
    return int.from_bytes(hashlib.sha256(line.encode()).digest(), "big")


def small(lines):
    """order-independent digest of one entry's parts"""
    return "%d:%064x" % (len(lines), sum(h(x) for x in lines) % MOD)


class Multi:
    """category -> (sum of line sha256, count); keep = categories whose lines are retained (for a mismatch report)"""

    def __init__(self, keep=()):
        self.sum, self.n, self.keep, self.lines = collections.defaultdict(int), collections.Counter(), set(keep), collections.defaultdict(list)

    def add(self, cat, line, sign=1):
        self.sum[cat] = (self.sum[cat] + sign * h(line)) % MOD
        self.n[cat] += sign
        if cat in self.keep:
            if sign > 0:
                self.lines[cat].append(line)
            else:
                self.lines[cat].remove(line)

    def table(self):
        return {k: "%d:%064x" % (self.n[k], self.sum[k]) for k in sorted(self.sum) if self.n[k] or self.sum[k]}


def combined(table):
    return hashlib.sha256("\n".join("%s %s" % kv for kv in sorted(table.items())).encode()).hexdigest()


class Side:
    """one database: source = callable returning a fresh iterator of DEF lines; lib / tech LEF texts"""

    def __init__(self, source, lib_text, tech_text, unserialised=()):
        """unserialised = special-wire shapes on nets not flagged special: metal write_def (and with it the router, the DEF and the
        GDS made from it) does not see, read from the database itself"""
        self.source, self.lib_text, self.tech_text, self.unserialised = source, lib_text, tech_text, list(unserialised)
        self.dbu = 1000
        for section, tok in G.def_items(self.source()):
            if section is not None:
                break
            if tok[0] == "UNITS":
                self.dbu = int(tok[-1])
        self.T = G.tech(tech_text, self.dbu)
        self.lib = G.macros(lib_text, self.dbu, self.T["vias"])


def instance_line(name, master, opts):
    kept = [" ".join(o) for o in opts if o[0] not in DROP_ATTRS]
    return " ".join([name, master] + sorted(kept))


def untaper(p, rule, ndr, layers):
    """metal form of a wiring path: TAPER is dropped where the net's rule has the default width on that layer (same metal; only
    the spacing rule the router applies there differs).  -> (path, dropped 0 / 1)"""
    if "TAPER" not in p:
        return p, 0
    i = p.index("TAPER")
    layer = p[i - 1] if i and p[i - 1] in layers else next((x for x in p if x in layers), None)
    info, wide = layers.get(layer), ndr.get(rule, {}).get(layer)
    if info is None or (wide is not None and wide != info["width"]):
        return p, 0
    return p[:i] + p[i + 1:], 1


def row(tok):
    """a DEF ROW statement -> (x, y, orientation, sites, step)"""
    nx, step = (int(tok[7]), int(tok[11])) if len(tok) > 11 else (1, 0)
    return int(tok[3]), int(tok[4]), tok[5], nx, step


def digest(side, skip=None, keep=(), metal=None, rows=(), found=None):
    """-> (Multi, set of instance names).  skip = None for the seed; else the seed's instance names: instances outside it are filler
    candidates, judged while streaming (on the SEED's rows: ROW statements are not digested, so the final database may not bring
    its own) and taken out of the digest only when benign; then also -> filler record"""
    M, names, used = Multi(keep), set(), collections.Counter()
    fill = None
    cand_lines, cand_master = {}, {}
    if skip is not None:
        fill = G.Fillers(side.T, side.lib, rows)
        for section, tok in G.def_items(side.source()):
            if section == "COMPONENTS" and tok[1] not in skip:
                _, opts = G.options(tok[3:])
                fill.add(tok[1], tok[2], G.placement(opts))
    vias, ndr = dict(side.T["vias"]), {}
    for section, tok in G.def_items(side.source()):
        if section is None:
            if tok[0] not in SKIP_STATEMENTS:
                M.add("header", " ".join(tok))
            elif found is not None and tok[0] == "ROW":
                found.append(row(tok))
            continue
        if section == "COMPONENTS":
            name, master = tok[1], tok[2]
            _, opts = G.options(tok[3:])
            line = instance_line(name, master, opts)
            names.add(name)
            used[master] += 1
            M.add("instances", line)
            if skip is not None and name not in skip:
                cand_lines[name], cand_master[name] = line, master
                if name not in fill.cand:
                    fill.instance(name, master, G.placement(opts))
            elif fill is not None:
                fill.instance(name, master, G.placement(opts))
        elif section in ("NETS", "SPECIALNETS"):
            name, terms, attrs, paths = G.net(tok)
            use = G.net_use(attrs)
            if fill is not None:
                supply = use in G.SUPPLY
                if not supply:
                    for t in terms:
                        if t[0] in cand_lines:
                            fill.reject(t[0], "named by signal net %s" % name)
                else:
                    terms = [t for t in terms if t[0] not in cand_lines]
                kind = use[0] if supply else "S"
                low = fill.low
                for p in paths:
                    if low is None or not fill.cand:
                        break
                    try:
                        rule = next((a[1] for a in attrs if a[0] == "NONDEFAULTRULE"), None)
                        shapes = G.wire_shapes(p, section == "SPECIALNETS", side.T, vias, ndr, rule) if _on_low(p, low, vias) else []
                    except (ValueError, KeyError, IndexError):
                        for n in list(fill.cand):
                            fill.reject(n, "unreadable lowest-layer wiring of net %s" % name)
                        shapes = []
                    for _, rs in shapes:
                        for layer, r in rs:
                            if layer == low:
                                fill.obstacle(kind, r, "net %s" % name)
            if metal is not None and section == "NETS":
                rule = next((a[1] for a in attrs if a[0] == "NONDEFAULTRULE"), None)
                done = [untaper(p, rule, ndr, side.T["layers"]) for p in paths]
                paths = [p for p, _ in done]
                if any(n for _, n in done):
                    metal[name] = metal.get(name, 0) + sum(n for _, n in done)
            cat = "nets" if section == "NETS" else "specialnets"
            M.add(cat, "%s terms=%s attrs=%s wires=%s" % (name, small([" ".join(t) for t in terms]),
                                                          "; ".join(sorted(" ".join(a) for a in attrs if a[0] not in DROP_ATTRS)),
                                                          small([" ".join(p) for p in paths])))
        elif section == "PINS":
            head, opts = G.options(tok[1:])
            ports = [[]]
            for o in opts:
                if o[0] == "PORT":
                    ports.append([])
                elif o[0] not in DROP_ATTRS:
                    ports[-1].append(" ".join(o))
            M.add("pins", "%s %s" % (" ".join(head), " | ".join(sorted(" + ".join(p) for p in ports))))
            if fill is not None and fill.cand:
                _, _, use, shapes = G.pin_shapes(tok, vias)
                for layer, r in shapes:
                    if layer == fill.low:
                        fill.obstacle(use[0] if use in G.SUPPLY else "S", r, "block pin %s" % head[0])
        else:
            if section == "VIAS":
                n, rs = G.def_via(tok)
                if rs:
                    vias[n] = rs
            elif section == "NONDEFAULTRULES":
                n, w = G.ndr_widths(tok)
                ndr[n] = w
            head, opts = G.options(tok[1:])
            M.add(section.lower(), " + ".join([" ".join(head)] + sorted(" ".join(o) for o in opts if o[0] not in DROP_ATTRS)))
    record = None
    if fill is not None:
        good = fill.benign()
        count = collections.Counter()
        for n in good:
            M.add("instances", cand_lines[n], -1)
            used[cand_master[n]] -= 1
            count[cand_master[n]] += 1
        record = dict(added_fillers=len(good), added_filler_masters=dict(sorted(count.items())),
                      rejected=len(cand_lines) - len(good),
                      rejected_why=sorted("%s: %s" % kv for kv in fill.bad.items() if kv[0] in cand_lines)[:10],
                      halo=dict(layer=fill.low, spacing=fill.spacing, eol=fill.eol))
    texts = G.macro_texts(side.lib_text)
    for m, n in used.items():
        if n > 0:
            M.add("masters", "%s %s" % (m, hashlib.sha256(" ".join(texts[m].split()).encode()).hexdigest() if m in texts else "MISSING"))
    M.add("tech", " ".join(side.tech_text.split()))
    for line in side.unserialised:
        M.add("unserialised", line)
    return M, names, record


def _on_low(p, low, vias):
    """cheap test whether a wiring path can put metal on the lowest layer"""
    return low in p[:2] or any(t in vias and any(ly == low for ly, _ in vias[t]) for t in p)


def opens(side):
    """signal nets of one database whose terminals are not all joined -> dict(checked, open, unresolved, first)"""
    T, lib, comps, pins, vias, ndr = side.T, side.lib, {}, collections.defaultdict(list), dict(side.T["vias"]), {}
    res = dict(checked=0, open=0, unresolved=0, first=[])
    special = collections.defaultdict(list)
    for pass_nets in (False, True):
        for section, tok in G.def_items(side.source()):
            if not pass_nets:
                if section == "COMPONENTS":
                    _, opts = G.options(tok[3:])
                    m = lib.get(tok[2])
                    if not (m and m.spacer):
                        comps[tok[1]] = (tok[2], G.placement(opts))
                elif section == "VIAS":
                    n, rs = G.def_via(tok)
                    if rs:
                        vias[n] = rs
                elif section == "NONDEFAULTRULES":
                    n, w = G.ndr_widths(tok)
                    ndr[n] = w
                elif section == "PINS":
                    try:
                        name, net, _, shapes = G.pin_shapes(tok, vias)
                    except (KeyError, ValueError, IndexError):
                        res["unresolved"] += 1
                        continue
                    pins[name] = shapes
                elif section == "SPECIALNETS":
                    name, _, attrs, paths = G.net(tok)
                    if G.net_use(attrs) not in G.SUPPLY:
                        special[name] += paths
                continue
            if section != "NETS":
                continue
            name, terms, attrs, paths = G.net(tok)
            if G.net_use(attrs) in G.SUPPLY or len(terms) < 2:
                continue
            res["checked"] += 1
            try:
                rule = next((a[1] for a in attrs if a[0] == "NONDEFAULTRULE"), None)
                ts = []
                for t in terms:
                    if t[0] == "PIN":
                        shapes = pins[t[1]]
                    else:
                        master, xy = comps[t[0]]
                        shapes = lib[master].placed(lib[master].pins[t[1]], xy)
                    if not shapes:
                        raise ValueError("terminal without shapes")
                    ts.append((" ".join(t), shapes))
                wires = []
                for p in paths:
                    wires += [rs for _, rs in G.wire_shapes(p, False, T, vias, ndr, rule)]
                for p in special.get(name, ()):
                    wires += [rs for _, rs in G.wire_shapes(p, True, T, vias, ndr, None)]
                lost = G.open_terms(ts, wires)
            except (KeyError, ValueError, IndexError) as e:
                res["unresolved"] += 1
                if len(res["first"]) < 10:
                    res["first"].append("%s: unresolved %s: %s" % (name, type(e).__name__, str(e)[:80]))
                continue
            if lost:
                res["open"] += 1
                if len(res["first"]) < 10:
                    res["first"].append("%s: open at %s" % (name, ", ".join(lost[:3])))
    return res


def sides_result(seed_half, final_side, seed_side=None, want_opens="differ", metal=False):
    """seed_half = (table, instance names, rows) of the seed; -> the digest record.  metal = compare metal only (untaper): used around a
    router iteration, which rewrites the TAPER flag of clock access segments without moving metal"""
    table, names, rows = seed_half
    flags = {} if metal else None
    M, _, record = digest(final_side, skip=names, metal=flags, rows=rows)
    ft = M.table()
    differ = sorted(k for k in set(table) | set(ft) if table.get(k) != ft.get(k))
    diff = {k: dict(seed=int(table.get(k, "0:").split(":")[0]), final=int(ft.get(k, "0:").split(":")[0])) for k in differ}
    if differ and seed_side is not None:
        a = digest(seed_side, keep=differ, metal={} if metal else None)[0].lines
        b = digest(final_side, skip=names, keep=differ, metal={} if metal else None, rows=rows)[0].lines
        for k in differ:
            x, y = collections.Counter(a[k]), collections.Counter(b[k])
            r, ad = x - y, y - x
            diff[k].update(removed=sum(r.values()), added=sum(ad.values()),
                           first_removed=[s[:200] for s in sorted(r)[:3]], first_added=[s[:200] for s in sorted(ad)[:3]])
    res = dict(schema=SCHEMA, seed_digest=combined(table), final_digest=combined(ft), equal=not differ, difference=diff,
               counts={k: int(v.split(":")[0]) for k, v in ft.items()}, **record)
    res["metal_only"] = bool(metal)
    if flags is not None:                                # what the metal-only comparison set aside
        res["untapered"] = dict(final_nets=len(flags), final_segments=sum(flags.values()))
    res["unserialised"] = dict(n=len(final_side.unserialised), first=sorted(final_side.unserialised)[:5])
    if want_opens == "always" or (want_opens == "differ" and differ):
        res["opens"] = opens(final_side)
    return res


def seed_half(side, metal=False):
    rows = []
    M, names, _ = digest(side, metal={} if metal else None, found=rows)
    return M.table(), names, rows


def result(seed, final, want_opens="differ", metal=False, markers=None):
    """seed / final = (def lines, library LEF text, tech LEF text) -> the digest record; markers = router marker lines to measure
    on the SEED database (record["gaps"])"""
    a, b = (Side(lambda v=list(x[0]): iter(v), x[1], x[2]) for x in (seed, final))
    res = sides_result(seed_half(a, metal), b, a, want_opens, metal)
    if markers:
        res["gaps"] = G.measure(a, markers)
    return res


# ---- OpenROAD side ----------------------------------------------------------------------------------------------------
def unserialised_metal(block):
    out = []
    for n in block.getNets():
        if n.isSpecial():
            # the mirror case: a regular wire on a net flagged special (no routed database holds one: 6 samples, 12-03) is
            # written to the DEF, but the router treats a special net's metal as given and does not check it
            if n.getWire() is not None:
                out.append("%s regular-wire-on-special-net" % n.getName())
            continue
        for sw in n.getSWires():
            for b in sw.getWires():
                if b.isVia():
                    v = b.getTechVia() or b.getBlockVia()
                    what = v.getName()
                else:
                    what = b.getTechLayer().getName()
                out.append("%s %s %d %d %d %d" % (n.getName(), what, b.xMin(), b.yMin(), b.xMax(), b.yMax()))
    return out


def dump(path, tmp, tag):
    """one database -> Side over its DEF / LEF dump in tmp"""
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, path)
    f = os.path.join(tmp, tag)
    odb.write_def(db.getChip().getBlock(), f + ".def")
    extra = unserialised_metal(db.getChip().getBlock())
    form = wire_form.scan(odb, db.getChip().getBlock(), cap=20)     # wires that the router's DRC would read on another layer than the database holds
    odb.write_tech_lef(db.getTech(), f + ".tech.lef")
    lib = []
    for i, library in enumerate(db.getLibs()):
        odb.write_lef(library, "%s.lib%d.lef" % (f, i))
        with open("%s.lib%d.lef" % (f, i), errors="replace") as fh:
            lib.append(fh.read())
    odb.dbDatabase.destroy(db)
    with open(f + ".tech.lef", errors="replace") as fh:
        t = fh.read()
    side = Side(lambda: open(f + ".def", errors="replace"), "\n".join(lib), t, extra)
    side.wire_form = form
    return side


def cache_file():
    d, sha = os.environ.get("OT_RD_CACHE"), os.environ.get("OT_RD_SEED_SHA")
    if not (d and sha):
        return None
    me = hashlib.sha256()
    for n in ("route_digest.py", "route_geom.py", "wire_form.py"):
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), n), "rb") as fh:
            me.update(fh.read())
    return os.path.join(d, "%s.%s.json.gz" % (sha, me.hexdigest()[:16]))


def main():
    seed, final, out, tmp = (os.environ[k] for k in ("OT_RD_SEED", "OT_RD_FINAL", "OT_RD_OUT", "OT_RD_TMP"))
    metal = os.environ.get("OT_RD_METAL") == "1"
    os.makedirs(tmp, exist_ok=True)
    try:
        half, side, seed_form, cf = None, None, None, None if metal else cache_file()
        if cf and os.path.isfile(cf):
            try:
                with gzip.open(cf, "rt") as fh:
                    c = json.load(fh)
                half, seed_form = (c["table"], set(c["names"]), [tuple(r) for r in c["rows"]]), c["wire_form"]
            except (OSError, ValueError, KeyError, TypeError, EOFError):
                half = None
        cached = half is not None
        if half is None:
            side = dump(seed, tmp, "seed")
            half, seed_form = seed_half(side, metal), side.wire_form
            if cf:
                try:
                    with gzip.open(cf + ".tmp%d" % os.getpid(), "wt", compresslevel=1) as fh:
                        json.dump(dict(table=half[0], names=sorted(half[1]), rows=half[2], wire_form=seed_form), fh)
                    os.replace(cf + ".tmp%d" % os.getpid(), cf)
                except OSError:
                    pass
        f = dump(final, tmp, "final")
        res = sides_result(half, f, side, os.environ.get("OT_RD_OPENS", "differ"), metal)
        res["seed_cached"] = cached
        res["wire_form"] = dict(seed=seed_form, final=f.wire_form)
        wanted = os.environ.get("OT_RD_MARKERS")
        if wanted:
            with open(wanted) as fh:
                markers = json.load(fh)
            res["gaps"] = G.measure(side if side is not None else dump(seed, tmp, "seed"), markers)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1)
    print("ROUTE_DIGEST equal=%d fillers=%d rejected=%d differing=%s opens=%s" % (
        res["equal"], res["added_fillers"], res["rejected"], ",".join(sorted(res["difference"])) or "-",
        (res.get("opens") or {}).get("open", "-")))


if __name__ == "__main__":
    main()
