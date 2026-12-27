#!/usr/bin/env python3
"""Make a kit load m1v1_route_rules.tcl before detail route: `m1v1_wire.py KIT`.

A database that stops at pin access with these rules (DRT-1231): `m1v1_wire.py KIT --fallback LOG --m1 NM --v1 NM` (0 = leave
that layer at the tech value).  It writes the lower values into the kit's copy of the rules and m1v1_fallback.json, which keeps
the LOG's DRT-1231 line and sha256; the kit check passes.  Stage 1 only: the row says fallback, and a signature still needs the
M1/V1 check clean.

Before global route: sourced first in the kit's POST_GLOBAL_ROUTE_TCL (stored in 5_1_grt.odb, detail route loads it).
Always also at detail route (PRE_DETAIL_ROUTE_TCL, or first in the file it already names): the rules wrap detailed_route there and
put the PDK's 18 nm back when it returns, so the routed database is not saved with the router-only values.
A kit that has routed is left alone."""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

RULES = "m1v1_route_rules.tcl"
LINE = "source /work/%s\n" % RULES
RECORD = "m1v1_fallback.json"


def hook_file(config, var):
    """the /work file the last `export <var> =` line of a config.mk text names, else None"""
    found = re.findall(r"^(?:override\s+)?export\s+%s\s*[:?]?=\s*/work/(\S+)\s*$" % var, config, re.M)
    return found[-1] if found else None


def stage_file(kd, name):
    return any(Path(kd).glob("run/results/asap7/*/*/" + name))


def install(kd):
    """-> what was done (one line)"""
    kd = Path(kd)
    mk = kd / "config.mk"
    config = mk.read_text()
    if stage_file(kd, "5_2_route.odb"):
        return "left alone: already routed"
    shutil.copyfile(Path(__file__).with_name(RULES), kd / RULES)
    (kd / RECORD).unlink(missing_ok=True)    # the normal rules again: an older fallback record no longer describes the kit
    done = []
    if not stage_file(kd, "5_1_grt.odb"):
        name = hook_file(config, "POST_GLOBAL_ROUTE_TCL")
        if name is not None:
            prefix(kd, "POST_GLOBAL_ROUTE_TCL", name)
            done.append("POST_GLOBAL_ROUTE_TCL (/work/%s)" % name)
    # detail route too, always: only there is detailed_route wrapped, which puts the PDK spacing back before the database is saved
    name = hook_file(config, "PRE_DETAIL_ROUTE_TCL")
    declared = re.search(r"^(?:override\s+)?export\s+PRE_DETAIL_ROUTE_TCL\b", config, re.M)
    if name is not None and (name == RULES or (kd / name).is_file()):
        prefix(kd, "PRE_DETAIL_ROUTE_TCL", name)
        done.append("PRE_DETAIL_ROUTE_TCL (/work/%s)" % name)
    elif not declared:
        mk.write_text(config.rstrip("\n") + "\nexport PRE_DETAIL_ROUTE_TCL = /work/%s\n" % RULES)
        done.append("config.mk: export PRE_DETAIL_ROUTE_TCL added (RESYNTH-GUARD may now see config.mk as newer than restored results)")
    elif not done:
        if name is not None:
            prefix(kd, "PRE_DETAIL_ROUTE_TCL", name)    # not a kit file: refuses
        raise SystemExit("m1v1_wire: PRE_DETAIL_ROUTE_TCL is not a /work file; add `%s` to that hook by hand" % LINE.strip())
    else:
        done.append("PRE_DETAIL_ROUTE_TCL not wired: the routed database keeps the raised M1 / V1 spacing")
    return "loaded by " + ", ".join(done)


def prefix(kd, var, name):
    """source the rules first in the kit hook `var` names"""
    if name == RULES:
        return
    hook = kd / name
    if not hook.is_file():
        raise SystemExit("m1v1_wire: %s = /work/%s is not a kit file" % (var, name))
    text = hook.read_text()
    if LINE not in text:
        hook.write_text(LINE + text)


def fallback(kd, log, m1, v1):
    """-> what was done; refuses without a DRT-1231 line in `log` or with a value that is not below the normal one"""
    kd, data = Path(kd), Path(log).read_bytes()
    error = next((l for l in data.decode(errors="replace").split("\n") if "DRT-1231" in l), None)
    if error is None:
        raise SystemExit("m1v1_wire: %s has no DRT-1231 line: no fallback" % log)
    if not (0 <= m1 <= 25 and 0 <= v1 <= 27 and (m1, v1) != (25, 27)):
        raise SystemExit("m1v1_wire: --m1 0..25 and --v1 0..27, at least one lower than 25 / 27")
    done = install(kd)
    rules = kd / RULES
    rules.write_text("set ::m1v1_nm {M1 %d V1 %d}\n" % (m1, v1) + Path(__file__).with_name(RULES).read_text())
    (kd / RECORD).write_text(json.dumps(dict(reason="DRT-1231", m1_nm=m1, v1_nm=v1, log=str(log), error=error.strip()[:300],
                                             log_sha256=hashlib.sha256(data).hexdigest()), indent=1) + "\n")
    return "fallback M1 %d V1 %d (%s); %s" % (m1, v1, RECORD, done)


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 1:
        print("M1V1-WIRE", install(a[0]))
    elif len(a) == 7 and a[1::2] == ["--fallback", "--m1", "--v1"]:
        print("M1V1-WIRE", fallback(a[0], a[2], int(a[4]), int(a[6])))
    else:
        raise SystemExit(__doc__)
