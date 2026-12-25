#!/usr/bin/env python3
"""stage_profile.py -- the ONE stage switch of every kit, wave and gate (STAGE1-PROFILE, OWNER 12-06 rule 1 / 7 / 9).

  stage 1 (DEFAULT) = exported detailed routing only: route flow = synth .. CTS .. GRT .. detail route .. 6_final.odb, then the
                      all-layer short scan + PG connectivity record (stage1_record.py) and the export.  No hold / setup repair,
                      no LEC, no merged DRC, no sign-off timing run.  Every paperwork / later-stage gate is ADVISORY: one line
                      `STAGE1-ADVISORY <CODE>: <detail> (<reason>)`, never rc != 0.
  stage 2           = timing: the full flow with hold / setup repair and the sign-off run (the pre-12-06 behaviour), launched
                      after the stage-1 export.
  stage 3           = merged DRC + equivalence.
Nothing of a later stage gates, stops, holds or delays an earlier one.

Selection (first that is set): env OT_STAGE = 1 | 2 | 3, kit file <kit>/stage (written at kit generation from the gen env), else 1.
OT_STAGE1_STRICT = 1 (every class) or a comma list of codes restores the hard failure of those classes in stage 1.

A gate asks `advisory(CODE, detail)`: True = report only (the line is already printed), the caller must NOT fail.  False = the gate
keeps its old behaviour (stage >= 2, strict, or a code that is not registered here).  A check that PROVES the run cannot route
(a missing netlist / LEF / liberty / database) is not paperwork and must not be routed through this module.
"""
import os
import re
import sys
from pathlib import Path

STAGE_ENV = "OT_STAGE"
STRICT_ENV = "OT_STAGE1_STRICT"
KIT_FILE = "stage"
PREFIX = "STAGE1-ADVISORY"

# code -> one-line reason it does not gate stage 1
PAPERWORK = {
    "SRC_MANIFEST": "sealed-source hash / manifest check is provenance paperwork",
    "ENV-PROVENANCE": "gen-env / wave-reference provenance record is paperwork",
    "KIT_INPUT_MISSING": "the missing input is a later-stage record (LEC / sign-off / timing), not a routing input",
    "KIT_NOT_SELF_CONTAINED": "kit self-containment record is paperwork; a missing routing input fails the flow itself",
    "KEYCLASH": "row key bookkeeping; the bind is the authority",
    "COMPOSEDROP": "compose-drop bookkeeping; the bind is the authority",
    "TYPE_DEFINE_NOEFFECT": "a define without effect is a lint finding",
    "RESET_RELAY_RECORD": "recorded reset relay name is a timing / paperwork record",
    "ENV-EFFECT": "a requested knob that did not reach config.mk; the stage-1 runner ignores the hold / setup repair knobs anyway",
    "LEC": "equivalence is stage 3",
    "HOLD_GATE": "hold is stage 2",
    "SETUP_GATE": "setup timing is stage 2",
    "GRT_POLICY": "GRT TT/FF timing policy is stage 2",
    "MERGED_DRC": "merged DRC is stage 3",
    "KIT_SIGNOFF_BIND": "sign-off binding (FF files, merged-DRC modules, alias step, view shas) is stage 2 / 3 input, never a routing input",
    "EXPORT_RECORD": "the export builds the short-scan + PG record itself (stage1_record.py)",
    "ARCHIVE": "archive / export / disk reserve never block",
    "CX_REANCHOR": "a carried collector chain re-anchored at another release depth or over the reach is a latency / timing price (reset release legs may be multicycle)",
    "RAW_REPICK": "a type whose landing reset relays could not be re-picked keeps its rows; the strict bind is the authority and names every such type at once",
    "TAPREACH_REVERT": "a type the tap-reach step put back keeps its old taps: its reach stays unmet (clock timing, stage 2); it routes",
    "STREET_HOP": "a street hop over the reach (check_street_hops, a die obligation of the die owner) prices a register stage (timing, stage 2); the wire still routes",
    "ADV_C2_REACH": "a reader-start hop over the 405 um reach (adv_c2_reach length finding) prices a register stage (timing, stage 2); the wire still routes",
    "G0_REACH": "a hop / station spacing / clock landing leg over the reach prices a register stage (timing, stage 2); the wire still routes",
}
# KIT_INPUT_MISSING is advisory only for these later-stage files (basename patterns)
_LATER_INPUT = re.compile(r"(^|/)(lec[^/]*\.json|lec(_post|_run)?(/|$)|signoff[^/]*\.json|PROVENANCE\.json|merged_gds_drc|"
                          r"[^/]*\.(spef|sdf)(\.gz)?$|[^/]*timing[^/]*\.(json|rpt)$|kit_env_provenance\.json|SRC_MANIFEST[^/]*)")


def stage(environ=None, kit=None):
    """-> 1 | 2 | 3"""
    env = os.environ if environ is None else environ
    v = str(env.get(STAGE_ENV) or "").strip()
    if not v and kit:
        try:
            v = (Path(kit) / KIT_FILE).read_text().split()[0]
        except (OSError, IndexError):
            v = ""
    return int(v) if v in ("1", "2", "3") else 1


def is_stage1(environ=None, kit=None):
    return stage(environ, kit) == 1


def strict(code, environ=None):
    v = str((os.environ if environ is None else environ).get(STRICT_ENV) or "").strip()
    if v in ("", "0"):
        return False
    return v == "1" or code.upper() in {x.strip().upper() for x in v.split(",")}


def later_stage_input(path):
    """True when a missing kit input is a later-stage record (LEC / sign-off / timing / provenance), never a routing input"""
    return bool(_LATER_INPUT.search(str(path)))


def is_advisory(code, environ=None, kit=None):
    return code in PAPERWORK and is_stage1(environ, kit) and not strict(code, environ)


def line(code, detail=""):
    d = " ".join(str(detail).split())[:400]
    return "%s %s: %s (%s; OT_STAGE=2 or %s=%s restores the stop)" % (PREFIX, code, d or "-", PAPERWORK.get(code, "?"), STRICT_ENV, code)


def advisory(code, detail="", environ=None, kit=None, out=None, log=None):
    """True = stage 1 and the class is paperwork: the one-line reason is printed (and appended to `log` when given), the caller goes on."""
    if not is_advisory(code, environ, kit):
        return False
    text = line(code, detail)
    print(text, file=sys.stderr if out is None else out, flush=True)
    if log:
        try:
            with open(log, "a") as fh:
                fh.write(text + "\n")
        except OSError:
            pass
    return True


def rc(code, old_rc, detail="", environ=None, kit=None, out=None, log=None):
    """exit-code form: 0 when `advisory`, else old_rc"""
    return 0 if (old_rc and advisory(code, detail, environ, kit, out, log)) else old_rc


def write_kit_marker(kit, environ=None):
    """kit generation: record the stage this kit was generated for (run_kit.sh reads it; env OT_STAGE at run time wins)"""
    s = stage(environ)
    (Path(kit) / KIT_FILE).write_text("%d\n" % s)
    return s


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    if a[:1] == ["stage"]:
        print(stage(kit=a[1] if len(a) > 1 else None))
        return 0
    if a[:1] == ["advisory"] and len(a) >= 2:      # shell form: exit 0 = advisory (go on), 1 = the gate stands
        return 0 if advisory(a[1], " ".join(a[3:]), kit=a[2] if len(a) > 2 and a[2] != "-" else None) else 1
    if a[:1] == ["classes"]:
        for k, v in PAPERWORK.items():
            print("%s\t%s" % (k, v))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
