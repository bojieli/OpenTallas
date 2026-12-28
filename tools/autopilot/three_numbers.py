#!/usr/bin/env python3
"""Three numbers per die (OWNER 12-27: "separate routing errors, timing errors and DRC errors").

stage 1 routed = router clean; stage 2 = timing pass (merged / M1V1 DRC not counted against it);
stage 3 = DRC clean (all DRC including M1.S.2, M1.S.4-5, M1.S.6, V1.S.4; not checked = unknown, never clean).

Inputs, all in lanes/ (writer COUNT):
  M1V1-RESULTS.tsv   db_sha12, dirty|clean, detail      clean = the four rules 0 with deck b418059d58de and a planted control
  PARENT-CORES.tsv   die, unit, core_sha12[,core_sha12] a parent with a hard core is clean only if every core is
  TIMING-HOLD.tsv    die, unit, reason                  unsigned for DRC but its record does not show timing pass
  TIMING-PASS.tsv    die, unit, db_sha12, evidence  unsigned block whose setup TT and hold FF pass on that db, no logic or other exclusion
"""
import re

DIES = ("S81", "HEAD", "QC", "KV")
NOT_DRC = re.compile(r"supply|logic|fault proven|timing|slack|CLOSURE", re.I)
DRC_TEXT = re.compile(r"record DRC rule FAIL|merged deck FAIL|DRC FAILS|M1/V1 (DRC )?markers|M1/V1-dirty")


def _rows(path):
    try:
        return [ln.split("\t") for ln in path.read_text().split("\n") if ln.strip() and not ln.startswith("#")]
    except OSError:
        return []


def drc_only(reason):
    """an exclusion row whose only ground is M1/V1 DRC markers"""
    return reason.startswith("KNOWN DEFECT 12-2") and "M1/V1" in reason and not NOT_DRC.search(reason)


def inputs(lanes):
    res = {f[0]: (f[1], f[2] if len(f) > 2 else "") for f in _rows(lanes / "M1V1-RESULTS.tsv")}
    if not res:
        raise ValueError("lanes/M1V1-RESULTS.tsv is missing or empty")
    excl = {}
    for f in _rows(lanes / "SIGNED-EXCLUDE.tsv"):
        if len(f) > 2:
            excl.setdefault((f[0], f[1]), []).append(f[2])
    ack = {f[2] for f in _rows(lanes / "COUNT-DROP-ACK.tsv") if len(f) > 3 and f[1].startswith("signed")}
    cores = {(f[0], f[1]): f[2].split(",") for f in _rows(lanes / "PARENT-CORES.tsv") if len(f) > 2}
    hold = {(f[0], f[1]) for f in _rows(lanes / "TIMING-HOLD.tsv") if len(f) > 1}
    passed = {(f[0], f[1], f[2]) for f in _rows(lanes / "TIMING-PASS.tsv") if len(f) > 3}
    return res, excl, ack, cores, hold, passed


def classify(row, res, excl, ack, cores, hold, passed=frozenset()):
    """-> (router, timing, drc) for one routed tally row"""
    key, sha = (row["die"], row["unit"]), row["odb_sha256"][:12]
    try:
        router = "clean" if float(row["drc_router"]) == 0 else "errors"
    except (ValueError, TypeError):
        router = "unknown"
    if "router DRC" in (row.get("router_drc") or ""):
        router = "errors"
    why = excl.get(key, [])
    if row["signed"] == "yes" or key + (sha,) in passed:
        timing = "pass"
    elif why and all(map(drc_only, why)) and row["unit"] in ack and key not in hold:
        timing = "pass"
    else:
        timing = "not-shown"
    marks = (row.get("record_drc") or "", row.get("mdrc_recheck") or "")
    state = res.get(sha, ("", ""))[0]
    if state == "dirty" or DRC_TEXT.search(" ".join(marks + tuple(why))):
        drc = "errors"
    elif state == "clean" and row["signed"] == "yes" and all(m in ("", "yes") for m in marks):
        below = [res.get(c, ("", ""))[0] for c in cores.get(key, [])]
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
            "  3 DRC CLEAN (all DRC incl. the four M1/V1 rules, proven): %s; DRC errors %s; not checked %s\n"
            % (len(t), n(0, "clean"), n(0, "errors"), n(0, "unknown"), n(1, "pass"), n(2, "clean"), n(2, "errors"), n(2, "unknown")))
