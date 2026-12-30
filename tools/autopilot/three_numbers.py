#!/usr/bin/env python3
"""Three numbers per die (OWNER 12-27: "separate routing errors, timing errors and DRC errors").

stage 1 routed = router clean; stage 2 = timing pass (merged / M1V1 DRC not counted against it);
stage 3 = DRC clean (all DRC including M1.S.2, M1.S.4-5, M1.S.6, V1.S.4 and the M2/V2 rules of mid.lydrc; not checked = unknown, never clean).

Inputs, all in lanes/ (writer COUNT):
  M1V1-RESULTS.tsv   db_sha12, dirty|clean, detail      clean = the four rules 0 with deck b418059d58de and a planted control
  PARENT-CORES.tsv   die, unit, core_sha12[,core_sha12] a parent with a hard core is clean only if every core is
  TIMING-HOLD.tsv    die, unit, reason                  unsigned for DRC but its record does not show timing pass
  TIMING-PASS.tsv    die, unit, db_sha12, evidence[, rebuilt_sha12]
                     unsigned block whose setup TT and hold FF pass; db_sha12 = the counted database.  A hold or a non-DRC exclusion still wins,
                     except that with rebuilt_sha12 (timing measured on a rebuild) the exclusions that name the old database db_sha12 do not apply
All five inputs above (the two exclusion lists included) must exist: a missing one gives no numbers at all.

  MID-RESULTS.tsv    db_sha12, dirty|clean, mid_deck_sha12, control, detail
                     the M2/V2 run (mid.lydrc) on the counted database.  clean only when control starts with PASS (the planted error of that run went
                     red) and the deck is named.  A database, or a parent's hard core, without such a row is not DRC clean; dirty wins over clean.
                     No file = no database has a result: nothing is clean, the other numbers are published
"""
import re

DIES = ("S81", "HEAD", "QC", "KV")
NOT_DRC = re.compile(r"supply|logic|fault proven|timing|slack|CLOSURE", re.I)
# the wording of a SIGNED-EXCLUDE row written from a full-deck run (DECK-CENSUS 12-28): DRC markers only, any layer
DECK_ROW = r"real full-deck markers|proven unwaived deck markers"
DRC_TEXT = re.compile(r"record DRC rule FAIL|merged deck FAIL|DRC FAILS|M1/V1 (DRC )?markers|M1/V1-dirty|" + DECK_ROW)


def _rows(path):
    """the rows of one input; a missing file raises (an absent list must never raise a count)"""
    return [ln.split("\t") for ln in path.read_text().split("\n") if ln.strip() and not ln.startswith("#")]


def drc_only(reason):
    """an exclusion row whose only ground is DRC: M1/V1 or full-deck markers, M1/V1 not judged, or merged DRC not run"""
    if NOT_DRC.search(reason):
        return False
    return (reason.startswith("KNOWN DEFECT 12-2") and ("M1/V1" in reason or re.search(DECK_ROW, reason) is not None) or reason.startswith("M1/V1 NOT JUDGED")
            or reason.startswith("HOLD ") and "merged_gds_drc not run" in reason)


def mid_results(lanes):
    """-> {db_sha12: "clean" | "dirty"}; a clean row without a passed planted control or a named deck is no result"""
    path, res = lanes / "MID-RESULTS.tsv", {}
    for f in _rows(path) if path.exists() else []:
        if len(f) > 1 and f[1] == "dirty":
            res[f[0]] = "dirty"
        elif len(f) > 3 and f[1] == "clean" and f[2].strip() and f[3].startswith("PASS"):
            res.setdefault(f[0], "clean")
    return res


def inputs(lanes):
    res = {f[0]: (f[1], f[2] if len(f) > 2 else "") for f in _rows(lanes / "M1V1-RESULTS.tsv")}
    if not res:
        raise ValueError("lanes/M1V1-RESULTS.tsv is empty")
    excl = {}
    for f in _rows(lanes / "SIGNED-EXCLUDE.tsv"):
        if len(f) > 2:
            excl.setdefault((f[0], f[1]), []).append(f[2])
    ack = {f[2] for f in _rows(lanes / "COUNT-DROP-ACK.tsv") if len(f) > 3 and f[1].startswith("signed")}
    cores = {(f[0], f[1]): f[2].split(",") for f in _rows(lanes / "PARENT-CORES.tsv") if len(f) > 2}
    hold = {(f[0], f[1]) for f in _rows(lanes / "TIMING-HOLD.tsv") if len(f) > 1}
    passed = {(f[0], f[1], f[2]): f[4] if len(f) > 4 else "" for f in _rows(lanes / "TIMING-PASS.tsv") if len(f) > 3}
    return res, excl, ack, cores, hold, passed, mid_results(lanes)


def classify(row, res, excl, ack, cores, hold, passed=None, mid=None):
    """-> (router, timing, drc) for one routed tally row"""
    key, sha = (row["die"], row["unit"]), row["odb_sha256"][:12]
    try:
        router = "clean" if float(row["drc_router"]) == 0 else "errors"
    except (ValueError, TypeError):
        router = "unknown"
    if "router DRC" in (row.get("router_drc") or ""):
        router = "errors"
    why = excl.get(key, [])
    rebuilt = (passed or {}).get(key + (sha,))
    blocking = [w for w in why if not drc_only(w) and not (rebuilt and sha in w)]
    if row["signed"] == "yes":
        timing = "pass"
    elif key in hold or blocking:
        timing = "not-shown"
    elif rebuilt is not None:
        timing = "pass"
    elif why and row["unit"] in ack and all(sha in w for w in why):
        timing = "pass"
    else:
        timing = "not-shown"
    marks = (row.get("record_drc") or "", row.get("mdrc_recheck") or "")
    state, mid = res.get(sha, ("", ""))[0], mid or {}
    if "dirty" in (state, mid.get(sha)) or DRC_TEXT.search(" ".join(marks + tuple(why))):
        drc = "errors"
    elif state == "clean" and row["signed"] == "yes" and all(m in ("", "yes") for m in marks):
        dbs = [sha] + list(cores.get(key, []))
        below = [res.get(c, ("", ""))[0] for c in dbs] + [mid.get(c) for c in dbs]
        drc = "errors" if "dirty" in below else "unknown" if any(s != "clean" for s in below) else "clean"
    else:
        drc = "unknown"
    return router, timing, drc


def table(rows, lanes):
    """-> [(row, (router, timing, drc))] for the routed units of the four dies"""
    data = inputs(lanes)
    return [(r, classify(r, *data)) for r in rows if r["die"] in DIES and r["stage1"] == "yes"]


def text(rows, lanes):
    """the headline block of PUBLISHED-COUNT"""
    t = table(rows, lanes)

    def n(i, value):
        per = ", ".join("%s %d" % (d, sum(r["die"] == d and c[i] == value for r, c in t)) for d in DIES)
        return "%d (%s)" % (sum(c[i] == value for _, c in t), per)

    return ("THREE NUMBERS (use these; OWNER 12-27), of %d routed exports on the four dies:\n"
            "  1 ROUTED, router clean: %s; router errors %s; unknown %s\n"
            "  2 TIMING PASS (merged / M1V1 DRC not counted against it): %s\n"
            "  3 DRC CLEAN (all DRC incl. the four M1/V1 rules and M2/V2 by mid.lydrc, proven): %s; DRC errors %s; not checked %s\n"
            % (len(t), n(0, "clean"), n(0, "errors"), n(0, "unknown"), n(1, "pass"), n(2, "clean"), n(2, "errors"), n(2, "unknown")))
