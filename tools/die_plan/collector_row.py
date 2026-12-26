"""COLLECTOR-ROW 12-25 (DIE-S81, COORD): the plan and the clock landing table hold the same collector row of a type twice.

The die top is emitted from the table's row (collector.types[T]), the block and its kit from the plan's (partition_types.T.clock.landing_contract).  In T28 the two
differ in 170 of 326 types (table t28.landing.v2.json): other relays, another number of clock taps, another root.  A block built that way does not fit its die.

    collector_row.py PLAN LANDING [--types A,B]       rc 1 when a row differs or is missing in the table

Compared: root, root node, depth, tap names, core resets, outputs, every relay, child and local source as a whole (band and its area included), the bands.  Numbers
to 0.001; a relay's tap by its NAME, since the index alone hides a changed tap list.  Not compared: counters and notes worked out from these (DERIVED), base_type.
A type with a row in the table only (street stations, PHY) has nothing in the plan to compare: counted, never a finding."""
import argparse
import json
import re
import sys
from pathlib import Path

DERIVED = {"tap_depth", "n_tree", "n_pad", "n_clock_taps", "n_reset_consumers", "max_hop_um", "own_depth", "resited_crossing"}
LISTS = (("collector_children", "children", "index", "child"), ("collector_local_sources", "local_sources", "name", "source"))
SHOWN = 6


def _norm(v):
    if isinstance(v, bool) or v is None or isinstance(v, str):
        return v
    if isinstance(v, (int, float)):
        return round(float(v), 3)
    if isinstance(v, (list, tuple)):
        return [_norm(x) for x in v]
    return {str(k): _norm(x) for k, x in v.items() if x is not None}


def _tap_name(tree, i):
    """a tap index that names no tap stays an index, marked, so that it can't equal a name"""
    taps = tree.get("taps") or []
    return taps[i] if isinstance(i, int) and not isinstance(i, bool) and 0 <= i < len(taps) else None if i is None else f"index {i}"


def _records(rows, key, tree):
    """{key: record}; two records of one key are kept apart, so that a doubled one shows"""
    out = {}
    for r in rows or []:
        k = r.get(key)
        while k in out:
            k = f"{k} (again)"
        out[k] = _norm({**r, "tap": _tap_name(tree, r.get("tap"))})
    return out


def _cmp(what, a, b, out):
    diff = sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))
    if diff:
        k = diff[0]
        x, y = a.get(k), b.get(k)
        while isinstance(x, dict) and isinstance(y, dict):
            f = next(f for f in sorted(x.keys() | y.keys()) if x.get(f) != y.get(f))
            k, x, y = f"{k}.{f}", x.get(f), y.get(f)
        out.append(f"{len(diff)} {what}(s) of {len(a)} / {len(b)} differ, first {k}: plan {str(x)[:60]}, table {str(y)[:60]}")


def differences(contract, row):
    """contract = the plan's landing_contract, row = the table's collector.types[T] -> [text], empty when they agree"""
    a, b = contract.get("collector_tree") or {}, row.get("tree") or {}
    out = []
    skip = DERIVED | {"relays", "type"}
    _cmp("tree field", *({k: v for k, v in _norm(t).items() if k not in skip} for t in (a, b)), out)
    _cmp("root field", *({"collector_root_node": x.get("collector_root_node")} for x in (contract, row)), out)
    _cmp("relay", _records(a.get("relays"), "name", a), _records(b.get("relays"), "name", b), out)
    for pk, tk, key, what in LISTS:
        _cmp(what, _records(contract.get(pk), key, a), _records(row.get(tk), key, b), out)
    _cmp("band", _norm(contract.get("bands") or {}), _norm(row.get("bands") or {}), out)
    return out


def check(raw, table, types=None):
    """-> ({type: [text]}, {"same": n, "differ": n, "table_only": n, "no_row": n}); types None = all of the plan"""
    rows = (table.get("collector") or {}).get("types") or {}
    found, n = {}, dict(same=0, differ=0, table_only=0, no_row=0)
    for t, v in raw["partition_types"].items():
        if types is not None and t not in types:
            continue
        c, r = (v.get("clock") or {}).get("landing_contract"), rows.get(t)
        if not c:
            n["table_only"] += r is not None
            continue
        if r is None:
            if not c.get("collector_tree"):
                continue
            found[t] = ["the table has no row"]
            n["no_row"] += 1
            continue
        d = differences(c, r)
        n["differ" if d else "same"] += 1
        if d:
            found[t] = d
    return found, n


def lines(found):
    return [f"COLLECTOR-ROW {t}: plan and clock landing table differ: {'; '.join(d)}" for t, d in sorted(found.items())]


def select(raw, requested):
    """names, patterns and split bases as bind's --types reads them; T__v1 (a variant the bind makes itself) asks for its plan type T"""
    import fnmatch
    requested = set(requested) | {re.sub(r"__v\d+$", "", r) for r in requested}
    T = raw["partition_types"]
    keys = {t: {t, (T[t] or {}).get("split_of") or t, t.split("__v")[0]} for t in T}
    return {t for t in T if any(fnmatch.fnmatchcase(k, r) for k in keys[t] for r in requested)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("landing")
    ap.add_argument("--types", default="")
    a = ap.parse_args(argv)
    raw = json.loads(Path(a.plan).read_text())
    want = {x for x in re.split(r"[,\s]+", a.types) if x}
    sel = select(raw, want) if want else None
    if want and not sel:
        print(f"COLLECTOR-ROW: --types {a.types} matches no type of the plan")
        return 2
    found, n = check(raw, json.loads(Path(a.landing).read_text()), sel)
    print("\n".join(lines(found) + [f"COLLECTOR-ROW {'FAIL' if found else 'PASS'} {n}"]))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
