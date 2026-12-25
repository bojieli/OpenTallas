#!/usr/bin/env python3
"""BAY-MAP gate (DIE-HEAD 12-24, COORD order): `die_trial.py kit --bay-maps DIR` trusts a free-bay map only when it was written from the
counted db.  HEAD kit4n_v2e had an hd_tile map built from dbs_e/hd_tile_1eb5.odb (map header source.sha256 1eb5e129...) while the
tally counts hd_tile 330d23dd4a94, and hd_lep0N had no map at all; the kit ran without complaint.

For every PLACED type (a partition of the plan) that has a counted db in the tally (abstract_sha_gate.read_tally):
  * a map for the type must exist, unless the type is named in the waiver file;
  * the map's source.sha256 must start with the tally's counted sha (the map header may hold the full sha or a prefix of >= 12 hex);
  * the map's stats.warning must not say obstructions were dropped ("database holds N obstructions, none on M2-M7 in the written DEF").
Types without a counted db in the tally are not judged.  `do_not_count=True` (trials) reports and does not stop.
"""
import json
import re
from pathlib import Path

DROPPED_RE = re.compile(r"obstruction", re.I)


def read_waiver(path):
    """type names, one per line or a JSON list; '#' starts a comment"""
    if not path:
        return set()
    text = Path(path).read_text()
    try:
        v = json.loads(text)
        if isinstance(v, list) and all(isinstance(x, str) for x in v):
            return set(v)
    except ValueError:
        pass
    return {ln.split("#")[0].strip() for ln in text.splitlines() if ln.split("#")[0].strip()}


def check(maps, placed_types, tally, waived=()):
    """maps = {type: BayMap}; tally = {unit: sha256}.  -> (n_judged, [refusal strings])"""
    bad, n = [], 0
    for tn in sorted(placed_types):
        want = tally.get(tn)
        if want is None:
            continue
        n += 1
        if tn in waived:
            continue
        m = maps.get(tn)
        if m is None:
            bad.append(f"{tn}: counted db {want[:12]} in the tally but no bay map (name it in the waiver file to run without one)")
            continue
        d = m.d if hasattr(m, "d") else m
        src = (d.get("source") or {}).get("sha256") or ""
        if not re.fullmatch(r"[0-9a-f]{12,64}", src) or not want.startswith(src):
            bad.append(f"{tn}: map {getattr(m, 'path', '')} was built from db {src[:12] or '(no source.sha256)'}, the tally counts {want[:12]}")
        warn = (d.get("stats") or {}).get("warning")
        if warn and DROPPED_RE.search(str(warn)):
            bad.append(f"{tn}: map {getattr(m, 'path', '')} stats warning: {warn}")
    return n, bad


def gate(maps, plan_path, tally_path, die, waiver_path=None, do_not_count=False):
    """Raise SystemExit on any finding unless do_not_count; returns the kit.json record."""
    import abstract_sha_gate
    if not tally_path or not die:
        msg = "bay-map gate: --abstract-tally and --abstract-die are required with --bay-maps (or --do-not-count for a trial)"
        if do_not_count:
            print("BAY_MAP_GATE UNCHECKED (DO_NOT_COUNT): " + msg, flush=True)
            return {"status": "UNCHECKED", "do_not_count": True, "why": msg}
        raise SystemExit(msg)
    plan = json.loads(Path(plan_path).read_text())
    placed = {p["type"] for p in plan["partitions"] if p.get("type")}
    waived = read_waiver(waiver_path)
    n, bad = check(maps, placed, abstract_sha_gate.read_tally(tally_path, die), waived)
    rec = {"status": "PASS" if not bad else "FAIL", "judged": n, "waived": sorted(waived), "refused": bad[:50], "do_not_count": bool(do_not_count)}
    if bad:
        print(f"BAY_MAP_GATE FAIL: {len(bad)} finding(s) over {n} counted placed type(s):\n  " + "\n  ".join(bad[:20]), flush=True)
        if not do_not_count:
            raise SystemExit(f"bay-map gate: {len(bad)} finding(s) (wrong or missing map; use --do-not-count for a trial)")
    else:
        print(f"BAY_MAP_GATE PASS: {n} counted placed type(s) have a map from the counted db", flush=True)
    return rec
