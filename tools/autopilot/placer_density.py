#!/usr/bin/env python3
"""R86 P19: did the PLACER use the density the kit asked for?  OT_PLACE_DENSITY is recorded as applied when config.mk carries `export PLACE_DENSITY = <v>` (the A/B
consumed check, env_provenance.translated, reads that line only); a fence / region hook that sets its own density would leave the config line right and the placement unchanged.
This reads what the placer PRINTED in the kit's global-placement log (run/logs/asap7/*/base/3_3_place_gp.log): the `global_placement ... -density D` command lines and the
`[INFO GPL-0023] Placement target density: D` lines, and compares them with the requested value (kit_env_provenance.json env OT_PLACE_DENSITY, else config.mk).

    python3 placer_density.py KIT         prints one line; rc 0 = PASS or nothing to check / not measured yet, 3 = the placer used another density

A log that does not exist (the kit has not placed yet) or prints no density at all is NOT MEASURED, never a pass."""
import glob
import json
import os
import re
import sys

FAIL_RC = 3
GPL_TARGET = re.compile(r"GPL-0023\]?\s+Placement target density:\s*([0-9.]+)")
GPL_CMD = re.compile(r"^(?:OT_GPL_SPARSE )?global_placement\b.*?\s-density\s+([0-9.]+)")


def _g(v):
    return "%g" % float(v)


def printed(log_text):
    """-> (command densities, target densities) in the order printed, as :g strings"""
    cmds, targets = [], []
    for ln in log_text.splitlines():
        m = GPL_CMD.match(ln)
        if m:
            cmds.append(_g(m.group(1)))
        m = GPL_TARGET.search(ln)
        if m:
            targets.append(_g(m.group(1)))
    return cmds, targets


def requested(kit):
    """-> (value as :g or None, where): OT_PLACE_DENSITY of the kit's provenance record, else the config.mk line (None when neither)"""
    try:
        rec = json.load(open(os.path.join(kit, "kit_env_provenance.json")))
        v = str((rec.get("env") or {}).get("OT_PLACE_DENSITY") or "").strip()
        if v:
            return _g(v), "kit_env_provenance.json env OT_PLACE_DENSITY"
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    try:
        m = re.findall(r"(?m)^export PLACE_DENSITY\s*=\s*([0-9.]+)\s*$", open(os.path.join(kit, "config.mk"), errors="replace").read())
        if m:
            return _g(m[-1]), "config.mk PLACE_DENSITY"
    except (OSError, ValueError):
        pass
    return None, ""


def judge(want, where, log_text):
    """-> (verdict, line): PASS | FAIL | NOT-MEASURED | NOTHING-REQUESTED"""
    if want is None:
        return "NOTHING-REQUESTED", "PLACER-DENSITY NOTE: the kit requests no density (no OT_PLACE_DENSITY, no config PLACE_DENSITY)"
    if log_text is None:
        return "NOT-MEASURED", "PLACER-DENSITY NOT MEASURED: no global-placement log yet (requested %s from %s)" % (want, where)
    cmds, targets = printed(log_text)
    if not cmds and not targets:
        return "NOT-MEASURED", "PLACER-DENSITY NOT MEASURED: the global-placement log prints no -density command line and no GPL-0023 line (requested %s from %s)" % (want, where)
    off = sorted({d for d in cmds + targets if d != want})
    if off:
        return "FAIL", ("PLACER-DENSITY FAIL: requested %s (%s) but the placer printed %s (global_placement -density %s; GPL-0023 target %s): a fence/region/hook set its own "
                        "density, the knob changed nothing" % (want, where, ", ".join(off), ",".join(sorted(set(cmds))) or "-", ",".join(sorted(set(targets))) or "-"))
    return "PASS", "PLACER-DENSITY PASS: requested %s (%s), the placer printed it in %d command line(s) and %d target line(s)" % (want, where, len(cmds), len(targets))


def check(kit):
    kit = os.path.abspath(kit)
    logs = sorted(glob.glob(os.path.join(kit, "run/logs/asap7/*/base/3_3_place_gp.log")))
    text = None
    if logs:
        try:
            text = open(logs[-1], errors="replace").read()
        except OSError:
            text = None
    want, where = requested(kit)
    return judge(want, where, text)


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    if len(a) != 1:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    verdict, line = check(a[0])
    print(line)
    return FAIL_RC if verdict == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
