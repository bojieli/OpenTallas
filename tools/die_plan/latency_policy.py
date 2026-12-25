"""LATENCY-ADVISORY (OWNER 12-06: no accelerator has a fixed latency budget in hardware; the as-built netlist is the truth and the
latency calendar / R8 tables are regenerated at the END).  One classifier for the bind: which error classes are latency-derived
ADVISORIES (reported, written to the receipt, never an error, exit 0) and which stay blocking.  OT_LATENCY_STRICT=1 restores the
old hard-fail mode.

ADVISORY (default):  LANE_ASBUILT / LANE_ASBUILT_TOTAL (delivered stages != latency table), LANE_LATENCY, LANE_CYCLES,
  ALIGN_GROUP / ALIGN_BUDGET (equal-depth groups), LF_CS_DEPTH depth mismatches (plan stage(s) vs bound), FIXED_LATENCY_* and R8_UNLANDED
  (latency consumers), R8_STALE / R8_STALE_TOTAL / R8_UNCOVERED (the R8 table is regenerated from the as-built bind),
  PARAM_REGEN 'pair image ... is stale for this bind' and 'K round trips differ'.
BLOCKING (unchanged): R8_TABLE (an unreadable / malformed table), ALIGN_GROUP_DECL (a malformed declaration), LF_CS_DEPTH structural
  findings (not a plan type / no bound module file), every other PARAM_REGEN, EMIT, unbound / undriven / multiply bound, widths, PRE, G0, GENDRY.
"""
import os
import re

STRICT_ENV = "OT_LATENCY_STRICT"
LAST_ENV = "OT_BIND_LATENCY_LAST"          # row_gate --latency-last: just the pair-image-stale class (stays valid under strict)

_PREFIX = ("LANE_ASBUILT", "LANE_LATENCY", "LANE_CYCLES", "ALIGN_BUDGET", "FIXED_LATENCY_", "R8_UNLANDED", "R8_STALE", "R8_UNCOVERED")
_STALE_PAIR = re.compile(r"^PARAM_REGEN \S+: pair image \S+ is stale for this bind")
_K_RT = re.compile(r"^PARAM_REGEN \S+: .*K round trips differ")
_LFCS = re.compile(r"^LF_CS_DEPTH \S+ .*(stage\(s\)|unrealized core station|station\(s\))")


def strict(environ=None):
    return (os.environ if environ is None else environ).get(STRICT_ENV) == "1"


def is_pair_stale(msg):
    return bool(_STALE_PAIR.match(str(msg)))


def is_latency_class(msg):
    m = str(msg)
    if m.startswith(_PREFIX):
        return True
    if m.startswith("ALIGN_GROUP ") or m.startswith("ALIGN_GROUP:"):      # not ALIGN_GROUP_DECL
        return True
    return bool(_STALE_PAIR.match(m) or _K_RT.match(m) or _LFCS.match(m))


def is_advisory(msg, environ=None):
    env = os.environ if environ is None else environ
    if env.get(LAST_ENV) == "1" and is_pair_stale(msg):
        return True
    return (not strict(env)) and is_latency_class(msg)


def klass(msg):
    p = str(msg).split()
    return p[0].rstrip(":") if p else "?"
