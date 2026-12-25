#!/usr/bin/env python3
"""core_record_quick.py ROOT JOBS TOOLS: for every kit without a result, let lec.py build the AIGs, co-simulate them, and stop the
(long) proof once the AIGs exist.  Rows say verdict AIG-ONLY: the verdict is the co-simulation's, not a proof."""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root, jobs, tools = Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
os.environ.setdefault("OT_ORFS_IMAGE", "openroad/orfs:asap7lock-ot6")
done = set()
if (root / "results.jsonl").is_file():
    done = {r["kit"] for r in map(json.loads, open(root / "results.jsonl")) if r["verdict"] not in ("TIMEOUT", "NO-RESULT")}
NEED = ("gold.aig", "gold.map", "gate.aig", "gate.map")

def containers(kit):
    ids = subprocess.run(["docker", "ps", "-q"], capture_output=True, text=True).stdout.split()
    out = []
    for c in ids:
        m = subprocess.run(["docker", "inspect", "-f", '{{range .Mounts}}{{if eq .Destination "/work"}}{{.Source}}{{end}}{{end}}', c], capture_output=True, text=True).stdout.strip()
        if m == str(kit.resolve()):
            out.append(c)
    return out

def stop(p, kit):
    for c in containers(kit):
        subprocess.run("docker kill %s || { docker unpause %s; docker kill %s; }" % (c, c, c), shell=True, capture_output=True)
    p.kill(); p.wait()

def build(kit, frontend, tag):
    d = kit / tag
    if (d / "aig_inputs.sha256").is_file() and all((d / f).is_file() for f in NEED):
        return d, None
    if d.exists():
        d.rename(kit / ("%s.old%d" % (tag, int(time.time()))))
    cmd = ["python3", "-I", tools + "/lec.py", str(kit), "--netlist", str(kit / "netlist.v"), "--out", str(d), "--mem", os.environ.get("LEC_MEM", "12")]
    if frontend:
        cmd += ["--gold-frontend", frontend]
    p = subprocess.Popen(cmd, stdout=open(kit / (tag + ".log"), "w"), stderr=subprocess.STDOUT)
    while p.poll() is None:
        if (d / "aig_inputs.sha256").is_file() and all((d / f).is_file() for f in NEED):
            time.sleep(5); stop(p, kit)
            return d, None
        time.sleep(10)
    try:
        r = json.loads((d / "lec.json").read_text())
    except (OSError, ValueError):
        r = dict(verdict="NO-RESULT")
    return (d if all((d / f).is_file() for f in NEED) else None), r

def job(kit):
    t = time.time()
    d, r = build(kit, None, "lec")
    if d is None and (r or {}).get("verdict") != "EQUIVALENT":
        d, r = build(kit, "slang", "lec_slang")
    row = dict(kit=kit.name, verdict=(r or {}).get("verdict", "AIG-ONLY"), frontend="slang" if d and d.name == "lec_slang" else "verilog",
               counts=(r or {}).get("counts"), reason=str((r or {}).get("reason") or (r or {}).get("note") or "proof not run: AIGs co-simulated")[:600])
    if row["verdict"] != "EQUIVALENT" and d is not None:
        try:
            cp = subprocess.run(["python3", "-I", str(Path(__file__).with_name("core_record_cosim.py")), tools + "/lec.py", str(d), "--cycles", "180", "--json", str(d / "cosim.json")],
                           capture_output=True, timeout=5400)
            c = json.loads((d / "cosim.json").read_text()); last = c["runs"][-1]
            row["cosim"] = dict(verdict=c["verdict"], shift=last["shift"], n_diff=last["n_diff"], diff=last["diff"][:4], active=last["active_ports"], ports=last["ports"])
        except Exception as e:
            row["cosim"] = dict(verdict="COSIM-NO-RESULT", why=type(e).__name__ + " " + str(getattr(locals().get("cp"), "stderr", b""))[-400:])
    row["s"] = round(time.time() - t)
    with open(root / "results.jsonl", "a") as f:
        f.write(json.dumps(row) + "\n")
    print(kit.name, row["verdict"], (row.get("cosim") or {}).get("verdict", ""), row["s"], flush=True)

kits = sorted((k for k in root.iterdir() if (k / "netlist.v").is_file() and k.name not in done and not k.name.startswith("CTRL")),
              key=lambda k: (k / "netlist.v").stat().st_size)
# alternative wrapper sources of one core: only the first (newest) candidate unless it fails to elaborate
seen_ok = set()
def group(k):
    m = json.loads((k / "meta.json").read_text())
    key = (m["module"], str(m["defines"]), str(m["params"]), k.name.endswith("__counted"))
    if m.get("wrapper") and key in seen_ok:
        return
    job(k)
    rows = [json.loads(l) for l in open(root / "results.jsonl")]
    r = [x for x in rows if x["kit"] == k.name][-1]
    if r["verdict"] == "EQUIVALENT" or (r.get("cosim") or {}).get("verdict") == "COSIM-MATCH":
        seen_ok.add(key)
with ThreadPoolExecutor(jobs) as ex:
    list(ex.map(group, kits))
print("DONE", flush=True)
