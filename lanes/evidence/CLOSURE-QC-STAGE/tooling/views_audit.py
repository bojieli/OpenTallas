import json, sys, os, hashlib, re, glob
root = sys.argv[1]
V = root + "/physical/die_plan/qwen_compute/qcviews_1111/views"
plan = json.load(open(root + "/physical/die_plan/qwen_compute/plan_of_record/plan_roll_qwen_compute_r002t.json"))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
use = {}
for tn, t in plan["partition_types"].items():
    for c in t.get("hard_cores") or []:
        if "qcviews_1111/views/" in str(c.get("lef")):
            use.setdefault(c["module"], set()).add(tn)
out = []
for d in sorted(os.listdir(V)):
    p = V + "/" + d
    prov = {}
    try: prov = json.load(open(p + "/provenance.json"))
    except Exception: pass
    flat = json.dumps(prov)
    odbs = sorted(set(re.findall(r'"(?:odb_sha256|routed_db_sha256|final_odb_sha256|db_sha256)": "([0-9a-f]{64})"', flat)))
    sos = sorted(set(re.findall(r'"(?:signoff_sha256|record_sha256)": "([0-9a-f]{64})"', flat)))
    lef = glob.glob(p + "/*.lef")
    out.append(dict(view=d, lef_sha256=sha(lef[0])[:12] if lef else None, prov_keys=sorted(prov.keys())[:12], odb=[o[:12] for o in odbs], signoff=[s[:12] for s in sos],
                    plan_types=len(use.get(d, ())), record=open(p + "/RECORD.txt").read().split("\n")[0][:80] if os.path.isfile(p + "/RECORD.txt") else None))
json.dump(out, sys.stdout, indent=0)
# pins_file vs a LEF (argv 2..: module=lefpath)
def lefpins(path):
    t = open(path).read(); pins = {}
    for pm in re.finditer(r'\n\s*PIN\s+(\S+)(.*?)\n\s*END\s+\1', t, re.S):
        lay = None; rects = []
        for ln in pm.group(2).splitlines():
            ln = ln.strip()
            if ln.startswith("LAYER"): lay = ln.split()[1]
            elif ln.startswith("RECT"): x = list(map(float, ln.split()[1:5])); rects.append((lay, x))
        pins[pm.group(1)] = rects
    return pins
print()
for arg in sys.argv[2:]:
    mod, lp = arg.split("=")
    pf = None
    for t in plan["partition_types"].values():
        for c in t.get("hard_cores") or []:
            if c.get("module") == mod: pf = c.get("pins_file")
    cand = [root + "/physical/die_plan/qwen_compute/plan_of_record/" + pf, root + "/physical/die_plan/qwen_compute/" + pf, root + "/" + pf]
    pfp = next((c for c in cand if os.path.isfile(c)), None)
    pj = json.load(open(pfp)); rows = pj if isinstance(pj, list) else pj.get("pins", pj)
    lp_ = lefpins(lp); names = set()
    miss = 0; off = 0; layer = 0; n = 0
    for r in rows:
        nm = r.get("name") or (r["bus"] + (("[%d]" % r["bit"]) if r.get("bit") is not None else ""))
        n += 1; names.add(nm)
        cands = [nm, nm.replace("[0]", "")] if nm.endswith("[0]") else [nm]
        hit = next((lp_[c] for c in cands if c in lp_), None)
        if hit is None: miss += 1; continue
        x, y = r.get("x"), r.get("y")
        ok = any(lay == r.get("layer") and x1 - 0.02 <= x <= x2 + 0.02 and y1 - 0.02 <= y <= y2 + 0.02 for lay, (x1, y1, x2, y2) in hit)
        if not ok:
            if any(x1 - 0.02 <= x <= x2 + 0.02 and y1 - 0.02 <= y <= y2 + 0.02 for lay, (x1, y1, x2, y2) in hit): layer += 1
            else: off += 1
    print("PINS", mod, "pins_file", pf, "sha", sha(pfp)[:12], "rows", n, "lef pins", len(lp_), "missing in LEF", miss, "position off", off, "layer differs", layer, "sample row", str(rows[0])[:120])
