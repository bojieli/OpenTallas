#!/usr/bin/env python3
"""stack13_postgen: STACK13-POSTGEN 12-16 (FORMG-GEN-PIN option (b)).  A kit generated with OT_GEN_STACK13=1 on a generator that cannot
apply stack13 (a bind-pinned whole rt older than 12-08: S81 formG on ac15acf1d7e8, QC on 171a54152144) silently stayed M8: the knob was inert.  The
wave runs this, from rt/current on the kit's host, right after gen:

  stack13_postgen.py KIT --plan P --type T [--max-layer M9]

  - KIT already carries stack13_kit.json (the generator applied stack13): PRESENT, nothing changed, exit 0.
  - otherwise stack13.patch(KIT, the plan's taps of T, MAX) with the kit's plan_pins.json, then kit_m9_cap_check and
    signoff.m9_reservation_check on the patched kit: PATCHED, exit 0.
  - the patch raises, or either check finds a problem, or stack13_kit.json is still missing: FAIL, exit 3.  The kit is REFUSED: the
    wave fails the attempt with the reason.  A kit that asked for stack13 never goes on as an M8 kit.

Every outcome writes KIT/stack13_postgen.json {verdict, reason, ...} and prints ONE line 'STACK13_POSTGEN <verdict> ...'.
No resynthesis: a fresh gen has no 1_synth yet (stack13.py docstring: only an already synthesised kit needs it)."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

RECEIPT = "stack13_postgen.json"
MAX_LAYERS = ("M9", "M10", "M11")


def _write(kit, rec):
    try:
        (Path(kit) / RECEIPT).write_text(json.dumps(rec, indent=1) + "\n")
    except OSError:
        pass
    return rec


def ensure(kit, plan=None, tn=None, max_layer="M9", taps=None):
    """-> {verdict: PRESENT | PATCHED | FAIL, reason, ...}; writes KIT/stack13_postgen.json.  taps: the die clock tap points (tests);
    default the plan's taps of type TN (stack13.plan_taps)."""
    kit = Path(kit)
    if not (kit / "config.mk").is_file():
        return _write(kit, dict(verdict="FAIL", reason=f"no kit at {kit} (config.mk missing)"))
    if (kit / "stack13_kit.json").is_file():
        return _write(kit, dict(verdict="PRESENT", reason="the generator applied stack13 (stack13_kit.json present)"))
    if max_layer not in MAX_LAYERS:
        return _write(kit, dict(verdict="FAIL", reason=f"max layer {max_layer!r}: stack13 block signals top out at one of {', '.join(MAX_LAYERS)}"))
    try:
        import stack13
        if taps is None:
            if not (plan and tn):
                raise ValueError("no --plan / --type: the die clock tap pads cannot be listed")
            taps = stack13.plan_taps(plan, tn)
        rec = stack13.patch(kit, taps, max_layer)
    except Exception as exc:                             # any patch failure refuses the kit (fail closed)
        return _write(kit, dict(verdict="FAIL", reason=f"stack13 patch failed: {type(exc).__name__}: {exc}"))
    out = dict(max_routing_layer=rec.get("max_routing_layer"), die_reservation_removed=rec.get("die_reservation_removed"),
               clock_taps=rec.get("clock_taps"), reset_pin_pads=rec.get("reset_pin_pads"))
    if not (kit / "stack13_kit.json").is_file():
        return _write(kit, dict(out, verdict="FAIL", reason="stack13 patch returned but wrote no stack13_kit.json"))
    try:
        import kit_m9_cap_check
        cap = kit_m9_cap_check.kit_findings(kit)
        import signoff
        res = signoff.m9_reservation_check(kit)
    except Exception as exc:
        return _write(kit, dict(out, verdict="FAIL", reason=f"post-patch checks could not run: {type(exc).__name__}: {exc}"))
    out.update(m9_cap=cap or "ok", m9_reservation=res)
    if cap:
        return _write(kit, dict(out, verdict="FAIL", reason="kit_m9_cap_check: " + "; ".join(cap)))
    if res.get("verdict") != "PASS":
        return _write(kit, dict(out, verdict="FAIL", reason=f"m9_reservation_check {res.get('verdict')}: {res.get('reason') or res}"))
    return _write(kit, dict(out, verdict="PATCHED", reason="stack13 applied after gen; kit_m9_cap_check ok, m9_reservation_check PASS"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kit")
    ap.add_argument("--plan")
    ap.add_argument("--type", dest="tn")
    ap.add_argument("--max-layer", default="M9")
    a = ap.parse_args(argv)
    r = ensure(a.kit, a.plan, a.tn, a.max_layer)
    keys = ("max_routing_layer", "die_reservation_removed", "clock_taps", "reset_pin_pads")
    print(f"STACK13_POSTGEN {r['verdict']} {a.kit}: {r['reason']}" + ("  " + json.dumps({k: r[k] for k in keys if k in r}) if r["verdict"] == "PATCHED" else ""),
          flush=True)
    return 3 if r["verdict"] == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
