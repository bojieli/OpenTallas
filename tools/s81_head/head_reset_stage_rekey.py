#!/usr/bin/env python3
"""Re-point the landing START / status stage resets and the local reset copies of ONE type after its reset tree was re-solved.

A macro move re-solves the type's reset tree: relays are renumbered (hd_lep0N 12-22: 534 of 703 relays change, 6 are added).
The plan rows clock.landing_reader_start / landing_writer_start / landing_status_input_stages (.raw_reset) and
clock.landing_local_resets (.raw) name relays by net.  gen phys only stops when a name no longer exists (it stopped on
rst_rl_540); every other stale name would bind, unnoticed, to a DIFFERENT relay with another site and maybe another depth.

Rule (the rule of head_reset_exports.py): the SAME physical relay = same xy, depth and kind in the old and the new tree,
under its new net name.  Only when that relay no longer exists: the non-exported relay of the same depth and kind nearest
the old site, reported as "other relay".  A depth is never changed, so every reset latency stays as planned.

    python3 -I tools/s81_head/head_reset_stage_rekey.py OLD_PLAN NEW_PLAN TYPE --out OUT_PLAN   (run inside the prep bundle)
    python3 -I tools/s81_head/head_reset_stage_rekey.py OLD_PLAN NEW_PLAN TYPE --check          (exit 1 unless nothing to do)
Run head_reset_exports.py fix first (it owns reset_start_raw_exports and the pin source fields).
"""
import argparse
import json
import sys
from pathlib import Path


def md(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def rows(clock):
    """(where, row, key) of every plan row that names a raw relay net"""
    for key in ("landing_reader_start", "landing_writer_start"):
        for b, br in sorted((clock.get(key) or {}).get("branches", {}).items()):
            for i, s in enumerate(br["stages"]):
                yield f"{key}.{b}.{i}", s, "raw_reset"
    for tgt, rr in sorted((clock.get("landing_status_input_stages") or {}).items()):
        for r, st in sorted(rr.items()):
            for i, s in enumerate(st):
                if "raw_reset" in s:
                    yield f"status.{tgt}.{r}.{i}", s, "raw_reset"
    for i, s in enumerate(clock.get("landing_local_resets") or []):
        yield f"local.{i}", s, "raw"


def same(a, b):
    return tuple(a["xy"]) == tuple(b["xy"]) and a["depth"] == b["depth"] and a.get("kind") == b.get("kind")


def rekey(clock, exported, old, new):
    """clock: the type's clock dict (edited in place); old / new: {net: relay dict(xy, depth, kind)}; exported: nets that
    are reset_start_raw_exports sources.  -> list of (where, old net, new net, class, moved um)."""
    out = []
    for where, s, k in rows(clock):
        name = s[k]
        if name not in old:
            raise ValueError(f"{where}: {name} is not a relay of the OLD tree (wrong OLD plan)")
        o = old[name]
        if name in new and same(new[name], o):
            continue
        c = sorted(q for q, r in new.items() if same(r, o))
        if c:
            pick, cls = c[0], "same relay"
        else:
            c = [q for q, r in new.items() if r["depth"] == o["depth"] and r.get("kind") == o.get("kind") and q not in exported]
            if not c:
                raise ValueError(f"{where}: no relay of depth {o['depth']} kind {o.get('kind')} in the new tree")
            pick, cls = min(c, key=lambda q: (md(new[q]["xy"], o["xy"]), q)), "other relay"
        out.append((where, name, pick, cls, round(md(new[pick]["xy"], o["xy"]), 2)))
        s[k] = pick
    return out


def tree(path, tn):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "die_plan"))
    import schema
    import reset_tree
    raw = json.loads(Path(path).read_text())
    t = reset_tree.for_type(schema.Plan(raw, Path(path).resolve()), tn)
    return raw, {r["q"]: r for r in t["relays"]}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("old"), ap.add_argument("new"), ap.add_argument("type")
    ap.add_argument("--out"), ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    if bool(a.out) == a.check:
        ap.error("give exactly one of --out / --check")
    if a.out and Path(a.out).resolve() in (Path(a.old).resolve(), Path(a.new).resolve()):
        ap.error("--out must not overwrite an input plan")
    _, old = tree(a.old, a.type)
    raw, new = tree(a.new, a.type)
    T = raw["partition_types"][a.type]
    ch = rekey(T["clock"], {e["net"] for e in T.get("reset_start_raw_exports", [])}, old, new)
    for r in ch:
        print("  ", *r)
    print(json.dumps(dict(type=a.type, changed=len(ch), same_relay=sum(r[3] == "same relay" for r in ch),
                          other_relay=sum(r[3] == "other relay" for r in ch))))
    if a.check:
        return 1 if ch else 0
    Path(a.out).write_text(json.dumps(raw, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
