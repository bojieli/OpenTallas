#!/usr/bin/env python3
"""signed_store.py: the durable record store of counted sign-offs (COUNT-ARCHIVE-1, OWNER 2026-11-08 22:3x:
"the hosts are volatile and we cannot point anything from a counted record to inside the directory").

A counted record lives here and on AGIdock, never only on a fleet host:
  <coord>/signed-store/records/<id[:2]>/<id>.json.gz    one file per sign-off record (schema opentallas.signed_store.v1): die, rows, verdict,
      flow tag, src commit, the scan fields the counter needs, aliases (host:path copies), archive dir, files (rel path, size, sha256),
      the signoff.json and PROVENANCE.json themselves (gz+b64), routed netlist sha256, pin table.
  <agidock>:/archive/opentallas-signed-1106/_signed-store/store-<stamp>.tar.gz    a copy, never overwritten.

Counter: tools/release_tree_plan.py reads load_records() when OT_COUNT_SOURCE=store (no host walk, no ssh).
New sign-offs: ot-autoclean's archive step calls ingest() after a verified archive, with no agent.
Consumers: `stage` pushes signed views from the archive through localhost to a host dir (the AGIdock key is localhost only).

  signed_store.py show [--die D] [--key K]
  signed_store.py stage --host H --dest DIR --die D [--key K ...] [--classes v,spef,sdc,lef,lib,odb,def,gds] [--layout die_ci|raw]
  signed_store.py verify [--sample N]      re-hash archive files on AGIdock against the manifest
"""
import argparse
import base64
import fcntl
import gzip
import hashlib
import json
import os
import re
import zlib
import shlex
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HOME = os.path.expanduser("~")
STORE = os.environ.get("OT_SIGNED_STORE", os.path.join(HOME, "coord", "signed-store"))
RECORDS = "records"
SCHEMA = "opentallas.signed_store.v1"
ARCHIVE_ROOT = "/archive/opentallas-signed-1106"
AGIDOCK = ["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20",
           "-i", os.path.join(HOME, ".ssh/agidock_ot"), "ubuntu@155.103.253.53"]
SCAN_FIELDS = ("name", "top", "generated", "host", "pins_path", "src_commit", "flow_tag", "prov_file", "resign", "routed_db",
               "build_commit", "lec", "versioned", "resign_error", "legacy", "source_commit",
               "signed_period_ps")
CLASS_SUFFIX = {"v": (".v", ".v.gz"), "spef": (".spef", ".spef.gz"), "sdc": (".sdc",), "lef": (".lef",), "lib": (".lib", ".lib.gz"),
                "odb": (".odb",), "def": (".def", ".def.gz"), "gds": (".gds", ".gds.gz")}
DIE_CI_NAMES = ("6_final.v", "6_final.spef", "6_final.sdc")


def records_dir(store=None):
    return os.path.join(store or STORE, RECORDS)


def revoked_odb_shas(coord):
    """Exact routed DB identities excluded from the archive headline."""
    path = Path(coord) / "lanes/COUNT-REVOKED.tsv"
    try:
        lines = path.read_text().splitlines()
    except OSError:
        return set()
    keys = [line.split("\t", 3)[2].strip() for line in lines
            if not line.startswith("#") and line.count("\t") >= 3]
    return {key.partition(":")[2] for key in keys
            if re.fullmatch(r"(?:odb|odb_sha256):[0-9a-f]{64}", key)}


def entry_path(eid, store=None):
    return os.path.join(records_dir(store), eid[:2], eid + ".json.gz")


def blob(obj):
    return base64.b64encode(gzip.compress(json.dumps(obj, sort_keys=True).encode(), 9)).decode()


def unblob(s):
    return json.loads(gzip.decompress(base64.b64decode(s))) if s else None


def read_entry(p):
    with gzip.open(p, "rt") as fh:
        return json.load(fh)


def iter_entries(store=None):
    """Read each manifest entry independently in filesystem traversal order (the hub ingest keeps only what it needs; it does not hold the whole manifest)."""
    for dp, _, fns in os.walk(records_dir(store)):
        for fn in sorted(fns):
            if fn.endswith(".json.gz"):
                yield read_entry(os.path.join(dp, fn))


def read_manifest(store=None):
    """every store entry (one file per sign-off record; a removed file is a removed manifest row), sorted by ID"""
    return sorted(iter_entries(store), key=lambda e: e["id"])


def write_entry(e, store=None):
    """atomic; never rewrites an existing entry with different content (sign-off records are immutable, id = sha256 of signoff.json)"""
    p = entry_path(e["id"], store)
    data = gzip.compress((json.dumps(e, sort_keys=True) + "\n").encode(), 9, mtime=0)
    if os.path.exists(p):
        return False
    os.makedirs(os.path.dirname(p), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".e.")
    with os.fdopen(fd, "wb") as fh:
        fh.write(data)
    os.replace(tmp, p)
    return True


def store_lock(store=None):
    d = store or STORE
    os.makedirs(d, exist_ok=True)
    fh = open(os.path.join(d, ".lock"), "w")
    fcntl.flock(fh, fcntl.LOCK_EX)
    return fh


def _alias_split(a):
    h, _, p = a.partition(":")
    return h, p


def _gate():
    """merged_drc_gate.py: beside this file (the flat hub tool copy) or in ../autopilot (a checkout)"""
    import importlib.util
    here = os.path.dirname(os.path.abspath(__file__))
    for p in (os.path.join(here, "merged_drc_gate.py"), os.path.join(here, "..", "autopilot", "merged_drc_gate.py")):
        if os.path.isfile(p):
            spec = importlib.util.spec_from_file_location("merged_drc_gate", p)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            return m
    raise RuntimeError("merged_drc_gate.py not found beside %s or in ../autopilot" % here)


def stored_mgd_need(e):
    """OWNER 11-30: the record sha of a stored sign-off that counts only with a merged-DRC PASS, else None.  The store's scan fields never carried
    it, so every stored record of a new macro block counted without the check (RECORDS 12-01).  Only records generated since the rule are decoded."""
    gen = str((e.get("scan") or {}).get("generated") or e.get("generated") or "")
    if not re.match(r"\d{4}-\d{2}-\d{2}", gen):
        return e["id"]            # no readable date: the rule's start cannot be ruled out, so the record needs the check (fail closed; the hub's flat copy let it count)
    if gen < "2026-11-29":
        return None
    try:
        record = unblob(e.get("signoff_json"))
    except (OSError, ValueError, TypeError, AttributeError, EOFError, zlib.error):
        record = None
    if not isinstance(record, dict):
        return e["id"]            # the blob cannot be decoded: whether it needs the check cannot be told, so it needs it (fail closed)
    return e["id"] if _gate().mgd_needed(record) else None


def load_records(store=None, eligible=None):
    """-> (records, pins): one scan-format record per alias (the same dicts scan_host returned, so RETIRED / COUNT-REVOKED /
    COUNT-CREDIT keep working on their host:path keys) and pins {(scan_host, pins_path): stored pin table}.  No host is read."""
    recs, pins = [], {}
    gate = _gate()
    sidecar = gate.load_record_dbs(os.path.join(os.path.dirname(os.path.abspath(store or STORE)), "lanes", "RECORD-DB.tsv"))
    for e in read_manifest(store):
        if str(e.get("origin", "")).startswith("origin/main:"):
            continue                                # counted from the git tree (main_records); the entry holds its archive copy
        if eligible is not None and e.get("signoff_json"):
            try:
                record = unblob(e["signoff_json"])
            except (OSError, EOFError, ValueError):
                continue
            if not isinstance(record, dict) or not eligible(record):
                continue
        s = {k: e["scan"][k] for k in SCAN_FIELDS if k in (e.get("scan") or {})}
        p = e.get("pins")
        odb_shas = {f[2] for f in (e.get("files") or []) if len(f) >= 3 and os.path.basename(f[0]) == "6_final.odb"}
        odb_sha = next(iter(odb_shas)) if len(odb_shas) == 1 else None
        if not odb_sha:                # a RE-SIGN stores no database file: the record (or the sidecar) names the database it judged
            try:
                own = unblob(e["signoff_json"]) if e.get("signoff_json") else None
                own = json.loads(own) if isinstance(own, (str, bytes)) else own
            except (OSError, EOFError, ValueError):
                own = None
            odb_sha = gate.record_db_sha(own, e.get("id") or "", sidecar)
        need = stored_mgd_need(e)
        for a in e.get("aliases") or [e["origin"]]:
            h, ap = _alias_split(a)
            r = dict(s, path=ap, scan_host=h, store_id=e["id"], archive=e.get("archive"), netlist_sha=e.get("netlist_sha"))
            if odb_sha:
                r["odb_sha"] = odb_sha
            if need:
                r["mgd_need"] = need
            r.setdefault("versioned", bool(r.get("src_commit") and r.get("flow_tag")))
            recs.append(r)
            if p is not None and r.get("pins_path"):
                pins[(h, r["pins_path"])] = p
    return recs, pins


def entry_files(e, classes=None):
    """[[rel, size, sha, archive base]]: the unit's files, then the extra archived sets (routed views found outside the unit)"""
    fl = [list(f[:3]) + [e["archive"]] for f in e.get("files") or []]
    for x in e.get("extra") or []:
        fl += [list(f[:3]) + [x["archive"]] for f in x["files"]]
    if classes:
        suf = tuple(y for c in classes for y in CLASS_SUFFIX[c])
        fl = [f for f in fl if f[0].endswith(suf)]
    return fl


def add_extra(eid, archive, files, note, store=None):
    """add an archived file set to an entry (the record itself stays immutable: only 'extra' grows); an extra with the same note is not added twice"""
    p = entry_path(eid, store)
    with store_lock(store):
        e = read_entry(p)
        if any(x.get("note") == note for x in e.get("extra") or []):
            return False
        e.setdefault("extra", []).append(dict(archive=archive, files=files, note=note))
        data = gzip.compress((json.dumps(e, sort_keys=True) + "\n").encode(), 9, mtime=0)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".e.")
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp, p)
    return True


def late_provenance(eid, scan, prov_json, archive, files, store=None, changed_logs=(), pins=None):
    """COUNT-ARCHIVE-2 11-09: a re-sign writes PROVENANCE.json (and lec/) after signoff.json; an ingest that ran in between stored
    the record without them, so the counter saw it unversioned (QC NK nk_eco2_resign_fc, 02:08 vs 03:26).  Same sign-off (same id):
    take the scan fields and provenance once, and the new unit files as an archived extra set.  Only for an entry that is not
    versioned yet (no provenance, or an unversioned one); a versioned provenance is never replaced.  -> True when the entry changed."""
    p = entry_path(eid, store)
    with store_lock(store):
        e = read_entry(p)
        # 11-09 07:0x: an entry whose stored provenance is UNVERSIONED (no flow tag + src commit; e.g. the kit's own
        # i1/PROVENANCE.json taken before the re-sign wrote resign_gj/PROVENANCE.json, HBM rootg1c) also takes the fresh,
        # versioned one; the old one is kept in late_provenance.replaced.  A versioned provenance is never replaced.
        if (e.get("flow_tag") and e.get("src_commit")) or not scan.get("prov_file") or not prov_json:
            return False
        if not (scan.get("flow_tag") and scan.get("src_commit")) or scan.get("prov_file") == e.get("prov_file"):
            return False
        replaced = dict(prov_file=e.get("prov_file"), provenance_json=e.get("provenance_json")) if e.get("provenance_json") else None
        e["scan"] = dict(e.get("scan") or {}, **{k: scan[k] for k in SCAN_FIELDS if k in scan})
        for k in ("flow_tag", "src_commit", "prov_file"):
            if scan.get(k) is not None:
                e[k] = scan[k]
        e["provenance_json"] = blob(prov_json)
        # 11-09 17:4x (HBM smk): an entry ingested from a copy without its routed DB has no pin table; the late copy's own
        # pins (read on its host from the routed DEF it names) fill it, never replace one
        if pins is not None and e.get("pins") is None:
            e["pins"] = pins
        note = "late-provenance %s" % time.strftime("%F %T %Z")
        if files:
            e.setdefault("extra", []).append(dict(archive=archive, files=files, note=note))
        e["late_provenance"] = dict(time=time.strftime("%F %T %Z"), prov_file=scan["prov_file"], files=len(files or []),
                                    changed_logs_kept_first_version=list(changed_logs), replaced=replaced)
        data = gzip.compress((json.dumps(e, sort_keys=True) + "\n").encode(), 9, mtime=0)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".e.")
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp, p)
    return True


def pins_doc(p):
    """a fetch_rec_pins value as stored in an entry (shape tuples -> lists)"""
    return dict(p, shapes={k: [list(q) for q in v] for k, v in p["shapes"].items()}) if p and p.get("shapes") else p


def set_pins(eid, pins, store=None):
    """fill an entry's missing pin table (11-09 backfill of late-provenance entries); an existing one is never replaced -> True when set"""
    p = entry_path(eid, store)
    with store_lock(store):
        e = read_entry(p)
        if e.get("pins") is not None or pins is None:
            return False
        e["pins"] = pins
        data = gzip.compress((json.dumps(e, sort_keys=True) + "\n").encode(), 9, mtime=0)
        fd, tmp = tempfile.mkstemp(dir=os.path.dirname(p), prefix=".e.")
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp, p)
    return True


def find_entries(die, keys=None, entries=None):
    es = read_manifest() if entries is None else entries
    keys = set(keys or ())
    out = []
    for e in es:
        rows = [r for r in e.get("rows") or [] if r.get("die") == die]
        if rows and (not keys or keys & {r["key"] for r in rows}):
            out.append(e)
    return out


COLLECT_PY = r"""
import json, os, sys
out = {}
for p in sys.stdin.read().split("\n"):
    if not p:
        continue
    o = {}
    try:
        o["signoff"] = open(p).read()
    except OSError as e:
        out[p] = {"err": str(e)[:100]}
        continue
    q = os.path.dirname(p)
    for _ in range(7):
        f = os.path.join(q, "PROVENANCE.json")
        if os.path.exists(f):
            o["prov"], o["prov_file"] = open(f).read(), f
            break
        q = os.path.dirname(q)
    out[p] = o
print(json.dumps(out))
"""


def _rtp():
    """the counter module (scan and pin logic), in host-reading mode whatever the live source is"""
    sys.path.insert(0, os.path.join(HOME, "coord", "tools"))
    import release_tree_plan as rtp
    rtp.SIGNED_SOURCE = "hosts"
    return rtp


def netlist_of(rec, shas):
    """sha256 of the record's routed 6_final.v, the same file rec_netlist_sha reads; shas = {abs path: [size, sha]}"""
    if rec.get("routed_db"):
        v = shas.get(os.path.join(os.path.dirname(rec["routed_db"]), "6_final.v"))
        return v[1] if v else None
    base = os.path.dirname(os.path.dirname(rec["path"])) + "/run/results/"
    c = [v for p, v in shas.items() if p.startswith(base) and p.endswith("/base/6_final.v")]
    return c[0][1] if len(c) == 1 else None


def ingest(host, shas, archive_base, runner=None, store=None, rtp=None, aliases=None, kind="auto-archive"):
    """called by the auto-archive after a verified copy (shas = {abs path: [size, sha256]} of the archived unit).  One store entry per
    SIGNED record in the unit, using the counter's own scan and pin code on the host.  Unsigned records and known ids are skipped."""
    rtp = rtp or _rtp()
    run = runner or (lambda cmd, inp: subprocess.run(host_argv(host) + [cmd], input=inp, capture_output=True, text=True, timeout=600))
    paths = sorted(p for p in shas if os.path.basename(p) == "signoff.json" or p.endswith(".signoff.json"))
    if not paths:
        return []
    r = run("python3 -I -c %s" % shlex.quote(rtp.SCAN_PY), "\n".join(paths) + "\nOT_WALK_RC=0\n")
    recs = json.loads(r.stdout.strip().splitlines()[-1]) if r.stdout.strip() else []
    if not recs:
        return []
    c = run("python3 -I -c %s" % shlex.quote(COLLECT_PY), "\n".join(x["path"] for x in recs) + "\n")
    texts = json.loads(c.stdout)
    for x in recs:
        x["scan_host"] = host
    hosts0 = rtp.HOSTS
    rtp.HOSTS = [host]
    try:
        pin = rtp.fetch_rec_pins(recs)
    finally:
        rtp.HOSTS = hosts0
    done = []
    with store_lock(store):
        for x in recs:
            t = texts.get(x["path"]) or {}
            if "signoff" not in t:
                continue
            d = json.loads(t["signoff"])
            p = pin.get((host, x.get("pins_path")))
            e = dict(schema=SCHEMA, id=hashlib.sha256(t["signoff"].encode()).hexdigest(), origin="%s:%s" % (host, x["path"]), rows=[],
                     verdict=d.get("verdict"), local_verdict=d.get("local_verdict"), flow_tag=x.get("flow_tag"), src_commit=x.get("src_commit"),
                     generated=x.get("generated"), name=x.get("name"), top=x.get("top"), scan={k: x[k] for k in SCAN_FIELDS if k in x},
                     aliases=sorted(set((aliases or {}).get(x["path"], []) + ["%s:%s" % (host, x["path"])])), archive=archive_base,
                     files=[[f.lstrip("/"), v[0], v[1]] for f, v in sorted(shas.items())], bytes=sum(v[0] for v in shas.values()),
                     netlist_sha=netlist_of(x, shas), pins=dict(p, shapes={k: [list(q) for q in v] for k, v in p["shapes"].items()}) if p and p.get("shapes") else p,
                     signoff_json=blob(d), provenance_json=blob(json.loads(t["prov"])) if t.get("prov") else None, prov_file=t.get("prov_file"),
                     ingest=dict(kind=kind, source="archive" if str(kind).startswith("archive") else "host", time=time.strftime("%F %T %Z")))
            if write_entry(e, store):
                done.append(e["id"])
    return done


def host_argv(host):
    return ["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host]


# INGEST-LIB-ZST: runs ON the archive host, cwd = the entry's archive base.  stdin = JSON {rel: plain size}; stdout = a tar of the PLAIN bytes.  A file that exists as <rel> is added as is;
# else <rel>.zst is decompressed into the stream (declared size = the plain size).  A broken .zst, a missing file, or a size that is not the plain size ends the tar with an error: exit 1.
ARCHIVE_TAR_PY = r"""
import json, os, subprocess, sys, tarfile
want = json.load(sys.stdin)
tf = tarfile.open(fileobj=sys.stdout.buffer, mode="w|")
for rel, size in want.items():
    if os.path.isfile(rel):
        tf.add(rel, arcname=rel, recursive=False)
    elif os.path.isfile(rel + ".zst"):
        pr = subprocess.Popen(["zstd", "-dc", "--", rel + ".zst"], stdout=subprocess.PIPE)
        st = os.stat(rel + ".zst")                           # the .zst carries the original's mtime and mode (the compress step copies them)
        ti = tarfile.TarInfo(rel); ti.size = int(size); ti.mode = st.st_mode & 0o7777; ti.mtime = int(st.st_mtime)
        tf.addfile(ti, pr.stdout)
        if pr.stdout.read(1):                                # the declared size is SMALLER than the real one: stop, do not wait on a writer that blocks on a full pipe
            pr.kill(); pr.wait(); sys.exit("size mismatch (stored file is longer than declared) " + rel)
        if pr.wait() != 0:
            sys.exit("broken zst " + rel)
    else:
        sys.exit("missing " + rel)
tf.close()
"""

# the archive-side check of "sha  name" lines (stdin): the plain file when it is there, else <name>.zst through zstd -dc.  Prints the failing names, exit 1.
ARCHIVE_CHECK_PY = r"""
import hashlib, os, subprocess, sys
bad = []
for ln in sys.stdin:
    sha, _, name = ln.rstrip("\n").partition("  ")
    if not name:
        continue
    h = hashlib.sha256()
    if os.path.isfile(name):
        with open(name, "rb") as fh:
            for b in iter(lambda: fh.read(1 << 22), b""):
                h.update(b)
    elif os.path.isfile(name + ".zst"):
        pr = subprocess.Popen(["zstd", "-dc", "--", name + ".zst"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        for b in iter(lambda: pr.stdout.read(1 << 22), b""):
            h.update(b)
        if pr.wait() != 0:
            bad.append(name + ": broken .zst"); continue
    else:
        bad.append(name + ": missing"); continue
    if h.hexdigest() != sha:
        bad.append(name + ": FAILED")
for b in bad:
    print(b)
sys.exit(1 if bad else 0)
"""


def stream_files(entry, host, destdir, files, rename=None, throttle="", timeout=7200):
    """archive -> localhost -> host:destdir, verified by sha256 on the host.  files = [[rel, size, sha, archive base]], one base; rename {rel: name}"""
    base = files[0][3] if files and len(files[0]) > 3 else entry["archive"]
    rels = [f[0] for f in files]
    # INGEST-LIB-ZST: the archive side is a small python tar writer: a file that is stored as <rel>.zst goes out as its PLAIN bytes (size = the entry's plain size)
    src = f"cd {shlex.quote(base)} && python3 -I -c {shlex.quote(ARCHIVE_TAR_PY)}"
    dst = f"mkdir -p {shlex.quote(destdir)} && tar -C {shlex.quote(destdir)} -xf -"
    p1 = subprocess.Popen(AGIDOCK + [src], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    p2 = subprocess.Popen(host_argv(host) + [dst], stdin=p1.stdout, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    p1.stdin.write(json.dumps({f[0]: f[1] for f in files}).encode()); p1.stdin.close()
    p1.stdout.close()
    out, err = p2.communicate(timeout=timeout)
    if p1.wait(60) or p2.returncode:
        raise RuntimeError(f"stream {base} -> {host}:{destdir} failed: {err.decode(errors='replace')[-200:]}")
    want = {os.path.join(destdir, (rename or {}).get(f[0], f[0])): f[2] for f in files}
    if rename:
        mv = "; ".join(f"mv -f {shlex.quote(os.path.join(destdir, r))} {shlex.quote(os.path.join(destdir, n))}" for r, n in rename.items())
        subprocess.run(host_argv(host) + [f"mkdir -p {shlex.quote(destdir)} && {mv}"], check=True, timeout=120)
    chk = "\n".join(f"{sha}  {p}" for p, sha in want.items()) + "\n"
    r = subprocess.run(host_argv(host) + ["sha256sum --quiet -c -"], input=chk, text=True, capture_output=True, timeout=7200)
    if r.returncode:
        raise RuntimeError(f"sha mismatch on {host}: {r.stdout[-300:]}")
    return len(want)


def stage(args):
    """push the signed views of rows to host:dest.  layout die_ci: <dest>/<die>/<type>/6_final.{v,spef,sdc} (die_ci.resolve_view);
    raw: <dest>/<key>/<archive-relative path>.  Writes <dest>/.../FETCHED.json with manifest id, archive and sha list."""
    entries = find_entries(args.die, args.key)
    if not entries:
        raise SystemExit(f"no store entries for die {args.die} keys {args.key}")
    classes = args.classes.split(",") if args.classes else ["v", "spef", "sdc", "lef", "lib"]
    done = 0
    for e in entries:
        keys = [r["key"] for r in e["rows"] if r.get("die") == args.die and (not args.key or r["key"] in args.key)]
        fl = entry_files(e, classes)
        if args.layout == "die_ci":
            names = {}
            for f in fl:
                b = os.path.basename(f[0])
                if b in DIE_CI_NAMES and b not in names.values():
                    names[f[0]] = b
            fl = [f for f in fl if f[0] in names]
            for k in keys:
                d = os.path.join(args.dest, args.die, k)
                for base in {f[3] for f in fl}:
                    sub = [f for f in fl if f[3] == base]
                    stream_files(e, args.host, d, sub, {f[0]: names[f[0]] for f in sub})
                done += 1
        else:
            for k in keys:
                d = os.path.join(args.dest, k)
                for base in {f[3] for f in fl}:
                    stream_files(e, args.host, d, [f for f in fl if f[3] == base])
                done += 1
    print(f"stage: {done} rows to {args.host}:{args.dest}")
    return 0


def verify(args):
    entries = read_manifest()
    if args.sample:
        import random
        random.seed(int(time.time()))
        entries = random.sample(entries, min(args.sample, len(entries)))
    bad = 0
    n = 0
    for e in entries:
        fl = entry_files(e)
        n += len(fl)
        fail = ""
        for base in sorted({f[3] for f in fl}):
            chk = "\n".join(f"{f[2]}  {f[0]}" for f in fl if f[3] == base) + "\n"
            r = subprocess.run(AGIDOCK + [f"cd {shlex.quote(base)} && nice -n 15 python3 -I -c {shlex.quote(ARCHIVE_CHECK_PY)}"], input=chk,
                               capture_output=True, text=True, timeout=7200)
            if r.returncode:
                fail += f" {base}: {r.stdout[:300]}{r.stderr[:200]}"
        if fail:
            bad += 1
            print(f"MISMATCH {e['id']}{fail}")
    print(f"verify: {len(entries)} entries, {n} files, {bad} entries with mismatches")
    return 1 if bad else 0


def show(args):
    for e in read_manifest():
        rows = e.get("rows") or []
        if args.die and not any(r.get("die") == args.die for r in rows):
            continue
        if args.key and not any(r.get("key") == args.key for r in rows):
            continue
        print(json.dumps({k: e.get(k) for k in ("id", "rows", "verdict", "flow_tag", "src_commit", "archive", "origin")}), f"files {len(e.get('files') or [])}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show"); s.add_argument("--die"); s.add_argument("--key")
    s = sub.add_parser("stage"); s.add_argument("--host", required=True); s.add_argument("--dest", required=True); s.add_argument("--die", required=True)
    s.add_argument("--key", action="append"); s.add_argument("--classes"); s.add_argument("--layout", choices=("die_ci", "raw"), default="raw")
    s = sub.add_parser("verify"); s.add_argument("--sample", type=int)
    a = ap.parse_args(argv)
    return {"show": show, "stage": stage, "verify": verify}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
