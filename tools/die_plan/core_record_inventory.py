#!/usr/bin/env python3
"""CORE-RECORD PARITY (lane CORE-DEFINES 2026-12-08), report only, never a gate: does the netlist / view of record of every
hard core a die plan binds match what its parents are elaborated against?  Order: core_record_inventory -> core_record_params ->
core_record_kits -> (copy each netlist of record to <kit>/netlist.v) -> core_record_run (lec.py, then core_record_cosim for any
row not EQUIVALENT); core_record_lefdef compares the bound LEF with the routed DEF of record.

core_record_inventory.py DIE PLAN BASE ASBUILT TOOLS OUT : hard cores the plan binds, parent define sets, bound view files."""
import hashlib, json, re, sys
from pathlib import Path
die, plan, base, ab, tools, out = sys.argv[1:7]
sys.path.insert(0, tools)
import view_define_check as V
p = json.load(open(plan)); base = Path(base)
a = json.load(open(ab))
ddefs = [d[2:] if d.startswith("-D") else d for d in (a.get("defines") or [])]
mod, info = V.rtl_index(base)
mods = {}
for tn, t in p["partition_types"].items():
    for h in t.get("hard_cores") or []:
        m = h.get("module") or h.get("physical_master")
        if not m or re.match(r"(ot_sram|ot_rom|d2d_sram|ot_serdes_phy|ot_hbm_phy)", m):
            continue
        r = mods.setdefault(m, dict(die=die, module=m, parents={}, lef=set(), lib=set(), n=0, param_wrap=[], outline=h.get("outline_um")))
        r["n"] += 1
        r["parents"][tn] = t.get("verilog_defines") or []
        if h.get("lef"): r["lef"].add(h["lef"])
        if h.get("lib"): r["lib"].add(h["lib"])
        if h.get("param_wrap") and h["param_wrap"] not in r["param_wrap"]:
            r["param_wrap"].append(h["param_wrap"])
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
for m, r in mods.items():
    rd = sorted(x for x in V.reads(m, mod, info) if not V.IGNORE.search(x))
    r["reads"] = rd
    r["in_rtl"] = m in mod
    r["rtl_file"] = mod[m].split("::")[0] if m in mod else None
    sets = {}
    for tn, td in r["parents"].items():
        s = {d.split("=", 1)[0]: (d.split("=", 1) + [""])[1] for d in ddefs + [x[2:] if x.startswith("-D") else x for x in td]}
        key = tuple(sorted((x, s[x]) for x in rd if x in s))
        sets.setdefault(key, []).append(tn)
    r["define_sets"] = [dict(defines=[k if v == "" else k + "=" + v for k, v in key], n_types=len(v), types=v[:6]) for key, v in sets.items()]
    r["n_types"] = len(r["parents"]); r["parents"] = sorted(r["parents"])[:12]
    views = []
    for f in sorted(r["lef"] | r["lib"]):
        q = Path(f) if f.startswith("/") else base / f
        v = dict(path=f, exists=q.is_file(), sha256=sha(q) if q.is_file() else None)
        if q.is_file():
            t = q.read_text(errors="replace")[:4000]
            c = [l.strip() for l in t.splitlines() if re.search(r"stub|generated|placeholder|PLANNED|NOT SIGNED|estimate", l, re.I)]
            if c: v["markers"] = c[:5]
            if q.suffix == ".lib":
                full = q.read_text(errors="replace")
                v["arcs"] = len(re.findall(r"\btiming\s*\(", full))
            d = q.parent
            v["dir_files"] = sorted(x.name for x in d.iterdir())[:40]
            for x in d.iterdir():
                if x.is_file() and (x.name.endswith(".view.json") or x.name in ("signoff.json", "PROVENANCE.json", "receipt.json", "receipt.json.src", "view.json", "MANIFEST.json", "manifest.json", "provenance.json")) and x.stat().st_size < 3_000_000:
                    s = x.read_text(errors="replace")
                    v.setdefault("meta", {})[x.name] = dict(shas=sorted(set(re.findall(r"\b[0-9a-f]{64}\b", s)))[:60], head=s[:600],
                        defines=sorted(set(re.findall(r"-D(OT_\w+(?:=\w+)?)", s))), bind_defines=(json.loads(s).get("bind_defines") if x.name.endswith(".view.json") else None))
        views.append(v)
    r["views"] = views
    r["lef"] = sorted(r["lef"]); r["lib"] = sorted(r["lib"])
json.dump(dict(die=die, plan=plan, base=str(base), asbuilt=ab, die_defines=ddefs, cores=mods), open(out, "w"), indent=1)
print(die, "cores", len(mods), "die defines", len(ddefs))
