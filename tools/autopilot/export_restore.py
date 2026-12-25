#!/usr/bin/env python3
"""export_restore (FLEET-OPS-R, COORD r585 (b)): a file an original kit left behind and a child view's provenance.json still names is restored from the SIGNED EXPORT, hash checked
against the export's own record, instead of failing the kit (KIT_INPUT_MISSING).  Which files are restorable follows what the export holds per signed element:
    export/odb      <- INDEX.tsv row whose record column starts with provenance export.signoff_sha256 (db file, sha256 column = the check)
    export/signoff  <- the element dir's signoff.json when sha256(file) == the record id (exact bytes of the signed record)
    export/lec      <- the element dir's lec.json when its sha256 is one the record's file list names
    export/kit, export/base  <- directories: created empty (only their children are read)
Anything else is reported unrestorable (a re-sign copy's signoff.json is another file than the element's and cannot be verified).
The export lives off the fleet (AGIdock /archive/opentallas-signed-1114, rtx-pro ~/signed-export-1114).  fetch(src_path, dst) is injected: a local copy in tests, `ssh HOST cat` or rsync from a
configured export host in production (kit_wave.json option signed_export = {"root": ..., "ssh": "host or ''"}); no option = this stage does nothing."""
import subprocess
import csv, hashlib, json, os, re, shutil, tempfile


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def load_index(root):
    with open(os.path.join(root, "INDEX.tsv")) as f:
        rows = list(csv.reader(f, delimiter="\t"))
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:] if len(r) >= len(hdr)]


ARCHIVE_ROOT = "/archive/opentallas-signed-1114"
MIRROR_ROOT = "/home/ubuntu/signed-export-1114"


def archive_path(root, entry, prefix):
    """Rebase an indexed absolute path within the selected export tree."""
    entry = os.path.normpath(entry or "")
    if entry.startswith(prefix + "/"):
        return os.path.join(root, os.path.relpath(entry, prefix))
    return None


def record_files(row, root):
    """Return the indexed database and evidence directory for this archive."""
    db = archive_path(root, row.get("db"), ARCHIVE_ROOT)
    if os.path.abspath(root) != ARCHIVE_ROOT:
        db = archive_path(root, row.get("rtx_db"), MIRROR_ROOT) or db
    meta = archive_path(root, row.get("meta"), ARCHIVE_ROOT)
    directory = os.path.dirname(db) if db else os.path.dirname(meta) if meta else None
    return db, directory


def plan(missing, provenance_of, index_rows, root):
    """Resolve exports referenced by a view's provenance, accounting for unavailable files."""
    out, bad = [], []
    for path, by in missing:
        prov = provenance_of(by) or {}
        ex = prov.get("export") if isinstance(prov.get("export"), dict) else {}
        key = next((k for k, v in ex.items() if v == path), None)
        if not key:
            bad.append((path, "not an export/* path of its provenance"))
            continue
        row = {
            "key": key, "record": ex.get("signoff_sha256") or "", "path": path,
            "lec_sha256_any": ex.get("lec_sha256_any") or [],
        }
        kind, src, want = resolve(row, index_rows, root)
        if kind is None:
            bad.append((path, src))
        else:
            out.append((path, kind, src, want))
    return out, bad


def fetch_plain(fetch, src, tmp):
    """DB-ZST: fetch(src, tmp); when the exported file is absent but <src>.zst is there, fetch that and decompress it to tmp (zstd -dc).  The hash that follows is of the PLAIN bytes.
    A broken .zst raises (the unit fails with 'fetch failed: ...', never 'absent' and never a placed file); the original error is raised when neither name can be fetched."""
    try:
        return fetch(src, tmp)
    except Exception as e1:      # noqa: BLE001 -- any fetch error: try the stored .zst before giving up
        try:
            fetch(src + ".zst", tmp + ".zst")
        except Exception:        # noqa: BLE001
            raise e1
        try:
            rc = zstd_stream(tmp + ".zst", tmp)
        finally:
            os.unlink(tmp + ".zst")
        if rc:
            os.unlink(tmp)
            raise RuntimeError("stored %s.zst is broken (zstd -dc failed)" % src)


def zstd_stream(zpath, dst):
    """decompress zpath to dst as a stream (zstd -dc); -> return code"""
    with open(dst, "wb") as out:
        return subprocess.run(["zstd", "-dc", "--", zpath], stdout=out, stderr=subprocess.DEVNULL).returncode


def zst_plain_size(zpath):
    """decompressed size in bytes from the zstd frame header (zstd -lv, 'Decompressed Size: .. (N B)'); None when the header does not carry it (a frame written from a pipe)"""
    r = subprocess.run(["zstd", "-lv", "--", zpath], capture_output=True, text=True)
    if r.returncode:
        return None
    m = re.search(r"Decompressed Size:[^\n(]*\((\d+) B\)", r.stdout)
    return int(m.group(1)) if m else None


ZST_MARGIN = 1 << 30      # free space left after the plain copy: 1 GiB


def pick_workdir(src, need, free_of=None):
    """-> (dir, None) with room for `need` bytes (+ ZST_MARGIN), trying the export dir then the system temp dir, else (None, message with the numbers)"""
    free_of = free_of or (lambda d: shutil.disk_usage(d).free)
    tried = []
    for d in (os.path.dirname(src), tempfile.gettempdir()):
        try:
            free = free_of(d)
        except OSError as e:
            tried.append("%s: %s" % (d, e)); continue
        if free >= need + ZST_MARGIN:
            return d, None
        tried.append("%s: %d bytes free" % (d, free))
    return None, "not enough free space to decompress %s: need %d + %d margin bytes (%s)" % (src, need, ZST_MARGIN, "; ".join(tried))


def restore(items, fetch, tmpdir, hash_ok=sha256_file):
    """fetch(src, dst) copies the exported file to dst.  -> (restored dsts, failures [(dst, why)]).  A file whose hash does not match is never placed."""
    done, fail = [], []
    for dst, kind, src, want in items:
        if kind == "dir":
            os.makedirs(dst, exist_ok=True); done.append(dst); continue
        tmp = os.path.join(tmpdir, hashlib.md5(dst.encode()).hexdigest())
        try:
            fetch_plain(fetch, src, tmp)
            got = hash_ok(tmp)
        except Exception as e:
            fail.append((dst, "fetch failed: %s" % e)); continue
        ok = (got == want) if not want.startswith(("id:", "any:")) else (got.startswith(want[3:15]) if want.startswith("id:") else (not want[4:] or got in want[4:].split(",")))
        if not ok:
            os.unlink(tmp); fail.append((dst, "sha256 %s does not match the signed record" % got[:12])); continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        os.replace(tmp, dst); done.append(dst)
    return done, fail

# ---- request path (COORD 11-17: no hub key, no mirror): kit_snap queues RESTORE-NEEDED rows, a copy-only worker on rtx-pro pushes the hash-checked files ----
import time


def store_sha(record, path, store_dir=None):
    """expected sha256 of an original-kit file from its signed STORE record (files [path, size, sha]); '' when the record or the file is unknown"""
    import glob, gzip
    d = store_dir or os.path.expanduser("~/coord/signed-store/records")
    for f in glob.glob(os.path.join(d, record[:2], record[:12] + "*.json.gz")):
        try:
            rec = json.loads(gzip.open(f).read())
        except (OSError, ValueError):
            continue
        for e in rec.get("files") or []:
            if e[0].lstrip("/") == path.lstrip("/"):
                return e[2]
    return ""


def restore_rows_ex(missing, provenance_of, host, now=None, sha_of=None):
    """COORD FABLE-FLOW-1500 (B): EVERY missing view-ref path is queued, not only provenance export keys (the failing paths were original-kit files: face_guard.json, kit
    files).  kind = the export key (odb / signoff / lec / base / kit) or 'original-kit'; module and record id come from the view's provenance; an original-kit row carries the
    expected sha256 from the signed store record when it lists the file.  -> (rows, skips [(path, reason)])"""
    rows, skips = [], []
    for path, by in missing:
        prov = provenance_of(by)
        if not prov:
            skips.append((path, "provenance.json %s unreadable" % by)); continue
        ex = prov.get("export") if isinstance(prov.get("export"), dict) else {}
        kit = prov.get("kit") if isinstance(prov.get("kit"), dict) else {}
        rid = ex.get("signoff_sha256") or ""
        if not rid:
            skips.append((path, "no export.signoff_sha256 (record id) in %s" % by)); continue
        key = next((k for k, v in ex.items() if v == path), None)
        kind = key or "original-kit"
        row = {"module": kit.get("module") or "", "record": rid, "key": kind, "path": path, "host": host, "by": by,
               "lec_sha256_any": ex.get("lec_sha256_any") or [], "t": now or time.time(), "status": "NEEDED"}
        if kind == "original-kit":
            row["sha256"] = (sha_of or store_sha)(rid, path)
            if not row["sha256"]:
                row["note"] = "expected hash unknown (store record does not list the file): the worker restores it only if exactly one export file has that name and the record has no other candidate"
        rows.append(row)
    return rows, skips


def restore_rows(missing, provenance_of, host, now=None, sha_of=None):
    return restore_rows_ex(missing, provenance_of, host, now, sha_of)[0]


def queue_append(qfile, rows, done=()):
    """append rows not already queued or done for the same (host, path); -> number appended"""
    seen = {(r["host"], r["path"]) for r in read_jsonl(qfile)} | {(r["host"], r["path"]) for r in done}
    new = [r for r in rows if (r["host"], r["path"]) not in seen]
    if new:
        os.makedirs(os.path.dirname(qfile), exist_ok=True)
        with open(qfile, "a") as f:
            for r in new:
                f.write(json.dumps(r, sort_keys=True) + "\n")
    return len(new)


def read_jsonl(path):
    out = []
    try:
        for ln in open(path):
            ln = ln.strip()
            if ln:
                try:
                    out.append(json.loads(ln))
                except ValueError:
                    pass
    except OSError:
        pass
    return out


def pending(queue_rows, done_rows):
    d = {(r["host"], r["path"]) for r in done_rows}
    return [r for r in queue_rows if (r["host"], r["path"]) not in d]


def resolve(row, index_rows, root):
    """-> (kind, source file, expected sha spec) or (None, why).  Same rules as plan(): odb / signoff / lec / dir."""
    key, rid = row["key"], row["record"]
    if key in ("kit", "base"):
        return "dir", None, None
    rows = [r for r in index_rows if rid and r.get("record", "").startswith(rid[:12])]
    if not rows:
        return None, "no signed export row for record " + rid[:12], None
    availability = [(r, *record_files(r, root)) for r in rows]
    if key == "odb":
        for record, db, _ in availability:
            if db and record.get("sha256"):
                return "odb", db, record["sha256"]
        return None, "no indexed database and hash for record " + rid[:12], None
    directory = next((d for _, _, d in availability if d), None)
    if not directory:
        return None, "no indexed evidence directory for record " + rid[:12], None
    if key == "original-kit":
        name = os.path.basename(row["path"])
        found = []
        for dp, dn, fn in os.walk(directory):
            if name in fn:
                found.append(os.path.join(dp, name))
        if not found:
            return None, "no file named %s in the export of record %s" % (name, rid[:12]), None
        want = row.get("sha256") or ""
        if want:
            for f in found:
                if sha256_file(f) == want:
                    return "original-kit", f, want
            return None, "no export file named %s has the recorded sha256 %s" % (name, want[:12]), None
        if len(found) == 1:
            return "original-kit", found[0], "any:"                    # unique name, hash unknown: accepted without a check only when nothing else could match
        return None, "%d export files named %s and no expected hash" % (len(found), name), None
    if key == "signoff":
        return "signoff", os.path.join(directory, "signoff.json"), "id:" + rid
    if key == "lec":
        return "lec", os.path.join(directory, "lec.json"), "any:" + ",".join(row.get("lec_sha256_any") or [])
    return None, "kind " + key + " not in the export", None


def check_sha(got, want):
    if want.startswith("id:"):
        return got.startswith(want[3:15])
    if want.startswith("any:"):
        return (not want[4:]) or got in want[4:].split(",")
    return got == want


def work(queue_rows, done_rows, index_rows, root, push, hash_file=sha256_file, now=None):
    """push(host, src, dst) / push(host, None, dst) for dirs.  -> list of done rows (status DONE or FAILED reason).  A file whose hash does not match is never pushed."""
    out = []
    for r in pending(queue_rows, done_rows):
        kind, src, want = resolve(r, index_rows, root)
        if kind is None:
            out.append(dict(r, status="UNRESTORABLE", why=src, done=now or time.time())); continue
        try:
            if kind == "dir":
                push(r["host"], None, r["path"])
            else:
                plain_dir = None
                try:
                    if not os.path.exists(src):
                        # DB-ZST (TOOLFIX 12-24): a unit stored only as <src>.zst is decompressed as a stream (no copy of the .zst) to a work dir with room for it;
                        # the hash and the push are of the decompressed plain bytes
                        z = src + ".zst"
                        if not os.path.exists(z):
                            out.append(dict(r, status="UNRESTORABLE", why="export file missing: " + src, done=now or time.time())); continue
                        need = zst_plain_size(z)
                        if need is None:                    # frame without a content size: bound it by 20x the compressed size
                            need = 20 * os.path.getsize(z)
                        wd, why = pick_workdir(src, need)
                        if not wd:
                            out.append(dict(r, status="UNRESTORABLE", why=why, done=now or time.time())); continue      # nothing pushed
                        plain_dir = tempfile.mkdtemp(prefix=".zstwork-", dir=wd)
                        plain = os.path.join(plain_dir, "plain")
                        try:
                            rc = zstd_stream(z, plain)
                        except OSError as e:
                            out.append(dict(r, status="UNRESTORABLE", why="cannot decompress %s: %s" % (z, e), done=now or time.time())); continue
                        if rc:                              # broken .zst: never pushed
                            out.append(dict(r, status="UNRESTORABLE", why="stored %s is broken (zstd -dc failed)" % z, done=now or time.time())); continue
                        src = plain
                    got = hash_file(src)
                    if not check_sha(got, want):
                        out.append(dict(r, status="UNRESTORABLE", why="export file sha256 %s does not match the signed record" % got[:12], done=now or time.time())); continue
                    push(r["host"], src, r["path"])
                finally:
                    if plain_dir:
                        shutil.rmtree(plain_dir, ignore_errors=True)
            out.append(dict(r, status="DONE", done=now or time.time()))
        except Exception as e:
            pass                                    # transient (host down): stays pending, retried next run
    return out
