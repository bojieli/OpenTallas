"""ot_mem_guard: ot-run lowers an over-sized --mem of a known class to the measured figure (COORD 12-22, HEAD-REBUILD asked 136 GB for a route_bind check
that peaks at 32 GB; many HEAD/QC/KV units waited hours for the reservation).  COORD review of #690 (a wrong lowering kills hours of work):

  * the class comes ONLY from the program really run: the first script argument after the interpreter and the known wrappers (env, nohup, time, nice,
    stdbuf, timeout, VAR=val); never from a word anywhere in the joined command.  A shell chain (bash -c with && ; | ...), an unknown wrapper
    (peak.py around the program, python -m ...) or an unparsable command is NEVER lowered, it only gets a MEM-WARN;
  * the class table is /var/tmp/ot-heavy/sizes.fleet.json (peak_gb of finished runs, suggest_gb = max(1.25 x peak, peak + 4)); classes route_bind.py:check,
    signoff.py:run, signoff.py:stage# (stage 2), stage#_close.py:run, drc_truth.py, drc_passes.sh, drc_passes_seeded.sh;
  * route_bind check, signoff run / stage2 and drc_truth use the DATABASE SIZE (--odb, or the 6_final.odb under --kit / --base; the LARGEST found, and when databases of different sizes are found it only warns): measured peak per size,
    suggestion = 1.2 x that peak and at least peak + 8 GB; a size unknown or outside the measured range (SIZE_TABLES) gets no lowering, only the warning;
  * a request above 1.5 x the suggestion is lowered to it, one printed line; stage2_close is never lowered below its class peak (growers reach 195 GB);
    a class with fewer than MIN_RUNS finished runs is never lowered; a request below the measured peak only warns;
  * threads are not considered (the message says so); OT_MEM_FORCE=<reason> keeps the lane's number."""
import glob
import json
import math
import os
import re
import shlex
import sys

SIZES_FLEET = "/var/tmp/ot-heavy/sizes.fleet.json"
FACTOR = 1.5
MIN_RUNS = 10
NOTE = "threads are not considered"
MARGIN_GB = 8
# (largest database MB, measured peak GB); above the last row the peak scales linearly with the size
ROUTE_BIND_BY_MB = ((50, 4.94), (200, 17.56), (500, 26.52), (1000, 29.26), (1500, 35.31), (2100, 43.55))
# classes whose lowering needs the database size: (smallest MB, ((upper MB, peak GB of finished runs up to that size), ...)); outside [smallest, last upper] NO lowering.
# MEASURED 12-22, finished runs 12-01.. on 8 hosts (peaks.tsv + admit.log, database found from --odb / --kit / --base), peak = running maximum over the size bins,
# bins with fewer than 5 runs left out (drc_truth <200 MB n=2 and >=2100 n=2; signoff run >=2100 n=2).
SIZE_TABLES = {
    "drc_truth.py": (200, ((500, 34.32), (1000, 34.32), (1500, 34.32), (2100, 36.85))),
    "signoff.py:run": (200, ((500, 13.23), (1000, 29.41), (1500, 42.96), (2100, 69.18))),
    "signoff.py:stage#": (1000, ((1500, 14.55), (2100, 59.58), (6249, 62.36))),
}
LOOSE = (                                      # (regex over the joined text, class key): used for a WARNING only, never to lower
    (r"route_bind\.py\s+check\b", "route_bind.py:check"),
    (r"stage2_close\.py\s+run\b", "stage#_close.py:run"),
    (r"signoff\.py\s+stage2\b", "signoff.py:stage#"),
    (r"signoff\.py\s+run\b", "signoff.py:run"),
    (r"drc_truth\.py\b", "drc_truth.py"),
    (r"drc_passes_seeded\.sh\b", "drc_passes_seeded.sh"),
    (r"drc_passes\.sh\b", "drc_passes.sh"),
)
CHAIN = re.compile(r"&&|\|\||[;|&\n`]|\$\(")
INTERPRETERS = ("python3", "python", "bash", "sh")


def program(words):
    """-> (class key, how): the program really run = the first script argument after the interpreter and the known wrappers.
    how is "" when the class is certain; "chain" (bash -c with && ; | ...) or "wrapper" (unknown wrapper, python -m, unparsable) otherwise"""
    w = [str(x) for x in words]
    for _ in range(12):
        while w and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", w[0]):          # VAR=val prefix
            w = w[1:]
        if not w:
            return "", ""
        b = os.path.basename(w[0])
        if b in ("env", "nohup", "time", "stdbuf", "nice", "timeout"):
            w = w[1:]
            while w and (w[0].startswith("-") or re.fullmatch(r"\d+[smhd]?|[A-Za-z_][A-Za-z0-9_]*=.*", w[0])):
                w = w[1:]
            continue
        if b in INTERPRETERS:
            w = w[1:]
            while w and w[0].startswith("-") and w[0] != "-c":
                if w[0] == "-m":
                    return "", "wrapper"
                w = w[1:]
            if w and w[0] == "-c":
                s = " ".join(w[1:2])
                if CHAIN.search(s):
                    return "", "chain"
                try:
                    w = shlex.split(s)
                except ValueError:
                    return "", "wrapper"
                continue
            if not w:
                return "", ""
            if os.path.basename(w[0]) in INTERPRETERS:
                continue
            b = os.path.basename(w[0])                                         # the script
        script, rest = b, w[1:]
        plain = next((x for x in rest if not x.startswith("-")), "")
        if script == "route_bind.py" and plain == "check":
            return "route_bind.py:check", ""
        if script == "stage2_close.py" and plain == "run":
            return "stage#_close.py:run", ""
        if script == "signoff.py" and plain in ("run", "stage2"):
            return ("signoff.py:run" if plain == "run" else "signoff.py:stage#"), ""
        if script in ("drc_truth.py", "drc_passes.sh", "drc_passes_seeded.sh"):
            return script, ""
        return "", "wrapper"                      # another script (a wrapper such as peak.py around the real program), or unknown
    return "", "wrapper"


def loose_class(words):
    text = " ".join(str(w) for w in words)
    return next((k for rx, k in LOOSE if re.search(rx, text)), "")


def db_sizes(words):
    """sizes in MB of every database named by the command (--odb) or found in the kit (6_final.odb under --kit / --base / --run-dir), all of them"""
    text = " ".join(str(w) for w in words)
    cands = set()
    m = re.search(r"--odb[ =](\S+)", text)
    if m:
        cands.add(m.group(1).strip("'\""))
    for flag in ("--kit", "--base", "--run-dir"):
        m = re.search(flag + r"[ =](\S+)", text)
        if m:
            d = m.group(1).strip("'\"")
            for pat in ("6_final.odb", "*/6_final.odb", "*/*/6_final.odb", "*/*/*/6_final.odb", "results/*/*/*/6_final.odb", "*/results/*/*/*/6_final.odb"):
                cands.update(glob.glob(os.path.join(d, pat)))
    out = []
    for c in sorted(cands):
        try:
            out.append(os.path.getsize(c) / 1e6)
        except OSError:
            pass
    return out


def db_mb(words):
    """-> (size in MB of the LARGEST database found or None, True when databases of different sizes were found: which one is used is unclear)"""
    sz = db_sizes(words)
    if not sz:
        return None, False
    return max(sz), (max(sz) - min(sz)) > 0.1


def suggestion(peak):
    """1.2 x the peak of the size bin, at least peak + 8 GB (COORD 12-22: a wrongly lowered limit kills hours of work)"""
    return max(math.ceil(peak * 1.2), math.ceil(peak + MARGIN_GB))


def route_bind_demand(mb):
    """GB route_bind.py check itself demands for a database of this size (tools/die_plan/route_bind_need.py, the table route_bind's Session.fits uses);
    None when that module cannot be found next to this tool: then the class is never lowered (a cut below the demand makes route_bind refuse)"""
    try:
        import importlib.util
        here = os.path.dirname(os.path.realpath(__file__))
        for c in (os.path.join(here, "..", "die_plan", "route_bind_need.py"), os.path.join(here, "route_bind_need.py")):
            if os.path.isfile(c):
                sp = importlib.util.spec_from_file_location("route_bind_need", c)
                m = importlib.util.module_from_spec(sp)
                sp.loader.exec_module(m)
                return m.demand_gb(int(mb * 1e6))
    except Exception:                                      # noqa: BLE001
        pass
    return None


def route_bind_peak(mb):
    for lim, peak in ROUTE_BIND_BY_MB:
        if mb <= lim:
            return peak
    return ROUTE_BIND_BY_MB[-1][1] * mb / ROUTE_BIND_BY_MB[-1][0]


def table_peak(key, mb):
    """measured peak for this database size, None outside the measured size range (no lowering there)"""
    lo, rows = SIZE_TABLES[key]
    if mb is None or mb < lo or mb > rows[-1][0]:
        return None
    return next(p for lim, p in rows if mb <= lim)


def check(words, mem, env=None, table=None):
    """-> (mem to use, message to print or ''); MEM-GUARD = lowered / forced, MEM-WARN = below the peak, or lowering not allowed (chain, unknown wrapper, size unknown / outside the measured range)"""
    env = os.environ if env is None else env
    key, how = program(words)
    certain = bool(key) and not how
    if not key:
        key = loose_class(words) if how else ""
        if not key:
            return mem, ""
    try:
        t = table if table is not None else json.load(open(env.get("OT_SIZES_FLEET") or SIZES_FLEET))
        e = t[key]
        peak, n = float(e["peak_gb"]), int(e.get("n", 0))
    except (OSError, ValueError, KeyError, TypeError):
        return mem, ""
    if key == "drc_truth.py" and (env.get("OT_DRC_TRUTH_PAR_SHIFTS") == "1" or "--parallel-shifts" in words or "OT_DRC_TRUTH_PAR_SHIFTS=1" in words):
        return mem, ""          # two shifted passes at once: the measured (serial) peaks do not apply, the lane's 2 x ask is kept
    sugg = e.get("suggest_gb") or math.ceil(max(peak * 1.25, peak + 4))
    how_s = "class %s: peak %.1f GB over %d finished runs" % (key, peak, n)
    sized = True
    dem = None
    if key == "route_bind.py:check":
        mb, mixed = db_mb(words)
        if mb is not None:
            p = route_bind_peak(mb)
            peak, sugg = p, suggestion(p)
            how_s = "route_bind check of a %.0f MB database (largest found): measured peak %.1f GB" % (mb, p)
            dem = route_bind_demand(mb)
            if dem is None:
                sized = False
                how_s += "; route_bind's own demand could not be read (route_bind_need.py missing), so no lowering"
            elif dem > sugg:                    # 12-23: never cut below what route_bind.py itself demands for this database (else it refuses: re-check needs N GB)
                sugg = dem
                how_s += "; route_bind demands %d GB" % dem
            if mixed:
                sized = False
                how_s += "; databases of different sizes found, which one is used is unclear"
    elif key in SIZE_TABLES:
        mb, mixed = db_mb(words)
        p = table_peak(key, mb)
        if p is not None and mixed:
            sized = False                           # several databases of different sizes: unclear which one the program uses -> peak of the largest, warning only
            peak, sugg = p, suggestion(p)
            how_s = "%s, largest database %.0f MB: measured peak %.1f GB; databases of different sizes found, which one is used is unclear" % (key, mb, p)
        elif p is None:
            sized = False                           # size unknown or outside the measured range: the class figure only warns
            how_s += "; database size %s outside the measured range" % ("unknown" if mb is None else "%.0f MB" % mb)
        else:
            peak, sugg = p, suggestion(p)
            how_s = "%s of a %.0f MB database: measured peak %.1f GB" % (key, mb, p)
    if key == "stage#_close.py:run":
        sugg = max(sugg, math.ceil(peak))           # never below the class peak (growers up to 195 GB)
    if mem < peak:
        return mem, "MEM-WARN: --mem %g is below the measured peak (%s); suggested --mem %d; %s" % (mem, how_s, max(sugg, math.ceil(peak)), NOTE)
    if key == "route_bind.py:check" and sized and dem is not None and mem < dem:
        return mem, "MEM-WARN: --mem %g is below route_bind's own demand of %d GB for this database (%s); route_bind will refuse it; suggested --mem %d; %s" % (mem, dem, how_s, max(sugg, dem), NOTE)
    if mem > FACTOR * sugg and n >= MIN_RUNS:
        if not certain:
            return mem, "MEM-WARN: --mem %g is above 1.5 x the measured suggestion %d (%s) but the command is %s, so it is NOT lowered; %s" % (
                mem, sugg, how_s, "a shell chain" if how == "chain" else "run through an unknown wrapper", NOTE)
        if not sized:
            return mem, "MEM-WARN: --mem %g is above 1.5 x the class suggestion %d (%s); NOT lowered; %s" % (mem, sugg, how_s, NOTE)
        reason = env.get("OT_MEM_FORCE", "").strip()
        if reason:
            return mem, "MEM-GUARD: --mem %g kept (OT_MEM_FORCE=%s); suggestion %d (%s); %s" % (mem, reason, sugg, how_s, NOTE)
        return sugg, "MEM-GUARD: --mem %g lowered to %d (%s; request above %.1f x the suggestion; OT_MEM_FORCE=<reason> keeps it; %s)" % (mem, sugg, how_s, FACTOR, NOTE)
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
    raise SystemExit(main(sys.argv[1:]))
