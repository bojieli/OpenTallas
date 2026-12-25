#!/usr/bin/env python3
"""probe default_flip (FABLE-FLOW-0447 2.13/4.3, COORD 11-29; relaxed by COORD ruling 506f8ff, owner: no A/B requirement for tool defaults): a tool
default that changes between the reference and the candidate rt must cite that the tool's tests pass and that a smoke kit ran to CTS (or later) on one
unclosed type without a crash.  No A/B record is required any more.

A default = the fallback literal of an OT_* knob read by the flow tools: python os.environ.get / os.getenv / environ.get("OT_X", <literal>)
(ast, never imported) and shell ${OT_X:-literal} / ${OT_X-literal}, in tools/die_plan, tools/autopilot, physical/common_flow (*.py *.sh *.tcl).
A file whose reads of OT_X had NO fallback argument (environ.get("OT_X"), getenv("OT_X"): unset) and now carry a non-empty literal
(env.get("OT_X", "1")), or the reverse, is a flip "" <-> literal (HEAD-HOLDFLIP-R1 11-29: the OT_HOLD_AFTER_TT default flip was invisible as a
"new site").  Only a file with bare reads alone on one side counts, so adding a bare read beside a literal one, or gaining "", is no flip.
getenv("OT_X", default="1") reads the keyword.
A knob whose fallback literal(s) at the SAME file differ between the two trees is a DEFAULT-FLIP (a new or removed reading site is not).  It is covered by a
record in the CANDIDATE's tools/release/flips/*.json:
  {"id", "knob": "OT_X", "to": "<new default>" (optional), "owner",
   "tests": "<where the tool's tests passed: ot-push-main log / pytest line / hub post>",
   "smoke": {"die", "type": "<one unclosed type>", "stage": "cts" | "grt" | "route" | "signoff", "crash": false, "evidence": "<kit path or hub post>"}}
(legacy tools/release/ab/*.json A/B records still cover a flip, they are just no longer required).  Uncovered flips -> FAIL DEFAULT-FLIP; a knob that
only appears or disappears is not a flip (a new knob defaults to its own behaviour).

TURNING A DEFAULT ON also needs the early-stage on/off comparison (TOOL-AB, OWNER 11-29; tools/release/tool_ab/tool_ab.py): "no measured
harm" on the suite types, post-place / CTS / GRT only.  It is not a routed-win A/B (ruling 506f8ff stands) and it gates only the default
change, never die plans or kits; switching a default OFF needs nothing here.  A turn-on is: an OT_* fallback literal going from off values
to an on value; a kit_wave <x>_default die default added, widened to a die, or changed from opt-in to on; a gen_phys *_DEFAULT env dict
entry; a rc_wire_cal.json die entry gaining "default": true; a new opt-out read (== / != "0" / "off") of a knob the reference never read.
A missing verdict is reported for the push that introduces the
turn-on (push_check judges a delta; ot-push-main no longer calls it, OWNER 12-04); the release probe only reports it (WARN), so it never holds back unrelated
fixes in a release.  It is covered by "tool_ab" in a flips/ or ab/ record of that knob (in the same push):
  "tool_ab": "tools/release/tool_ab/verdicts/<knob>-<MMDD>.json"  (status NO-HARM for this knob), or
  "tool_ab": {"exempt": "<why this knob does not change a physical result>"}

  --args {"ref": "<ref rt dir>"}
"""
import argparse
import ast
import json
import os
import re
import subprocess
import sys
import tempfile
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


BARE = "\0bare"          # a python read with no fallback argument (the knob unset)


def py_defaults(src):
    out = []
    try:
        tree = ast.parse(src)
    except (SyntaxError, ValueError):
        return out
    for n in ast.walk(tree):
        if not (isinstance(n, ast.Call) and n.args and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)):
            continue
        k = n.args[0].value
        if not k.startswith("OT_"):
            continue
        f = n.func
        name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
        base = f.value if isinstance(f, ast.Attribute) else None
        bname = (base.attr if isinstance(base, ast.Attribute) else base.id if isinstance(base, ast.Name) else "") if base is not None else ""
        if name == "getenv" or (name == "get" and bname in ("environ", "env")):
            kw = [x.value for x in n.keywords if x.arg == "default"]
            v = _lit(n.args[1]) if len(n.args) >= 2 else (_lit(kw[0]) if kw else (BARE if not n.keywords else None))
            if v is not None:
                out.append((k, v))
    return out


def defaults(rt):
    """-> ({(file, knob): {fallback literals}}, {(file, knob) read with no fallback})"""
    m, bare = {}, set()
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
                if v == BARE:
                    bare.add((rel, k))
                else:
                    m.setdefault((rel, k), set()).add(v)
    return m, bare


def injected(rt):
    """-> {(file, knob): {literals}} a python tool puts into an env itself (kit_wave die defaults: env["OT_X"] = "1",
    env.setdefault("OT_X", "1"), {"OT_X": "1"}) or reads with a module-constant fallback.  COVERAGE ONLY, never judged."""
    m = {}
    for d in ("tools/die_plan", "tools/autopilot"):
        for p in sorted((Path(rt) / d).rglob("*.py")):
            if p.is_symlink() or not p.is_file() or "test_" in p.name:
                continue
            try:
                tree = ast.parse(p.read_text(errors="replace"))
            except (OSError, SyntaxError, ValueError):
                continue
            const = {t.id: _lit(n.value) for n in tree.body if isinstance(n, ast.Assign) and _lit(n.value) is not None
                     for t in n.targets if isinstance(t, ast.Name)}
            val = lambda v: _lit(v) if _lit(v) is not None else (const.get(v.id) if isinstance(v, ast.Name) else None)
            pairs = []
            for n in ast.walk(tree):
                if isinstance(n, ast.Assign):
                    pairs += [(t.slice, n.value) for t in n.targets if isinstance(t, ast.Subscript)]
                elif isinstance(n, ast.Dict):
                    pairs += list(zip(n.keys, n.values))
                elif isinstance(n, ast.Call) and len(n.args) == 2 and isinstance(n.func, ast.Attribute):
                    if n.func.attr == "setdefault" or (n.func.attr in ("get", "getenv") and isinstance(n.args[1], ast.Name)):
                        pairs.append((n.args[0], n.args[1]))
            for k, v in pairs:
                if isinstance(k, ast.Constant) and isinstance(k.value, str) and k.value.startswith("OT_") and val(v) is not None:
                    m.setdefault((str(p.relative_to(rt)), k.value), set()).add(val(v))
    return m


def unjudged(ref, rt):
    """injected / constant defaults that differ: ['OT_X a->b (file)'].  A report of what the judge does not cover."""
    r, c = injected(ref), injected(rt)
    return [f"{k} {'|'.join(sorted(r.get((f, k), ()))) or '(none)'}->{'|'.join(sorted(c[(f, k)]))} ({f})"
            for f, k in sorted(c) if c[(f, k)] != r.get((f, k))]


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


OFF_VALUES = {"", "0", "off", "false", "no", "none", "unsited", "report", "None", "False"}


def _tree(p):
    try:
        return ast.parse(Path(p).read_text(errors="replace"))
    except (OSError, SyntaxError, ValueError):
        return None


def die_defaults(rt):
    """-> {(knob, die)} on by default through a kit_wave `def <x>_default(cfg, die, item)` function (opt-in ones, `is not True`, excluded)"""
    tree = _tree(Path(rt) / "tools/autopilot/kit_wave.py")
    if tree is None:
        return set()
    const = {}
    for n in tree.body:
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name):
            v = n.value
            if isinstance(v, ast.Constant):
                const[n.targets[0].id] = v.value
            elif isinstance(v, (ast.Tuple, ast.List)):
                const[n.targets[0].id] = [e.value for e in v.elts if isinstance(e, ast.Constant)]
            elif isinstance(v, ast.Name) and v.id in const:
                const[n.targets[0].id] = const[v.id]
    out = set()
    for f in tree.body:
        if not (isinstance(f, ast.FunctionDef) and f.name.endswith("_default")):
            continue
        nodes = list(ast.walk(f))
        if any(isinstance(n, ast.Compare) and isinstance(n.ops[0], ast.IsNot) and isinstance(n.comparators[0], ast.Constant)
               and n.comparators[0].value is True for n in nodes):
            continue                                            # opt-in: off by default
        dies = [d for n in nodes if isinstance(n, ast.Name) and n.id.endswith("_DIES") for d in const.get(n.id, [])]
        for n in nodes:
            if not isinstance(n, ast.Dict):
                continue
            for k, v in zip(n.keys, n.values):
                val = v.value if isinstance(v, ast.Constant) else const.get(v.id) if isinstance(v, ast.Name) else None
                if isinstance(k, ast.Constant) and str(k.value).startswith("OT_") and val is not None and str(val) not in OFF_VALUES:
                    out.update((k.value, d) for d in (dies or ["*"]))
    return out


def dict_defaults(rt):
    """-> {knob} of gen_phys module-level *_DEFAULT env dicts: the first OT_ key is the switch (the rest are its settings)"""
    tree = _tree(Path(rt) / "tools/die_plan/gen_phys.py")
    out = set()
    for n in (tree.body if tree else []):
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Dict) and any(isinstance(t, ast.Name) and t.id.endswith("_DEFAULT") for t in n.targets):
            for k, v in zip(n.value.keys, n.value.values):
                if isinstance(k, ast.Constant) and str(k.value).startswith("OT_"):
                    if isinstance(v, ast.Constant) and str(v.value) not in OFF_VALUES:
                        out.add(k.value)
                    break
    return out


def rc_cal_defaults(rt):
    try:
        d = json.loads((Path(rt) / "tools/die_plan/rc_wire_cal.json").read_text())["dies"]
        return {k for k, v in d.items() if isinstance(v, dict) and v.get("default") is True}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return set()


OPTOUT_LIT = re.compile(r"""[=!]=\s*["'](0|off)["']""")


def _read_knob(node):
    """the OT_ knob an expression reads (env.get / getenv / environ[...] inside it), else None"""
    for c in ast.walk(node):
        if isinstance(c, ast.Call) and c.args and isinstance(c.args[0], ast.Constant) and str(c.args[0].value).startswith("OT_"):
            return c.args[0].value
    return None


def optout_reads(tree):
    """-> {knob} compared == / != with "0" / "off", directly or through a name assigned from the read in the same function.  Opt-in reads
    are not opt-outs: a name whose bare value is also a truth test (`if bound:`, `bound and ...`, `not name`) is off when unset
    (OT_TOOLPLACE_BOUND_UM: `bound = "" if bound == "0" else bound` ... `if bound and ...`)."""
    out = set()
    for scope in [tree] + [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]:
        names = {}
        for n in ast.walk(scope):
            if isinstance(n, ast.Assign) and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name) and _read_knob(n.value):
                names[n.targets[0].id] = _read_knob(n.value)
        truthy = set()
        for n in ast.walk(scope):
            tests = [n.test] if isinstance(n, (ast.If, ast.IfExp, ast.While)) else n.values if isinstance(n, ast.BoolOp) else \
                [n.operand] if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not) else n.ifs if isinstance(n, ast.comprehension) else []
            truthy.update(t.id for t in tests if isinstance(t, ast.Name))
        for n in ast.walk(scope):
            if not (isinstance(n, ast.Compare) and isinstance(n.ops[0], (ast.Eq, ast.NotEq))
                    and isinstance(n.comparators[0], ast.Constant) and n.comparators[0].value in ("0", "off")):
                continue
            k = _read_knob(n.left)
            if not k and scope is not tree:
                k = next((names[c.id] for c in ast.walk(n.left) if isinstance(c, ast.Name) and c.id in names and c.id not in truthy), None)
            if k:
                out.add(k)
    return out


def knob_reads(rt):
    """-> {knob} the judged dirs read with an opt-out test (on unless set to 0 / off)"""
    optout = set()
    for d in DIRS:
        root = Path(rt) / d
        for p in (root.rglob("*.py") if root.is_dir() else []):
            # kit_wave: infrastructure switches; its die defaults are judged by die_defaults
            if not p.is_file() or p.is_symlink() or "test_" in p.name or p.name == "kit_wave.py":
                continue
            try:
                src = p.read_text(errors="replace")
            except OSError:
                continue
            if "OT_" not in src or not OPTOUT_LIT.search(src):       # prefilter: 4000 files in the 300 s probe budget
                continue
            tree = _tree(p)
            if tree:
                optout |= optout_reads(tree)
    return optout


def turned_on(ref, rt, flips):
    """-> {knob: why} of the defaults the candidate turns on (see the module doc)"""
    out = {}
    for k, (old, new) in flips.items():
        if set(old) <= OFF_VALUES and set(new) - OFF_VALUES:
            out[k] = f"literal {'|'.join(old) or '(unset)'}->{'|'.join(new)}"
    for k, die in sorted(die_defaults(rt) - die_defaults(ref)):
        out.setdefault(k, f"kit_wave die default for {die}")
    for k in sorted(dict_defaults(rt) - dict_defaults(ref)):
        out.setdefault(k, "gen_phys *_DEFAULT env dict")
    for die in sorted(rc_cal_defaults(rt) - rc_cal_defaults(ref)):
        out.setdefault("OT_RC_WIRE_CAL", f"rc_wire_cal.json default for {die}")
    for k in sorted(knob_reads(rt) - knob_reads(ref)):
        out.setdefault(k, "new opt-out read (on unless set to 0 / off)")
    return out


def tool_ab_cover(rt, knob):
    """-> '' text of the cover of a turned-on knob, or None"""
    for d in ("flips", "ab"):
        for f in sorted((Path(rt) / "tools/release" / d).glob("*.json")):
            try:
                r = json.loads(f.read_text())
                if (str(r.get("knob", "")).split() or [""])[0] != knob:
                    continue
                t = r.get("tool_ab")
                if isinstance(t, dict) and str(t.get("exempt") or "").strip():
                    return f"{f.stem}: exempt ({str(t['exempt'])[:80]})"
                if isinstance(t, str) and t.startswith("tools/release/tool_ab/verdicts/") and ".." not in t:
                    v = json.loads((Path(rt) / t).read_text())
                    if v.get("knob") == knob and v.get("status") == "NO-HARM":
                        return f"{f.stem}: {Path(t).name} NO-HARM"
            except (OSError, ValueError, AttributeError):
                continue
    return None


def flips_of(ref, rt):
    """-> ({knob: (old literals, new literals)} between the two trees, the candidate's {(file, knob): literals})"""
    (c, cb), (r, rb) = defaults(rt), defaults(ref)
    flips = {}
    for fk in sorted(set(c) & set(r)):
        if c[fk] != r[fk]:
            o, n = flips.setdefault(fk[1], (set(), set()))
            o.update(r[fk]); n.update(c[fk])
    for fk in sorted((rb - set(r)) & set(c)):          # bare-only reads -> a non-empty literal default
        if c[fk] - {""}:
            o, n = flips.setdefault(fk[1], (set(), set()))
            o.add(""); n.update(c[fk])
    for fk in sorted((cb - set(c)) & set(r)):          # a non-empty literal default -> bare-only reads
        if r[fk] - {""}:
            o, n = flips.setdefault(fk[1], (set(), set()))
            o.update(r[fk]); n.add("")
    return {k: (sorted(o), sorted(n)) for k, (o, n) in flips.items()}, c


def push_check(repo, base, head):
    """-> [unmeasured turn-ons that base..head of the git repo introduces] (ot-push-main).  Only the pushed delta is judged, so a missing
    verdict refuses the push that introduces it and never another lane's fix.  Reads git objects: works in a sparse lane clone."""
    def git(*a):
        return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, timeout=600)

    def judged(p):
        return p.startswith(tuple(d + "/" for d in DIRS)) and p.endswith((".py", ".sh", ".tcl", "rc_wire_cal.json"))

    def lines(*a):
        return git(*a).stdout.decode(errors="replace").split("\n")

    changed = [p for p in lines("diff", "--name-only", "--no-renames", base, head) if p and judged(p)]
    if not changed:
        return []
    with tempfile.TemporaryDirectory() as tmp:
        trees = {base: Path(tmp) / "ref", head: Path(tmp) / "cand"}

        def put(rev, path, to):
            r = git("cat-file", "blob", f"{rev}:{path}")
            if r.returncode == 0:
                (to / path).parent.mkdir(parents=True, exist_ok=True)
                (to / path).write_bytes(r.stdout)

        for rev, to in trees.items():
            to.mkdir()
            for p in changed:
                put(rev, p, to)
        ref, cand = trees[base], trees[head]
        # a knob newly read in a changed file may already be read in an unchanged one: bring those files into both trees
        for k in sorted(knob_reads(cand) - knob_reads(ref)):
            for ln in lines("grep", "-l", "-F", k, base, "--", *DIRS):
                p = ln.partition(":")[2]
                if p and p not in changed and judged(p):
                    put(base, p, ref)
                    put(head, p, cand)
        for p in lines("ls-tree", "-r", "--name-only", head, "--", "tools/release/flips", "tools/release/ab", "tools/release/tool_ab/verdicts"):
            if p.endswith(".json"):
                put(head, p, cand)
        flips, _ = flips_of(ref, cand)
        return [f"{k} ({why})" for k, why in sorted(turned_on(ref, cand, flips).items()) if not tool_ab_cover(cand, k)]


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
    flips, c = flips_of(ref, a.rt)
    recs = flip_records(a.rt) + ab_records(a.rt)
    try:                                    # coverage record only: never changes the status
        cov = unjudged(ref, a.rt)
    except Exception as e:                  # noqa: BLE001
        cov = [f"coverage scan failed: {type(e).__name__}"]
    bad, ok = [], []
    for k, (old, new) in flips.items():
        rec = next((x for x in recs if x["knob"] == k and (not x.get("to") or str(x["to"]) in new)), None)
        (ok if rec else bad).append(f"{k} {'|'.join(old)}->{'|'.join(new)}" + (f" (record {rec.get('id')}: {', '.join(sorted(rec['evidence']))})" if rec else ""))
    try:
        on = turned_on(ref, a.rt, flips)
    except Exception as e:                  # noqa: BLE001
        return emit("FAIL", f"probe error in the turn-on scan: {type(e).__name__}: {e}")
    unmeasured = []
    for k, why in sorted(on.items()):
        got = tool_ab_cover(a.rt, k)
        if got:
            ok.append(f"{k} turn-on measured ({got})")
        else:
            unmeasured.append(f"{k} ({why})")
    # report only here: a release is one tree, and a FAIL would hold back every unrelated fix in it.  The refusal is at push (push_check).
    warn = f"; WARN UNMEASURED TURN-ON (report only; ot-push-main refuses the push that introduces one): {'; '.join(unmeasured)}" if unmeasured else ""
    if bad:
        return emit("FAIL", "FAIL DEFAULT-FLIP without a flip record (tools/release/flips/<id>.json {knob, to, tests, smoke{die, type, stage cts|grt|route|signoff, crash false, evidence}}): "
                    + "; ".join(bad) + warn, flips=bad, turned_on=unmeasured, covered=ok, unjudged=cov, knobs=len({k for _, k in c}))
    note = f"; {len(cov)} env-injected / constant default change(s) not judged (data.unjudged): {'; '.join(cov[:3])}" if cov else ""
    return emit("PASS", ((f"{len(ok)} default flip(s) cite a flip record: " + "; ".join(ok)) if ok else f"no default flips ({len({k for _, k in c})} OT_ knobs)") + warn + note,
                turned_on=unmeasured, covered=ok, unjudged=cov, knobs=len({k for _, k in c}))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:                                  # noqa: BLE001
        emit("FAIL", f"probe error: {type(e).__name__}: {e}")
        sys.exit(0)
