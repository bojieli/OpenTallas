#!/usr/bin/env python3
"""kv_base_check.py TREE [--constants FILE]: a tree that declares itself the base of a KV die is bound with its own receipt.

plan_of_record/split_lane_receipts.json of such a tree carries a "base" object (main has none, and nothing here acts then):
    {"receipt": "n30base", "vport_bounds": {"DQ": 104, "RT": 150}}
A second netlist of the same base has its own lanes and so its own receipt.  "receipts_by_netlist": {"<as-built netlist path>": "<name>"}
names it; that netlist takes only that receipt, every other netlist only "receipt".
In the bind each of these is an error, the first three while the lanes are packed (split_source_guard, after the RTL receipts pass):
  * the split-lane reference is another one than the named receipt (main1225 also stands for main's older astk modules);
  * OT_KV_PV_ELASTIC is defined for the die or a type: it adds ports to the V port, the receipted lanes do not know them;
  * the V port bounds of the environment, of the boot image tool and of the constants tool are not all the declared ones.  Without
    this a bind that lacks OT_KV_VPORT_DQ passes and the die only faults at boot;
  * a V port of the bound netlist does not carry the declared bounds (port_errors, called by bind.py after regen_params).  The
    as-built netlist writes DQ 15 / RT 31 into every port and only the param_regen hook, which needs the packed lanes, raises them:
    asked while the lanes are packed, this stopped every bind (ad172cf49a16c524e, v1n 12-25).
vport_limits.py then holds the landed lanes against the same raised values of the ports.
The command line form is the check before a release: environment, tools and, with --constants, every VPORT_DQ / VPORT_RT value.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import sys
from pathlib import Path

TABLE = "physical/die_plan/qwen_kvsys/plan_of_record/split_lane_receipts.json"
VPORT = "qkd_pv16_vport_b"
ELASTIC = "OT_KV_PV_ELASTIC"
ENV = {"DQ": "OT_KV_VPORT_DQ", "RT": "OT_KV_VPORT_RT"}
KEY = "split_reference_receipt_key"    # as-built field: one build asks for one of base["receipts_by_key"] by name


def base_of(tree):
    """-> (table, base object) or (table or None, None) for a tree without a declared base"""
    p = Path(tree) / TABLE
    if not p.is_file():
        return None, None
    table = json.loads(p.read_text())
    return table, table.get("base")


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    saved = sys.path[:]
    sys.path.insert(0, str(Path(path).parent))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path[:] = saved
    return mod


def tool_bounds(tree):
    """the two bounds as the boot image tool and the constants tool of this tree read them now"""
    b = _load(Path(tree) / "tools/qwen_kv_die/kv_bootage.py", "_kvbase_bootage").BOUNDS
    c = _load(Path(tree) / "tools/die_plan/regen_constants.py", "_kvbase_constants")
    return {"boot image": {"DQ": b["VPORT_DQ"], "RT": b["VPORT_RT"]},
            "constants": {"DQ": getattr(c, "VPORT_DQ_MAX", 15), "RT": c.VPORT_RT_MAX}}


def bounds_errors(want, sources):
    return [f"KV_BASE_CHECK V port bound {k} is {got.get(k)} in {name}, the base says {want[k]}"
            for name, got in sources.items() for k in ("DQ", "RT") if str(got.get(k)) != str(want[k])]


def static_errors(tree, base):
    try:
        tools = tool_bounds(tree)
    except (AssertionError, OSError, KeyError, AttributeError) as exc:
        return [f"KV_BASE_CHECK V port bounds of the tools cannot be read: {exc}"]
    return bounds_errors(base["vport_bounds"], {"the environment": {k: os.environ.get(v) for k, v in ENV.items()}, **tools})


def elastic_uses(ab, plan):
    # no word boundary in front: -DOT_KV_PV_ELASTIC is a definition too
    uses = [f"asbuilt {k}" for k in ("defines", "lib_defines") if re.search(rf"{ELASTIC}\b", json.dumps(ab.get(k)))]
    return uses + [f"type {t}" for t, d in (plan.get("partition_types") or {}).items()
                   if re.search(rf"{ELASTIC}\b", json.dumps(d.get("verilog_defines")))]


def receipt_name(base, netlists=()):
    """the one receipt this set of as-built netlists must have; netlists that name different ones have none"""
    own = base.get("receipts_by_netlist") or {}
    names = {own.get(str(n), base["receipt"]) for n in netlists or [""]}
    return names.pop() if len(names) == 1 else None


def keyed_receipt_name(base, key, netlists):
    """-> (receipt name, None) or (None, error): a build that names a key gets exactly that receipt or nothing"""
    entry = (base.get("receipts_by_key") or {}).get(key) if isinstance(key, str) else None
    if not entry:
        return None, f"KV_BASE_CHECK {KEY} {key!r} is not a key of this base"
    if not netlists or any(str(n) not in entry["netlists"] for n in netlists):
        return None, f"KV_BASE_CHECK {KEY} {key} is not for the netlists {sorted(map(str, netlists))}"
    return entry["receipt"], None


_NO_KEY = object()


def receipt_errors(table, base, reference, netlists=(), key=_NO_KEY):
    if key is _NO_KEY:
        name = receipt_name(base, netlists)
    else:
        name, error = keyed_receipt_name(base, key, netlists)
        if error:
            return [error]
    if name is None:
        return [f"KV_BASE_CHECK the as-built netlists {sorted(map(str, netlists))} belong to different receipts"]
    want = (table.get("references") or {}).get(name)
    if want is None:
        return [f"KV_BASE_CHECK the base names receipt {name}, which the table does not hold"]
    have = sorted((e["module"], e["file"], e["sha256"]) for e in reference.get("rtl_sources", []) if e.get("kind") == "module")
    need = sorted((m["module"], m["file"], m["sha256"]) for m in want["modules"])
    if have != need or reference.get("payload_sha256") != want["payload_sha256"]:
        return [f"KV_BASE_CHECK the split-lane reference is not receipt {name} of this base"]
    return []


def vport_sources(b):
    """bounds per bound V port, keyed by path; a parameter absent from the cell stands at the RTL default"""
    return {c.path: {k: str(c.params.get(k, "RTL default")).strip('"') for k in ("DQ", "RT")}
            for c in b.F.cells if c.module == VPORT}


def bind_errors(reference, b):
    table, base = base_of(b.base)
    if base is None:
        return []
    nets = b.ab.get("netlist") or []
    asked = dict(key=b.ab[KEY]) if KEY in b.ab else {}     # present but empty / wrong is an error, never the default
    errs = receipt_errors(table, base, reference, [nets] if isinstance(nets, str) else nets, **asked)
    errs += [f"KV_BASE_CHECK {ELASTIC} is set ({u}); the receipted lanes do not know its ports" for u in
             elastic_uses(b.ab, getattr(b, "plan", None) or {})]
    return errs + static_errors(b.base, base)


def port_errors(b):
    """the V ports with the parameters the bound RTL gets: only right after Binder.regen_params"""
    base = base_of(b.base)[1]
    if base is None:
        return []
    ports = vport_sources(b)
    if not ports:
        return [f"KV_BASE_CHECK the bound netlist has no {VPORT}"]
    return bounds_errors(base["vport_bounds"], ports)


def record(tree):
    """what the as-built names: which receipt, which bounds, and the sha of the table they come from"""
    base = base_of(tree)[1]
    if base is None:
        return None
    return dict(base, table_sha256=hashlib.sha256((Path(tree) / TABLE).read_bytes()).hexdigest())


def constants_errors(doc, want):
    """every VPORT_DQ / VPORT_RT value of a constants file (any nesting) lies within the declared bounds"""
    errs, seen = [], set()

    def values(x):
        if isinstance(x, dict):
            for v in x.values():
                yield from values(v)
        elif isinstance(x, list):
            for v in x:
                yield from values(v)
        elif isinstance(x, (int, float)) and not isinstance(x, bool):
            yield x

    def walk(x):
        if isinstance(x, dict):
            named = x.get("name")
            for k, v in x.items():
                key = k if k in ("VPORT_DQ", "VPORT_RT") else named if named in ("VPORT_DQ", "VPORT_RT") and k == "value" else None
                if key:
                    vals = list(values(v.get("value") if isinstance(v, dict) and "value" in v else v))
                    if vals:
                        seen.add(key)
                    if any(n < 0 or n > want[key[-2:]] for n in vals):
                        errs.append(f"KV_BASE_CHECK constants: {key} reaches {max(vals)} (lowest {min(vals)}), bound {want[key[-2:]]}")
                else:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(doc)
    return errs + [f"KV_BASE_CHECK constants: no {k} value found" for k in ("VPORT_DQ", "VPORT_RT") if k not in seen]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tree")
    ap.add_argument("--constants")
    a = ap.parse_args(argv)
    base = base_of(a.tree)[1]
    if base is None:
        print("KV_BASE_CHECK FAIL this tree declares no base")
        return 1
    errs = static_errors(a.tree, base)
    if a.constants:
        errs += constants_errors(json.loads(Path(a.constants).read_text()), base["vport_bounds"])
    print("\n".join(errs + [f"KV_BASE_CHECK {'FAIL' if errs else 'PASS'} " + json.dumps(record(a.tree), sort_keys=True)]))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
