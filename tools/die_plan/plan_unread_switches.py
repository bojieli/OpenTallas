#!/usr/bin/env python3
"""plan_unread_switches.py PLAN ASBUILT TREE [TOOLDIR] : per-type OT_ switches of a plan that select nothing.
Uses type_define_effect.classify (the bind's own rule: named files, then TREE/rtl; a reader file whose modules all come from another file
does not count) and the generator modules in TOOLDIR (default: beside this script).  Control in every run: a planted switch OT_ZZ_PLANTED must be reported, else rc 3.
rc 0 = PASS, 1 = switches found, 3 = control failed.   Before the elaboration, so parents are not told apart from leaves; the bind repeats it."""
import json, os, sys
from pathlib import Path
plan, asb, tree = sys.argv[1:4]
td = sys.argv[4] if len(sys.argv) > 4 else str(Path(__file__).resolve().parent)
sys.path.insert(0, td)
import type_define_effect as T
P, A = json.load(open(plan)), json.load(open(asb))
want = {"OT_ZZ_PLANTED": {"planted"}}
for t, v in (P.get("partition_types") or {}).items():
    for d in v.get("verilog_defines") or []:
        if T.bare(d).startswith("OT_"):
            want.setdefault(T.bare(d), set()).add(t)
ab = lambda p: p if os.path.isabs(p) else os.path.join(tree, p)
named = [ab(f) for f in A.get("files", [])]
roots = [ab(r) for r in A.get("rtl_roots", ["rtl"])]
pref = [ab(f) for f in A.get("prefer", [])]
missing = sorted({f for f in named + pref + roots if not os.path.exists(f)})
lib = list(dict.fromkeys([f for f in named if os.path.isfile(f)] + T.tree_sources(roots)))
P.setdefault("partition_types", {})["planted"] = dict(verilog_defines=["OT_ZZ_PLANTED"])
noise = dict(A, defines=[])                    # a switch set per type AND die-wide is judged by its readers too
rows = [r for r in T.classify(P, noise, dict(tops=[], full=[], lib=lib), [ab("rtl")], prefer=[f for f in pref if os.path.isfile(f)]) if r["define"].startswith("OT_")]
bad = {}
for r in T.unread_switches(rows, td):
    bad.setdefault(r["define"], []).append(r)
none = {r["define"] for r in rows if r["verdict"] in ("DEAD", "NOT_SELECTED")} - set(bad)
wide = {}
for r in rows:
    if r["verdict"] == "KIT" and not r["leaf_readers"]:
        wide.setdefault(r["define"], set()).update(os.path.relpath(f, tree) for f in r["other_readers"])
print(f"plan types {len(P['partition_types']) - 1}, per-type switches {len(want) - 1}, named source files {len(lib)}, missing {len(missing)}")
for m in missing[:8]:
    print("  MISSING", m)
for d in sorted(none):
    print("  GENERATOR", d, T.tool_readers({d}, td)[d])
for d in sorted(wide):
    print("  READER NOT NAMED IN THE AS-BUILT, found under rtl/:", d, sorted(wide[d])[:3])
ok = "OT_ZZ_PLANTED" in bad
print("CONTROL planted switch", "reported" if ok else "NOT REPORTED")
for d in sorted(bad):
    if d != "OT_ZZ_PLANTED":
        print("UNREAD", d, bad[d][0]["verdict"], [(os.path.relpath(s["file"], tree), {m: os.path.relpath(f, tree) for m, f in s["selected"].items()}) for s in bad[d][0]["shadowed_readers"][:2]], len(bad[d]), [r["type"] for r in bad[d]])
n = len(bad) - ok
print("RESULT", "CONTROL FAILED" if not ok else f"{n} UNREAD" if n else "PASS")
sys.exit(3 if not ok else 1 if n else 0)
