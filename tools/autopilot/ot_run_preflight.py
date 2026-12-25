#!/usr/bin/env python3
"""ot_run_preflight.py (B7 LAUNCH-PREFLIGHT, COORD 12-11): one lightweight check to run before every ot-run launch of the
AUTO-CLOSE / hold_eco_internal_run.py / capskew_eco_run.py close-and-sign-off pipeline, so a bad launch fails in seconds,
not after a multi-hour ot-run slot.  Five checks, run together; the refusal names EVERY problem found, never just the first:

  input        every path in --input exists (file or dir) on this host
  config-key   every key in --require-key is present and non-empty in --config (JSON object, or make-style KEY=VALUE /
               'export KEY = VALUE' / 'override export KEY := VALUE' lines, as config.mk uses)
  workdir      --workdir exists or can be created, and a real file can be written there (not just os.access, which lies
               on some network mounts)
  tool         every name in --tool resolves on PATH (shutil.which)
  drt-legacy   when --kit names a kit that already ran GRT (run/logs/asap7/*/base/5_1_grt.log exists) and its config.mk
               still names MAX_ROUTING_LAYER, the floorplanned ODB's layer (the GRT-0021 line in that log) must still
               match config.mk.  GRT reads the routing layer baked into the ODB at floorplan time, so a config.mk edit
               made AFTER floorplan is silently ignored (KW-FIX-30 11-07, COORD 14:48) -- exactly the case a RESUMED job
               hits after an owner routing-layer ruling (M10-M11 added, M10-M11 pitch fixed to 124 nm, MAX_ROUTING_LAYER
               default <= M9 / cap M11): the resumed job would route and sign off quietly at the OLD layer.  Reuses
               tools/die_plan/legacy_gate.grt_layer_check() rather than re-deriving the rule.

  ot_run_preflight.py [--input PATH ...] [--config PATH] [--require-key KEY ...] [--workdir DIR] [--tool NAME ...] [--kit DIR]
exit 0 = every requested check passed (a check with nothing to check is a pass); 1 = at least one problem (full list printed).
"""
import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "die_plan"))

CFG_LINE_RE = re.compile(r'^\s*(?:override\s+)?(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*[:?]?=\s*(.*?)\s*$', re.M)


def check_inputs(paths):
    """-> [problem]: one line per path in `paths` that is neither a file nor a directory on this host."""
    return ["input missing: %s" % p for p in paths if not os.path.isfile(p) and not os.path.isdir(p)]


def load_config(path):
    """PATH -> {key: value}: a JSON object as-is; else config.mk-style KEY=VALUE / export KEY = VALUE / override export
    KEY := VALUE lines (last occurrence of a repeated key wins, matching make's own override semantics)."""
    text = Path(path).read_text(errors="replace")
    try:
        doc = json.loads(text)
    except ValueError:
        doc = None
    if isinstance(doc, dict):
        return {str(k): v for k, v in doc.items()}
    out = {}
    for m in CFG_LINE_RE.finditer(text):
        out[m.group(1)] = m.group(2)
    return out


def check_config_keys(config_path, keys):
    """-> [problem]: every key in `keys` missing or empty in the config at config_path; a key requested with no
    --config given, or a config that cannot be read, is itself a problem (fail closed, not silently skipped)."""
    if not keys:
        return []
    if not config_path:
        return ["config key requested (%s) but --config not given" % k for k in keys]
    try:
        cfg = load_config(config_path)
    except OSError as exc:
        return ["config unreadable: %s (%s)" % (config_path, exc)]
    out = []
    for k in keys:
        v = cfg.get(k)
        if v is None or str(v).strip() == "":
            out.append("config key missing or empty: %s (%s)" % (k, config_path))
    return out


def check_workdir(path):
    """-> [problem]: path (when given) does not exist / cannot be created, or a real file cannot be written under it."""
    if not path:
        return []
    p = Path(path)
    try:
        p.mkdir(parents=True, exist_ok=True)
        probe = p / (".ot_run_preflight_probe_%d" % os.getpid())
        probe.write_text("ok")
        probe.unlink()
    except OSError as exc:
        return ["work dir not writable: %s (%s)" % (path, exc)]
    return []


def check_tools(names):
    """-> [problem]: every name in `names` that does not resolve on PATH."""
    return ["tool not on PATH: %s" % n for n in names if not shutil.which(n)]


def check_drt_legacy(kit):
    """-> [problem]: --kit's config.mk MAX_ROUTING_LAYER against the ODB's already-floorplanned GRT layer (see module
    docstring); [] when --kit is not given, the kit has not reached GRT yet, or config.mk names no layer (nothing to
    compare -- legacy_gate.grt_layer_check's own 'nothing to compare' case, not a pass by omission)."""
    if not kit:
        return []
    try:
        import legacy_gate
    except ImportError as exc:
        return ["drt-legacy check unavailable: %s" % exc]
    try:
        legacy_gate.grt_layer_check(kit)
    except ValueError as exc:
        return ["deprecated/stale DRT option: %s" % exc]
    return []


def grt_layer_finding_advisories(kit):
    """-> [advisory line]: the kit's GRT_LAYER_FINDING.json (written by `ot_m12_hold.py grt-layer` after a GRT whose first GRT-0021 layer is not the effective one).  An
    advisory, never a problem: the job is not refused.  An unreadable record is itself reported"""
    if not kit:
        return []
    p = Path(kit) / "GRT_LAYER_FINDING.json"
    if not p.is_file():
        return []
    try:
        rec = json.loads(p.read_text())
        return ["ADVISORY GRT-LAYER-FINDING %s: %s (%s)" % (rec["finding"], rec["why"], p)]
    except (OSError, ValueError, KeyError, TypeError):
        return ["ADVISORY GRT-LAYER-FINDING record unreadable: %s" % p]


def preflight(a):
    """-> [problem]; every check runs regardless of earlier failures, so the caller sees the complete list."""
    out = []
    out += check_inputs(a.input or [])
    out += check_config_keys(a.config, a.require_key or [])
    out += check_workdir(a.workdir)
    out += check_tools(a.tool or [])
    out += check_drt_legacy(a.kit)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", action="append", help="path that must exist (repeatable)")
    ap.add_argument("--config", help="JSON or config.mk-style file to read --require-key from")
    ap.add_argument("--require-key", action="append", help="key that must be present and non-empty in --config (repeatable)")
    ap.add_argument("--workdir", help="directory that must exist (or be createable) and be writable")
    ap.add_argument("--tool", action="append", help="name that must resolve on PATH (repeatable)")
    ap.add_argument("--kit", help="kit dir: check its MAX_ROUTING_LAYER against an already-floorplanned ODB's GRT layer")
    a = ap.parse_args(argv)
    for adv in grt_layer_finding_advisories(a.kit):
        print("OT-RUN-PREFLIGHT " + adv)                  # loud, not a refusal
    problems = preflight(a)
    if problems:
        print("OT-RUN-PREFLIGHT REFUSED, %d problem(s):" % len(problems))
        for p in problems:
            print("  " + p)
        return 1
    print("OT-RUN-PREFLIGHT OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
