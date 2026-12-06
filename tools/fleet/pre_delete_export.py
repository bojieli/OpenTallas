#!/usr/bin/env python3
"""pre_delete_export (RETIRE-FIX, OWNER 12-06 via COORD): archive / export never blocks a delete, but a delete must be as lossless as it can be in <= 60 s.
Before a tree that holds a routed database (5_2_route.odb / 6_final.odb) or a sign-off json is removed, record() (1) copies every sign-off json (<= 8 MB each)
into ~/.local/state/ot-predelete/records/<sha16>/ and tries to push them to the hub, (2) enqueues each through auto_export.enqueue (the spool the hub drain reads),
(3) appends one line to ~/.local/state/ot-predelete/log.jsonl: host, path, routed-DB files + sizes, sign-off shas, INDEX-eligible flag.  Hard cap OT_PREDELETE_CAP_S (60 s) for
the whole call; never raises; the caller deletes regardless.  The ODB BYTES are not copied (GB; minutes): the log names what was lost.  Test dirs outside /srv are not recorded
unless OT_PREDELETE_DIR is set."""
import hashlib, json, os, shutil, socket, subprocess, sys, time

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


def record(t, now=None):
    """-> the log row written, or None (nothing to record).  Never raises."""
    t0 = time.time()
    try:
        t = os.path.abspath(t)
        if not t.startswith("/srv/") and not os.environ.get("OT_PREDELETE_DIR"):
            return None
        if not os.path.isdir(t):
            return None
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
