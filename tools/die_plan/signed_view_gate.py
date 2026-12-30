#!/usr/bin/env python3
"""VIEWSHA (COORD 12-30: signed views are the truth): every core view a plan row names must be the signed view, by sha.

Before this class only gen_phys compared views (core_view_sha, and only with $OT_SIGNED_VIEW_SHA set), so a release could name old lef / lib
files and still pass PRE (S81 non-faulty leaf cut: 21 stale entries).

Rows: partition_types.*.hard_cores[], contents[] rows with a lef, contents[].physical_parts[].
Signed table (one file, {module: {".lef": sha256, "_tt.lib": sha256, "_ff.lib": sha256}}): --signed-views, else $OT_SIGNED_VIEW_SHA,
else the one signed_view_sha*.json under <tree>/physical/die_plan/<die>/.  Beside the module entries (the SIGNED views) the table may hold:
  "revoked_views" {module: {sha: reason}}   a view that must not be built on, signed or not: FAIL VIEWSHA-REVOKED in every mode
  "stage1_views"  {module: {".lef", "_tt.lib", "class", "provenance", "owed"}}   accepted only in a declared stage-1 check
                  (--stage1-views or $OT_STAGE1_VIEWS=1); on the default (signature) path the same view is FAIL VIEWSHA-STAGE1-REFUSED
  "macro_views"   {module: {".lef", "_tt.lib", "class", "provenance"}}   views pinned by sha that are NOT signed (SRAM, PMA ...), read
                  only for a kind the module has no signed entry for; counted apart in the LIST line, never called signed
A section value is one sha or a list (one module name can have several views). An entry without its records is ignored.
There is no baseline and no exception list:
  FAIL VIEWSHA-NOSIGNED  no signed table, unreadable, empty or ambiguous: nothing can be judged
  FAIL VIEWSHA-STALE     the file has another sha than the signed one (the row's own lef_sha256 / lib_sha256 never replaces the table)
  FAIL VIEWSHA-PIN       the row's lef_sha256 / lib_sha256 is not the signed sha
  FAIL VIEWSHA-UNSIGNED  a view the row names (lef or lib), or an entry of the table, that this checker cannot match: no module entry, no key
                         of that kind, not a sha256, or a key this checker does not know
  FAIL VIEWSHA-MISSING   the file of a signed view does not exist / cannot be read
  FAIL VIEWSHA-NOVIEW    the table signs a view the row does not name
  WARN VIEWSHA-FF-UNSIGNED  the FF library beside the row's _tt.lib (the kit reads it; the row does not name it) has no "_ff.lib" entry.
                         With an "_ff.lib" entry it is compared like any other view.
Which dies: a die with a signed table is judged and fails closed (S81 always).  A die with none anywhere is not judged and says so
(WARN VIEWSHA-NOT-CHECKED, printed even with --quiet and kept in the PRE record).  Revocations are read from the table in use AND from
every table committed in the tree and beside this tool, so an old copy named by $OT_SIGNED_VIEW_SHA cannot bring a revoked view back.
Reads only; writes nothing into the tree."""
import argparse
import hashlib
import json
import os
import re
import sys
from pathlib import Path

KINDS = (".lef", "_tt.lib", "_ff.lib")
SECTIONS = ("_note", "revoked_views", "stage1_views", "macro_views", "signed_provenance")
REQUIRED_DIES = ("s81",)        # these have a signed table: none found is a FAIL, never NOT CHECKED
TOOL_ROOT = Path(__file__).resolve().parents[2]
_HEX = re.compile(r"[0-9a-f]{64}\Z")


def file_sha(path, cache):
    k = str(path)
    if k not in cache:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        cache[k] = h.hexdigest()
    return cache[k]


def rows(plan):
    """(type, row) of every plan row that carries a core view"""
    for tn, t in sorted((plan.get("partition_types") or {}).items()):
        for c in t.get("hard_cores") or []:
            yield tn, c
        for c in t.get("contents") or []:
            if c.get("lef") or c.get("lib"):
                yield tn, c
            for q in c.get("physical_parts") or []:
                yield tn, dict(q, module=q.get("module") or q.get("physical_master"))


def die_tables(root, die="*"):
    """signed view tables committed under <root>/physical/die_plan/<die>/"""
    return sorted((Path(root) / "physical" / "die_plan").glob(f"{die}/**/signed_view_sha*.json"))


def revocations(*roots, tables=()):
    """{module: {sha: reason}} of every committed table under the roots and of the given table objects.  A committed table that cannot
    be read is a ValueError."""
    out, objs = {}, list(tables)
    for r in dict.fromkeys(Path(x).resolve() for x in roots if x):
        for p in die_tables(r):
            objs.append(json.loads(p.read_text()))
    for t in objs:
        for m, shas in (t.get("revoked_views") or {}).items():
            out.setdefault(m, {}).update(shas)
    return out


def die_names(plan, plan_path):
    """the die of the plan's path (physical/die_plan/<die>/) and of its "die" key; either may be missing"""
    import die_name
    out = [die_name.path_die(plan_path)]
    try:
        out.append(die_name.key_die(plan))
    except ValueError:
        pass
    return [d for d in dict.fromkeys(out) if d]


def find_table(tree, plan, plan_path, signed=None, env=None):
    """-> (path or None, verdict when None: "FAIL ..." or "WARN ... NOT CHECKED").  A named table is used as named; else the die's one
    table in the tree, else the one committed beside this tool."""
    env = os.environ if env is None else env
    p = signed or env.get("OT_SIGNED_VIEW_SHA")
    if p:
        return Path(p), None
    dies = die_names(plan, plan_path)
    if not dies:
        return None, "FAIL VIEWSHA-NOSIGNED no --signed-views, no $OT_SIGNED_VIEW_SHA, and the plan's die is unknown"
    for root in (tree, TOOL_ROOT):
        for die in dies if root else ():
            hits = die_tables(root, die)
            if len(hits) == 1:
                return hits[0], None
            if hits:
                return None, f"FAIL VIEWSHA-NOSIGNED {len(hits)} signed_view_sha*.json under {root}/physical/die_plan/{die} (want exactly 1)"
    if set(dies) & set(REQUIRED_DIES):
        return None, f"FAIL VIEWSHA-NOSIGNED die {dies[0]} has a signed view table and none was found under {tree} or {TOOL_ROOT}"
    return None, (f"WARN VIEWSHA-NOT-CHECKED die {'/'.join(dies)}: no signed view table for this die; its core views were NOT CHECKED "
                  "against signed views (revoked shas are still refused)")


def pinned(entry, kind, need):
    """the shas a section entry pins for kind; empty when the entry is absent or lacks one of its required records"""
    if not isinstance(entry, dict) or not all(isinstance(entry.get(k), str) and entry[k].strip() for k in need):
        return ()
    v = entry.get(kind)
    return tuple(x for x in (v if isinstance(v, list) else [v]) if isinstance(x, str) and _HEX.match(x))


def view_set(entry, got):
    """A signed entry is one view set {kind: sha}, or a list of sets when one module name has several signed variants.  A row is judged
    against ONE set, the one most of its files match (ties: the first): views of two variants never pass together."""
    if isinstance(entry, list):
        sets = [e for e in entry if isinstance(e, dict)]
        if not sets or len(sets) != len(entry):
            return {}
        return max(sets, key=lambda e: sum(e.get(k) == h for k, h in got.items()))
    return entry if isinstance(entry, dict) else {}


def stage1_declared(flag=False, env=None):
    """-> True when the caller declares a stage-1 check (--stage1-views or $OT_STAGE1_VIEWS=1); never when $OT_STAGE names another stage"""
    env = os.environ if env is None else env
    return bool(flag or env.get("OT_STAGE1_VIEWS") == "1") and env.get("OT_STAGE", "1") in ("", "1")


def _not_checked(plan, tree, scope, why):
    """a die with no signed table: say so, and still refuse revoked views"""
    import cores as CR
    base, cache, bad = Path(tree).absolute() if tree else None, {}, {}
    try:
        revoked = revocations(tree, TOOL_ROOT)
    except (OSError, ValueError, AttributeError) as e:
        return [why, f"FAIL VIEWSHA-NOSIGNED a committed table is unreadable: {type(e).__name__}: {str(e)[:160]}"]
    for tn, c in rows(plan):
        rv = revoked.get(c.get("module"))
        if not rv or (scope is not None and tn not in scope):
            continue
        for key in ("lef", "lib"):
            if not c.get(key):
                continue
            try:
                got = file_sha(CR.resolve(c[key], base), cache)
            except OSError as e:
                bad.setdefault(f"VIEWSHA-MISSING {key} of revocable core module {c['module']}: {c[key]}: {type(e).__name__}", set()).add(tn)
                continue
            if got in rv:
                bad.setdefault(f"VIEWSHA-REVOKED {key} of core module {c['module']}: {c[key]} sha {got[:12]} is REVOKED: {rv[got]}", set()).add(tn)
    return [why] + [f"FAIL {m} ({len(t)} type(s): {', '.join(sorted(t)[:8])})" for m, t in sorted(bad.items())]


def findings(plan, tree, plan_path=None, signed=None, scope=None, env=None, stage1=False):
    stage1 = stage1_declared(stage1, env)
    if not any(c.get("lef") or c.get("lib") or c.get("module") for tn, c in rows(plan) if scope is None or tn in scope):
        return ["LIST VIEWSHA no core view row in scope"]
    path, why = find_table(tree, plan, plan_path, signed, env)
    if path is None:
        return [why] if why.startswith("FAIL ") else _not_checked(plan, tree, scope, why)
    try:
        raw = path.read_bytes()
        table = json.loads(raw)
        sect = {k: table.get(k) or {} for k in SECTIONS[1:]}
        if not all(isinstance(v, dict) for v in sect.values()):
            raise ValueError(f"{', '.join(SECTIONS[1:])} must be objects")
        table = {m: e for m, e in table.items() if m not in SECTIONS}
        sect["revoked_views"] = revocations(tree, TOOL_ROOT, tables=[sect])
    except (OSError, ValueError, AttributeError) as e:
        return [f"FAIL VIEWSHA-NOSIGNED signed table {path} unreadable: {type(e).__name__}: {str(e)[:160]}"]
    if not table:
        return [f"FAIL VIEWSHA-NOSIGNED signed table {path} signs no module"]
    import cores as CR
    base = Path(tree).absolute() if tree else None
    cache, bad, warn, n = {}, {}, {}, 0     # message -> {type}
    other = {}                              # class of an accepted view that is not signed -> comparisons

    def hit(store, msg, tn):
        store.setdefault(msg, set()).add(tn)

    for tn, c in rows(plan):
        if scope is not None and tn not in scope:
            continue
        m = c.get("module") or c.get("inst") or "?"
        views = {}
        if c.get("lef"):
            views[".lef"] = c["lef"]
        lib = c.get("lib")
        if lib:
            views["_tt.lib"] = lib
        if not views:
            hit(bad, f"VIEWSHA-NOVIEW core module {m}: the row names no lef and no lib", tn)
        probe = dict(views)
        ff = str(lib or "")[:-len("_tt.lib")] + "_ff.lib"
        if str(lib or "").endswith("_tt.lib") and CR.resolve(ff, base).is_file():
            probe["_ff.lib"] = ff
        got_sha = {}
        for k, p in probe.items():
            try:
                got_sha[k] = file_sha(CR.resolve(p, base), cache)
            except OSError:
                pass                    # reported below as VIEWSHA-MISSING
        ent = view_set(table.get(m), got_sha)
        for k in sorted(set(ent) - set(KINDS)):
            hit(bad, f"VIEWSHA-UNSIGNED core module {m}: signed table key {k!r} is a view this checker cannot compare", tn)
        if lib and str(lib).endswith("_tt.lib"):
            ff = str(lib)[:-len("_tt.lib")] + "_ff.lib"
            if "_ff.lib" in ent:
                views["_ff.lib"] = ff
            elif CR.resolve(ff, base).is_file():
                hit(warn, f"VIEWSHA-FF-UNSIGNED core module {m}: {ff} is beside the signed-view slot but the table has no _ff.lib entry", tn)
        for k in KINDS:
            want = ent.get(k)
            if k not in views:
                if k in ent:
                    hit(bad, f"VIEWSHA-NOVIEW core module {m}: the table signs {k} but the row names no such view", tn)
                continue
            p = views[k]
            signed_ok = isinstance(want, str) and _HEX.match(want)
            s1 = pinned(sect["stage1_views"].get(m), k, ("class", "provenance", "owed"))
            mv = () if k in ent else pinned(sect["macro_views"].get(m), k, ("class", "provenance"))
            cls = sect["macro_views"][m]["class"] if mv else None
            pin = c.get({".lef": "lef_sha256", "_tt.lib": "lib_sha256"}.get(k, ""))
            try:
                got = file_sha(CR.resolve(p, base), cache)
            except OSError as e:
                hit(bad, f"VIEWSHA-MISSING {k} of core module {m}: {p}: {type(e).__name__}", tn)
                continue
            n += 1
            why = (sect["revoked_views"].get(m) or {}).get(got)
            if why:
                hit(bad, f"VIEWSHA-REVOKED {k} of core module {m}: {p} sha {got[:12]} is REVOKED: {why}", tn)
                continue
            if pin and pin != got:
                hit(bad, f"VIEWSHA-PIN {k} of core module {m}: row pins sha {str(pin)[:12]} but {p} is {got[:12]}", tn)
            if signed_ok and got == want:
                continue
            if got in s1:
                e1 = sect["stage1_views"][m]
                if stage1:
                    other["stage-1"] = other.get("stage-1", 0) + 1
                    hit(warn, f"VIEWSHA-STAGE1 {k} of core module {m}: {p} sha {got[:12]} accepted for stage 1 only, NOT signed; "
                              f"owed: {e1['owed']}", tn)
                else:
                    hit(bad, f"VIEWSHA-STAGE1-REFUSED {k} of core module {m}: {p} sha {got[:12]} is a stage-1 view, not a signed one "
                             f"(owed: {e1['owed']}); refused on a signature path (stage-1 checks declare --stage1-views)", tn)
            elif signed_ok:
                hit(bad, f"VIEWSHA-STALE {k} of core module {m}: {p} sha {got[:12]} != signed {want[:12]}", tn)
            elif got in mv:
                other[cls] = other.get(cls, 0) + 1
            elif mv or s1:
                hit(bad, f"VIEWSHA-STALE {k} of core module {m}: {p} sha {got[:12]} != " + (f"pinned {mv[0][:12]} (class {cls}, not signed)"
                    if mv else f"stage-1 view {s1[0][:12]} (no signed entry)"), tn)
            else:
                hit(bad, f"VIEWSHA-UNSIGNED {k} of core module {m}: {p} sha {got[:12]}: " + ("no signed entry" if want is None
                    else f"signed value {str(want)[:20]!r} is not a sha256"), tn)

    def lines(level, store):
        return [f"{level} {msg} ({len(t)} type(s): {', '.join(sorted(t)[:8])}{' ...' if len(t) > 8 else ''})" for msg, t in sorted(store.items())]

    head = f"signed table {path} sha {hashlib.sha256(raw).hexdigest()[:12]}"
    out = [f"LIST VIEWSHA {head}: {len(table)} signed module(s), {n} row view comparison(s), mode {'stage-1' if stage1 else 'signature'}"
           + (", accepted but not signed: " + ", ".join(f"{k} {v}" for k, v in sorted(other.items())) if other else "")]
    out += lines("FAIL", bad) + lines("WARN", warn)
    if not bad:
        out.append(f"PASS VIEWSHA every row view is " + ("in an accepted class, see the LIST line" if other else "the signed view") + f" ({head})")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="VIEWSHA: every core view a plan row names must be the signed view")
    ap.add_argument("--tree", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--signed-views", help="signed table (default $OT_SIGNED_VIEW_SHA, else the tree's)")
    ap.add_argument("--types", help="comma list of types to judge, or @file of names (a release: its bind_types; default all)")
    ap.add_argument("--stage1-views", action="store_true", help="this is a stage-1 check: accept the table's stage1_views (default: signature path)")
    a = ap.parse_args(argv)
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        plan = json.loads(Path(a.plan).read_text())
        scope = None
        if a.types:
            spec = Path(a.types[1:]).read_text() if a.types.startswith("@") else a.types
            scope = {x for x in re.split(r"[\s,]+", spec) if x}
            unknown = scope - set(plan.get("partition_types") or {})
            if unknown or not scope:
                print(f"signed_view_gate: unknown or empty --types: {sorted(unknown)}", file=sys.stderr)
                return 2
        out = findings(plan, a.tree, a.plan, a.signed_views, scope, stage1=a.stage1_views)
    except (OSError, ValueError) as e:
        print(f"signed_view_gate: cannot read input: {e}", file=sys.stderr)
        return 2
    for x in out:
        print(x)
    fails = sum(x.startswith("FAIL ") for x in out)
    skipped = any(x.startswith("WARN VIEWSHA-NOT-CHECKED ") for x in out)
    print(f"VIEWSHA-GATE {'FAIL' if fails else 'NOT-CHECKED' if skipped else 'PASS'} tree={a.tree} plan={a.plan} findings={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
