#!/usr/bin/env python3
"""AUTOLOOP ledger: hub ~/coord/lanes/AUTOLOOP.tsv, one row per (die, type) the automatic timing loop has taken or is watching.
Every other watcher reads ownership from here (type_status owner, OWNERS.tsv, noprog owner routing, fail_route).  Stdlib only.

  ledger.py show [--coord DIR]
  ledger.py update --die D --type T [--iter N] [--step S] [--wns PS] [--families F] [--verdict V] [--host H] [--unit U] [--note TEXT]

verdicts: WATCH (another lane holds a live job on the type: never duplicated), NOADAPTER (no registered family adapter yet),
NOT-AUTO (adapter registered, launching not enabled for the family),
HELD-REDESIGN (family under redesign, not a representative: classification / cut request only, no rebuild),
LAUNCHING / RUNNING (an autoloop run owns it), PASS (loop passed, adoption pending), ADOPTED (plan row emitted),
STUCK (loop stopped with per-bundle reasons: released), ERROR (the run died without a verdict).
"""
import argparse
import contextlib
import fcntl
import os
import re
import sys
import time

COLS = ("die", "type", "iter", "step", "wns_ps", "families", "verdict", "host", "unit", "updated", "kit", "launched", "attempts", "fp", "note")
OWNED = ("LAUNCHING", "RUNNING", "PASS", "ADOPTED")
VERDICTS = ("WATCH", "NOADAPTER", "NOT-AUTO", "HELD-REDESIGN", "STUCK", "ERROR") + OWNED
OWNER = "AUTOLOOP"
SHORT = {"s81": "S81", "s81_head": "HEAD", "qwen_compute": "QC", "qwen_kvsys": "KV", "hbm": "HBM"}
LONG = {v: k for k, v in SHORT.items()}
HEADER = "# AUTOLOOP ledger (tools/autoloop/ledger.py): types the automatic timing loop owns (LAUNCHING/RUNNING/PASS/ADOPTED) or watches\n"
KIT_RE = re.compile(r"/private/AUTOLOOP/|/claude/AUTOLOOP/")
MEASURE_RE = re.compile(r"autoloop[-_/]measure|/claude/AUTOLOOP/measure/", re.I)


def default_coord():
    return os.environ.get("OT_COORD_DIR") or os.path.expanduser("~/coord")


def path(coord=None):
    return os.path.join(coord or default_coord(), "lanes", "AUTOLOOP.tsv")


def short_die(die):
    return SHORT.get(die, die)


def key(die, type_id):
    return short_die(die), type_id


def read(coord=None):
    """-> {(die, type): row}; {} when there is no ledger"""
    out = {}
    try:
        lines = open(path(coord), errors="replace").read().splitlines()
    except OSError:
        return out
    cols = None
    for ln in lines:
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if cols is None:
            cols = f
            continue
        r = {c: "" for c in COLS}
        r.update(zip(cols, f))
        out[(r["die"], r["type"])] = r
    return out


def _clean(v):
    return re.sub(r"[\t\r\n]+", " ", "" if v is None else str(v))[:400]


def write(rows, coord=None):
    p = path(coord)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    text = HEADER + "\t".join(COLS) + "\n" + "".join("\t".join(_clean(rows[k].get(c)) for c in COLS) + "\n" for k in sorted(rows))
    tmp = "%s.tmp.%d" % (p, os.getpid())
    with open(tmp, "w") as f:
        f.write(text)
    os.replace(tmp, p)


@contextlib.contextmanager
def locked(coord=None):
    d = os.path.join(coord or default_coord(), "autopilot", "autoloop")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "ledger.lock"), "a") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def stamp(now=None):
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(now))


def set_row(rows, die, type_id, now=None, **fields):
    k = key(die, type_id)
    r = rows.get(k) or dict({c: "" for c in COLS}, die=k[0], type=type_id)
    bad = set(fields) - set(COLS)
    if bad:
        raise ValueError("unknown ledger column(s) %s" % sorted(bad))
    r.update({f: v for f, v in fields.items() if v is not None})
    r["updated"] = stamp(now)
    rows[k] = r
    return r


def update(die, type_id, coord=None, now=None, **fields):
    if fields.get("verdict") and fields["verdict"] not in VERDICTS:
        raise ValueError("verdict %r: one of %s" % (fields["verdict"], ", ".join(VERDICTS)))
    with locked(coord):
        rows = read(coord)
        r = set_row(rows, die, type_id, now, **fields)
        write(rows, coord)
    return r


def owned(coord=None):
    """-> {(die short, type): row} of the types the loop owns now"""
    return {k: r for k, r in read(coord).items() if r.get("verdict") in OWNED}


def owned_row(die, names, coord=None, table=None):
    """the owned row of any of `names` on die (long or short die name), else None"""
    t = owned(coord) if table is None else table
    d = short_die(die)
    return next((t[(d, n)] for n in names if (d, n) in t), None)


def describe(r):
    return "autoloop %s iter %s %s%s" % (r.get("verdict"), r.get("iter") or "0", r.get("step") or "-",
                                         (" (%s %s)" % (r.get("host"), r.get("unit"))) if r.get("unit") else "")


def is_autoloop_kit(p):
    return bool(KIT_RE.search((p or "").rstrip("/") + "/"))


def is_measure(ident):
    """a measurement-only job of the loop (STA / CTS of a private copy of a kit that already fails): it is not meant to sign"""
    return bool(MEASURE_RE.search(ident or ""))


def overlay_owners(orows, coord=None):
    """mark OWNERS.tsv rows (ownership.py, die long names) of owned types in place -> count"""
    t = owned(coord)
    n = 0
    for o in orows:
        if not t or o.get("state") in ("SIGNED", "RETIRED"):
            continue
        names = [o.get("item")] + [m.strip() for m in str(o.get("members") or "").split(",") if m.strip()]
        r = owned_row(o.get("die"), names, table=t)
        if not r:
            continue
        o["owner"] = OWNER
        if r["verdict"] in ("LAUNCHING", "RUNNING"):
            o["live_job"] = "autoloop unit %s on %s (%s)" % (r.get("unit") or "-", r.get("host") or "-", r.get("step") or "start")
        o["next_step"] = "AUTOLOOP: " + describe(r)
        n += 1
    return n


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("show", "update"))
    ap.add_argument("--coord")
    ap.add_argument("--die")
    ap.add_argument("--type")
    for f in ("iter", "step", "wns", "families", "verdict", "host", "unit", "note"):
        ap.add_argument("--" + f)
    a = ap.parse_args(argv)
    if a.cmd == "show":
        for k, r in sorted(read(a.coord).items()):
            print("\t".join(r.get(c, "") for c in COLS))
        return 0
    if not (a.die and a.type):
        ap.error("update needs --die and --type")
    update(a.die, a.type, a.coord, iter=a.iter, step=a.step, wns_ps=a.wns, families=a.families, verdict=a.verdict, host=a.host,
           unit=a.unit, note=a.note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
