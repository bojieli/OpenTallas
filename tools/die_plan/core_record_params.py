#!/usr/bin/env python3
"""core_record_params.py INV.json TOOLS BIND_DIR|- OUT.json : parameter overrides each bound parent type passes to every hard core."""
import json, sys
from pathlib import Path
inv_p, tools, bind, out = sys.argv[1:5]
sys.path.insert(0, tools)
import hard_core_param_all as H
inv = json.load(open(inv_p)); plan = json.load(open(inv["plan"])); root = inv["base"]
defines = inv["die_defines"]
gen, files, modules = [], [], {}
if bind != "-":
    bd = Path(bind)
    for n in ("bind.f", "portbind.f"):
        if (bd / n).is_file():
            files += (bd / n).read_text().split()
    gen = sorted(str(p) for p in (bd / "rtl").glob("*.sv"))
    rep = H._json(bd / "bind_report.json") or {}
    modules = {t: v.get("module") for t, v in (rep.get("types") or {}).items() if isinstance(v, dict)}
idx, _ = H.load_index(gen + [f for f in files if f not in set(gen)], defines)
full = H._full_index(root, idx, defines)
want_all = set(inv["cores"])
reach = H._reach(full, want_all)
res, missing = {}, []
for tn, t in sorted(plan["partition_types"].items()):
    rows = t.get("hard_cores") or []
    want = {h.get("module") for h in rows} & want_all
    if not want:
        continue
    top = modules.get(tn) or t.get("module")
    found = H.elaborate(full, top, want, reach, extra=want_all)
    if found is None:
        missing.append(tn); continue
    for f in found:
        key = json.dumps({k: H.norm(v) for k, v in sorted(f.explicit.items())}, default=str)
        r = res.setdefault(f.module, {}).setdefault(key, dict(types=set(), n=0, declared=f.declared))
        r["types"].add(tn); r["n"] += 1
for m in res:
    for k in res[m]:
        res[m][k]["types"] = sorted(res[m][k]["types"])[:5]
json.dump(dict(params=res, no_top=missing), open(out, "w"), indent=1)
print("modules", len(res), "of", len(want_all), "types without top", len(missing))
