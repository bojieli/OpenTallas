#!/usr/bin/env python3
"""viewpull (DIE-ASSEMBLY; DIE-QC 12-08): die views of the COUNTED records -> views/<die>/<type>/<module>.lef.
Run on the hub.  The record of a type is the one whose database sha256 STAGE1-TALLY.tsv counts (column odb_sha256,
stage1 = yes): never the newest directory (that pulled 36/73 S81, 9/18 KV and 62/112 QC views from another record).
A record matches by its MANIFEST.json odb_sha256 (tally record sha preferred).  A view is taken only if its MACRO SIZE
equals the plan outline.  No counted record, or no LEF in it: the type has NO view; an older pulled file is renamed
*.not_counted and listed in NOVIEW.tsv.  Nothing is invented and nothing falls back.
  viewpull.py [--tally FILE] [--dry-run]"""
import json, os, subprocess as S, sys, time

BASE = os.environ.get("VIEWPULL_BASE", "/srv/opentallas-scratch2/claude/DIE-S1-OTHERS/pull")
TALLY = os.path.expanduser("~/coord/lanes/STAGE1-TALLY.tsv")
ROOT = "/archive/opentallas-signed-1114"
DIE_OF = {"qwen_compute": "QC", "s81": "S81", "qwen_kvsys": "KV", "head": "HEAD", "s81_head": "HEAD"}
A = ["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-i", os.path.expanduser("~/.ssh/agidock_ot"), "ubuntu@155.103.253.53"]


def counted(lines):
    """{(DIE, unit): (odb sha256, record sha256)} of the stage1 = yes rows that name a database"""
    head, out = None, {}
    for ln in lines:
        f = ln.rstrip("\n").split("\t")
        if ln.startswith("#"):
            continue
        if head is None:
            head = {n: i for i, n in enumerate(f)}
            continue
        get = lambda n: f[head[n]] if head[n] < len(f) else ""
        if get("stage1") == "yes" and get("odb_sha256"):
            out[get("die"), get("unit")] = (get("odb_sha256"), get("record"))
    return out


REMOTE = r'''
import json, os, re, sys
root = "/archive/opentallas-signed-1114"
req = json.load(sys.stdin)
out = {}
index = {}                      # database sha -> record directories, from the store's own index (any die folder)
try:
    for ln in open(os.path.join(root, "INDEX.tsv"), errors="replace"):
        f = ln.split("\t")
        for k, x in enumerate(f):
            if re.fullmatch(r"[0-9a-f]{64}", x):
                for y in f:
                    m = re.match(r"/(?:archive/opentallas-signed-1114|home/ubuntu/signed-export-1114)/(.+)/6_final\.odb", y)
                    if m:
                        index.setdefault(x, []).append(m.group(1))
except OSError:
    pass
for die, types in req.items():
    d = os.path.join(root, die)
    names = os.listdir(d) if os.path.isdir(d) else []
    by = {}
    for e in names:
        by.setdefault(e.split("__ax_")[0], []).append(e)
    for t, (mod, W, H, sha, rec) in types.items():
        hits, why = [], "no record with the counted database"
        listed = set(index.get(sha, []))
        for e in [os.path.join(die, x) for x in by.get(t, [])] + sorted(listed):
            try:
                m = json.load(open(os.path.join(root, e, "MANIFEST.json")))
            except (OSError, ValueError):
                if ("__ax_" + sha[:10]) not in e and e not in listed:
                    continue
                m = {}
            if m.get("odb_sha256", sha) != sha:
                continue
            p = os.path.join(root, e, "display", mod + ".lef")
            if not os.path.isfile(p):
                why = "counted record has no display LEF"
                continue
            size = None
            with open(p) as f:
                for line in f:
                    q = re.match(r"\s*SIZE\s+(\S+)\s+BY\s+(\S+)", line)
                    if q:
                        size = (float(q.group(1)), float(q.group(2)))
                        break
            if not size or abs(size[0] - W) > 0.01 or abs(size[1] - H) > 0.01:
                why = "counted view size %s != plan outline" % (size,)
                continue
            hits.append((m.get("record") != rec, len(e), os.path.basename(e), p, os.path.getsize(p)))
        if hits:
            _, _, e, p, n = sorted(hits)[0]
            out[die + "/" + t] = [e, p, n, ""]
        else:
            out[die + "/" + t] = ["", "", 0, why]
print(json.dumps(out))
'''


def main(argv):
    tally = argv[argv.index("--tally") + 1] if "--tally" in argv else TALLY
    plans = json.load(open(BASE + "/plan_outlines.json"))          # {die: {type: [module, W, H, instances]}}
    with open(tally) as f:
        want = counted(f)
    if not want:
        raise SystemExit("viewpull: no counted row in %s" % tally)
    req, noview = {}, {}
    for die, types in plans.items():
        for t, v in types.items():
            row = want.get((DIE_OF.get(die, die), t))
            if row:
                req.setdefault(die, {})[t] = [v[0], v[1], v[2], row[0], row[1]]
            else:
                noview[die + "/" + t] = "no counted record in the tally"
    S.run(A + ["cat > /tmp/ot_viewpull_scan.py"], input=REMOTE, text=True, check=True)
    r = S.run(A + ["python3 -I /tmp/ot_viewpull_scan.py"], input=json.dumps(req), text=True, capture_output=True, check=True)
    found = json.loads(r.stdout)
    state = json.load(open(BASE + "/state.json")) if os.path.exists(BASE + "/state.json") else {}
    new = []
    for key, (rec, path, size, why) in sorted(found.items()):
        die, t = key.split("/")
        if not rec:
            noview[key] = why
            continue
        mod = plans[die][t][0]
        sha = req[die][t][3]
        od = "%s/views/%s/%s" % (BASE, die, t)
        if state.get(key, {}).get("record") == rec and state[key].get("odb_sha256") == sha and os.path.isfile("%s/%s.lef" % (od, mod)):
            continue
        if "--dry-run" in argv:
            new.append(key)
            continue
        os.makedirs(od, exist_ok=True)
        cmd = " ".join(A) + " \"zstd -1 -q -c '%s'\" | zstd -d -q -f -o '%s/%s.lef'" % (path, od, mod)
        if S.run(cmd, shell=True, executable="/bin/bash").returncode:
            noview[key] = "fetch failed"
            continue
        state[key] = dict(record=rec, odb_sha256=sha, bytes=size, pulled=time.strftime("%FT%TZ", time.gmtime()))
        new.append(key)
        json.dump(state, open(BASE + "/state.json", "w"))
    if "--dry-run" not in argv:
        for key in noview:                 # never leave a view of another database in place
            die, t = key.split("/")
            f = "%s/views/%s/%s/%s.lef" % (BASE, die, t, plans[die][t][0])
            if os.path.isfile(f):
                os.replace(f, f + ".not_counted")
            state.pop(key, None)
        json.dump(state, open(BASE + "/state.json", "w"))
        with open(BASE + "/NOVIEW.tsv", "w") as f:
            f.write("die/type\treason\n" + "".join("%s\t%s\n" % kv for kv in sorted(noview.items())))
    for die in plans:
        have = [t for t in plans[die] if die + "/" + t in state]
        inst = sum(plans[die][t][3] for t in have)
        tot = sum(v[3] for v in plans[die].values())
        print("VIEWPULL %s: counted-record views %d/%d types, %d/%d instances; %s this run %d; no view %d" % (
            die, len(have), len(plans[die]), inst, tot, "would pull" if "--dry-run" in argv else "pulled",
            sum(k.startswith(die + "/") for k in new), sum(k.startswith(die + "/") for k in noview)))


if __name__ == "__main__":
    main(sys.argv[1:])
