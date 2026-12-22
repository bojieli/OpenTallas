"""ot_mem_guard: ot-run lowers an over-sized --mem of a known class to the measured figure (COORD 12-22, HEAD-REBUILD asked 136 GB for a route_bind check
that peaks at 32 GB; many HEAD/QC/KV units waited hours for the reservation).

The class table is /var/tmp/ot-heavy/sizes.fleet.json (ot-heavy-reconcile: peak_gb of finished runs, suggest_gb = max(1.25 x peak, peak + 4)); classes are
route_bind.py:check, signoff.py:run, signoff.py:stage# (stage 2), stage#_close.py:run, drc_truth.py, drc_passes.sh, drc_passes_seeded.sh.
  * a request above 1.5 x the suggestion is lowered to the suggestion, one printed line; never below the class peak (stage2_close: the class peak is
    the floor, its growers reach 195 GB, unless a sibling is measured, which this table does not know);
  * route_bind check also knows the database size (--odb): ROUTE_BIND_BY_MB, measured peaks of 104 finished checks 12-19..12-22 on 8 hosts
    (peak 4.9 GB <= 50 MB, 17.6 <= 200, 26.5 <= 500, 29.3 <= 1000, 35.3 <= 1500, 43.6 <= 2100 MB), suggestion = 1.2 x the peak of that size;
  * a request below the measured peak only prints a warning;
  * a class with fewer than MIN_RUNS finished runs is never lowered;  OT_MEM_FORCE=<reason> keeps the lane's number (the reason is printed)."""
import json
import math
import os
import re
import sys

SIZES_FLEET = "/var/tmp/ot-heavy/sizes.fleet.json"
FACTOR = 1.5
MIN_RUNS = 10
# (largest database MB, measured peak GB); above the last row the peak scales linearly with the size
ROUTE_BIND_BY_MB = ((50, 4.94), (200, 17.56), (500, 26.52), (1000, 29.26), (1500, 35.31), (2100, 43.55))
CLASSES = (                                    # (regex over the joined command words, class key in sizes.fleet.json)
    (r"route_bind\.py\s+check\b", "route_bind.py:check"),
    (r"stage2_close\.py\s+run\b", "stage#_close.py:run"),
    (r"signoff\.py\s+stage2\b", "signoff.py:stage#"),
    (r"signoff\.py\s+run\b", "signoff.py:run"),
    (r"drc_truth\.py\b", "drc_truth.py"),
    (r"drc_passes_seeded\.sh\b", "drc_passes_seeded.sh"),
    (r"drc_passes\.sh\b", "drc_passes.sh"),
)


def command_class(words):
    text = " ".join(str(w) for w in words)
    for rx, key in CLASSES:
        if re.search(rx, text):
            return key
    return ""


def odb_mb(words):
    m = re.search(r"--odb[ =](\S+)", " ".join(str(w) for w in words))
    try:
        return os.path.getsize(m.group(1).strip("'\"")) / 1e6 if m else None
    except OSError:
        return None


def route_bind_peak(mb):
    for lim, peak in ROUTE_BIND_BY_MB:
        if mb <= lim:
            return peak
    return ROUTE_BIND_BY_MB[-1][1] * mb / ROUTE_BIND_BY_MB[-1][0]


def check(words, mem, env=None, table=None):
    """-> (mem to use, message to print or ''); the message starts MEM-GUARD (lowered / forced) or MEM-WARN (below the peak)"""
    env = os.environ if env is None else env
    key = command_class(words)
    if not key:
        return mem, ""
    try:
        t = table if table is not None else json.load(open(env.get("OT_SIZES_FLEET") or SIZES_FLEET))
        e = t[key]
        peak, n = float(e["peak_gb"]), int(e.get("n", 0))
    except (OSError, ValueError, KeyError, TypeError):
        return mem, ""
    sugg = e.get("suggest_gb") or math.ceil(max(peak * 1.25, peak + 4))
    how = "class %s: peak %.1f GB over %d finished runs" % (key, peak, n)
    if key == "route_bind.py:check":
        mb = odb_mb(words)
        if mb is not None:
            p = route_bind_peak(mb)                 # the size's own measured peak replaces the class maximum
            peak, sugg = p, math.ceil(p * 1.2)
            how = "route_bind check of a %.0f MB database: measured peak %.1f GB" % (mb, p)
    if key == "stage#_close.py:run":
        sugg = max(sugg, math.ceil(peak))           # never below the class peak (growers up to 195 GB)
    if mem < peak:
        return mem, "MEM-WARN: --mem %g is below the measured peak (%s); suggested --mem %d" % (mem, how, max(sugg, math.ceil(peak)))
    if mem > FACTOR * sugg and n >= MIN_RUNS:
        reason = env.get("OT_MEM_FORCE", "").strip()
        if reason:
            return mem, "MEM-GUARD: --mem %g kept (OT_MEM_FORCE=%s); suggestion %d (%s)" % (mem, reason, sugg, how)
        return sugg, "MEM-GUARD: --mem %g lowered to %d (%s; request above %.1f x the suggestion; OT_MEM_FORCE=<reason> keeps it)" % (mem, sugg, how, FACTOR)
    return mem, ""


def main(argv):
    """CLI for ot-heavy: `ot_mem_guard.py --mem N -- CMD...` prints the --mem to use on stdout, the MEM-GUARD / MEM-WARN line on stderr"""
    mem = int(argv[argv.index("--mem") + 1])
    words = argv[argv.index("--") + 1:] if "--" in argv else []
    try:
        new, msg = check(words, mem)
    except Exception as e:                          # never block a job on the guard
        new, msg = mem, "MEM-GUARD skipped (%s: %s)" % (type(e).__name__, e)
    if msg:
        print(msg, file=sys.stderr)
    print(new)
    return 0


if __name__ == "__main__":
    import sys
    raise SystemExit(main(sys.argv[1:]))
