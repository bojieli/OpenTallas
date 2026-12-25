#!/usr/bin/env python3
"""pre_delete_export (RETIRE-FIX, OWNER 12-06 via COORD): archive / export never blocks a delete, but a delete must be as lossless as it can be in <= 60 s.
Before a tree that holds a routed database (5_2_route.odb / 6_final.odb) or a sign-off json is removed, record() (1) copies every sign-off json (<= 8 MB each)
into ~/.local/state/ot-predelete/records/<sha16>/ and tries to push them to the hub, (2) enqueues each through auto_export.enqueue (the spool the hub drain reads),
(3) appends one line to ~/.local/state/ot-predelete/log.jsonl: host, path, routed-DB files + sizes, sign-off shas, INDEX-eligible flag.  Hard cap OT_PREDELETE_CAP_S (60 s) for
the whole call; never raises; the caller deletes regardless.  The ODB BYTES are not copied (GB; minutes): the log names what was lost.  Test dirs outside /srv are not recorded
unless OT_PREDELETE_DIR is set."""
import hashlib, io, json, os, re, shutil, socket, stat, subprocess, sys, tarfile, time

DB_NAMES = ("5_2_route.odb", "6_final.odb")
HERE = os.path.dirname(os.path.abspath(__file__))
CAP_S = float(os.environ.get("OT_PREDELETE_CAP_S", "60"))


def state_dir():
    return os.environ.get("OT_PREDELETE_DIR") or os.path.expanduser("~/.local/state/ot-predelete")


def scan(t, max_entries=200000):
    dbs, sos, n = [], [], 0
    for dp, dn, fn in os.walk(t):
        for f in fn:
            n += 1
            p = os.path.join(dp, f)
            if f in DB_NAMES:
                try:
                    dbs.append((os.path.relpath(p, t), os.path.getsize(p)))
                except OSError:
                    pass
            elif f.startswith("signoff") and f.endswith(".json"):
                sos.append(p)
        if n > max_entries:
            break
    return dbs, sos


def _enqueue(so):
    try:
        sys.path.insert(0, os.path.join(HERE, "..", "autopilot"))
        import auto_export
        return bool(auto_export.enqueue(so))
    except Exception:  # noqa: BLE001
        return False


EVIDENCE_EXT_TAIL = (".log", ".out", ".err", ".rpt")
EVIDENCE_WHOLE = (".json", ".mk", ".sdc", ".tcl", ".sh", ".tsv", ".txt", ".md")
EVIDENCE_NAMES = ("rc", "RC", "KIT_RC", "BIND_RC", "FAIL", "PASS", "VERDICT")


def salvage(t, now=None, budget_s=30.0, total_cap=48 << 20, file_cap=24 << 20, tail_bytes=65536, keep_days=14):
    """FLEET 12-08 (two lost-evidence cases: a bound plan and a failed build swept before anyone read it): save the SMALL evidence of a tree
    (log tails, verdicts, configs, plan json) as one tar.gz under state_dir()/evidence/<day>/.  A record only: never raises, never stops the
    delete, never protects the tree.  -> the tar path or None."""
    try:
        t = os.path.abspath(t)
        if not os.path.isdir(t) or (not t.startswith("/srv/") and not os.environ.get("OT_PREDELETE_DIR")):
            return None
        t0, picks, n = time.time(), [], 0
        for dp, dn, fn in os.walk(t):
            dn[:] = [d for d in dn if d not in (".git", "objects", "obj_dir", "__pycache__", "node_modules")]
            for f in fn:
                n += 1
                p = os.path.join(dp, f)
                tail = f.endswith(EVIDENCE_EXT_TAIL)
                if not (tail or f in EVIDENCE_NAMES or f.endswith(EVIDENCE_WHOLE)):
                    continue
                try:
                    st = os.lstat(p)
                except OSError:
                    continue
                if not stat.S_ISREG(st.st_mode) or (not tail and st.st_size > file_cap):
                    continue
                # verdicts and plans first, then the newest files
                rank = 0 if (f in EVIDENCE_NAMES or re.search(r"(?i)plan|verdict|ready|status|signoff|asbuilt|config\.mk", f)) else 1
                picks.append((rank, len(os.path.relpath(p, t).split(os.sep)), -st.st_mtime, p, tail, st.st_size))
            if n > 200000 or time.time() - t0 > budget_s:
                break
        if not picks:
            return None
        day = time.strftime("%Y-%m-%d", time.localtime(now))
        root = os.path.join(state_dir(), "evidence")
        os.makedirs(os.path.join(root, day), exist_ok=True)
        out = os.path.join(root, day, "%s-%s.tar.gz" % (time.strftime("%H%M%S"), re.sub(r"[^A-Za-z0-9_.-]+", "_", t)[-150:]))
        used = 0
        with tarfile.open(out, "w:gz", compresslevel=6) as tf:
            for _r, _d, _m, p, tail, size in sorted(picks):
                take = min(size, tail_bytes) if tail else size
                if used + take > total_cap or time.time() - t0 > budget_s:
                    continue
                try:
                    with open(p, "rb") as fh:
                        if tail and size > tail_bytes:
                            fh.seek(size - tail_bytes)
                        raw = fh.read(take)
                except OSError:
                    continue
                ti = tarfile.TarInfo(os.path.relpath(p, t))
                ti.size, ti.mtime = len(raw), int(-_m)
                tf.addfile(ti, io.BytesIO(raw))
                used += len(raw)
        cut = time.strftime("%Y-%m-%d", time.localtime((now or time.time()) - keep_days * 86400))
        for d in os.listdir(root):
            if re.fullmatch(r"\d{4}-\d\d-\d\d", d) and d < cut:
                shutil.rmtree(os.path.join(root, d), ignore_errors=True)
        return out
    except Exception:  # noqa: BLE001
        return None


def record(t, now=None):
    """-> the log row written, or None (nothing to record).  Never raises."""
    t0 = time.time()
    try:
        t = os.path.abspath(t)
        if not t.startswith("/srv/") and not os.environ.get("OT_PREDELETE_DIR"):
            return None
        if not os.path.isdir(t):
            return None
        salvage(t, now)
        dbs, sos = scan(t)
        if not dbs and not sos:
            return None
        sd = state_dir(); os.makedirs(os.path.join(sd, "records"), exist_ok=True)
        shas, queued = [], 0
        for so in sos:
            if time.time() - t0 > CAP_S:
                break
            try:
                if os.path.getsize(so) > 8 << 20:
                    continue
                raw = open(so, "rb").read()
                h = hashlib.sha256(raw).hexdigest()
                shas.append(h)
                d = os.path.join(sd, "records", h[:16]); os.makedirs(d, exist_ok=True)
                open(os.path.join(d, os.path.basename(so)), "wb").write(raw)
                open(os.path.join(d, "from.txt"), "w").write(so + "\n")
                queued += 0     # EXPORT-RESCUE: no enqueue here; the source dies right after, which only left failed spool units
            except OSError:
                continue
        row = {"t": int(time.time()), "host": socket.gethostname(), "path": t, "routed_dbs": dbs[:20], "signoffs": shas[:20],
               "enqueued": queued, "secs": round(time.time() - t0, 1)}
        with open(os.path.join(sd, "log.jsonl"), "a") as f:
            f.write(json.dumps(row) + "\n")
        left = CAP_S - (time.time() - t0)
        if shas and left > 5 and not os.environ.get("OT_PREDELETE_DIR"):
            try:
                subprocess.run(["rsync", "-a", "-e", "ssh -o BatchMode=yes -o ConnectTimeout=10 -o ControlPath=none", os.path.join(sd, "records") + "/",
                                "intel2:/srv/opentallas-scratch2/claude/hub-coord/predelete-records/%s/" % socket.gethostname()],
                               timeout=left, capture_output=True)
            except Exception:  # noqa: BLE001
                pass
        return row
    except Exception:  # noqa: BLE001
        return None
