#!/usr/bin/env python3
"""split_reference_carry: use a frozen split-lane reference with another netlist set, only when that set is proven to carry
the same lane payload.

    split_reference_carry.py snapshot OUT.json[.gz] [--also PATH.PIN[BIT]]... -- bind PLAN --asbuilt AB ...   (once per set)
    split_reference_carry.py carry REF.json OLD_SNAPSHOT NEW_SNAPSHOT OUT.json [--added prefer=FILE,FILE...] [--replaced prefer:OLD=NEW]
                             [--redirected-module M,M] [--changed-cell PATH,PATH] [--changed-lane L1,L2]
                             [--moved-driver LANE:PATH.PIN[BIT]=PATH.PIN[BIT]]...

Why: the reference (split_lane_reference_export.py) is bound to the source rules and the logical graph of the set it was
frozen from.  The full exporter needs the bind of the UNSPLIT plan; where that plan no longer exists, a set that only adds
parts elsewhere on the die cannot be bound at all.

SNAPSHOT runs the ordinary bind up to the place where the reference is checked, and stops there.  It records the rule fields,
rule and graph hashes (functions of split_source_guard), the answer of that guard, every cell (fingerprint, partition), and
for every payload bit of the reference the partitions and stage counts of its readers.  It binds nothing.

CARRY writes a NEW reference only when all of this holds, else it writes nothing:
  1. both snapshots are of this reference, this plan and this tree; the OLD set passes the unchanged guard;
  2. every rule difference is a list addition named with --added, order of the old entries kept, or one entry replaced in its place
     by one that was not in the list, named with --replaced FIELD:OLD=NEW; nothing else differs.  In a list of records (substitute_inst) OLD and
     NEW are the values of "module"; every other key of that record must stay as it is;
  3. no module that existed before is read from another file, or gets its first file, unless named with --redirected-module;
  4. every driver cell of the reference has the same fingerprint and partition in the new set, unless it is named with
     --changed-cell: a named cell keeps its path and partition, and every output port that drives a payload bit keeps its width;
  5. every payload bit has the same number of readers in the same partitions with the same stages, unless its lane is named with --changed-lane.
     A named lane may only GAIN readers (none less of any kind), and only in the partition of the bit's own driver or
     where a reader with the same partition and stages was before: nothing new crosses a boundary.
     Cells the binder puts in no partition (relay glue it looks through) are not readers.
  6. --moved-driver: a new cell was put in front of a lane, so its bit now comes from there.  The old bit must be on that lane; the
     new one (measured with --also in the new snapshot) must be an output in the partition of the old driver and have exactly the
     readers the old bit had.  The bit keeps its place on the lane; the payload hash is recomputed and the new driver's cell and
     module receipt are added.
  7. a driver module that is now read from another file (--redirected-module) keeps its receipt only when its text there has exactly the
     sha of the receipt; the receipt then names the new file, as the bind's guard asks.  Another text refuses.
Names that are not needed refuse too.  Other lanes and receipts are copied untouched; the two hashes and the fingerprints of the named
cells and the file of redirected receipts change, to the values measured in the new set.  Whether the carried reference fits is decided by the bind's own guard and
prefill, which stay as they are.  A named cell is another module: that its port bits still MEAN the same is for the design owner to
show, not this tool.  The record beside the output lists added, removed and changed cells of the whole die: those are NOT judged."""
import argparse
import gzip
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SCHEMA = "opentallas.split_reference_snapshot.v1"


class CarryRefused(ValueError):
    pass


def _sha(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


def _count(rows):
    return Counter({(part, stages): n for part, stages, n in rows})


def driver(text):
    m = re.fullmatch(r"(.+)\.([^.\[\]]+)\[(\d+)\]", text)
    if not m:
        raise CarryRefused(f"{text}: want PATH.PIN[BIT]")
    return m[1], m[2], int(m[3])


def _pins(value, stages=0):
    """(path, pin, bit, stages) of every cell pin in a symbolic source; stages of an enclosing or/and are added."""
    if value[0] == "pin":
        yield value[1], value[2], value[3], stages + value[4]
    elif value[0] in ("or", "and"):
        for child in value[1]:
            yield from _pins(child, stages + value[2])


def readers(b, wanted):
    """{(path, pin, bit): [[partition, stages, count], ...]} for the wanted driver bits"""
    import split_source_guard as SSG
    found, cache = {k: Counter() for k in wanted}, {}
    for ci, c in enumerate(b.F.cells):
        if b.cpart.get(ci) is None:
            continue
        directions = b.G.dirs[ci] if hasattr(b.G, "dirs") else c.dirs
        for pn, bits in c.ports.items():
            if directions.get(pn) not in ("input", "inout"):
                continue
            for net in bits:
                if net not in cache:
                    cache[net] = [p for p in _pins(SSG.symbolic_source(b, b.G.source(net))) if p[:3] in found]
                for path, pin, bit, stages in cache[net]:
                    found[(path, pin, bit)][(str(b.cpart.get(ci)), stages)] += 1
    return {k: sorted([p, s, n] for (p, s), n in v.items()) for k, v in found.items()}


def snapshot(reference, b, plan_sha, also=()):
    import bind_elab as E
    import split_bind_routes as SBR
    import split_source_guard as SSG
    try:
        SSG.validate_guard(reference, b)
        guard = "PASS"
    except SSG.SourceGuardError as exc:
        guard = str(exc)
    rules = {k: SSG._config_value(b.ab.get(k), b.base, k) for k in SSG.SOURCE_RULE_FIELDS}
    rules_sha = SSG.source_rules_fingerprint(b)
    if _sha(rules) != rules_sha:
        raise CarryRefused("rule fields do not reproduce the guard's own hash")
    wanted = {tuple(d) for r in reference["lanes"] for d in r["drivers"]}
    also = [driver(t) for t in also]
    read, table = readers(b, wanted | set(also)), {}
    at = {c.path: (ci, c) for ci, c in enumerate(b.F.cells)}
    more = {}
    for path, pin, bit in also:
        ci, c = at.get(path, (None, None))
        if c is not None and c.dirs.get(pin) in ("output", "inout") and bit < len(c.ports[pin]):
            more[f"{path}.{pin}[{bit}]"] = dict(module=c.module, readers=read[(path, pin, bit)])
    lanes = {r["id"]: [table.setdefault(json.dumps(read[tuple(d)]), len(table)) for d in r["drivers"]] for r in reference["lanes"]}
    extra = list(getattr(b, "extra_lib", []))
    absolute = lambda f: str(f if Path(f).is_absolute() else Path(b.base) / f)
    prefer = [absolute(f) for f in list(b.ab.get("prefer", [])) + extra]
    index = E.module_index(b.ab.get("rtl_roots", ["rtl"]), list(b.ab.get("files", [])) + extra, b.base)
    names = set(index) | {c.module for c in b.F.cells}
    picked = {m: E.pick(index, m, prefer)[0] for m in sorted(names)}
    return dict(schema=SCHEMA, reference_sha256=_sha(reference), plan_sha256=plan_sha, base=str(Path(b.base).resolve()), guard=guard,
                rules=rules, source_rules_sha256=rules_sha, source_graph_sha256=SSG.logical_graph_fingerprint(b),
                cells={c.path: [SBR.cell_fingerprint(c), b.cpart.get(ci)] for ci, c in enumerate(b.F.cells)},
                outputs={c.path: {pn: len(v) for pn, v in sorted(c.ports.items()) if c.dirs.get(pn) in ("output", "inout")}
                         for c in b.F.cells if c.path in reference["cells"]},
                also=more, readers=[json.loads(k) for k in table], lanes=lanes,
                modules={m: f and [str(f), hashlib.sha256((E.module_body(Path(f), m) or "").encode()).hexdigest()]
                         for m, f in picked.items()})


def compare(reference, old, new, added, redirected=(), changed_lanes=(), changed_cells=(), moved_drivers=(), replaced=None):
    """The facts for the record; raises CarryRefused with the first reason."""
    for name, s in (("old", old), ("new", new)):
        if s.get("schema") != SCHEMA or s.get("reference_sha256") != _sha(reference):
            raise CarryRefused(f"{name} snapshot is not of this reference")
        if _sha(s["rules"]) != s["source_rules_sha256"]:
            raise CarryRefused(f"{name} snapshot: rule fields do not reproduce their hash")
    if old["plan_sha256"] != new["plan_sha256"] or old["base"] != new["base"]:
        raise CarryRefused("the snapshots are of different plans or trees")
    if old["guard"] != "PASS":
        raise CarryRefused(f"the old set does not pass the guard: {old['guard']}")
    for key in ("source_rules_sha256", "source_graph_sha256"):
        if old[key] != reference[key]:
            raise CarryRefused(f"old snapshot {key} is not the reference's")
    differ = {k for k in set(old["rules"]) | set(new["rules"]) if old["rules"].get(k) != new["rules"].get(k)}
    replaced = dict(replaced or {})
    if differ != set(added) | set(replaced):
        raise CarryRefused(f"rule fields differ {sorted(differ)}, named {sorted(set(added) | set(replaced))}")
    for key in sorted(differ):
        a, b = old["rules"].get(key) or [], new["rules"].get(key) or []
        if not isinstance(a, list) or not isinstance(b, list):
            raise CarryRefused(f"rule {key} is not a list: only named list additions can be carried")
        if key in replaced:
            was, now = replaced[key]
            name = lambda x: x.get("module") if isinstance(x, dict) else x      # a substitute_inst entry is named by its module
            na, nb = [name(x) for x in a], [name(x) for x in b]
            if na.count(was) != 1 or now in na or was in nb or was == now:
                raise CarryRefused(f"rule {key}: {was} must be there once in the old list and {now} only in the new one")
            a = [x if name(x) != was else dict(x, module=now) if isinstance(x, dict) else now for x in a]
        plus = [x for x in b if x not in a]
        if [x for x in b if x in a] != a or len(set(map(str, b))) != len(b):
            raise CarryRefused(f"rule {key}: old entries removed, repeated or reordered")
        if sorted(map(str, plus)) != sorted(added.get(key, [])):
            raise CarryRefused(f"rule {key} adds {sorted(map(str, plus))}, named {sorted(added.get(key, []))}")
    moved = {m for m in set(old["modules"]) & set(new["modules"])
             if old["modules"][m] != new["modules"][m]} | {m for m in set(old["modules"]) - set(new["modules"])}
    if moved != set(redirected):
        raise CarryRefused(f"modules read from another file {sorted(moved)[:20]}, named {sorted(redirected)}")
    used = {}
    for r in reference["lanes"]:
        for path, pin, _bit in r["drivers"]:
            used.setdefault(path, set()).add(pin)
    other = {}
    for path in sorted(reference["cells"]):
        a, b = old["cells"].get(path), new["cells"].get(path)
        if a is None or b is None or a[1] != b[1] or (a != b and path not in changed_cells):
            raise CarryRefused(f"driver cell {path}: {a} in the old set, {b} in the new one")
        if a != b:
            x, y = ({pn: s["outputs"][path].get(pn) for pn in sorted(used.get(path, ()))} for s in (old, new))
            if x != y or None in x.values():
                raise CarryRefused(f"driver cell {path}: output ports {x} in the old set, {y} in the new one")
            other[path] = dict(old=a[0], new=b[0], part=a[1], outputs=x)
    if set(other) != set(changed_cells):
        raise CarryRefused(f"driver cells changed {sorted(other)}, named {sorted(changed_cells)}")
    moved_bits = {}
    for lane, was, now in moved_drivers:
        row = next((r for r in reference["lanes"] if r["id"] == lane), None)
        if row is None or list(driver(was)) not in row["drivers"] or (lane, row["drivers"].index(list(driver(was)))) in moved_bits:
            raise CarryRefused(f"moved driver: {was} is not on lane {lane} or is named twice")
        k, path = row["drivers"].index(list(driver(was))), driver(now)[0]
        fact, cell = new["also"].get(now), new["cells"].get(path)
        if fact is None or cell is None or cell[1] != old["cells"][driver(was)[0]][1]:
            raise CarryRefused(f"moved driver {now}: not an output in the partition of {was} in the new set (snapshot it with --also)")
        before = old["readers"][old["lanes"][lane][k]]
        if _count(fact["readers"]) != _count(before) or not before:
            raise CarryRefused(f"moved driver {now}: readers {fact['readers'][:6]}, {was} had {before[:6]}")
        if not new["modules"].get(fact["module"]):
            raise CarryRefused(f"moved driver {now}: no source file of module {fact['module']}")
        if list(driver(now)) in row["drivers"]:
            raise CarryRefused(f"moved driver {now} is on lane {lane} already")
        moved_bits[(lane, k)] = dict(lane=lane, position=k, old=was, new=now, cell=cell, readers=before,
                                     module=[fact["module"], *new["modules"][fact["module"]]])
    lanes = {}
    for r in reference["lanes"]:
        a, b = ([s["readers"][i] for i in s["lanes"][r["id"]]] for s in (old, new))
        if len(a) != len(r["drivers"]) or len(b) != len(a):
            raise CarryRefused(f"lane {r['id']}: snapshot has another number of bits")
        bits = [i for i, (x, y) in enumerate(zip(a, b)) if _count(x) != _count(y) and (r["id"], i) not in moved_bits]
        for i in bits if r["id"] in changed_lanes else ():
            was, now, home = _count(a[i]), _count(b[i]), old["cells"][r["drivers"][i][0]][1]
            if was - now or any(q[0] != home and q not in was for q in now - was):
                raise CarryRefused(f"lane {r['id']} bit {r['drivers'][i]}: a named lane may only gain readers in {home} or beside a reader it had, had {a[i][:6]}, now {b[i][:6]}")
        if bits:
            lanes[r["id"]] = dict(bits=len(bits), first=[r["drivers"][bits[0]], a[bits[0]], b[bits[0]]])
    if set(lanes) != set(changed_lanes):
        raise CarryRefused(f"lanes whose bits have other readers {sorted(lanes)}, first {json.dumps(dict(list(sorted(lanes.items()))[:4]))} "
                           f"({len(lanes)}), named {sorted(changed_lanes)}")
    A, B = old["cells"], new["cells"]
    return dict(added_rules={k: sorted(v) for k, v in added.items()}, replaced_rules={k: list(v) for k, v in replaced.items()}, redirected_modules={m: [old["modules"][m], new["modules"].get(m)] for m in sorted(moved)},
                changed_driver_cells=other, moved_drivers=[moved_bits[k] for k in sorted(moved_bits)], changed_lanes=lanes, driver_cells=len(reference["cells"]), lanes=len(reference["lanes"]),
                bits=sum(len(r["drivers"]) for r in reference["lanes"]), new_set_guard_before=new["guard"],
                cells_added={p: B[p] for p in sorted(set(B) - set(A))}, cells_removed={p: A[p] for p in sorted(set(A) - set(B))},
                cells_changed={p: [A[p], B[p]] for p in sorted(set(A) & set(B)) if A[p] != B[p]})


def _relative(file, base):
    path = Path(file).resolve()
    return str(path.relative_to(base)) if path.is_relative_to(base) else str(path)


def redirect(receipts, new, redirected, widened=None):
    """(receipts, record): the receipt of a redirected module follows to its new file, only with exactly the text it names"""
    out, record = [], {}
    widened = dict(widened or {})
    unused = set(widened)
    for e in receipts:
        m = e.get("module")
        if e.get("kind") == "module" and m in redirected:
            chosen = new["modules"].get(m)
            if m in unused:
                unused.discard(m)
                out_e, record[m] = _widened(e, new, m, widened[m])
                out.append(out_e)
                continue
            if not chosen or chosen[1] != e["sha256"]:
                raise CarryRefused(f"driver module {m}: its text in {chosen and chosen[0]} is not the one of the receipt ({e['file']})")
            file = _relative(chosen[0], new["base"])
            record[m] = [e["file"], file]
            e = dict(e, file=file)
        out.append(e)
    if unused:
        raise CarryRefused(f"widened module(s) {sorted(unused)}: not a redirected module with a receipt")
    return out, record


def _widened(receipt, new, module, spec_path):
    """the one other way a receipt may change its text: split_widened_receipt proves the successor, or the carry refuses"""
    import bind_elab as E
    import split_widened_receipt as W
    chosen = new["modules"].get(module)
    old_file = Path(new["base"]) / receipt["file"]
    body = E.module_body(old_file, module) if old_file.is_file() else None
    if not body or hashlib.sha256(body.encode()).hexdigest() != receipt["sha256"]:
        raise CarryRefused(f"widened module {module}: {receipt['file']} is not the text of the receipt")
    if not chosen or chosen[1] == receipt["sha256"]:
        raise CarryRefused(f"widened module {module}: its text did not change, the flag is not needed")
    new_body = E.module_body(Path(chosen[0]), module)
    if not new_body or hashlib.sha256(new_body.encode()).hexdigest() != chosen[1]:
        raise CarryRefused(f"widened module {module}: {chosen[0]} changed since the snapshot")
    sources = {m: f[0] for m, f in new["modules"].items() if f}
    for m, f in new["modules"].items():
        if f and hashlib.sha256((E.module_body(Path(f[0]), m) or "").encode()).hexdigest() != f[1]:
            raise CarryRefused(f"widened module {module}: {f[0]} changed since the snapshot")
    try:
        proof = W.prove(json.loads(Path(spec_path).read_text()), module, old_file, chosen[0], sources)
    except (W.WidenedRefused, ValueError, KeyError, OSError) as exc:
        raise CarryRefused(f"widened module {module}: {exc}") from exc
    file = _relative(chosen[0], new["base"])
    return dict(receipt, file=file, sha256=chosen[1]), dict(old=[receipt["file"], receipt["sha256"]], new=[file, chosen[1]], proof=proof)


def carry(ref_path, old_path, new_path, out_path, added, redirected=(), changed_lanes=(), changed_cells=(), moved_drivers=(), replaced=None,
          widened=None):
    ref_path, out_path = Path(ref_path), Path(out_path)
    record_path = Path(str(out_path) + ".carry.json")
    if out_path.exists() or record_path.exists():
        raise CarryRefused(f"{out_path} or its record exists: a carried reference is a NEW file")
    reference, old, new = (_read(p) for p in (ref_path, old_path, new_path))
    facts = compare(reference, old, new, added, redirected, changed_lanes, changed_cells, moved_drivers, replaced)
    out = dict(reference, source_rules_sha256=new["source_rules_sha256"], source_graph_sha256=new["source_graph_sha256"],
               cells={p: (dict(v, fingerprint=new["cells"][p][0]) if p in changed_cells else v) for p, v in reference["cells"].items()})
    out["rtl_sources"], facts["redirected_receipts"] = redirect(reference["rtl_sources"], new, redirected, widened)
    if facts["moved_drivers"]:
        out["lanes"] = [dict(r, drivers=list(r["drivers"])) for r in out["lanes"]]
        for m in facts["moved_drivers"]:
            new_driver, (module, file, sha) = driver(m["new"]), m["module"]
            next(r for r in out["lanes"] if r["id"] == m["lane"])["drivers"][m["position"]] = list(new_driver)
            out["cells"].setdefault(new_driver[0], dict(fingerprint=m["cell"][0], part=m["cell"][1]))
            if not any(e.get("module") == module for e in out["rtl_sources"]):
                out["rtl_sources"].append(dict(kind="module", module=module, sha256=sha, file=_relative(file, new["base"])))
        import split_bind_routes as SBR
        out["payload_sha256"] = SBR.payload_sha256(out["lanes"])
    files = {n: [str(p), hashlib.sha256(Path(p).read_bytes()).hexdigest()] for n, p in (("reference", ref_path), ("old", old_path), ("new", new_path))}
    text = json.dumps(out, separators=(",", ":")) + "\n"
    record_path.write_text(json.dumps(dict(inputs=files, output_sha256=hashlib.sha256(text.encode()).hexdigest(),
                                           tool_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), **facts), indent=1) + "\n")
    out_path.write_text(text)
    return facts


def _read(path):
    raw = Path(path).read_bytes()
    return json.loads(gzip.decompress(raw) if str(path).endswith(".gz") else raw)


def _snapshot_main(argv):
    cut = argv.index("--") if "--" in argv else 0
    also = argv[1:cut]
    if not cut or len(also) % 2 or set(also[::2]) - {"--also"} or len(argv) < cut + 3 or argv[cut + 1] != "bind":
        print(__doc__)
        return 2
    out, argv, also = Path(argv[0]), argv[cut - 1:], also[1::2]
    for text in also:
        driver(text)
    if out.exists():
        print(f"SPLIT_REFERENCE_SNAPSHOT REFUSED {out} exists")
        return 3
    import bind
    import bind_release
    import split_source_guard as SSG
    bind_release.SNAPSHOT_RUN = True          # the old reference does not fit the new set: that is what is measured here
    plan_sha, original = hashlib.sha256(Path(argv[3]).read_bytes()).hexdigest(), SSG.validate_guard

    def hook(reference, b):
        SSG.validate_guard = original
        s = snapshot(reference, b, plan_sha, also)
        raw = json.dumps(s, sort_keys=True, separators=(",", ":")).encode()
        out.write_bytes(gzip.compress(raw, mtime=0) if str(out).endswith(".gz") else raw)
        print("SPLIT_REFERENCE_SNAPSHOT " + json.dumps(dict(file=str(out), guard=s["guard"], also=s["also"], cells=len(s["cells"]), modules=len(s["modules"]),
              source_rules_sha256=s["source_rules_sha256"], source_graph_sha256=s["source_graph_sha256"])), flush=True)
        raise SystemExit(0)
    SSG.validate_guard = hook
    sys.argv = ["bind.py"] + argv[2:]
    bind.main()
    print("SPLIT_REFERENCE_SNAPSHOT REFUSED the bind never reached the reference check")
    return 3


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "snapshot":
        return _snapshot_main(argv[1:])
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["carry"])
    for name in ("reference", "old", "new", "out"):
        ap.add_argument(name)
    ap.add_argument("--added", action="append", default=[], metavar="FIELD=FILE,...")
    ap.add_argument("--replaced", action="append", default=[], metavar="FIELD:OLD=NEW")
    ap.add_argument("--redirected-module", default="")
    ap.add_argument("--widened", action="append", default=[], metavar="MODULE=SPEC.json",
                    help="a redirected module whose outputs were widened on purpose: proven by split_widened_receipt, one flag per module")
    ap.add_argument("--changed-cell", default="")
    ap.add_argument("--changed-lane", default="")
    ap.add_argument("--moved-driver", action="append", default=[], metavar="LANE:PATH.PIN[BIT]=PATH.PIN[BIT]")
    a = ap.parse_args(argv)
    added = {}
    for item in a.added:
        key, eq, files = item.partition("=")
        if not eq or key in added or not files:
            ap.error(f"--added {item}: want FIELD=FILE,... once per field")
        added[key] = [f for f in files.split(",") if f]
    replaced = {}
    for item in a.replaced:
        m = re.fullmatch(r"([^:=]+):([^=]+)=([^=]+)", item)
        if not m or m[1] in replaced:
            ap.error(f"--replaced {item}: want FIELD:OLD=NEW once per field")
        replaced[m[1]] = (m[2], m[3])
    drivers = []
    for item in a.moved_driver:
        m = re.fullmatch(r"([^:]+):([^=]+)=([^=]+)", item)
        if not m:
            ap.error(f"--moved-driver {item}: want LANE:PATH.PIN[BIT]=PATH.PIN[BIT]")
        drivers.append(m.groups())
    widened = {}
    for item in a.widened:
        module, eq, spec = item.partition("=")
        if not (module and eq and spec) or module in widened:
            ap.error(f"--widened {item}: want MODULE=SPEC.json once per module")
        widened[module] = spec
    names = lambda s: [x for x in s.split(",") if x]
    try:
        facts = carry(a.reference, a.old, a.new, a.out, added, names(a.redirected_module), names(a.changed_lane), names(a.changed_cell), drivers, replaced, widened)
    except CarryRefused as exc:
        print(f"SPLIT_REFERENCE_CARRY REFUSED {exc}")
        return 3
    print("SPLIT_REFERENCE_CARRY " + json.dumps({k: (len(v) if k.startswith("cells_") else v) for k, v in facts.items()}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
