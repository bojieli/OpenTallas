#!/usr/bin/env python3
"""gate_scope: the types a die-plan change touches (GATE-SPEEDUP, OWNER 11-29: check the types a change touches plus their neighbours,
and anything sharing a changed module / budget).

USE: it only ADDS types to a scoped row gate (row_gate --types auto).  It does NOT narrow publish_gate or the form replay: a
change of tree content, as-built tables or bound netlist is not visible in the plans, and every combined form measured 11-29 (QC,
KV, S81 consecutive live events) changed a global key, i.e. was the whole die anyway.

closure(base plan, candidate plan) -> dict
  touched     types whose partition_types entry, instances, die connections (ports / lanes / lane latency) or type-keyed global rows differ
  shared      types sharing a changed hard-core module / pins file / LEF or a partition module
  neighbours  one hop from touched / shared over the die connections of BOTH plans, plus instances abutting a touched one
  all / why   True whenever the change cannot be bounded to types (any other global key, an unreadable input): unsure = include

  python3 -I tools/die_plan/gate_scope.py --base B.json --plan P.json [--json OUT]"""
import argparse
import json
import re
import sys
from pathlib import Path

TYPE_SECTIONS = ("partition_types", "partitions", "ports", "lanes", "latency")
RECORD_KEYS = re.compile(r"^(note|notes|comment|comments)([_-].*)?$|^compose_drop_list$")
ABUT_UM = 5.0
_MISSING = object()


def _key(o):
    return json.dumps(o, sort_keys=True)


def _differ(a, b):
    return (a is _MISSING) != (b is _MISSING) or (a is not _MISSING and _key(a) != _key(b))


def type_diff(a, b, names, path, out, why):
    """add to `out` the types a change of a global value a -> b names; anything that cannot be tied to types goes to `why`.
    A dict is walked: a changed key that is a type name names that type, any other changed key is walked into.  A list of type names
    names its symmetric difference."""
    if not _differ(a, b):
        return
    ad, bd = (a if isinstance(a, dict) else None), (b if isinstance(b, dict) else None)
    if (ad is not None or a is _MISSING) and (bd is not None or b is _MISSING):
        for k in sorted(set(ad or {}) | set(bd or {})):
            if RECORD_KEYS.match(k):
                continue
            x, y = (ad or {}).get(k, _MISSING), (bd or {}).get(k, _MISSING)
            if not _differ(x, y):
                continue
            if k in names:
                out.add(k)
            else:
                type_diff(x, y, names, f"{path}.{k}", out, why)
        return
    al, bl = ([] if a is _MISSING else a), ([] if b is _MISSING else b)
    if isinstance(al, list) and isinstance(bl, list) and all(isinstance(x, str) and x in names for x in al + bl):
        out.update(set(al) ^ set(bl))
        return
    why.append(f"global value {path} changed")


def _by(lst, key):
    return {e[key]: e for e in lst or [] if isinstance(e, dict) and key in e}


def _inst_types(raw):
    return {p["name"]: p.get("type") for p in raw.get("partitions") or [] if isinstance(p, dict) and "name" in p}


def _port_types(port, it):
    return {it[e["part"]] for e in (port.get("src"), port.get("dst")) if isinstance(e, dict) and e.get("part") in it}


def _lane_ids_types(lid, raw, it):
    """types at the ends of lane `lid` of plan raw (its ports; a lane with no lane row is read as a port id)"""
    ports = _by(raw.get("ports"), "id")
    lane = _by(raw.get("lanes"), "id").get(lid)
    ids = (lane or {}).get("ports") or [lid]
    out = set()
    for p in ids:
        if p in ports:
            out |= _port_types(ports[p], it)
    return out


def adjacency(raw):
    """{type: types connected to it by a die port}"""
    it = _inst_types(raw)
    adj = {}
    for p in raw.get("ports") or []:
        ts = _port_types(p, it)
        for t in ts:
            adj.setdefault(t, set()).update(ts - {t})
    return adj


def _rect(p, types):
    t = types.get(p.get("type")) or {}
    o, s = p.get("origin_um"), t.get("outline_um")
    if not (isinstance(o, list) and isinstance(s, list) and len(o) == 2 and len(s) == 2):
        return None
    w, h = (s[1], s[0]) if str(p.get("orient", "")).endswith(("90", "270")) else (s[0], s[1])
    return (o[0], o[1], o[0] + w, o[1] + h)


def abutting(raw, touched, margin=ABUT_UM):
    """types whose instance lies within `margin` um of an instance of a touched type"""
    types = raw.get("partition_types") or {}
    rects = [(p.get("type"), _rect(p, types)) for p in raw.get("partitions") or [] if isinstance(p, dict)]
    rects = [(t, r) for t, r in rects if r]
    mine = [r for t, r in rects if t in touched]
    out = set()
    for t, r in rects:
        if t in out:
            continue
        for m in mine:
            if r[0] <= m[2] + margin and m[0] <= r[2] + margin and r[1] <= m[3] + margin and m[1] <= r[3] + margin:
                out.add(t)
                break
    return out


def _core_ids(entry):
    return {str(entry[k]) for k in ("module", "master", "pins_file", "lef") if isinstance(entry, dict) and isinstance(entry.get(k), str)}


def shared_with(base, cand, touched):
    """types using a hard-core module / pins file / LEF whose entry changed in a touched type, or a touched type's partition module"""
    bt, ct = base.get("partition_types") or {}, cand.get("partition_types") or {}
    ids, mods = set(), set()
    for t in touched:
        x, y = bt.get(t) or {}, ct.get(t) or {}
        a = {_key(e): e for e in x.get("hard_cores") or []}
        b = {_key(e): e for e in y.get("hard_cores") or []}
        for k in set(a) ^ set(b):
            ids |= _core_ids(a.get(k) or b.get(k))
        mods |= {m for m in (x.get("module"), y.get("module")) if m}
    out = set()
    for t, d in ct.items():
        if d.get("module") in mods or any(_core_ids(e) & ids for e in d.get("hard_cores") or []):
            out.add(t)
    return out


def plan_closure(base, cand):
    """-> (touched types, [reasons for ALL])"""
    bt, ct = base.get("partition_types") or {}, cand.get("partition_types") or {}
    names = set(bt) | set(ct)
    touched, why = set(), []
    touched |= {t for t in names if _differ(bt.get(t, _MISSING), ct.get(t, _MISSING))}
    bit, cit = _inst_types(base), _inst_types(cand)
    for key, kk in (("partitions", "name"), ("ports", "id"), ("lanes", "id")):
        a, b = _by(base.get(key), kk), _by(cand.get(key), kk)
        if len(a) != len(base.get(key) or []) or len(b) != len(cand.get(key) or []):
            if _differ(base.get(key, _MISSING), cand.get(key, _MISSING)):
                why.append(f"{key} changed and has no unique {kk}")
            continue
        for n in set(a) | set(b):
            if not _differ(a.get(n, _MISSING), b.get(n, _MISSING)):
                continue
            if key == "partitions":
                got = {x.get("type") for x in (a.get(n), b.get(n)) if x}
            elif key == "ports":
                got = (_port_types(a[n], bit) if n in a else set()) | (_port_types(b[n], cit) if n in b else set())
                if not got:
                    why.append(f"port {n} changed and neither end is an instance")
            else:
                got = _lane_ids_types(n, base, bit) | _lane_ids_types(n, cand, cit)
                if not got:
                    why.append(f"lane {n} changed and its ends are not in the ports")
            touched |= got
    la, lb = base.get("latency") or {}, cand.get("latency") or {}
    for k in set(la) | set(lb):
        x, y = la.get(k, _MISSING), lb.get(k, _MISSING)
        if not _differ(x, y) or RECORD_KEYS.match(k):
            continue
        if k == "lanes" and isinstance(x, dict) and isinstance(y, dict):
            for lid in set(x) | set(y):
                if _differ(x.get(lid, _MISSING), y.get(lid, _MISSING)):
                    got = _lane_ids_types(lid, base, bit) | _lane_ids_types(lid, cand, cit)
                    if not got:
                        why.append(f"latency lane {lid} changed and its ends are not in the ports")
                    touched |= got
        else:
            type_diff(x, y, names, f"latency.{k}", touched, why)
    for k in set(base) | set(cand):
        if k in TYPE_SECTIONS or RECORD_KEYS.match(k):
            continue
        type_diff(base.get(k, _MISSING), cand.get(k, _MISSING), names, k, touched, why)
    return touched, why


def closure(base, cand):
    """base / cand: plan dicts.  -> {all, why, types (sorted: touched + shared + neighbours), touched, shared, neighbours, n_types}"""
    names = set(cand.get("partition_types") or {})
    try:
        touched, why = plan_closure(base, cand)
        shared = shared_with(base, cand, touched)
        seed = touched | shared
        near = {n for a in (adjacency(base), adjacency(cand)) for t in seed for n in a.get(t, ())}
        near |= abutting(base, touched) | abutting(cand, touched)
        near -= seed
    except Exception as e:  # noqa: BLE001 - a scope that cannot be computed is the whole die
        return dict(all=True, why=[f"closure failed: {type(e).__name__}: {str(e)[:200]}"], types=sorted(names), touched=[], shared=[],
                    neighbours=[], n_types=len(names))
    types = names if why else (seed | near) & names
    return dict(all=bool(why), why=why[:20], types=sorted(types), touched=sorted(touched & names), shared=sorted((shared - touched) & names),
                neighbours=sorted(near & names), n_types=len(names))


def summary(c):
    if c["all"]:
        return f"ALL {c['n_types']} types: {'; '.join(c['why'][:3])}"
    return (f"{len(c['types'])}/{c['n_types']} types (touched {len(c['touched'])}, shared {len(c['shared'])}, "
            f"neighbours {len(c['neighbours'])})")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    c = closure(json.loads(Path(a.base).read_text()), json.loads(Path(a.plan).read_text()))
    if a.json:
        Path(a.json).write_text(json.dumps(c, indent=1) + "\n")
    print("GATE-SCOPE " + summary(c))
    return 0


if __name__ == "__main__":
    sys.exit(main())
