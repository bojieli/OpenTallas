#!/usr/bin/env python3
"""core_record_run.py ROOT JOBS TOOLS [kitname ...]: lec.py on every ROOT/<kit> with netlist.v and no result yet; co-sim of the rest."""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root, jobs, tools = Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
only = set(sys.argv[4:])
os.environ.setdefault("OT_ORFS_IMAGE", "openroad/orfs:asap7lock-ot6")
os.environ.setdefault("OT_LEC_REFINE_S", "300")
os.environ.setdefault("OT_LEC_CONE_S", "60")
def one(kit, frontend=None, tag="lec"):
    out = kit / tag
    if not (out / "lec.json").is_file():
        cmd = ["python3", "-I", tools + "/lec.py", str(kit), "--netlist", str(kit / "netlist.v"), "--out", str(out), "--mem", os.environ.get("LEC_MEM", "24")]
        if frontend: cmd += ["--gold-frontend", frontend]
        with open(kit / (tag + ".log"), "w") as lg:
            try:
                subprocess.run(cmd, stdout=lg, stderr=subprocess.STDOUT, timeout=int(os.environ.get("LEC_TIMEOUT", "43200")))
            except subprocess.TimeoutExpired:
                return dict(verdict="TIMEOUT")
    try:
        return json.loads((out / "lec.json").read_text())
    except (OSError, ValueError):
        return dict(verdict="NO-RESULT")
def aigs(d):
    return all((d / f).is_file() for f in ("gold.aig", "gold.map", "gate.aig", "gate.map"))
def cosim(d):
    try:
        subprocess.run(["python3", "-I", str(Path(__file__).with_name("core_record_cosim.py")), tools + "/lec.py", str(d), "--json", str(d / "cosim.json")],
                       stdout=subprocess.DEVNULL, stderr=open(d / "cosim.err", "w"), timeout=int(os.environ.get("COSIM_TIMEOUT", "1500")))
        r = json.loads((d / "cosim.json").read_text())
    except (subprocess.TimeoutExpired, OSError, ValueError) as e:
        return dict(verdict="COSIM-NO-RESULT", why=type(e).__name__)
    last = r["runs"][-1]
    return dict(verdict=r["verdict"], ports=last["ports"], active=last["active_ports"], n_diff=last["n_diff"], diff=last["diff"][:4], n_shift=last["n_shift"], shift=last["shift"], only_gold=last["only_gold"], only_gate=last["only_gate"])
def job(kit):
    t = time.time()
    r = one(kit)
    used, d = "verilog", kit / "lec"
    if r["verdict"] != "EQUIVALENT" and not aigs(d):
        r2 = one(kit, "slang", "lec_slang"); used = "slang"; d = kit / "lec_slang"
        r = r2
    row = dict(kit=kit.name, verdict=r["verdict"], frontend=used, counts=r.get("counts"), reason=str(r.get("reason") or r.get("note") or "")[:600])
    if r["verdict"] != "EQUIVALENT" and aigs(d):
        row["cosim"] = cosim(d)
    row["s"] = round(time.time() - t)
    with open(root / "results.jsonl", "a") as f:
        f.write(json.dumps(row) + "\n")
    c = (row.get("cosim") or {}).get("verdict")
    print(kit.name, r["verdict"], c or "", row["s"], flush=True)
    return "EQUIVALENT" if r["verdict"] == "EQUIVALENT" or c == "COSIM-MATCH" else r["verdict"]
kits = sorted((k for k in root.iterdir() if (k / "netlist.v").is_file() and (not only or k.name in only)), key=lambda k: (k / "netlist.v").stat().st_size)
done = set()
if (root / "results.jsonl").is_file():
    done = {r["kit"] for r in map(json.loads, open(root / "results.jsonl")) if r["verdict"] not in ("TIMEOUT", "NO-RESULT")}
# generated-wrapper candidates of one (module, defines, params, netlist) stop at the first EQUIVALENT one
groups = {}
for k in kits:
    m = json.loads((k / "meta.json").read_text())
    key = (m["module"], str(m["defines"]), str(m["params"]), k.name.endswith("__counted")) if m.get("wrapper") else (k.name,)
    groups.setdefault(key, []).append(k)
eq = set()
if (root / "results.jsonl").is_file():
    eq = {r["kit"] for r in map(json.loads, open(root / "results.jsonl")) if r["verdict"] == "EQUIVALENT" or (r.get("cosim") or {}).get("verdict") == "COSIM-MATCH"}
def group(g):
    for k in sorted(g, key=lambda k: json.loads((k / "meta.json").read_text())["variant"]):
        if any(x.name in eq for x in g):
            return
        if k.name not in done:
            if job(k) == "EQUIVALENT":
                eq.add(k.name)
with ThreadPoolExecutor(jobs) as ex:
    list(ex.map(group, groups.values()))
print("DONE", flush=True)
