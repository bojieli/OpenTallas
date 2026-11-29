#!/usr/bin/env python3
"""probe default_flip (FABLE-FLOW-0447 2.13/4.3, COORD 11-29; relaxed by COORD ruling 506f8ff, owner: no A/B requirement for tool defaults): a tool
default that changes between the reference and the candidate rt must cite that the tool's tests pass and that a smoke kit ran to CTS (or later) on one
unclosed type without a crash.  No A/B record is required any more.

A default = the fallback literal of an OT_* knob read by the flow tools: python os.environ.get / os.getenv / environ.get("OT_X", <literal>)
(ast, never imported) and shell ${OT_X:-literal} / ${OT_X-literal}, in tools/die_plan, tools/autopilot, physical/common_flow (*.py *.sh *.tcl).
A knob whose fallback literal(s) at the SAME file differ between the two trees is a DEFAULT-FLIP (a new or removed reading site is not).  It is covered by a
record in the CANDIDATE's tools/release/flips/*.json:
  {"id", "knob": "OT_X", "to": "<new default>" (optional), "owner",
   "tests": "<where the tool's tests passed: ot-push-main log / pytest line / hub post>",
   "smoke": {"die", "type": "<one unclosed type>", "stage": "cts" | "grt" | "route" | "signoff", "crash": false, "evidence": "<kit path or hub post>"}}
(legacy tools/release/ab/*.json A/B records still cover a flip, they are just no longer required).  Uncovered flips -> FAIL DEFAULT-FLIP; a knob that
only appears or disappears is not a flip (a new knob defaults to its own behaviour).

  --args {"ref": "<ref rt dir>"}
"""
import argparse
import ast
import json
import os
import re
import sys
import warnings
from pathlib import Path

warnings.simplefilter("ignore")

DIRS = ("tools/die_plan", "tools/autopilot", "physical/common_flow")
SH = re.compile(r"\$\{(OT_[A-Z0-9_]+)(?::-|-)([^}\s]*)\}")


def emit(status, detail, **data):
    print(json.dumps({"status": status, "detail": detail[:900], "data": data}, sort_keys=True))
    return 0


def _lit(n):
    if isinstance(n, ast.Constant) and isinstance(n.value, (str, int, float, bool)) or (isinstance(n, ast.Constant) and n.value is None):
        return str(n.value)
    return None


def py_defaults(src):
    out = []
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return out
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and len(n.args) >= 2 and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)):
            continue
        k = n.args[0].value
        if not k.startswith("OT_"):
            continue
        f = n.func
        name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
        base = f.value if isinstance(f, ast.Attribute) else None
        bname = (base.attr if isinstance(base, ast.Attribute) else base.id if isinstance(base, ast.Name) else "") if base is not None else ""
        if name == "getenv" or (name == "get" and bname in ("environ", "env")):
            v = _lit(n.args[1])
            if v is not None:
                out.append((k, v))
    return out


def defaults(rt):
    m = {}
    for d in DIRS:
        root = Path(rt) / d
        if not root.is_dir():
            continue
        for p in root.rglob("*"):
            if p.suffix not in (".py", ".sh", ".tcl") or not p.is_file() or p.is_symlink() or "test_" in p.name:
                continue
            try:
                s = p.read_text(errors="replace")
            except OSError:
                continue
            pairs = py_defaults(s) if p.suffix == ".py" else []
            pairs += SH.findall(s)
            rel = str(p.relative_to(rt))
            for k, v in pairs:
                m.setdefault((rel, k), set()).add(v)
    return m


def ab_records(rt):
    recs = []
    for f in sorted((Path(rt) / "tools/release/ab").glob("*.json")):
        try:
            r = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        ev = r.get("evidence")
        if isinstance(r, dict) and r.get("knob") and isinstance(ev, dict) and ev and all(isinstance(v, str) and v.strip() for v in ev.values()):
            recs.append(r)
    return recs


SMOKE_STAGES = ("cts", "grt", "route", "signoff")


def flip_records(rt):
    """records of tools/release/flips/*.json that carry passing-tests evidence and a crash-free smoke kit to CTS or later on one type"""
    recs = []
    for f in sorted((Path(rt) / "tools/release/flips").glob("*.json")):
        try:
            r = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        sm = r.get("smoke") if isinstance(r, dict) else None
        if (isinstance(r, dict) and r.get("knob") and isinstance(r.get("tests"), str) and r["tests"].strip()
                and isinstance(sm, dict) and str(sm.get("stage", "")).lower() in SMOKE_STAGES and sm.get("crash") is False
                and all(isinstance(sm.get(k), str) and sm[k].strip() for k in ("die", "type", "evidence"))):
            recs.append(dict(r, evidence={sm["die"]: f"{sm['type']} smoke to {sm['stage']}, no crash"}))
    return recs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rt", required=True)
    ap.add_argument("--work", default="")
    ap.add_argument("--args", default="{}")
    a = ap.parse_args()
    ref = json.loads(a.args).get("ref") or ""
    if not ref or not os.path.isdir(ref):
        return emit("PASS", "no reference tree: nothing to compare")
    if os.path.realpath(ref) == os.path.realpath(a.rt):
        return emit("PASS", "reference run")
    c, r = defaults(a.rt), defaults(ref)
    flips = {}
    for fk in sorted(set(c) & set(r)):
        if c[fk] != r[fk]:
            o, n = flips.setdefault(fk[1], (set(), set()))
            o.update(r[fk]); n.update(c[fk])
    flips = {k: (sorted(o), sorted(n)) for k, (o, n) in flips.items()}
    recs = flip_records(a.rt) + ab_records(a.rt)
    bad, ok = [], []
    for k, (old, new) in flips.items():
        rec = next((x for x in recs if x["knob"] == k and (not x.get("to") or str(x["to"]) in new)), None)
        (ok if rec else bad).append(f"{k} {'|'.join(old)}->{'|'.join(new)}" + (f" (record {rec.get('id')}: {', '.join(sorted(rec['evidence']))})" if rec else ""))
    if bad:
        return emit("FAIL", "FAIL DEFAULT-FLIP without a flip record (tools/release/flips/<id>.json {knob, to, tests, smoke{die, type, stage cts|grt|route|signoff, crash false, evidence}}): "
                    + "; ".join(bad), flips=bad, covered=ok, knobs=len({k for _, k in c}))
    return emit("PASS", (f"{len(ok)} default flip(s) cite a flip record: " + "; ".join(ok)) if ok else f"no default flips ({len({k for _, k in c})} OT_ knobs)",
                covered=ok, knobs=len({k for _, k in c}))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                                  # noqa: BLE001
        emit("FAIL", f"probe error: {type(e).__name__}: {e}")
        sys.exit(0)
