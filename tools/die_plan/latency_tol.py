#!/usr/bin/env python3
"""LATENCY-TOL (BIND-TOL, LI-IMPL-A, OWNER 12-06 rule 2: latency is never a design budget): per-lane receiver tolerance in the plan
latency table, honoured wherever latency equality is checked or equalised.

Field (plan):
  latency.lanes[<lane>].tol        absent or 0 = today's behaviour (equality, byte-identical output)
                                   integer N   = |delivered - cycles| <= N passes silently (verdict TOL-PASS, counted)
                                   "any"       = the lane is ELASTIC: never an error or advisory in any mode (also OT_LATENCY_STRICT=1),
                                                 counted as LANE_ELASTIC n; excluded as a constraint from sibling pad / equal-depth
                                                 derivation (R8 class max, ALIGN groups): its depth neither receives nor causes pads
  latency.elastic_receivers        [{"type": <regex>, "module": <regex>, "port": <regex>, "tol": N|"any", "note": ".."}]
                                   resolved to lanes by SINK (the last port of the lane): the sink partition's type name (`type`) and / or
                                   its module name (`module`), and the sink bus name (`port`); every given regex must FULLMATCH; at least
                                   one of type / module and `port` are required.  Lane-level `tol` (even 0) wins over a rule; of several
                                   matching rules the FIRST in list order wins.
Fails closed (named classes, never latency-demoted: they do not start with a latency-advisory prefix):
  LATENCY_TOL_BAD            invalid tol (not a non-negative int or "any"), unknown rule key, missing key, bad regex, malformed list
  LATENCY_TOL_RULE_UNMATCHED a rule that matches no lane of the plan
"""
import re

RULE_KEYS = {"type", "module", "port", "tol", "note"}


def parse_tol(v):
    """-> int >= 0 or 'any'; ValueError otherwise (bool, float, negative, other strings are invalid)"""
    if v == "any":
        return "any"
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ValueError(f"tol {v!r}: want a non-negative integer or \"any\"")
    return v


def _parts(plan):
    ps = plan.get("partitions") or []
    return {p["name"]: p for p in ps} if isinstance(ps, list) else dict(ps)


def lane_sinks(plan):
    """{lane: (sink partition, sink partition type, sink module, sink bus)} from the last port of each plan lane"""
    ports = {x["id"]: x for x in plan.get("ports", [])}
    parts = _parts(plan)
    types = plan.get("partition_types") or {}
    out = {}
    for ln in plan.get("lanes", []):
        hp = [ports[q] for q in ln.get("ports", []) if q in ports]
        if not hp:
            continue
        d = hp[-1]["dst"]
        t = (parts.get(d["part"]) or {}).get("type")
        out[ln["id"]] = (d["part"], t, (types.get(t) or {}).get("module"), d["bus"])
    return out


def _rules(plan, errs):
    raw = ((plan or {}).get("latency") or {}).get("elastic_receivers")
    if raw is None:
        return []
    if not isinstance(raw, list):
        errs.append(f"LATENCY_TOL_BAD latency.elastic_receivers: want a list, got {type(raw).__name__}")
        return []
    rules = []
    for i, r in enumerate(raw):
        tag = f"latency.elastic_receivers[{i}]"
        if not isinstance(r, dict):
            errs.append(f"LATENCY_TOL_BAD {tag}: not an object")
            continue
        bad = sorted(set(r) - RULE_KEYS)
        if bad:
            errs.append(f"LATENCY_TOL_BAD {tag}: unknown key(s) {bad}")
            continue
        if "port" not in r or "tol" not in r or not (r.get("type") or r.get("module")):
            errs.append(f"LATENCY_TOL_BAD {tag}: needs port, tol and one of type / module")
            continue
        try:
            tol = parse_tol(r["tol"])
            rx = {k: re.compile(r[k]) for k in ("type", "module", "port") if r.get(k)}
        except (ValueError, re.error, TypeError) as exc:
            errs.append(f"LATENCY_TOL_BAD {tag}: {exc}")
            continue
        rules.append((i, rx, tol, r))
    return rules


def resolve(plan):
    """-> (tols {lane: 0|N|'any'} for every lane with a nonzero effective tol, errors, rule_hits {rule index: lanes matched}).
    No latency.elastic_receivers and no lane tol = ({}, [], {})."""
    errs = []
    lat = (plan or {}).get("latency") or {}
    rules = _rules(plan, errs)
    table = lat.get("lanes") or {}
    tols, own = {}, {}
    for lane, row in table.items():
        if isinstance(row, dict) and "tol" in row:
            try:
                own[lane] = parse_tol(row["tol"])
            except ValueError as exc:
                errs.append(f"LATENCY_TOL_BAD latency.lanes[{lane}].tol: {exc}")
    hits = {i: 0 for i, *_ in rules}
    if rules:
        for lane, (part, typ, mod, bus) in lane_sinks(plan).items():
            for i, rx, tol, _r in rules:
                if (("type" not in rx or (typ and rx["type"].fullmatch(typ))) and ("module" not in rx or (mod and rx["module"].fullmatch(mod)))
                        and rx["port"].fullmatch(bus)):
                    hits[i] += 1
                    if lane not in tols and lane not in own:
                        tols[lane] = tol
    for i, rx, tol, r in rules:
        if not hits[i]:
            errs.append(f"LATENCY_TOL_RULE_UNMATCHED latency.elastic_receivers[{i}] {dict((k, v.pattern) for k, v in rx.items())}: matches no lane")
    for lane, t in own.items():
        tols[lane] = t
    return {k: v for k, v in tols.items() if v != 0}, errs, hits


def lane_tols(plan):
    return resolve(plan)[0]


def elastic_lanes(plan):
    """lanes with tol 'any' (empty set when the plan has no tolerance data)"""
    lat = (plan or {}).get("latency") or {}
    if not lat.get("elastic_receivers") and not any(isinstance(r, dict) and "tol" in r for r in (lat.get("lanes") or {}).values()):
        return set()
    return {k for k, v in lane_tols(plan).items() if v == "any"}


def validate(plan):
    """fail-closed errors of the plan's tolerance data (bind / CLI call this once)"""
    return resolve(plan)[1]


def verdict(delta, tol):
    """'ELASTIC' | 'TOL-PASS' | 'PASS' | 'FAIL' for one lane with its delivered - table delta and effective tol (None / 0 = equality)"""
    if tol == "any":
        return "ELASTIC"
    if delta == 0:
        return "PASS"
    return "TOL-PASS" if tol and abs(delta) <= tol else "FAIL"
