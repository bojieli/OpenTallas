#!/usr/bin/env python3
"""export_restore (FLEET-OPS-R, COORD r585 (b)): a file an original kit left behind and a child view's provenance.json still names is restored from the SIGNED EXPORT, hash checked
against the export's own record, instead of failing the kit (KIT_INPUT_MISSING).  Which files are restorable follows what the export holds per signed element:
    export/odb      <- looked up by DATABASE sha256 (db_sources): the sha the request names, else the one sha the INDEX.tsv rows of record export.signoff_sha256 agree on
    export/signoff  <- the element dir's signoff.json when sha256(file) == the record id (exact bytes of the signed record)
    export/lec      <- the element dir's lec.json when its sha256 is one the record's file list names
    export/kit, export/base  <- directories: created empty (only their children are read)
Anything else is reported unrestorable (a re-sign copy's signoff.json is another file than the element's and cannot be verified).
The export lives off the fleet (AGIdock /archive/opentallas-signed-1114, rtx-pro ~/signed-export-1114).  fetch(src_path, dst) is injected: a local copy in tests, `ssh HOST cat` or rsync from a
configured export host in production (kit_wave.json option signed_export = {"root": ..., "ssh": "host or ''"}); no option = this stage does nothing."""
import subprocess
import csv, hashlib, json, os, re, shlex, shutil, tempfile


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def load_index(root, name="INDEX.tsv"):
    with open(os.path.join(root, name)) as f:
        return parse_index(f)


def parse_index(lines):
    rows = list(csv.reader(lines, delimiter="\t"))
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


SIDE_STORES = ("/archive/opentallas-trials-1223", "/archive/opentallas-signed-1106")      # beside the export on the archive host: INDEX.tsv names databases there too (by-sha store)
SHA = re.compile(r"[0-9a-f]{64}\Z")


def rebase(entry, root):
    """an absolute path from an index column -> the same file below `root`; the side stores exist on the archive host only.  None for anything else (never a path outside the stores)."""
    for prefix in (ARCHIVE_ROOT, MIRROR_ROOT):
        p = archive_path(root, entry, prefix)
        if p:
            return p
    entry = os.path.normpath(entry or "")
    if os.path.abspath(root) == ARCHIVE_ROOT and entry.startswith(tuple(s + "/" for s in SIDE_STORES)):
        return entry
    return None


def load_corrections(path):
    """ARCHIVE-INDEX-CORRECTIONS.tsv (kept on the hub, the archive itself is not edited): rows of INDEX.tsv whose name is not the design in the database.  -> [dict]"""
    with open(path) as f:
        return parse_corrections(f.read())


def parse_corrections(text):
    rows = [ln.split("\t") for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    if not rows or "odb_sha256" not in rows[0]:
        raise ValueError("corrections file has no header line with odb_sha256")
    return [dict(zip(rows[0], r)) for r in rows[1:]]


def same_record(a, b):
    """record ids are sha256; some index rows hold only the first 12+ characters"""
    if len(a) == 64 and len(b) == 64:
        return a == b
    return min(len(a), len(b)) >= 12 and a[:12] == b[:12]


def wanted_db(request, index_rows, corrections=()):
    """-> (sha256 of the database the request means, None) or (None, why).  An explicit db_sha256 decides; a record id counts only when all its index rows name ONE database, and
    not when the corrections file says that this database is another design than the requested module."""
    sha, rid = request.get("db_sha256") or "", request.get("record") or ""
    if sha:
        return (sha, None) if SHA.match(sha) else (None, "db_sha256 %r is not a sha256" % sha)
    rows = [r for r in index_rows if same_record(r.get("record") or "", rid)]
    if not rows:
        return None, "no signed export row for record " + rid[:12]
    shas = sorted({r["sha256"] for r in rows if SHA.match(r.get("sha256") or "")})
    if not shas:
        return None, "no indexed database and hash for record %s (index row without a sha256)" % rid[:12]
    if len(shas) > 1:
        return None, "record %s names %d databases (%s): ask by database sha256" % (rid[:12], len(shas), ", ".join(s[:12] for s in shas))
    for c in corrections:
        right = c.get("right_name") or ""
        if c.get("odb_sha256") == shas[0] and not right.startswith("OLD CORE") and request.get("module") == c.get("name_in_index_or_folder") != right:
            return None, "the index calls database %s %s, but the design in it is %s (ARCHIVE-INDEX-CORRECTIONS.tsv): ask by database sha256" % (shas[0][:12], request["module"], right)
    return shas[0], None


def db_sources(request, index_rows, root, corrections=()):
    """-> (sha256, [file paths below root, best first], None) or (sha256 or None, [], why).  Every path is a PLAIN name; the file may be stored as <path>.zst.
    Order: the db column of each row of that sha256, then the 6_final.odb of the folder its rtx_db / meta column names, then the folder of the corrections file."""
    sha, why = wanted_db(request, index_rows, corrections)
    if not sha:
        return None, [], why
    rows = [r for r in index_rows if r.get("sha256") == sha]
    if not rows:
        return sha, [], "no index row for database %s" % sha[:12]
    cols = ("rtx_db", "db") if os.path.abspath(root) != ARCHIVE_ROOT else ("db", "rtx_db")
    out = [rebase(r.get(c), root) for c in cols for r in rows]
    out += [os.path.join(os.path.dirname(m), "6_final.odb") for m in (rebase(r.get("meta"), root) for r in rows) if m]
    out += [archive_path(root, os.path.join(ARCHIVE_ROOT, c["folder"], "6_final.odb"), ARCHIVE_ROOT) for c in corrections if c.get("odb_sha256") == sha and c.get("folder")]
    out = list(dict.fromkeys(p for p in out if p))
    return (sha, out, None) if out else (sha, [], "no indexed database path for %s (its %d index rows name no file below %s)" % (sha[:12], len(rows), root))


def stored(paths, exists):
    """the paths that exist, plain or as <path>.zst, order kept"""
    return [p for p in paths if exists(p) or exists(p + ".zst")]


def absent_why(sha, paths, index_rows):
    gone = [r for r in index_rows if r.get("sha256") == sha and (r.get("status") or "").startswith("DELETED")]
    return "export file missing: database %s is at none of its %d indexed places, plain or .zst: %s%s" % (
        sha[:12], len(paths), ", ".join(paths), " (index: %s, %s)" % (gone[-1]["status"], (gone[-1].get("src") or "")[:120]) if gone else "")


def record_files(row, root):
    """Return the indexed database and evidence directory for this archive."""
    db = archive_path(root, row.get("db"), ARCHIVE_ROOT)
    if os.path.abspath(root) != ARCHIVE_ROOT:
        db = archive_path(root, row.get("rtx_db"), MIRROR_ROOT) or db
    meta = archive_path(root, row.get("meta"), ARCHIVE_ROOT)
    directory = os.path.dirname(db) if db else os.path.dirname(meta) if meta else None
    return db, directory


def provenance_db_sha(ex, path, sha_of):
    """the database sha256 a view's provenance pins: its own field, else the signed store record's file list; '' = unknown (then the record id decides)"""
    return ex.get("odb_sha256") or sha_of(ex.get("signoff_sha256") or "", path) or ""


def plan(missing, provenance_of, index_rows, root, corrections=(), exists=None, sha_of=None):
    """Resolve exports referenced by a view's provenance, accounting for unavailable files.  exists(path) (on the export host): take the first stored database path."""
    out, bad = [], []
    for path, by in missing:
        prov = provenance_of(by) or {}
        ex = prov.get("export") if isinstance(prov.get("export"), dict) else {}
        key = next((k for k, v in ex.items() if v == path), None)
        if not key:
            bad.append((path, "not an export/* path of its provenance"))
            continue
        row = {
            "key": key, "record": ex.get("signoff_sha256") or "", "path": path, "module": (prov.get("kit") or {}).get("module") or "",
            "lec_sha256_any": ex.get("lec_sha256_any") or [],
        }
        if key == "odb":
            row["db_sha256"] = provenance_db_sha(ex, path, sha_of or store_sha)
        kind, src, want = resolve(row, index_rows, root, corrections, exists)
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


def pick_workdir(src, need, free_of=None, dirs=None):
    """-> (dir, None) with room for `need` bytes (+ ZST_MARGIN), trying the export dir then the system temp dir (or `dirs`), else (None, message with the numbers)"""
    free_of = free_of or (lambda d: shutil.disk_usage(d).free)
    tried = []
    for d in dirs or (os.path.dirname(src), tempfile.gettempdir()):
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
        elif kind == "odb":
            row["db_sha256"] = provenance_db_sha(ex, path, sha_of or store_sha)
        if kind == "original-kit" and not row["sha256"]:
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


def resolve(row, index_rows, root, corrections=(), exists=None):
    """-> (kind, source file, expected sha spec) or (None, why, None).  Same rules as plan(): odb / signoff / lec / dir."""
    key, rid = row["key"], row["record"]
    if key in ("kit", "base"):
        return "dir", None, None
    if key == "odb":
        sha, paths, why = db_sources(row, index_rows, root, corrections)
        if paths and exists:
            found = stored(paths, exists)
            paths, why = found, None if found else absent_why(sha, paths, index_rows)
        return ("odb", paths[0], sha) if paths else (None, why, None)
    rows = [r for r in index_rows if same_record(r.get("record") or "", rid)]
    if not rows:
        return None, "no signed export row for record " + rid[:12], None
    availability = [(r, *record_files(r, root)) for r in rows]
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


def plain_file(src, dirs=None, most=None):
    """a stored local file as plain bytes: -> (path, work dir to remove or None, None) or (None, None, why).  DB-ZST (TOOLFIX 12-24): <src>.zst is decompressed as a stream (no copy
    of the .zst) to a work dir with room for it; hash and push are of the decompressed bytes."""
    if os.path.exists(src):
        return src, None, None
    z = src + ".zst"
    if not os.path.exists(z):
        return None, None, "export file missing: " + src
    need = zst_plain_size(z)
    if need is None:                    # frame without a content size: bound it by 20x the compressed size
        need = 20 * os.path.getsize(z)
    if most and need > most:
        return None, None, "%s needs %d bytes unpacked, over the limit of %d on this host" % (z, need, most)
    wd, why = pick_workdir(src, need, dirs=dirs)
    if not wd:
        return None, None, why
    plain_dir = tempfile.mkdtemp(prefix=".zstwork-", dir=wd)
    plain = os.path.join(plain_dir, "plain")
    try:
        why = "stored %s is broken (zstd -dc failed)" % z if zstd_stream(z, plain) else None
    except OSError as e:
        why = "cannot decompress %s: %s" % (z, e)
    if why:
        shutil.rmtree(plain_dir, ignore_errors=True)
        return None, None, why
    return plain, plain_dir, None


SINK_MARGIN = 20 << 30     # free space left on the target host after the file


def sink_script(dst, want, need):
    """sh script for the target host: stdin -> <dst>.restore-<pid> -> sha256 there -> dst only when it is `want`.  Prints 'sha <got>'; exit 3 = dst already exists, 4 = no space.  An
    existing dst is never replaced (ln, not mv); the partial file is removed in every case."""
    q = shlex.quote
    return ("d=%s; mkdir -p \"$(dirname \"$d\")\" || exit 5; if [ -e \"$d\" ]; then echo \"sha $(sha256sum < \"$d\" | cut -c1-64)\"; exit 3; fi; "
            "a=$(df -P -B1 \"$(dirname \"$d\")\" | awk 'NR==2 {print $4}'); [ \"$a\" -ge %d ] || { echo \"free $a\"; exit 4; }; "
            "t=\"$d.restore-$$\"; trap 'rm -f \"$t\"' EXIT; cat > \"$t\" || exit 5; g=$(sha256sum < \"$t\" | cut -c1-64); echo \"sha $g\"; "
            "if [ \"$g\" = %s ]; then ln \"$t\" \"$d\" || exit 5; fi" % (q(dst), need + SINK_MARGIN, q(want)))


def pipe_file(source, zst, sink):
    """source | zstd -dc (when zst) | sink, no copy on this host.  -> (sha256 the sink saw, None) or (None, why: the stored file is broken) or (sha256, why: the target already
    holds a file).  A failing source or sink raises OSError: the request stays pending.  A broken .zst drains the source, so that the source's own return code stays meaningful."""
    with subprocess.Popen(source, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as src:
        tail = src
        if zst:
            tail = subprocess.Popen(["sh", "-c", "zstd -dc 2>/dev/null; rc=$?; [ $rc -gt 128 ] || cat >/dev/null; exit $rc"], stdin=src.stdout, stdout=subprocess.PIPE)
            src.stdout.close()                  # only the decompressor reads it now
        out = subprocess.run(sink, stdin=tail.stdout, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        tail.stdout.close()                     # a sink that stopped early ends the source too
        rc, src_rc = tail.wait(), src.wait()
    word = (out.stdout.split() or [""])[-1]
    if out.returncode == 3:
        return word, "is already there with sha256 " + word[:12]
    if out.returncode == 4:
        raise OSError("target host: not enough free space (%s bytes free)" % word)
    if src_rc or out.returncode:
        raise OSError("copy failed (source rc %d, target rc %d)" % (src_rc, out.returncode))
    return (None, "is broken (zstd -dc failed)") if rc else (word, None)


def send_first(places, sha, plain_size, send):
    """places = [(stored name, argv that prints it, zst?, stored bytes)]: send each to the target until its bytes have `sha`.  -> None (delivered) or why"""
    bad = []
    for name, source, zst, stored_size in places:
        need = stored_size if not zst else plain_size if plain_size > stored_size else 20 * stored_size
        got, why = send(source, zst, sha, need)
        if got == sha:
            return None
        if got and why:
            return "the target file %s; it is not replaced" % why
        bad.append("%s %s" % (name, why or "holds sha256 %s, does not match %s" % (got[:12], sha[:12])))
    return "; ".join(bad)


def index_size(sha, rows):
    return max([int(r["size"]) for r in rows if r.get("sha256") == sha and (r.get("size") or "").isdigit()], default=0)


def from_store(request, store, corrections, send):
    """a database the local export no longer holds, from the archive host straight to the target.  store: .rows (its INDEX.tsv), .sizes(paths) -> {path: bytes} of those that exist,
    .cat(path) -> argv.  One file at a time, read only.  -> None (delivered) or why"""
    sha, paths, why = db_sources(request, store.rows, ARCHIVE_ROOT, corrections)
    if not paths:
        return why
    size = store.sizes([n for p in paths for n in (p, p + ".zst")])
    found = [p if p in size else p + ".zst" for p in stored(paths, size.__contains__)]
    if not found:
        return absent_why(sha, paths, store.rows)
    return send_first([(n, store.cat(n), n not in paths, size[n]) for n in found], sha, index_size(sha, store.rows), send)


def work(queue_rows, done_rows, index_rows, root, push, hash_file=sha256_file, now=None, corrections=(), store=None, on_done=None, send=None, work_dirs=None, work_max=None):
    """push(host, src, dst) / push(host, None, dst) for dirs.  -> list of done rows (status DONE or FAILED reason).  A file whose hash does not match is never pushed.
    A database is taken from the first local place whose bytes have the wanted sha256, else from `store` (the archive host).  on_done(row) is called per finished request.
    send(host, dst, source argv, zst, sha, need) -> as pipe_file: a stored .zst database and every file of `store` goes to the target without a copy on this host (store needs send).
    work_dirs / work_max: where, and up to which size, another stored .zst (no database) may be unpacked here."""
    out = []

    def finish(r, **kw):
        out.append(dict(r, done=now or time.time(), **kw))
        if on_done:
            on_done(out[-1])

    for r in pending(queue_rows, done_rows):
        try:
            if r["key"] == "odb":
                want, srcs, why = db_sources(r, index_rows, root, corrections)
                kind, srcs = ("odb", stored(srcs, os.path.exists) or srcs) if srcs else (None, [])
            else:
                kind, src, want = resolve(r, index_rows, root)
                srcs, why = [src], src
            if kind == "dir":
                push(r["host"], None, r["path"])
                finish(r, status="DONE"); continue
            whys = [] if kind else [why]
            sent = False
            for src in srcs if kind else ():
                if send and r["key"] == "odb" and not os.path.exists(src) and os.path.exists(src + ".zst"):
                    z = src + ".zst"
                    why = send_first([(z, ["cat", z], True, os.path.getsize(z))], want, index_size(want, index_rows), lambda *a: send(r["host"], r["path"], *a))
                    if why is None:
                        sent = True
                        break
                    whys.append(why); continue
                plain, plain_dir, why = plain_file(src, work_dirs, work_max)
                try:
                    if plain:
                        got = hash_file(plain)
                        if check_sha(got, want):
                            push(r["host"], plain, r["path"]); sent = True
                            break
                        why = "export file %s: sha256 %s does not match the signed record" % (src, got[:12])
                    whys.append(why)
                finally:
                    if plain_dir:
                        shutil.rmtree(plain_dir, ignore_errors=True)
            # the archive's index is asked with the sha the local one gave; a record the local index refuses (several databases, wrong design) is not asked again there
            known = r["key"] == "odb" and any(x.get("sha256") and same_record(x.get("record") or "", r.get("record") or "") for x in index_rows)
            if not sent and r["key"] == "odb" and store and (want or not known):
                why = from_store(dict(r, db_sha256=want or r.get("db_sha256") or ""), store, corrections, lambda *a: send(r["host"], r["path"], *a))
                if why is None:
                    sent = True
                else:
                    whys.append("archive host: " + why)
            finish(r, status="DONE") if sent else finish(r, status="UNRESTORABLE", why="; ".join(whys))
        except Exception as e:                      # transient (host down): stays pending, retried next run
            print("PENDING %s %s: %s: %s" % (r.get("host"), (r.get("path") or "")[-70:], type(e).__name__, str(e)[:200]))
    return out


def main(argv=None):
    """locate: where is a database?  Paths only, no database is read."""
    import argparse, sys
    ap = argparse.ArgumentParser(description="export_restore.py locate [--index INDEX.tsv] [--listing FILE] [--corrections TSV] (SHA256... | --table TSV): path of each database, found by its sha256")
    ap.add_argument("cmd", choices=["locate"]); ap.add_argument("sha", nargs="*")
    ap.add_argument("--index", default=os.path.join(ARCHIVE_ROOT, "INDEX.tsv")); ap.add_argument("--root", default=ARCHIVE_ROOT)
    ap.add_argument("--listing", help="file with one existing path per line (first column); default: look on this host's disk")
    ap.add_argument("--corrections"); ap.add_argument("--table", help="tsv with a column counted_db_sha256 (and unit)")
    a = ap.parse_intermixed_args(argv)
    index = load_index(os.path.dirname(os.path.abspath(a.index)), os.path.basename(a.index))
    corr = load_corrections(a.corrections) if a.corrections else []
    exists = os.path.exists
    if a.listing:
        with open(a.listing) as f:
            exists = {ln.rstrip("\n").split("\t")[0] for ln in f}.__contains__
    want = [("", s) for s in a.sha]
    if a.table:
        with open(a.table) as f:
            want += [(r.get("unit") or "", r["counted_db_sha256"]) for r in csv.DictReader(f, delimiter="\t")]
    lost = 0
    for unit, sha in want:
        kind, src, _ = resolve({"key": "odb", "record": "", "db_sha256": sha or "-"}, index, a.root, corr, exists)
        lost += kind is None
        print("\t".join((unit, sha, "FOUND" if kind else "NOT-FOUND", (src if exists(src) else src + ".zst") if kind else src)))
    print("%d databases, %d found, %d not found" % (len(want), len(want) - lost, lost), file=sys.stderr)
    return 1 if lost else 0


if __name__ == "__main__":
    raise SystemExit(main())
