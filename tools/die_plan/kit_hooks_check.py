#!/usr/bin/env python3
"""kit_hooks_check: ORFS silently skips a *_TCL hook whose file does not exist (source_env_var_if_exists), so a kit whose config.mk names
a missing hook builds WITHOUT it (col_h9_r2 pvfef7c177 routed on the stock M4/M5 spacing table: /work/prl_pre_route.tcl did not exist).

  referenced(kit)      -> [(var, file)] every  export *_TCL = /work/<file>  of config.mk plus the `source /work/<file>` lines of the chain
                          files it names (one level)
  missing(kit)         -> the referenced files the kit does not have
  assert_complete(kit) raises ValueError at GENERATION time when any is missing
  prl_required(kit)    the kit asks for the M4/M5 parallel-run spacing rule (prl_pre_route.tcl hook or OT_ROUTER_TECH_RULES = prl)
  record(kit, table)   the stage-1 record section: referenced hooks with file present, and the spacing table the routed database carries
                       (odb_short_scan stats.spacing_table); prl_ok False when the kit needs PRL and the database still has 24 nm (stock)"""
import re
import sys
from pathlib import Path

VAR = re.compile(r"(?m)^\s*(?:override\s+)?export\s+([A-Z0-9_]*_TCL)\s*[:+?]?=\s*(\S+)\s*$")
SOURCE = re.compile(r"(?m)^\s*source\s+(?:-\w+\s+)?/work/(\S+)\s*$")
PRL_VALUE = 25            # nm: M4 / M5 width 24, prl 20 with the deck rule (stock table: 24)


def referenced(kit):
    kit = Path(kit)
    try:
        cfg = (kit / "config.mk").read_text(errors="replace")
    except OSError:
        return []
    out, seen = [], set()
    for var, val in VAR.findall(cfg):
        if val.startswith("/work/"):
            out.append((var, val[len("/work/"):]))
    for var, name in list(out):
        chain = kit / name
        if chain.is_file() and chain.stat().st_size < 1_000_000:
            for sub in SOURCE.findall(chain.read_text(errors="replace")):
                out.append((var + " > " + name, sub))
    res = []
    for var, f in out:
        if (var, f) not in seen:
            seen.add((var, f))
            res.append((var, f))
    return res


def missing(kit):
    return [(var, f) for var, f in referenced(kit) if not (Path(kit) / f).is_file()]


def assert_complete(kit):
    m = missing(kit)
    if m:
        raise ValueError("kit %s: config.mk names hook file(s) the kit does not have (ORFS would skip them silently): %s"
                         % (kit, ", ".join("%s=/work/%s" % x for x in m[:8])))


def prl_required(kit):
    try:
        cfg = (Path(kit) / "config.mk").read_text(errors="replace")
    except OSError:
        return False
    return "prl_pre_route.tcl" in cfg or bool(re.search(r"(?m)^\s*(?:override\s+)?export\s+OT_ROUTER_TECH_RULES\s*=\s*prl\s*$", cfg))


def record(kit, table):
    """table = {"M4": value, "M5": value} (nm, findV55Spacing(24, 20) of the routed database) or None when not measured"""
    refs = referenced(kit)
    table = table if isinstance(table, dict) else None
    need = prl_required(kit)
    seen = bool(table) and all(table.get(k) == PRL_VALUE for k in ("M4", "M5"))
    return dict(referenced=[dict(var=v, file=f, present=(Path(kit) / f).is_file()) for v, f in refs],
                missing=[f for v, f in refs if not (Path(kit) / f).is_file()],
                spacing_table_w24_prl20=table, prl_required=need, prl_in_database=seen if table else None,
                prl_ok=(not need) or seen)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "check":
        bad = missing(sys.argv[2])
        for v, f in bad:
            print("MISSING", v, f)
        sys.exit(1 if bad else 0)
    print(__doc__)
    sys.exit(2)
