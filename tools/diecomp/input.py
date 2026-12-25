"""Load + validate the two-level diecomp input (INPUT-SCHEMA.md "v1 CHANGES").  stdlib only.

DIE file  (physical/die_plan/<die>/die_input.json): types (references to type files) + instances + dataflow + consumers
          + policy / clock / reset intent.  No coordinates, no station counts.
TYPE file (types/<type>.json): cores (hard cores, by view hash) + glue generator + intra-type dataflow + ft capacity.
          A type with a view carries NO outline / pin facts: they are read from the hashed LEF.  A provisional type
          (no view yet) declares them.

    python3 tools/diecomp/input.py physical/die_plan/<die>/die_input.json [--views DIR]

content_hash() = sha256 of the canonical JSON of the die file plus every type file's hash; hints are excluded."""
import argparse
import hashlib
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import views as V  # noqa: E402

SCHEMA = "diecomp.input.v1"
FACES = ("N", "S", "E", "W")
TIMING = re.compile(r"^(scheduled|elastic|unknown|fixed:\d+|loop:[\w.]+)$")
FORBIDDEN_INSTANCE_KEYS = ("origin_um", "orient", "x", "y")
FORBIDDEN_FLOW_KEYS = ("stations", "via", "ports", "window_um", "cycles")


class InputError(ValueError):
    pass


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()


def content_hash(inp):
    die = {k: v for k, v in inp.items() if k not in ("hints", "cores", "type_files")}
    return digest(dict(die=die, types={k: digest(v) for k, v in sorted(inp.get("type_files", {}).items())}))


def array_names(row):
    """{"id":"tE{0}o{1}","array":{"shape":[6,11]}} -> names in row-major order; a plain row -> [id]."""
    a = row.get("array")
    if not a:
        return [row["id"]]
    start = a.get("start") or [0] * len(a["shape"])
    return [row["id"].format(*ix) for ix in itertools.product(*[range(s, s + n) for s, n in zip(start, a["shape"])])]


def instances(inp):
    out = {}
    for row in inp["instances"]:
        for n in array_names(row):
            if n in out:
                raise InputError(f"instance {n} defined twice")
            out[n] = dict(core=row["type"], params=(row.get("params") or {}).get(n, {}), row=row["id"])
    return out


def cores(inp):
    return {c["id"]: c for c in inp["cores"]}


def endpoint(text):
    inst, _, port = text.rpartition(".")
    if not inst:
        raise InputError(f"endpoint '{text}' is not <instance>.<port>")
    return inst, port


def resolve_type(t, dirs=()):
    """type file -> compiler type spec; view facts are filled in from the hashed LEF"""
    spec = json.loads(json.dumps(t))
    ref = (spec.get("views") or {}).get("lef")
    if not ref:
        return spec
    for k in ("outline_um",):
        if k in spec:
            raise InputError(f"type {t['id']}: '{k}' is typed although a LEF view is bound (read, never typed)")
    path = V.find(ref, dirs)
    if path is None:
        raise InputError(f"type {t['id']}: LEF view {ref['sha256'][:12]} not found")
    view = V.lef(path)
    spec["outline_um"] = [round(view["size"][0], 4), round(view["size"][1], 4)]
    spec["_view"] = str(path)
    for p in spec.get("ports", []):
        for k in ("dir", "width", "face"):
            if k in p:
                raise InputError(f"type {t['id']}: port {p['name']} types '{k}' although a LEF view is bound")
        f = V.bus_facts(view, p["name"])
        if f is None:
            raise InputError(f"type {t['id']}: port {p['name']} is not in the LEF view")
        p.update(dir=f["dir"], face=f["face"], view_bits=f["bits"])
    return spec


def check(inp):
    """-> list of error strings (empty = valid).  inp = merged form (die file + resolved "cores")."""
    errs = []
    if inp.get("schema") != SCHEMA:
        errs.append(f"schema {inp.get('schema')!r} != {SCHEMA!r}")
    for k in ("die", "policy", "types", "cores", "instances", "dataflow", "consumers", "clock", "reset"):
        if k not in inp:
            errs.append(f"missing top key '{k}'")
    if errs:
        return errs
    for k in ("period_ps", "reach_um", "signal_max", "grid_um"):
        if k not in inp["policy"]:
            errs.append(f"policy.{k} missing")
    cs = {}
    for c in inp["cores"]:
        cid = c.get("id")
        if not cid or cid in cs:
            errs.append(f"type id missing or twice: {cid}")
            continue
        cs[cid] = c
        o = c.get("outline_um")
        if not (isinstance(o, list) and len(o) == 2 and all(v > 0 for v in o)):
            errs.append(f"type {cid}: outline_um (declare it, or bind a LEF view)")
        if not c.get("views") and not c.get("provisional"):
            errs.append(f"type {cid}: no views and not provisional")
        names = set()
        for p in c.get("ports", []):
            if p["name"] in names:
                errs.append(f"type {cid}: port {p['name']} twice")
            names.add(p["name"])
            if p.get("dir") not in ("in", "out"):
                errs.append(f"type {cid}: port {p['name']} dir")
            if p.get("face") not in (None,) + FACES:
                errs.append(f"type {cid}: port {p['name']} face")
            if "window_um" in p:
                errs.append(f"type {cid}: port {p['name']} carries a window (coordinates belong in hints)")
        ft = c.get("ft")
        if ft and (not set(ft.get("faces", [])) <= set(FACES) or int(ft.get("tracks", 0)) < 1):
            errs.append(f"type {cid}: ft faces/tracks")
        for h in c.get("cores", []):
            if "origin_um" in h or "orient" in h:
                errs.append(f"type {cid}: core {h.get('inst')} carries placement (belongs in hints)")
    for row in inp["instances"]:
        for k in FORBIDDEN_INSTANCE_KEYS:
            if k in row:
                errs.append(f"instance {row.get('id')}: '{k}' is a coordinate; not allowed in the input")
        if row.get("type") not in cs:
            errs.append(f"instance {row.get('id')}: unknown type {row.get('type')}")
    if errs:
        return errs
    try:
        inst = instances(inp)
    except (InputError, IndexError, KeyError) as exc:
        return [str(exc)]
    consumers = {c["id"] for c in inp["consumers"]}
    ids, used = set(), {}
    for r in inp["dataflow"]:
        rid = r.get("id")
        if rid in ids:
            errs.append(f"dataflow {rid} twice")
        ids.add(rid)
        for k in FORBIDDEN_FLOW_KEYS:
            if k in r:
                errs.append(f"dataflow {rid}: '{k}' is compiler output; not allowed in the input")
        if not TIMING.match(r.get("timing", "unknown")):
            errs.append(f"dataflow {rid}: timing '{r.get('timing')}'")
        if r.get("consumer") and r["consumer"] not in consumers:
            errs.append(f"dataflow {rid}: unknown consumer {r['consumer']}")
        for key, want in (("from", "out"), ("to", "in")):
            try:
                n, port = endpoint(r[key])
            except (InputError, KeyError) as exc:
                errs.append(f"dataflow {rid}: {exc}")
                continue
            if n == "@die":
                continue
            if n not in inst:
                errs.append(f"dataflow {rid}: unknown instance {n}")
                continue
            p = next((p for p in cs[inst[n]["core"]].get("ports", []) if p["name"] == port), None)
            if p is None:
                errs.append(f"dataflow {rid}: {n}.{port} is not a declared port (feed-through is never an input row)")
                continue
            if p["dir"] != want:
                errs.append(f"dataflow {rid}: {key} {n}.{port} has dir {p['dir']}")
            w = r.get("width")
            if "width" in p and p["width"] != w:
                errs.append(f"dataflow {rid}: width {w} != port {n}.{port} {p['width']}")
            if "view_bits" in p and p["view_bits"] not in (w, w + 1):
                errs.append(f"dataflow {rid}: width {w} but the view of {n}.{port} has {p['view_bits']} bits")
            if (n, port) in used:
                errs.append(f"port {n}.{port} bound by {used[(n, port)]} and {rid}")
            used[(n, port)] = rid
    return errs


def unbound(inp):
    """declared ports no dataflow row uses (reported, not an error: spare / tool-completed ports exist)"""
    inst, cs = instances(inp), cores(inp)
    used = {endpoint(r[k]) for r in inp["dataflow"] for k in ("from", "to")}
    return [f"{n}.{p['name']}" for n, i in inst.items() for p in cs[i["core"]].get("ports", []) if (n, p["name"]) not in used]


def merge(die, type_files, dirs=()):
    inp = dict(die)
    inp["type_files"] = type_files
    inp["cores"] = [resolve_type(type_files[t["id"]], dirs) for t in die["types"]]
    return inp


def load(path, dirs=(), strict=True):
    """die file -> (merged input, content hash).  Type files are read relative to the die file, hash-checked."""
    path = Path(path)
    die = json.loads(path.read_text())
    files = {}
    for t in die.get("types", []):
        obj = json.loads((path.parent / t["file"]).read_text())
        if t.get("sha256") and digest(obj) != t["sha256"]:
            raise InputError(f"type file {t['file']}: content differs from the die file's hash")
        files[t["id"]] = obj
    inp = merge(die, files, dirs)
    errs = check(inp)
    if errs and strict:
        raise InputError("; ".join(errs[:20]) + (f" (+{len(errs) - 20})" if len(errs) > 20 else ""))
    return inp, content_hash(inp)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("--views", action="append", default=[])
    a = ap.parse_args(argv)
    try:
        inp, h = load(a.input, a.views, strict=False)
    except InputError as exc:
        print("ERROR", exc)
        return 1
    errs = check(inp)
    for e in errs:
        print("ERROR", e)
    print(f"{'FAIL' if errs else 'PASS'} input_sha={h} types={len(inp['cores'])} "
          f"instances={len(instances(inp)) if not errs else '?'} dataflow={len(inp.get('dataflow', []))} "
          f"unbound_ports={len(unbound(inp)) if not errs else '?'}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
