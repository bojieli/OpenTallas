#!/usr/bin/env python3
"""equivalence.py (AUTOLOOP; STRATEGY DECISION-4, owner 12-03 "first add the registers, fix logic equivalence later";
DIECOMP INPUT-SCHEMA v1.7): the equivalence state of a build, and its EQUIVALENCE_PENDING.json marker.  Exactness never
blocks a build here; exact_check's own verdicts and ratings are copied verbatim and never improved.

  PASS     only when exact_check said PASS
  DEFECT   only a real failure: exact_check FAIL with positive evidence that the build is logically wrong
  PENDING  everything unproven: not run / running / CHECK-BLIND / UNOBSERVED / PREDICTED-LAG / NO-CONSUMER / a FAIL whose
           every error says a proof could not be made (the rating stays FAIL)"""
import re

MARKER = "EQUIVALENCE_PENDING.json"
LANE = "AUTOLOOP"
# an error of this kind says "not proven", not "wrong"
UNPROVEN = re.compile(r"(?:^|: )(?:NO-[A-Z]|no [a-z]|ERROR[: ]|PREPARE-FAILED|FAMILY-COMPLETE-FAILED|NOTHING-APPLIED|PARTIAL:|"
                      r"[A-Za-z0-9_.-]+: ERROR\b)", re.I)


def judge(doc):
    """exact.json -> dict(state, rating, reason, unobserved)"""
    rating = str(doc.get("verdict", "") or "NOT-RUN")
    unobserved = list(doc.get("unobserved") or [])
    out = dict(rating=rating, unobserved=unobserved, reason="")
    if rating == "PASS":
        return dict(out, state="PASS")
    errors = [str(e) for e in doc.get("errors") or []]
    for name, layer in (doc.get("layers") or {}).items():
        if layer.get("verdict") == "FAIL":
            errors += ["%s: %s" % (name, e) for e in (layer.get("errors") or ["FAIL"])]
    real = [e for e in errors if not UNPROVEN.search(e)]
    if rating == "FAIL" and (real or not errors):
        return dict(out, state="DEFECT", reason=("FAIL " + (real[0] if real else "(no error text)"))[:300])
    mode = ((doc.get("layers") or {}).get("asbuilt") or {}).get("mode", "")
    why = "PREDICTED-LAG" if mode == "predicted" else (errors[0] if errors else ("UNOBSERVED %d cell(s)" % len(unobserved) if unobserved else rating))
    return dict(out, state="PENDING", reason=why[:300])


def _applied(resp):
    return [r for r in resp.get("results", []) if r.get("status") in ("APPLIED", "WIDENED")]


def changes(sent, resp):
    """the cycle / constraint changes of one applied response -> the marker's changes[] (empty = no marker)"""
    byid = {q["id"]: q for q in sent.get("requests", [])}
    out = []
    for r in _applied(resp):
        q = byid.get(r["id"], {})
        action = r.get("x_action") or ""
        construct = q.get("construct", "")
        for lag in r.get("lag") or [{}]:
            where = lag.get("scope") or q.get("bundle", {}).get("name", r["id"])
            delta, rate, access = lag.get("delta_cycles", 0), lag.get("rate", 1), lag.get("access_cycles", 1)
            if action == "mcp" or (not action and (construct in ("multicycle", "rate") or rate > 1 or access > 1)):
                c = max(access, rate, (q.get("ask", {}).get("access_cycles") or q.get("ask", {}).get("rate") or r.get("x_cycles") or 1))
                st = r.get("x_stability") or {}
                out.append(dict(kind="multicycle", where=where, cycles=c, sdc=dict(setup=c, hold=c - 1, from_lag_entry=where),
                                stability=dict(statement=st.get("statement") or "address/enable held %d cycles" % c,
                                               proven=bool(st.get("proven", False)), evidence=st.get("evidence", ""))))
            elif action == "reseat" or construct == "reseat":
                out.append(dict(kind="replace", where=where, cycles=delta))
            elif delta:
                out.append(dict(kind="stage", where=where, cycles=delta))
    seen, uniq = set(), []
    for c in out:
        k = (c["kind"], c["where"], c["cycles"])
        if k not in seen:
            seen.add(k)
            uniq.append(c)
    return uniq


def missing_consumers(sent, resp):
    byid = {q["id"]: q for q in sent.get("requests", [])}
    out = []
    for r in resp.get("results", []):
        name = byid.get(r.get("id"), {}).get("bundle", {}).get("name", r.get("id"))
        if r.get("status") == "REFUSED" and str(r.get("reason", "")).startswith("NO-CONSUMER"):
            out.append("%s: %s" % (name, str(r["reason"])[:200]))
        x = r.get("x_equivalence")
        if x:
            items = (x.get("missing_consumers") or [x.get("reason", "")]) if isinstance(x, dict) else [x]
            out += ["%s: %s" % (name, str(i)[:200]) for i in items if i]
    return out


def overall(entries):
    """entries: {iteration: {state, reason, changes}} -> (state, reason) of everything built so far"""
    built = [e for e in entries.values() if e.get("changes") or e.get("state") == "DEFECT"]
    for e in built:
        if e.get("state") == "DEFECT":
            return "DEFECT", e.get("reason", "")
    if not built:
        return "NONE", ""
    if all(e.get("state") == "PASS" for e in built):
        return "PASS", ""
    return "PENDING", next((e.get("reason", "") for e in built if e.get("state") != "PASS"), "")


def text(state, reason):
    return "DEFECT:" + reason if state == "DEFECT" else state


def marker(die, type_id, entries, upto):
    """the marker of the kit built with the changes of iterations <= upto; None when nothing changes cycles / constraints"""
    use = {k: e for k, e in entries.items() if int(k) <= upto}
    ch = [dict(c) for k in sorted(use, key=int) for c in use[k].get("changes", [])]
    if not ch:
        return None
    state, reason = overall(use)
    last = use[max(use, key=int)]
    return {"equivalence": state, "changes": ch,
            "lag_consumers_missing": [m for k in sorted(use, key=int) for m in use[k].get("missing", [])],
            "plan_sha": last.get("plan_sha", ""), "lane": LANE, "die": die, "type": type_id, "iter": upto, "reason": reason,
            "exact_rating": {k: e.get("rating", "NOT-RUN") for k, e in use.items()},
            "unobserved": [u for k in sorted(use, key=int) for u in use[k].get("unobserved", [])][:200]}
