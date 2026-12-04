"""AUTOLOOP interface v1: load / validate / dump for autoloop.cut_request.v1, autoloop.cut_response.v1, autoloop.lag.v1.
Source of truth: hub ~/coord/lanes/handoff/AUTOLOOP/INTERFACE.md.  Stdlib only.

  load_request(path)  load_response(path)  load_lag(path)   -> dict, raises CutError listing every bad field
  dump(obj, path)                                          -> validates, writes canonical JSON atomically
  need_cycles(slack_ps)                                    -> 1 + ceil((-42 - slack)/833), never below 1
  request_sha(req)                                         -> sha256 of the canonical JSON of the request
  request_key(type, iter, rid)                             -> "<type>/<iter>/<id>"
  response_lag_entries(req, resp) / merge_lag(table, entries)  -> idempotent per request key
  record_lock(root, req, resp)                             -> write the APPLIED / WIDENED facts into the die lockfile
                                                              physical/die_plan/<die>/die_lock.json (diecomp.lock.v0, shape
                                                              of hub handoff/DIECOMP/INPUT-SCHEMA.md); adapters call it
  lookup_family(die, type)                                 -> registry entry of families.json or None
Unknown keys are errors; an extension key must be named "x_<name>".
"""
import copy
import hashlib
import json
import math
import os
import re
import sys

REQUEST_SCHEMA = "autoloop.cut_request.v1"
RESPONSE_SCHEMA = "autoloop.cut_response.v1"
LAG_SCHEMA = "autoloop.lag.v1"
FAMILIES_SCHEMA = "autoloop.families.v1"
LOCK_SCHEMA = "diecomp.lock.v0"
LOCK_SCOPES = ("edge", "core_word", "type", "region")
DIES = ("S81", "KV", "QC", "HEAD")
FAMILIES = ("FF", "PORT", "MACRO", "LOOP", "RESET", "RESEAT")
STAGES = ("place", "cts", "grt", "route")
PERIOD_PS = 833
LIMIT_PS = -42
STATUSES = ("APPLIED", "WIDENED", "ALREADY", "REFUSED")
REFUSE_CODES = ("NO-GENERATOR-KNOB", "INEXACT-AS-ASKED", "LOOP-NEEDS-RATE", "NOT-MY-FAMILY", "NO-CONSUMER")
# construct -> {ask key: kind}.  "?" suffix = optional.
CONSTRUCTS = {
    "stage": {"stages": "posint", "side?": "side"},
    "multicycle": {"access_cycles": "int2"},
    "rate": {"rate": "int2"},
    "reset": {"reset_stages": "posint"},
    "reseat": {"reseat": "dict"},
}
# constructs a family may ask for (first request or alternative)
FAMILY_CONSTRUCTS = {
    "FF": ("stage", "multicycle", "rate", "reseat"),
    "PORT": ("stage", "multicycle", "rate", "reseat"),
    "MACRO": ("stage", "multicycle", "rate", "reseat"),
    "LOOP": ("stage", "multicycle", "rate", "reseat"),
    "RESET": ("reset", "reseat"),
    "RESEAT": ("reseat", "stage"),
}
HERE = os.path.dirname(os.path.abspath(__file__))
FAMILIES_JSON = os.path.join(HERE, "families.json")
# die -> physical/die_plan/<dir> that holds autoloop_lag.json
DIE_PLAN_DIR = {"S81": "s81", "KV": "qwen_kvsys", "QC": "qwen_compute", "HEAD": "s81_head"}


class CutError(ValueError):
    def __init__(self, what, errors):
        self.errors = list(errors)
        super().__init__("%s: %d bad field(s):\n  %s" % (what, len(self.errors), "\n  ".join(self.errors)))


def need_cycles(slack_ps, period_ps=PERIOD_PS, limit_ps=LIMIT_PS):
    """Clock edges the arc needs: 1 + ceil((limit - slack)/period); a passing arc needs 1."""
    return max(1, 1 + math.ceil((limit_ps - slack_ps) / period_ps))


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)


def request_sha(req):
    return hashlib.sha256(canonical(req).encode()).hexdigest()


def request_key(type_id, iteration, rid):
    return "%s/%d/%s" % (type_id, iteration, rid)


# ---------------------------------------------------------------- field checks
def _isint(v):
    return isinstance(v, int) and not isinstance(v, bool)


def _isnum(v):
    return (_isint(v) or isinstance(v, float)) and math.isfinite(v)


KINDS = {
    "str": (lambda v: isinstance(v, str), "a string"),
    "nstr": (lambda v: isinstance(v, str) and v != "", "a non-empty string"),
    "int": (_isint, "an integer"),
    "uint": (lambda v: _isint(v) and v >= 0, "an integer >= 0"),
    "posint": (lambda v: _isint(v) and v >= 1, "an integer >= 1"),
    "int2": (lambda v: _isint(v) and v >= 2, "an integer >= 2"),
    "num": (_isnum, "a finite number"),
    "unum": (lambda v: _isnum(v) and v >= 0, "a finite number >= 0"),
    "bool": (lambda v: isinstance(v, bool), "true or false"),
    "dict": (lambda v: isinstance(v, dict), "an object"),
    "list": (lambda v: isinstance(v, list), "a list"),
    "strlist": (lambda v: isinstance(v, list) and all(isinstance(x, str) for x in v), "a list of strings"),
    "argv": (lambda v: isinstance(v, list) and len(v) > 0 and all(isinstance(x, str) for x in v), "a non-empty argv list of strings"),
    "die": (lambda v: v in DIES, "one of " + "|".join(DIES)),
    "family": (lambda v: v in FAMILIES, "one of " + "|".join(FAMILIES)),
    "stage": (lambda v: v in STAGES, "one of " + "|".join(STAGES)),
    "side": (lambda v: v in ("in", "out"), "'in' or 'out'"),
    "looptrue": (lambda v: v is True or v is False or v == "unknown", "true, false or \"unknown\""),
    "loopk": (lambda v: v is None or (_isint(v) and v >= 0), "null or an integer >= 0"),
    "any": (lambda v: True, "any value"),
}


def _obj(errs, path, v, spec):
    """spec: {key: kind}; key ending in '?' is optional.  Returns True when v is an object."""
    if not isinstance(v, dict):
        errs.append("%s: must be an object, got %s" % (path or "<root>", type(v).__name__))
        return False
    known = set()
    for k, kind in spec.items():
        opt = k.endswith("?")
        k = k.rstrip("?")
        known.add(k)
        p = path + "." + k if path else k
        if k not in v:
            if not opt:
                errs.append("%s: missing" % p)
            continue
        ok, text = KINDS[kind]
        if not ok(v[k]):
            errs.append("%s: must be %s, got %s" % (p, text, json.dumps(v[k], default=str)[:80]))
    for k in v:
        if k not in known and not k.startswith("x_"):
            errs.append("%s: unknown key (extension keys are named x_<name>)" % (path + "." + k if path else k))
    return True


def _schema(errs, v, want):
    if isinstance(v, dict) and v.get("schema") != want:
        errs.append("schema: must be \"%s\", got %s" % (want, json.dumps(v.get("schema"))))


def _ask(errs, path, construct, ask, family):
    if construct not in CONSTRUCTS:
        errs.append("%s.construct: must be one of %s, got %s" % (path, "|".join(CONSTRUCTS), json.dumps(construct)))
        return
    if family in FAMILY_CONSTRUCTS and construct not in FAMILY_CONSTRUCTS[family]:
        errs.append("%s.construct: family %s cannot ask \"%s\" (allowed: %s)" % (path, family, construct, "|".join(FAMILY_CONSTRUCTS[family])))
    _obj(errs, path + ".ask", ask, CONSTRUCTS[construct])
    if family == "PORT" and construct == "stage" and isinstance(ask, dict) and "side" not in ask:
        errs.append("%s.ask.side: missing (a PORT stage names side in|out)" % path)


def check_request(r):
    """-> list of error strings (empty = valid)."""
    errs = []
    if not _obj(errs, "", r, {"schema": "str", "die": "die", "type": "nstr", "plan": "str", "iter": "uint",
                              "kit": "dict", "clock": "dict", "summary": "dict", "requests": "list"}):
        return errs
    _schema(errs, r, REQUEST_SCHEMA)
    if isinstance(r.get("kit"), dict):
        _obj(errs, "kit", r["kit"], {"host": "nstr", "dir": "nstr", "stage": "stage", "db": "nstr", "db_sha": "str", "rt": "str"})
    if isinstance(r.get("clock"), dict):
        c = r["clock"]
        _obj(errs, "clock", c, {"period_ps": "num", "limit_ps": "num", "propagated": "bool"})
        if c.get("propagated") is False:
            errs.append("clock.propagated: must be true (never judge on ideal clocks)")
        if _isnum(c.get("period_ps")) and c["period_ps"] != PERIOD_PS:
            errs.append("clock.period_ps: must be %d, got %s" % (PERIOD_PS, c["period_ps"]))
        if _isnum(c.get("limit_ps")) and c["limit_ps"] != LIMIT_PS:
            errs.append("clock.limit_ps: must be %d, got %s" % (LIMIT_PS, c["limit_ps"]))
    reqs = r.get("requests") if isinstance(r.get("requests"), list) else []
    if isinstance(r.get("summary"), dict):
        s = r["summary"]
        _obj(errs, "summary", s, {"wns_ps": "num", "tns_ps": "num", "n_endpoints": "uint", "by_family": "dict"})
        if isinstance(s.get("by_family"), dict):
            _obj(errs, "summary.by_family", s["by_family"], {f: "uint" for f in FAMILIES})
            vals = [s["by_family"].get(f) for f in FAMILIES]
            if all(_isint(x) for x in vals) and _isint(s.get("n_endpoints")) and sum(vals) != s["n_endpoints"]:
                errs.append("summary.by_family: sums to %d, summary.n_endpoints is %d" % (sum(vals), s["n_endpoints"]))
    seen = set()
    for i, q in enumerate(reqs):
        p = "requests[%d]" % i
        if not _obj(errs, p, q, {"id": "nstr", "family": "family", "construct": "nstr", "bundle": "dict",
                                 "evidence": "dict", "ask": "dict", "alternatives": "list"}):
            continue
        rid = q.get("id")
        if isinstance(rid, str):
            if rid in seen:
                errs.append("%s.id: duplicate \"%s\"" % (p, rid))
            seen.add(rid)
            if "/" in rid:
                errs.append("%s.id: must not contain '/'" % p)
        fam = q.get("family")
        b = q.get("bundle")
        if isinstance(b, dict):
            _obj(errs, p + ".bundle", b, {"name": "nstr", "from": "dict", "to": "dict", "bits": "uint", "rtl_hint": "str"})
            for end in ("from", "to"):
                if isinstance(b.get(end), dict):
                    _obj(errs, "%s.bundle.%s" % (p, end), b[end], {"inst": "str", "module": "str", "pin_or_port": "str"})
        e = q.get("evidence")
        if isinstance(e, dict):
            _obj(errs, p + ".evidence", e, {"wns_ps": "num", "n_endpoints": "posint", "need_cycles": "posint", "path_um": "unum",
                                            "dist_um": "unum", "cells": "uint", "loop_k": "loopk", "loop_true": "looptrue",
                                            "worst_path": "strlist"})
            if _isnum(e.get("wns_ps")) and _isint(e.get("need_cycles")) and e["need_cycles"] != need_cycles(e["wns_ps"]):
                errs.append("%s.evidence.need_cycles: %d does not match wns_ps %s (expect %d)" % (p, e["need_cycles"], e["wns_ps"], need_cycles(e["wns_ps"])))
        if isinstance(q.get("construct"), str) and isinstance(q.get("ask"), dict):
            _ask(errs, p, q["construct"], q["ask"], fam)
        for j, a in enumerate(q.get("alternatives") if isinstance(q.get("alternatives"), list) else []):
            ap = "%s.alternatives[%d]" % (p, j)
            if _obj(errs, ap, a, {"construct": "nstr", "ask": "dict"}) and isinstance(a.get("construct"), str) and isinstance(a.get("ask"), dict):
                _ask(errs, ap, a["construct"], a["ask"], fam)
    return errs


LAG_ITEM = {"scope": "nstr", "delta_cycles": "uint", "rate": "posint", "access_cycles": "posint"}


def check_response(resp, req=None):
    """-> list of error strings.  With req: also checks die/type/iter/request_sha and that every request id is answered once."""
    errs = []
    if not _obj(errs, "", resp, {"schema": "str", "die": "die", "type": "nstr", "iter": "uint", "request_sha": "nstr",
                                 "results": "list", "outputs": "list", "new_plan": "str", "exact": "dict", "rebuild": "dict"}):
        return errs
    _schema(errs, resp, RESPONSE_SCHEMA)
    changed = False
    seen = []
    for i, q in enumerate(resp.get("results") if isinstance(resp.get("results"), list) else []):
        p = "results[%d]" % i
        if not isinstance(q, dict):
            errs.append("%s: must be an object" % p)
            continue
        st = q.get("status")
        if st not in STATUSES:
            errs.append("%s.status: must be one of %s, got %s" % (p, "|".join(STATUSES), json.dumps(st)))
        done = st in ("APPLIED", "WIDENED")
        spec = {"id": "nstr", "status": "str", "reason": "str", "widen_to?": "dict" if isinstance(q.get("widen_to"), dict) else "str",
                "generator": "dict", "cut": "dict", "lag": "list", "price": "dict"}
        if not done:  # a REFUSED / ALREADY result may leave the construct blocks out
            for k in ("generator", "cut", "lag", "price"):
                spec[k + "?"] = spec.pop(k)
        if q.get("widen_to") is not None and isinstance(q.get("widen_to"), list):
            spec["widen_to?"] = "list"
        _obj(errs, p, q, spec)
        if isinstance(q.get("id"), str):
            if q["id"] in seen:
                errs.append("%s.id: answered twice \"%s\"" % (p, q["id"]))
            seen.append(q["id"])
        if st == "REFUSED":
            words = str(q.get("reason", "")).replace(":", " ").split()
            code = words[0] if words else ""
            if code not in REFUSE_CODES:
                errs.append("%s.reason: a REFUSED result starts with one of %s" % (p, "|".join(REFUSE_CODES)))
            if code == "INEXACT-AS-ASKED" and not q.get("widen_to"):
                errs.append("%s.widen_to: missing (required with INEXACT-AS-ASKED)" % p)
        if done:
            changed = True
        if isinstance(q.get("generator"), dict) and done:
            _obj(errs, p + ".generator", q["generator"], {"tool": "nstr", "args": "strlist"})
        if isinstance(q.get("cut"), dict) and done:
            c = q["cut"]
            _obj(errs, p + ".cut", c, {"bundles": "list", "instances": "str"})
            for j, b in enumerate(c.get("bundles") if isinstance(c.get("bundles"), list) else []):
                _obj(errs, "%s.cut.bundles[%d]" % (p, j), b, {"name": "nstr", "bits": "uint"})
        if isinstance(q.get("lag"), list):
            if done and not q["lag"]:
                errs.append("%s.lag: empty (an applied construct states its lag; a re-seat states delta_cycles 0)" % p)
            for j, l in enumerate(q["lag"]):
                _obj(errs, "%s.lag[%d]" % (p, j), l, LAG_ITEM)
        if isinstance(q.get("price"), dict) and done:
            _obj(errs, p + ".price", q["price"], {"tok_s_pct": "num", "basis": "nstr"})
    for i, o in enumerate(resp.get("outputs") if isinstance(resp.get("outputs"), list) else []):
        _obj(errs, "outputs[%d]" % i, o, {"path": "nstr", "sha_before": "str", "sha_after": "str"})
    ex = resp.get("exact")
    # an empty exact block = no proof offered: legal (the driver records equivalence PENDING); a given block must be whole
    if isinstance(ex, dict) and ex:
        _obj(errs, "exact", ex, {"bench_off": "argv", "bench_on": "argv", "mutations": "list", "lag_table": "nstr"})
        muts = ex.get("mutations") if isinstance(ex.get("mutations"), list) else []
        if changed and not muts:
            errs.append("exact.mutations: at least one failing mutation is required")
        for i, m in enumerate(muts):
            if _obj(errs, "exact.mutations[%d]" % i, m, {"name": "nstr", "argv": "argv", "expect": "nstr"}) and m.get("expect") != "FAIL":
                errs.append("exact.mutations[%d].expect: must be \"FAIL\"" % i)
    rb = resp.get("rebuild")
    if isinstance(rb, dict) and (changed or rb):
        _obj(errs, "rebuild", rb, {"types": "strlist", "spec": "nstr"})
        if changed and rb.get("types") == []:
            errs.append("rebuild.types: empty although a construct was applied")
    ab = resp.get("x_asbuilt")
    if ab is not None:
        _obj(errs, "x_asbuilt", ab, {"leaf_internal": "nstr"})
    if req is not None:
        for k in ("die", "type", "iter"):
            if resp.get(k) != req.get(k):
                errs.append("%s: %s does not match the request's %s" % (k, json.dumps(resp.get(k)), json.dumps(req.get(k))))
        if resp.get("request_sha") != request_sha(req):
            errs.append("request_sha: does not match the request (expect %s)" % request_sha(req))
        want = [q.get("id") for q in req.get("requests", [])]
        for rid in want:
            if rid not in seen:
                errs.append("results: request \"%s\" is not answered" % rid)
        for rid in seen:
            if rid not in want:
                errs.append("results: id \"%s\" is not in the request" % rid)
    return errs


LAG_ENTRY = {"type": "nstr", "scope": "nstr", "delta_cycles": "uint", "rate": "posint", "access_cycles": "posint",
             "request": "nstr", "generator_args": "strlist"}


def check_lag(t):
    errs = []
    if not _obj(errs, "", t, {"schema": "str", "die": "die", "plan": "str", "entries": "list"}):
        return errs
    _schema(errs, t, LAG_SCHEMA)
    seen = set()
    for i, e in enumerate(t.get("entries") if isinstance(t.get("entries"), list) else []):
        p = "entries[%d]" % i
        if not _obj(errs, p, e, LAG_ENTRY):
            continue
        k = (e.get("request"), e.get("type"), e.get("scope"))
        if k in seen:
            errs.append("%s: duplicate (request, type, scope) %s" % (p, k))
        seen.add(k)
        if e.get("x_predicted") is False and not (e.get("x_asbuilt") or e.get("x_leaf_internal")):
            errs.append("%s: x_predicted false without x_asbuilt or x_leaf_internal (a predicted lag reported as as-built)" % p)
        if e.get("x_predicted") is True and e.get("x_asbuilt"):
            errs.append("%s: x_predicted true carries x_asbuilt" % p)
        if isinstance(e.get("request"), str) and not re.fullmatch(r"[^/]+/\d+/[^/]+", e["request"]):
            errs.append("%s.request: must be \"<type>/<iter>/<id>\", got %s" % (p, json.dumps(e["request"])))
    return errs


CHECKS = {REQUEST_SCHEMA: check_request, RESPONSE_SCHEMA: check_response, LAG_SCHEMA: check_lag}  # the lock: check_lock


def validate(obj, schema=None):
    """Raise CutError unless obj is a valid document of its (or the given) schema; returns obj."""
    s = schema or (obj.get("schema") if isinstance(obj, dict) else None)
    if s not in CHECKS:
        raise CutError("autoloop document", ["schema: unknown %s (know %s)" % (json.dumps(s), ", ".join(CHECKS))])
    errs = CHECKS[s](obj)
    if errs:
        raise CutError(s, errs)
    return obj


def _load(path, schema):
    try:
        with open(path) as f:
            obj = json.load(f)
    except (OSError, ValueError) as e:
        raise CutError(path, ["<file>: %s" % e])
    try:
        return validate(obj, schema)
    except CutError as e:
        raise CutError("%s (%s)" % (path, schema), e.errors)


def load_request(path):
    return _load(path, REQUEST_SCHEMA)


def load_response(path, req=None):
    obj = _load(path, RESPONSE_SCHEMA)
    if req is not None:
        errs = check_response(obj, req)
        if errs:
            raise CutError(path, errs)
    return obj


def load_lag(path, die=None):
    """Missing file + die given -> a new empty table."""
    if die is not None and not os.path.exists(path):
        return empty_lag(die)
    t = _load(path, LAG_SCHEMA)
    if die is not None and t["die"] != die:
        raise CutError(path, ["die: table is for %s, expected %s" % (t["die"], die)])
    return t


def write_json(obj, path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = "%s.tmp.%d" % (path, os.getpid())
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1, sort_keys=True, allow_nan=False)
        f.write("\n")
    os.replace(tmp, path)


def dump(obj, path):
    write_json(validate(obj), path)


# ---------------------------------------------------------------- lag table
def lag_path(root, die):
    return os.path.join(root, "physical", "die_plan", DIE_PLAN_DIR[die], "autoloop_lag.json")


def empty_lag(die, plan=""):
    return {"schema": LAG_SCHEMA, "die": die, "plan": plan, "entries": []}


# ---------------------------------------------------------------- measured lag (DIECOMP v1.4)
MEASURED_SCHEMA = "diecomp.lag.v1"      # the die lag.json read back from the re-bound die (tools/diecomp/kv_lag.py readback)


def leaf_internal(resp):
    ab = resp.get("x_asbuilt")
    return ab.get("leaf_internal", "") if isinstance(ab, dict) else ""


def changes_cycles(resp):
    """does any applied result claim a cycle / rate / access change?"""
    return any(l["delta_cycles"] or l["rate"] > 1 or l["access_cycles"] > 1
               for r in resp["results"] if r["status"] in ("APPLIED", "WIDENED") for l in r.get("lag", []))


def read_measured_lag(path, die=None, request_lag=None):
    """Read the die's as-built lag.json.  The moved set is recomputed from the members' ages (before: base_bound /
    base_landed, after: bound / landed), never taken from a label or from request + delta.
    -> {"moved": {lane: delta of the deepest landed age, None for a new member}, "requested": [lanes], "source": shas}"""
    try:
        with open(path, "rb") as f:
            raw = f.read()
        t = json.loads(raw)
        if t["schema"] != MEASURED_SCHEMA:
            raise ValueError("schema %r, expected %s" % (t["schema"], MEASURED_SCHEMA))
        if die and t["die"] != die:
            raise ValueError("die %s, expected %s" % (t["die"], die))
        bind = t["source"]["bus_groups_sha256"]
        base = t["source"]["base_bus_groups_sha256"]
        if not bind or not base:
            raise ValueError("source names no bind")
        want = t["source"].get("request_lag_sha256")
        if request_lag is not None and os.path.isfile(request_lag):
            with open(request_lag, "rb") as f:
                if want != hashlib.sha256(f.read()).hexdigest():
                    raise ValueError("read back for another request lag table (stale record)")
        moved, requested = {}, []
        if not t["lanes"]:
            raise ValueError("no lanes")
        for lane, row in t["lanes"].items():
            ms = row["members"]
            diff = [m for m in ms if (m["bound"], m["landed"]) != (m["base_bound"], m["base_landed"])]
            if bool(diff) != bool(row["moved"]):
                raise ValueError("lane %s: the label moved=%r disagrees with its ages" % (lane, row["moved"]))
            if row["requested"]:
                requested.append(lane)
            if diff:
                new = any(m["base_landed"] is None for m in ms)
                moved[lane] = None if new else max(m["landed"] for m in ms) - max(m["base_landed"] for m in ms)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        raise CutError(str(path), ["measured lag: %s: %s" % (type(e).__name__, e)])
    return {"moved": moved, "requested": sorted(requested),
            "source": {"bind_sha": bind, "base_bind_sha": base, "ages_sha": hashlib.sha256(raw).hexdigest()}}


def response_lag_entries(req, resp):
    """Table entries of every APPLIED / WIDENED / ALREADY result that states a lag.  These are the REQUEST record: each is
    x_predicted (the die's lag is only what the read-back lag.json says) unless the adapter declares leaf_internal."""
    out = []
    for q in resp["results"]:
        if q["status"] == "REFUSED":
            continue
        args = list(q.get("generator", {}).get("args", []))
        for l in q.get("lag", []):
            e = {"type": req["type"], "scope": l["scope"], "delta_cycles": l["delta_cycles"], "rate": l["rate"],
                 "access_cycles": l["access_cycles"], "request": request_key(req["type"], req["iter"], q["id"]),
                 "generator_args": args}
            if leaf_internal(resp):
                e.update(x_predicted=False, x_leaf_internal=leaf_internal(resp))
            else:
                e["x_predicted"] = True
            out.append(e)
    return out


def merge_lag(table, entries, plan=None):
    """-> (new table, changed).  Idempotent per request key: all old entries of a key present in `entries` are replaced
    by the new ones; other keys are untouched.  Order is canonical, so the same content gives the same bytes."""
    keys = {e["request"] for e in entries}
    kept = [e for e in table["entries"] if e["request"] not in keys]
    new = copy.deepcopy(table)
    new["entries"] = sorted(kept + [copy.deepcopy(e) for e in entries], key=lambda e: (e["type"], e["scope"], e["request"]))
    if plan is not None:
        new["plan"] = plan
    validate(new, LAG_SCHEMA)
    base = copy.deepcopy(table)
    base["entries"] = sorted(base["entries"], key=lambda e: (e["type"], e["scope"], e["request"]))
    return new, canonical(base) != canonical(new)


def total_lag(table, type_id, scope):
    """Accumulated (delta_cycles, rate, access_cycles) of one scope over all request keys (iterations add stages)."""
    es = [e for e in table["entries"] if e["type"] == type_id and e["scope"] == scope]
    return (sum(e["delta_cycles"] for e in es), max([e["rate"] for e in es] or [1]), max([e["access_cycles"] for e in es] or [1]))


# ---------------------------------------------------------------- die lockfile (diecomp.lock.v0, owned by DIECOMP)
LOCK_ENTRY = {"abs?": "dict", "scope": "nstr", "type": "nstr", "bundle": "str", "lag_scope": "nstr", "dataflow": "any", "min_stages": "uint",
              "access_cycles": "posint", "rate": "posint", "reset_stages": "uint", "reseat": "any", "generator": "dict", "sources": "list"}


def lock_path(root, die):
    return os.path.join(root, "physical", "die_plan", DIE_PLAN_DIR[die], "die_lock.json")


def empty_lock(die):
    return {"schema": LOCK_SCHEMA, "die": die, "input_sha": None, "entries": {}}


def check_lock(t):
    errs = []
    if not _obj(errs, "", t, {"schema": "str", "die": "die", "input_sha": "any", "entries": "dict"}):
        return errs
    _schema(errs, t, LOCK_SCHEMA)
    for k, e in (t.get("entries") if isinstance(t.get("entries"), dict) else {}).items():
        p = "entries[%s]" % k
        if not _obj(errs, p, e, LOCK_ENTRY):
            continue
        if e.get("scope") not in LOCK_SCOPES:
            errs.append("%s.scope: must be one of %s" % (p, "|".join(LOCK_SCOPES)))
        if k != "%s|%s" % (e.get("type"), e.get("lag_scope")):
            errs.append("%s: key must be \"<type>|<lag_scope>\"" % p)
        if e.get("reseat") is not None and not isinstance(e.get("reseat"), dict):
            errs.append("%s.reseat: must be null or an object" % p)
        keys = []
        for i, src in enumerate(e.get("sources") if isinstance(e.get("sources"), list) else []):
            if _obj(errs, "%s.sources[%d]" % (p, i), src, {"request_key": "nstr", "iter": "uint", "request_sha": "str", "delta": "dict", "abs?": "dict"}):
                keys.append(src.get("request_key"))
        if not keys or len(set(keys)) != len(keys):
            errs.append("%s.sources: must be non-empty with each request_key once" % p)
    return errs


def _lock_totals(e):
    e["sources"].sort(key=lambda s: (s["iter"], s["request_key"]))
    d = [s["delta"] for s in e["sources"]]
    e["min_stages"] = sum(x.get("stages", 0) for x in d)
    e["reset_stages"] = sum(x.get("reset_stages", 0) for x in d)
    e["access_cycles"] = max([x.get("access_cycles", 1) for x in d] or [1])
    e["rate"] = max([x.get("rate", 1) for x in d] or [1])
    seats = [x["reseat"] for x in d if x.get("reseat") is not None]
    e["reseat"] = seats[-1] if seats else None
    absolute = [s["abs"] for s in e["sources"] if "abs" in s]
    e["x_predicted"] = any(s.get("x_predicted", True) for s in e["sources"])
    built = [s["x_asbuilt"] for s in e["sources"] if "x_asbuilt" in s]
    if built:
        e["x_asbuilt"] = built[-1]
    else:
        e.pop("x_asbuilt", None)
    if absolute:      # the knob state the adapter reported after the latest cut; the sums above stay as provisional
        e["abs"] = absolute[-1]
    else:
        e.pop("abs", None)


def lock_facts(req, resp, asbuilt=None):
    """-> [(key, entry fields, source)] of every lag scope of the APPLIED / WIDENED results (REFUSED / ALREADY give none).
    req = the request the adapter was given (its construct says what delta_cycles counts: stages or reset stages)."""
    byid = {q["id"]: q for q in req["requests"]}
    out = []
    for r in resp["results"]:
        if r["status"] not in ("APPLIED", "WIDENED"):
            continue
        q = byid[r["id"]]
        names = [b["name"] for b in r["cut"]["bundles"]]
        for lag in r["lag"]:
            delta = {}
            if q["construct"] == "reset":
                delta["reset_stages"] = lag["delta_cycles"]
            elif q["construct"] == "stage":
                delta["stages"] = lag["delta_cycles"]
            elif q["construct"] == "reseat":
                delta["reseat"] = copy.deepcopy(q["ask"]["reseat"])
                if lag["delta_cycles"]:
                    delta["stages"] = lag["delta_cycles"]
            if lag["access_cycles"] > 1:
                delta["access_cycles"] = lag["access_cycles"]
            if lag["rate"] > 1:
                delta["rate"] = lag["rate"]
            kind = lag.get("x_scope_kind") or ("region" if q["construct"] == "reseat" else
                                               "core_word" if q["family"] == "MACRO" else
                                               "type" if lag["scope"] == req["type"] else "edge")
            match = [n for n in names if n and n in lag["scope"]]
            fields = {"scope": kind, "type": req["type"], "bundle": ",".join(match or names), "lag_scope": lag["scope"],
                      "dataflow": None, "generator": {"tool": r["generator"]["tool"], "args": list(r["generator"]["args"])}}
            src = {"request_key": request_key(req["type"], req["iter"], r["id"]), "iter": req["iter"],
                   "request_sha": request_sha(req), "delta": delta}
            if asbuilt:
                src.update(x_predicted=False, x_asbuilt=dict(asbuilt))
            elif leaf_internal(resp):
                src.update(x_predicted=False, x_leaf_internal=leaf_internal(resp))
            else:
                src["x_predicted"] = True
            state = lag.get("x_abs", r.get("x_abs"))
            if state is not None:
                if not isinstance(state, dict):
                    raise CutError(RESPONSE_SCHEMA, ["results[%s].x_abs: must be an object (absolute knob state after the cut)" % r["id"]])
                src["abs"] = copy.deepcopy(state)
                src["abs"].setdefault("tool_sha", "")
                src["abs"].setdefault("report_sha", req.get("x_source", {}).get("report_sha", ""))
            out.append(("%s|%s" % (req["type"], lag["scope"]), fields, src))
    return out


def merge_lock(lock, req, resp, asbuilt=None):
    """-> (new lock, changed).  Idempotent per request key (its earlier sources are replaced); stages / reset stages are the
    SUM over distinct request keys, access_cycles / rate the MAX, the last re-seat wins."""
    new = copy.deepcopy(lock)
    facts = lock_facts(req, resp, asbuilt)
    keys = {src["request_key"] for _k, _f, src in facts}
    touched = set()
    for k, e in new["entries"].items():
        n = len(e["sources"])
        e["sources"] = [s for s in e["sources"] if s["request_key"] not in keys]
        if len(e["sources"]) != n:
            touched.add(k)
    for k, fields, src in facts:
        e = new["entries"].get(k)
        if e is None:
            e = new["entries"][k] = dict(fields, sources=[])
        elif e.get("dataflow") is not None:
            fields = dict(fields, dataflow=e["dataflow"])      # the compiler's mapping is kept
        e.update(fields)
        mine = [s for s in e["sources"] if s["request_key"] == src["request_key"]]
        if mine:      # two lag items of one result share the scope
            for name, v in src["delta"].items():
                mine[0]["delta"][name] = v
            if "abs" in src:
                mine[0]["abs"] = src["abs"]
        else:
            e["sources"].append(src)
        touched.add(k)
    for k in touched:
        if new["entries"][k]["sources"]:
            _lock_totals(new["entries"][k])
        else:
            del new["entries"][k]
    errs = check_lock(new)
    if errs:
        raise CutError(LOCK_SCHEMA, errs)
    return new, canonical(new) != canonical(lock)


def lock_text(lock):
    """sorted keys, one entry per line"""
    one = lambda v: json.dumps(v, sort_keys=True, separators=(",", ":"), allow_nan=False)
    body = ",\n".join("  %s:%s" % (one(k), one(lock["entries"][k])) for k in sorted(lock["entries"]))
    head = ",".join("%s:%s" % (one(k), one(lock[k])) for k in sorted(lock) if k != "entries")
    return "{%s,\"entries\":{%s}}\n" % (head, "\n" + body + "\n " if body else "")


def load_lock(path, die):
    """missing file -> an empty lock of the die"""
    if not os.path.exists(path):
        return empty_lock(die)
    try:
        with open(path) as f:
            t = json.load(f)
    except (OSError, ValueError) as e:
        raise CutError(path, ["<file>: %s" % e])
    errs = check_lock(t)
    if not errs and t["die"] != die:
        errs = ["die: lock is for %s, expected %s" % (t["die"], die)]
    if errs:
        raise CutError(path, errs)
    return t


def _tool_shas(root, resp):
    """a result that reports absolute state without the generator's sha gets it from the tool file"""
    resp = copy.deepcopy(resp)
    for r in resp.get("results", []):
        states = [x["x_abs"] for x in [r] + list(r.get("lag", [])) if isinstance(x.get("x_abs"), dict)]
        tool = r.get("generator", {}).get("tool", "")
        path = tool if os.path.isabs(tool) else os.path.join(root, tool)
        if states and tool and os.path.isfile(path):
            with open(path, "rb") as f:
                sha = hashlib.sha256(f.read()).hexdigest()
            for st in states:
                st.setdefault("tool_sha", sha)
    return resp


def record_lock(root, req, resp, asbuilt=None):
    """THE call of an adapter after it wrote its response: merge the APPLIED / WIDENED facts into
    <root>/physical/die_plan/<die>/die_lock.json.  -> (path, changed); nothing is written when nothing changes.
    Optional: result (or lag item) key "x_abs": {...} = the ABSOLUTE knob state after the cut; stored as entry field
    "abs" with tool_sha (default: sha256 of generator.tool) and report_sha (default: request x_source.report_sha)."""
    import fcntl
    path = lock_path(root, req["die"])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd = os.open(os.path.dirname(path), os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        new, changed = merge_lock(load_lock(path, req["die"]), req, _tool_shas(root, resp), asbuilt)
        if changed:
            tmp = "%s.tmp.%d" % (path, os.getpid())
            with open(tmp, "w") as f:
                f.write(lock_text(new))
            os.replace(tmp, path)
    finally:
        os.close(fd)
    return path, changed


# ---------------------------------------------------------------- family registry
def load_families(path=FAMILIES_JSON):
    try:
        with open(path) as f:
            reg = json.load(f)
    except (OSError, ValueError) as e:
        raise CutError(path, ["<file>: %s" % e])
    errs = []
    if _obj(errs, "", reg, {"schema": "str", "families": "list"}):
        _schema(errs, reg, FAMILIES_SCHEMA)
        for i, f in enumerate(reg.get("families") if isinstance(reg.get("families"), list) else []):
            p = "families[%d]" % i
            if _obj(errs, p, f, {"type": "nstr", "die": "die", "family": "nstr", "adapter": "argv", "priority?": "int", "fallback?": "argv", "reseat?": "argv"}) and isinstance(f.get("type"), str):
                try:
                    re.compile(f["type"])
                except re.error as e:
                    errs.append("%s.type: bad regex: %s" % (p, e))
    if errs:
        raise CutError(path, errs)
    return reg


def lookup_family(die, type_id, path=FAMILIES_JSON):
    """-> the entry whose die matches and whose regex matches the WHOLE type id; highest priority wins; None if none.
    Two different families at the same priority = error (fix the regexes, do not rely on file order)."""
    hits = [f for f in load_families(path)["families"] if f["die"] == die and re.fullmatch(f["type"], type_id)]
    if not hits:
        return None
    top = max(f.get("priority", 0) for f in hits)
    hits = [f for f in hits if f.get("priority", 0) == top]
    if len({(f["family"], tuple(f["adapter"])) for f in hits}) > 1:
        raise CutError(path, ["families: %s %s matched by several adapters at priority %d: %s" % (die, type_id, top, ", ".join(f["family"] for f in hits))])
    return hits[0]


def main(argv):
    if len(argv) >= 2 and argv[0] == "validate":
        rc = 0
        for p in argv[1:]:
            try:
                with open(p) as f:
                    validate(json.load(f))
                print("OK %s" % p)
            except (OSError, ValueError) as e:
                print("BAD %s\n%s" % (p, e))
                rc = 1
        return rc
    if len(argv) == 3 and argv[0] == "lookup":
        print(json.dumps(lookup_family(argv[1], argv[2])))
        return 0
    print("usage: cutreq.py validate FILE... | lookup DIE TYPE", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
