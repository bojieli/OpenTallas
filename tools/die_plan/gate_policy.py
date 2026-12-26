#!/usr/bin/env python3
"""gate_policy: which die-plan-check findings BLOCK and which are REPORT-ONLY (GATE-SPEEDUP, OWNER 11-29 ~23:00).

BLOCK only on what makes a result wrong: generation and strict bind, die rules (G0), latency, netlist consistency / verify.
REPORT-ONLY, run beside the builds: lint-style advisory prechecks, plan / image reviews, deferral expiry, file-link checks,
estimators and proof receipts whose authority is a blocking step (the strict bind, LATCHECK, G0).

A class not listed in REPORT_ONLY BLOCKS (a new check blocks until someone files it here).

PRE tiers (plan_gate_pre.py check --tier, $OT_PRE_TIER):
  block   the gate path: report-only classes are not run
  report  the beside run: only report-only classes' lines are the point (every class they need still runs)
  all     everything runs; report-only findings are WARN REPORT-ONLY, never FAIL"""
import os

# plan_gate_pre classes / FAIL-line tokens that are report-only, with the reason
REPORT_ONLY = {
    "ADVISORY": "static estimator, WARN only",
    "TREEPRE": "tree lint, WARN only",
    "ABSPATH": "file-link check",
    "TOOLSTALE": "tool-copy age lint; TOOLROOT (blocking) pins the tools",
    "ROWS": "consumer-row proof receipt; the strict bind judges the rows",
    "R8STALE": "table-age predictor; strict bind + LATCHECK are the latency authority",
    "R8BOUND": "table-bound estimator, report only",
    "DEPTH": "logic-depth budget estimator (timing lint)",
    "RSTREACH": "reset reach estimator (timing)",
    "TAPREACH": "tap radius estimator",
    "STALETABLE": "derived-table age lint",
    "STNINV": "station chain order lint (zig-zag routes)",
    "INOUTLINE": "coordinate lint; SITE-OFF-OUTLINE (blocking) covers sites, pins and taps",
    "PINEDGE": "landing pins inside the block edge; the exceptions are not known yet",
    "STNXREF": "station cross-reference records, report only",
    "HALOCORNER": "halo corner estimator",
    "FTSITE": "feed-through site lint",
    "FENCEGEOM": "fence shape lint",
    "STRAPREACH": "strap reach estimator",
    "SOFTREACH": "soft-cell reach estimator",
    # COORD 12-16: not merely an estimator -- the measure cannot separate real from sound (i_kvs_hroot_Q_o_cN scores
    # identically at 1547.1 um where it is REAL and where it is SOUND), so no threshold on it can be right.  49 of the 106
    # bands in the ten counted records are false positives.  Never move this back to blocking.
    "BANDREACH": "band reach estimator; the measure carries no real-vs-sound information, report only",
    "MONLEG": "monitor leg estimator",
    "RSTPIN": "reset pin reach, report only",
    "RSTNAMES": "reset name list, report only",
    "LATPKG": "copied-forward latency package list, report only",
    "ABSTRACT-BLANKET-OBS": "view OBS lint",
    "RESET-RECEIPT": "re-sign receipt flag",
    "STRAP-REACH": "strap reach estimator (STRAPREACH's line token)",
}
# ADVISORY's lines are ADV-<CHECK> (a crash: ADV-<CHECK>-UNCHECKED); these ADV- checks are blocking classes of their own
BLOCKING_ADV = ("ADV-SITE-OFF-OUTLINE", "ADV-PHASE-BIND", "ADV-C2-REACH")
# classes whose run is skipped in the block tier (the others in REPORT_ONLY cost seconds or share a pass with a blocking class)
SKIP_IN_BLOCK = ("ADVISORY", "TREEPRE", "ABSPATH", "TOOLSTALE", "ROWS", "R8STALE", "R8BOUND", "DEPTH", "RSTREACH", "TAPREACH",
                 "STALETABLE", "STNINV", "INOUTLINE", "STNXREF", "HALOCORNER", "FTSITE", "FENCEGEOM", "STRAPREACH",
                 "SOFTREACH", "RSTPIN", "RSTNAMES", "LATPKG", "ABSTRACT-BLANKET-OBS", "BANDREACH")
# LATENCY-ADVISORY (OWNER 12-06: the latency calendar is done last; a stage added anywhere changes these counts): the latency-pricing PRE
# classes are report-only unless OT_LATENCY_STRICT=1.  Structural classes (SCHEMA, INPUT, GEOM, ROWSINK, RELAYSINK, LANDREMAP, GENDRY ...) still block.
LATENCY_ONLY = {
    "ISTPRICE": "stored latency row short of the live station counts (latency pricing)",
    "ISTCYC": "fixed_cycles not re-priced after a station change (latency pricing; ISTCYC-KIT too)",
    "FIXEDCYC": "lane fixed_cycles vs its latency table row (latency pricing)",
}
# STAGE-1 G0 (WIDEN-BIND 12-06, OWNER rules 1, 2, 3, 9): after an outline / spacing change every lane hop, ft slot and clock landing leg
# that crosses the new room is longer than the reach (486 "stations" + ~300 "hops" G0 errors on a 100 um S81 stretch; KV x1080 stopped on ONE
# "export relay leg 1282 um exceeds 405").  A longer leg costs a register stage, added later; it never proves the run cannot route.  These G0
# ERROR lines are the stage_profile class G0_REACH: (check, message pattern).  Every other G0 error still blocks.
STAGE1_G0_REACH = (
    ("stations", r"> ft_station_max_um"),
    ("hops", r"um > reach [0-9]"),
    ("clock_landings", r"(hop|leg) [0-9.]+ ?um exceeds ?[0-9]"),
    ("ft_s0_window", r"um \(worst bit [0-9.]+ um\) from its [NSEW] in window .* > reach [0-9]"),     # station 0 far from its window pin
    ("reset", r"reset wavefront: [0-9]+ partitions have no neighbour rst_o within [0-9.]+ um"),     # reset-release leg (may be multicycle)
)


def g0_reach(finding):
    """True when a G0 finding is a reach-only (timing price) line"""
    import re
    c, m = str(finding.get("check")), str(finding.get("msg"))
    return any(c == k and re.search(rx, m) for k, rx in STAGE1_G0_REACH)


def g0_stage1_split(errors):
    """G0 ERROR findings -> (blocking, reach_only)"""
    reach = [x for x in errors if g0_reach(x)]
    return [x for x in errors if not g0_reach(x)], reach


TIERS = ("block", "report", "all")
PREFIX = "WARN REPORT-ONLY "


def latency_classes(environ=None):
    """the latency-pricing PRE classes that are report-only now: all of LATENCY_ONLY, none under OT_LATENCY_STRICT=1"""
    import os
    return {} if (os.environ if environ is None else environ).get("OT_LATENCY_STRICT") == "1" else dict(LATENCY_ONLY)


def token_class(token):
    """the report-only class a FAIL token belongs to, or None (blocking).  `<C>-<SUB>` and `<C>-UNCHECKED` belong to C."""
    t = str(token).rstrip(":").upper()
    if t.startswith("ADV-"):
        return None if any(t == b or t.startswith(b + "-") for b in BLOCKING_ADV) else "ADVISORY"
    for c in {**REPORT_ONLY, **latency_classes()}:
        if t == c or t.startswith(c + "-"):
            return c
    return None


def demote(lines):
    """FAIL lines of report-only classes -> WARN REPORT-ONLY lines; everything else unchanged, order kept"""
    out = []
    for x in lines:
        if x.startswith("FAIL "):
            parts = x.split()
            if len(parts) > 1 and token_class(parts[1]):
                x = PREFIX + x[5:]
        out.append(x)
    return out


def tier_of(arg=None, environ=None):
    import os
    t = arg or (os.environ if environ is None else environ).get("OT_PRE_TIER") or "block"
    if t not in TIERS:
        raise ValueError(f"PRE tier {t!r}: one of {', '.join(TIERS)}")
    return t


def type_list(var, env=None):
    """the type names in $var: a file of names, or a list a,b -> set; None when it is not set.  ValueError: file not readable, or no name in it"""
    env = os.environ if env is None else env
    text = env.get(var, "").strip()
    if not text:
        return None
    if "/" in text or os.path.isfile(text):
        try:
            with open(text) as f:
                text = f.read()
        except OSError as e:
            raise ValueError(f"{var}: {e}") from e
    names = set(text.replace(",", " ").split())
    if not names:
        raise ValueError(f"{var} names no type")
    return names


def finished_only(tn, build, finished, limited=False):
    """may a finding on type tn be reported instead of stopping?  Only when tn is known to be finished (on the finished list), what is built is
    known (a build list, or a bind limited to other types) and tn is not on the build list.  Everything unknown stops."""
    return tn in (finished or ()) and (build is not None or limited) and tn not in (build or ())


def built_types_sig(env=None):
    """what a verdict under these lists depends on (for the signature of gate records); [] without them"""
    env = os.environ if env is None else env
    out = []
    for var in ("OT_PRE_BUILD_TYPES", "OT_PRE_FINISHED_TYPES"):
        try:
            names = type_list(var, env)
        except ValueError as e:
            names = [str(e)]
        out.append(None if names is None else sorted(names))
    return out + [env.get("OT_BIND_ONLY_TYPES", "")] if any(out) else []
