#!/usr/bin/env python3
"""viewpull (DIE-ASSEMBLY; DIE-QC 12-08): die views of the COUNTED records -> views/<die>/<type>/<module>.lef.
Run on the hub.  The record of a type is the one whose database sha256 STAGE1-TALLY.tsv counts (column odb_sha256,
stage1 = yes, eligible for current assembly): never the newest directory (that pulled 36/73 S81, 9/18 KV and 62/112 QC views from another record).
An archive entry must match the ODB and record hashes in the tally. A view is taken only if its MACRO SIZE
equals the plan outline.  No counted record, or no LEF in it: the type has NO view; an older pulled file is renamed
*.not_counted and listed in NOVIEW.tsv.  Nothing is invented and nothing falls back.
  viewpull.py [--tally FILE] [--dry-run]"""
import hashlib, json, os, shlex, subprocess as S, sys, tempfile, time
from pathlib import Path

BASE = os.environ.get("VIEWPULL_BASE", "/srv/opentallas-scratch2/claude/DIE-S1-OTHERS/pull")
LANES = Path.home() / "coord" / "lanes"
TALLY = LANES / "STAGE1-TALLY.tsv"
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


def current_assembly_exclusions(lanes):
    """Read the live policies that can exclude an otherwise exact historical tally entry."""
    tools = Path(__file__).resolve().parents[1] / "autopilot"
    if not (tools / "merged_drc_gate.py").is_file():
        # The hub pull loop can use an independent copy of this script.
        runtime = Path(os.environ.get("OT_RT_CURRENT", "/srv/opentallas-scratch2/claude/rt/current"))
        tools = runtime / "tools" / "autopilot"
    sys.path.insert(0, str(tools))
    try:
        from merged_drc_gate import hold_identities, id_match
        from tally_marks import old_stack
    finally:
        sys.path.pop(0)
    dnc = lanes / "COUNT-DO-NOT-COUNT.tsv"
    for path in (dnc, lanes / "OLD-STACK.tsv"):
        with path.open() as table:
            table.read(1)
    records, databases = hold_identities(dnc)
    old = old_stack(lanes)

    def exclusion(odb, record):
        if id_match(record, records) or id_match(odb, databases):
            return "held by COUNT-DO-NOT-COUNT.tsv"
        if odb in old:
            return "superseded technology in OLD-STACK.tsv"
        return None

    return exclusion


REMOTE = r'''
import csv, json, os, re, sys
from pathlib import PurePosixPath

root = sys.argv[1]
req = json.load(sys.stdin)
out = {}
index = {}
db_roots = (root, "/home/ubuntu/signed-export-1114")
try:
    with open(os.path.join(root, "INDEX.tsv"), errors="replace") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key = (row.get("sha256"), row.get("record"))
            for path in (row.get("db"), row.get("rtx_db")):
                if not path or not path.endswith("/6_final.odb"):
                    continue
                for prefix in db_roots:
                    if path.startswith(prefix + "/"):
                        rel = PurePosixPath(path[len(prefix) + 1:]).parent
                        if rel.parts and ".." not in rel.parts:
                            index.setdefault(key, set()).add(str(rel))
except OSError:
    pass
for die, types in req.items():
    d = os.path.join(root, die)
    names = os.listdir(d) if os.path.isdir(d) else []
    by = {}
    for e in names:
        by.setdefault(e.split("__ax_")[0], []).append(e)
    for t, (mod, W, H, sha, rec) in types.items():
        hits, why = [], "no archive entry for the counted record and database"
        listed = index.get((sha, rec), set())
        candidates = {os.path.join(die, x) for x in by.get(t, [])} | listed
        for e in sorted(candidates):
            try:
                with open(os.path.join(root, e, "MANIFEST.json")) as manifest:
                    m = json.load(manifest)
            except FileNotFoundError:
                if e not in listed:
                    continue
            except (OSError, ValueError):
                continue
            else:
                if m.get("odb_sha256") != sha or m.get("record") != rec:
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
            hits.append((len(e), e, p, os.path.getsize(p)))
        if hits:
            _, e, p, n = min(hits)
            out[die + "/" + t] = [e, p, n, ""]
        else:
            out[die + "/" + t] = ["", "", 0, why]
print(json.dumps(out))
'''


def fetch_lef(path, target, size):
    """Publish the complete view, even if the compressed transfer fails midway."""
    with tempfile.NamedTemporaryFile(dir=os.path.dirname(target), delete=False) as tmp:
        try:
            with S.Popen(A + ["zstd -1 -q -c -- " + shlex.quote(path)], stdout=S.PIPE) as producer:
                consumer = S.run(["zstd", "-d", "-q", "-c"], stdin=producer.stdout, stdout=tmp)
                producer.stdout.close()
                if producer.wait() or consumer.returncode or os.fstat(tmp.fileno()).st_size != size:
                    return None
            with open(tmp.name, "rb") as incoming:
                digest = hashlib.file_digest(incoming, "sha256").hexdigest()
            os.chmod(tmp.name, 0o644)
            os.replace(tmp.name, target)
            return digest
        finally:
            if os.path.exists(tmp.name):
                os.unlink(tmp.name)


def main(argv):
    dry_run = "--dry-run" in argv
    tally = argv[argv.index("--tally") + 1] if "--tally" in argv else TALLY
    plans = json.load(open(BASE + "/plan_outlines.json"))          # {die: {type: [module, W, H, instances]}}
    with open(tally) as f:
        want = counted(f)
    if not want:
        raise SystemExit("viewpull: no counted row in %s" % tally)
    exclusion = current_assembly_exclusions(LANES)
    req, noview = {}, {}
    for die, types in plans.items():
        for t, v in types.items():
            row = want.get((DIE_OF.get(die, die), t))
            if not row:
                noview[die + "/" + t] = "no counted record in the tally"
                continue
            reason = exclusion(*row)
            if reason:
                noview[die + "/" + t] = reason
                continue
            req.setdefault(die, {})[t] = [v[0], v[1], v[2], row[0], row[1]]
    remote = "python3 -I -c " + shlex.quote(REMOTE) + " " + shlex.quote(ROOT)
    r = S.run(A + [remote], input=json.dumps(req), text=True, capture_output=True, check=True)
    found = json.loads(r.stdout)
    state = json.load(open(BASE + "/state.json")) if os.path.exists(BASE + "/state.json") else {}
    new = []
    for key, (record_dir, path, size, why) in sorted(found.items()):
        die, t = key.split("/")
        if not record_dir:
            noview[key] = why
            continue
        mod = plans[die][t][0]
        _, width, height, db_sha, record_sha = req[die][t]
        od = "%s/views/%s/%s" % (BASE, die, t)
        target = os.path.join(od, mod + ".lef")
        identity = dict(record=os.path.basename(record_dir), archive_dir=record_dir,
                        record_sha256=record_sha, odb_sha256=db_sha, bytes=size, outline_um=[width, height])
        old = state.get(key, {})
        if (all(old.get(k) == v for k, v in identity.items()) and old.get("lef_sha256")
                and os.path.isfile(target) and os.path.getsize(target) == size):
            continue
        if dry_run:
            new.append(key)
            continue
        os.makedirs(od, exist_ok=True)
        lef_sha = fetch_lef(path, target, size)
        if lef_sha is None:
            noview[key] = "fetch failed or size mismatch"
            continue
        state[key] = dict(identity, lef_sha256=lef_sha, pulled=time.strftime("%FT%TZ", time.gmtime()))
        new.append(key)
    if not dry_run:
        for key in noview:                 # never leave a view of another database in place
            die, t = key.split("/")
            f = "%s/views/%s/%s/%s.lef" % (BASE, die, t, plans[die][t][0])
            if os.path.isfile(f):
                os.replace(f, f + ".not_counted")
            state.pop(key, None)
        with tempfile.NamedTemporaryFile(mode="w", dir=BASE, delete=False) as f:
            json.dump(state, f)
        os.replace(f.name, BASE + "/state.json")
        with open(BASE + "/NOVIEW.tsv", "w") as f:
            f.write("die/type\treason\n" + "".join("%s\t%s\n" % kv for kv in sorted(noview.items())))
    for die in plans:
        if dry_run:
            have = [t for t in plans[die] if die + "/" + t in found and found[die + "/" + t][0]]
        else:
            have = [t for t in plans[die] if die + "/" + t in state]
        inst = sum(plans[die][t][3] for t in have)
        tot = sum(v[3] for v in plans[die].values())
        mode = "eligible counted-record views" if dry_run else "installed counted-record views"
        print("VIEWPULL %s: %s %d/%d types, %d/%d instances; %s this run %d; no view %d" % (
            die, mode, len(have), len(plans[die]), inst, tot, "would pull" if dry_run else "pulled",
            sum(k.startswith(die + "/") for k in new), sum(k.startswith(die + "/") for k in noview)))


if __name__ == "__main__":
    main(sys.argv[1:])
