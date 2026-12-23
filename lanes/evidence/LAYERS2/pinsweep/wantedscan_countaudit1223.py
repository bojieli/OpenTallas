#!/usr/bin/env python3
# S81-RECORD-BOUND 12-15: copy of wantedscan33.py; only the want file, the REST file and the host list differ
"""Pin check of the counted units the DEF sweep cannot reach: ODB-only exports, and tally rows without a database hash (matched by
unit name in the archive index).  Results beside the sweep's: results/<index sha>.json; REST.tsv = one line per unit."""
import os, json, queue, subprocess, threading, collections
D = os.path.expanduser("~/coord/lanes/evidence/LAYERS2/pinsweep"); AG = "/archive/opentallas-signed-1114"
KEY = ["-i", os.path.expanduser("~/.ssh/agidock_ot"), "-o", "IdentitiesOnly=yes", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=30"]
SSH = ["ssh"] + KEY + ["ubuntu@155.103.253.53"]
HD = "/srv/opentallas-scratch2/claude/LAYERS2/macrosweep"
def agi(c): return subprocess.run(SSH + [c], capture_output=True, text=True, timeout=900, check=True).stdout
files = collections.defaultdict(set)
for l in agi("cd %s && find . -maxdepth 4 \\( -name '6_final.def*' -o -name '6_final.odb*' \\) -printf '%%P\\n'" % AG).split():
    files[os.path.dirname(l)].add(os.path.basename(l))
index, byunit = {}, collections.defaultdict(list)
for l in agi("cat %s/INDEX.tsv" % AG).split("\n"):
    f = l.split("\t")
    if len(f) > 9 and f[0] != "die":
        d = os.path.dirname(f[9])[len(AG) + 1:]
        d = d if d in files else f[0] + "/" + f[1]
        index[f[7]] = (d, f[1]); byunit[f[1]].append((f[7], d, f[3]))
jobs, nothing = {}, []
WANT = []
for fn in ("/tmp/rh_pin_rb1215_wanted.tsv",):
    for l in open(fn):
        f = l.rstrip("\n").split("\t")
        if l.startswith("#") or len(f) < 3:
            continue
        WANT.append("odb_only\t%s\t%s\t%s" % (f[0], f[1], f[2]))
for l in dict.fromkeys(WANT):
    k, die, unit, sha = l.split("\t")[:4]
    if k == "odb_only":
        cands = [(sha, index[sha][0])] if sha in index else []
    elif k == "no_sha_in_tally":
        c = [x for x in byunit.get(unit, []) if files.get(x[1])]
        cands = [(c[-1][0], c[-1][1])] if c else []          # the newest indexed export of that unit
    else:
        continue
    if not cands:
        nothing.append((k, die, unit, sha)); continue
    for s, d in cands:
        jobs.setdefault(s, dict(sha=s, dir=d, units=[]))["units"].append([die, unit, k])
q = queue.Queue()
for s, j in jobs.items():
    r = D + "/results/%s.json" % s
    if os.path.exists(r):
        rep = json.load(open(r))
        for u in j["units"]:
            open(D + "/REST-COUNTAUDIT1223.tsv", "a").write("%s\t%s\t%s\t%s\tshorts=%s\t(already scanned)\n" % (u[0], u[1], s, u[2], rep.get("shorts")))
    else:
        q.put(j)
for n in nothing:
    open(D + "/REST-COUNTAUDIT1223.tsv", "a").write("%s\t%s\t%s\t%s\tNO_DATABASE_IN_ARCHIVE\n" % (n[1], n[2], n[3], n[0]))
print("REST scan", q.qsize(), "no database", len(nothing), flush=True)
lock = threading.Lock()
def work(h):
    while True:
        try: j = q.get_nowait()
        except queue.Empty: return
        s, d = j["sha"], j["dir"]
        names = files[d]
        deff = next((n for n in ("6_final.def.zst", "6_final.def") if n in names), None)
        try:
            if deff:
                p = subprocess.run(["bash", D + "/scan1.sh", h, "%s/%s/%s" % (AG, d, deff), s], capture_output=True, text=True, timeout=7200)
            else:
                n = next(x for x in ("6_final.odb.zst", "6_final.odb") if x in names)
                unz = "zstd -dc" if n.endswith("zst") else "cat"
                c = "set -o pipefail; ssh %s ubuntu@155.103.253.53 \"cat '%s/%s/%s'\" | ssh -o BatchMode=yes -o ControlPath=none %s '%s > %s/%s.odb'" % (" ".join(KEY), AG, d, n, h, unz, HD, s)
                import shlex
                subprocess.run(["bash", "-c", "flock /tmp/sign_hq_agidock.lock bash -c " + shlex.quote(c)], check=True, timeout=7200, capture_output=True)
                run = ("cd %s && /usr/local/bin/ot-heavy --mem 32 -- docker run --rm --name pins-%s --memory=32g -u $(id -u) -v %s:/w -e OT_SHORT_SCAN_ARGS='/w/%s.odb --out /w/%s.pins.json --pins-only --max-list 200' "
                       "openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -python -exit /w/odb_short_scan.pins.py > %s.pins.log 2>&1; echo rc=$?; rm -f %s.odb; cat %s.pins.json") % (HD, s[:16], HD, s, s, s, s, s)
                p = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ControlPath=none", "-o", "ServerAliveInterval=60", h, run], capture_output=True, text=True, timeout=86400)
            head, _, body = p.stdout.partition("\n")
            rep = json.loads(body)
            rep.update(units=[u[:2] for u in j["units"]], host=h, rc=head, source_dir=d)
            with lock:
                json.dump(rep, open(D + "/results/%s.json" % s, "w"))
                for u in j["units"]:
                    open(D + "/REST-COUNTAUDIT1223.tsv", "a").write("%s\t%s\t%s\t%s\tshorts=%d\n" % (u[0], u[1], s, u[2], rep["shorts"]))
                    if rep["shorts"]:
                        open(D + "/NEW_FAILS.tsv", "a").write("%s\t%s\t%s\t%d\tcounted\n" % (u[0], u[1], s, rep["shorts"]))
            print("DONE", h, j["units"][0], rep["shorts"], "left", q.qsize(), flush=True)
        except Exception as e:
            print("FAIL", h, j["units"][0], s, type(e).__name__, str(getattr(e, "stderr", e))[-200:], flush=True)
T = [threading.Thread(target=work, args=(h,)) for h in ("epyc10",)]
[t.start() for t in T]; [t.join() for t in T]
print("REST complete", flush=True)
