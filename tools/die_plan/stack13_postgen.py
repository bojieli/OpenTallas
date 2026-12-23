#!/usr/bin/env python3
"""stack13_postgen: STACK13-POSTGEN 12-16 (FORMG-GEN-PIN option (b)).  A kit generated with OT_GEN_STACK13=1 on a generator that cannot
apply stack13 (a bind-pinned whole rt older than 12-08: S81 formG on ac15acf1d7e8, QC on 171a54152144) silently stayed M8: the knob was
inert.  The wave runs this, from rt/current on the kit's host, right after gen:

  stack13_postgen.py KIT --plan P --type T [--max-layer M9] [--runner RUN_KIT_SH] [--plan-opt-in]

  - KIT already carries stack13_kit.json (the generator applied stack13): PRESENT after checks, or PATCHED for an explicitly requested M9 signal cap.
  - otherwise stack13.patch(KIT, the plan's taps of T, MAX) with the kit's plan_pins.json: PATCHED.
  - checks (both): config.mk MAX_ROUTING_LAYER = the stack13 record's; signoff.m9_reservation_check PASS; kit_m9_cap_check: a
    MAX_ROUTING_LAYER below M9 fails unless MAX itself was asked below M9; an OT_CONS_SIGNAL_MAX below M9 fails only when the plan sets
    layer_budget.require_signal_m9 (gen_phys runs kit_m9_cap_check under exactly that rule), else it is recorded as advisory;
    --runner: the kit's run script must carry the stack13 fixlef step (the abstract's M8+ OBS over the die pads is cut there).
  - the patch raises or any check fails: FAIL, exit 3.  A PATCHED kit that fails is restored to its pre-patch files (no half-patched kit).
    The wave fails the attempt with the reason: a kit that asked for stack13 never goes on as an M8 kit.
  LAYER-DEFAULT 12-17: the ceiling is stack13.resolve's: default M9 (--default-stack = the row set no OT_GEN_STACK13); below M9 / --stack-off only
    with --low-stack-reason (logged into KIT/stack_ceiling.json), M10 / M11 only with the plan's layer_budget.stack_exception; else FAIL.
  --plan-opt-in (legacy; no longer produced by the wave): the row did not set OT_GEN_STACK13; stack13 is applied only when the plan asks (stack13.wanted: layer_budget.stack_layers
    = 13), else NOTREQ (exit 0, nothing written).

Every outcome but NOTREQ writes KIT/stack13_postgen.json {verdict, reason, ...}; one line 'STACK13_POSTGEN <verdict> ...' is printed.
No resynthesis: a fresh gen has no 1_synth yet (stack13.py docstring: only an already synthesised kit needs it)."""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

RECEIPT = "stack13_postgen.json"
BACKUP = ".stack13_postgen_backup"
FIXLEF = "stack13.py fixlef"
# every kit file stack13.patch rewrites, renames or creates (stack13.FILES names are added at run time)
PATCH_FILES = ("config.mk", "make_tracks.tcl", "setRC_rcx.tcl", "pdn.tcl", "m8_grant.json", "stack13.py", "stack13_kit.json",
               "stack14_kit.json", "stack14.py", "stack14.lef", "stack14.rcx.rules")
PATCH_NEW = ("m8_grant.json.pre_stack14", "stack14_kit.json.superseded", "stack14.py.superseded", "stack14.lef.superseded",
             "stack14.rcx.rules.superseded")


def _n(layer):
    m = re.fullmatch(r"M(\d+)", str(layer or "").strip())
    return int(m[1]) if m else 0


class Transient(Exception):
    """a check that could not run (unreadable input, I/O, an exception): this attempt is refused, no receipt is written, the next one retries"""


def _write(kit, rec):
    """the receipt, atomically: a temp file in the kit dir, then os.replace (COORD 12-16: a race or a full disk must never leave a partial
    receipt, which would refuse every later resume).  A failed write leaves the previous receipt (or none) and no temp file."""
    import tempfile
    tmp = None
    try:
        fd, tmp = tempfile.mkstemp(prefix="." + RECEIPT + ".", dir=str(kit))
        with os.fdopen(fd, "w") as fh:
            fh.write(json.dumps(rec, indent=1) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, Path(kit) / RECEIPT)
        tmp = None
    except OSError:
        pass
    finally:
        if tmp:
            try:
                os.unlink(tmp)
            except OSError:
                pass
    return rec


def _error(why):
    """ERROR: transient, NOT written (COORD 12-16: only a definite failed check writes FAIL; the next resume / gen retries)"""
    return dict(verdict="ERROR", reason=why)


def exception_grant(kit, layer, path=None, now=None):
    """P9 12-18: -> (row dict or None, why).  The row of the exceptions file (tools/fleet/ot_m12_hold.exception_rows: the SAME reader the admission
    hold uses) that grants THIS kit at this layer.  Only a row BOUND to a kit (`[bind kit=PATH host= sha=]`, written by m11_exception.py since P9)
    grants here, and only for exactly that kit dir whose macro placement still has the bound sha256; the 4 older rows (a unit name, no bind) grant the
    hold only, never postgen (grandfathered as before).  A provisional row is read only while unexpired.  Fail closed: an unreadable file or reader
    grants nothing.  The row returned carries the file path and its sha256 for the receipt."""
    try:
        import hashlib
        import m11_exception
        hold = m11_exception.HOLD
    except Exception as exc:
        return None, f"the exception reader (m11_exception / ot_m12_hold) could not be loaded ({type(exc).__name__}: {exc})"
    path = hold.ledger_path(path, now)          # the hub ledger, else this host's verified snapshot (P9 host fix 12-19)
    kitp = os.path.abspath(str(kit)).rstrip("/")
    why = f"no bound arm row for {layer} naming the kit {kitp} in {path}"
    for r in hold.exception_rows(path, now):
        b = r["bind"]
        if not b or r["layer"] != layer or b["kit"].rstrip("/") != kitp:
            continue
        try:
            text = (Path(kitp) / "config.mk").read_text(errors="replace")
            sha = m11_exception.macro_sha(m11_exception.Fs(""), kitp, text)[0]
        except Exception as exc:
            return None, f"row {r['unit']}: the kit's macro placement could not be read ({type(exc).__name__}: {exc})"
        if not sha or sha != b.get("sha"):              # an unreadable macro placement grants nothing
            why = f"row {r['unit']} is bound to macro_place sha256 {b.get('sha')} but the kit has {sha}"
            continue
        try:
            fsha = hashlib.sha256(Path(path).read_bytes()).hexdigest()
        except OSError as exc:
            return None, f"exceptions file unreadable ({exc})"
        return dict(r, file=str(path), file_sha256=fsha, from_snapshot=str(path) == str(hold.SNAPSHOT)), ""
    return None, why


def _load_plan(plan):
    import schema as S
    return S.Plan(S.load(plan), Path(plan))


def _backup(kit, names):
    """copy (mtime kept) every existing patch file (NAMES and the PATCH_NEW renames) into KIT/.stack13_postgen_backup; -> the names that existed"""
    b = kit / BACKUP
    if b.is_dir():                                       # an earlier run died mid-patch: its backup is the only pristine copy; put it back first
        _restore(kit, names, sorted(p.name for p in b.iterdir()))
    had = []
    # Only a complete snapshot may be used for automatic recovery.
    with tempfile.TemporaryDirectory(dir=kit, prefix=".stack13-save-") as d:
        stage = Path(d) / "snapshot"
        stage.mkdir()
        for n in list(names) + list(PATCH_NEW):
            if (kit / n).is_file():
                shutil.copy2(kit / n, stage / n)
                had.append(n)
        os.rename(stage, b)
    return had


def _finish_backup(kit):
    # Detach the snapshot atomically before cleaning up its files.
    with tempfile.TemporaryDirectory(dir=kit, prefix=".stack13-done-") as d:
        os.rename(kit / BACKUP, Path(d) / "snapshot")


def _restore(kit, names, had):
    """Keep the entire snapshot until every replacement has succeeded."""
    with tempfile.TemporaryDirectory(dir=kit, prefix=".stack13-restore-") as d:
        for n in had:
            shutil.copy2(kit / BACKUP / n, Path(d) / n)
        for n in had:
            os.replace(Path(d) / n, kit / n)
        for n in list(names) + list(PATCH_NEW):
            if n not in had and (kit / n).exists():
                (kit / n).unlink()
    _finish_backup(kit)


def checks(kit, asked_max, layer_budget=None, runner=None):
    """-> (problems, record) on a stack13 kit"""
    kit = Path(kit)
    bad, out = [], {}
    try:
        rec = json.loads((kit / "stack13_kit.json").read_text())
        cfg = (kit / "config.mk").read_text(errors="replace")
    except (OSError, ValueError) as exc:
        raise Transient(f"unreadable stack13_kit.json / config.mk ({exc})") from exc
    top = re.findall(r"(?m)^(?:override\s+)?export\s+MAX_ROUTING_LAYER\s*=\s*(\S+)", cfg)
    out["max_routing_layer"] = top[-1] if top else None
    if not top or set(top[-1:] + re.findall(r"(?m)^override\s+export\s+MAX_ROUTING_LAYER\s*=\s*(\S+)", cfg)) != {rec.get("max_routing_layer")}:
        bad.append(f"config.mk MAX_ROUTING_LAYER {' / '.join(top) if top else 'unset'} is not the stack13 record's {rec.get('max_routing_layer')}")
    import kit_m9_cap_check
    cap = kit_m9_cap_check.kit_findings(kit)
    cons = [f for f in cap if "OT_CONS_SIGNAL_MAX" in f]
    hard = [f for f in cap if f not in cons and not (_n(asked_max) < 9 and "MAX_ROUTING_LAYER" in f)]
    if (layer_budget or {}).get("require_signal_m9"):
        hard += cons
    elif cons:
        out["m9_cap_advisory"] = cons
    out["m9_cap"] = hard or "ok"
    bad += ["kit_m9_cap_check: " + f for f in hard]
    import signoff
    res = signoff.m9_reservation_check(kit)
    out["m9_reservation"] = res
    if res.get("verdict") == "NA" and _n(asked_max) < 8:
        pass                                             # an M7-max stack13 kit routes no M8+: nothing for the die pads to keep out of
    elif res.get("verdict") == "FAIL" and res.get("evidence_missing"):
        # LOG-OR-GEOMETRY 12-15 (as kit_preflight.layer_reservation): only the floorplan log is missing (a kit resumed on another kit's
        # floorplan); the export judges the keepouts from the routed database, so this is a note, not a refusal
        out["m9_reservation_note"] = res.get("reason")
    elif res.get("verdict") == "FAIL" and "unreadable" in str(res.get("reason") or ""):
        raise Transient(f"m9_reservation_check could not read the kit: {res.get('reason')}")
    elif res.get("verdict") != "PASS":
        bad.append(f"m9_reservation_check {res.get('verdict')}: {res.get('reason') or res}")
    if runner:
        # a WARNING, not a refusal (COORD 12-16 scan: 63 existing stack13 kits' run_kit.sh lack the step and 194 have no run_kit.sh beside
        # the kit); the wave's flow refresh installs the step from rt/current for every rt-tools kit
        try:
            if FIXLEF not in Path(runner).read_text(errors="replace"):
                out["runner_warning"] = (f"the run script {runner} has no '{FIXLEF}' step: the block abstract keeps its M8+ OBS over the die "
                                         "pads unless run_kit.sh is refreshed from rt/current")
        except OSError as exc:
            out["runner_warning"] = f"run script {runner} unreadable ({exc})"
    return bad, out


def check_only(kit, plan=None, layer_budget=None, runner=None):
    """--check-only (COORD 12-16, the resume auto-receipt): a kit that already carries stack13_kit.json and no receipt (made before this tool,
    e.g. by a generator that applied stack13 itself) is CHECKED, never patched, never restored: PRESENT or FAIL, written to the receipt.
    A leftover backup dir or no record is FAIL.  The plan is read only for layer_budget.require_signal_m9; an unreadable plan leaves the
    OT_CONS_SIGNAL_MAX finding advisory (noted)."""
    kit = Path(kit)
    if not (kit / "config.mk").is_file():
        return _error(f"no kit at {kit} (config.mk missing)")
    if (kit / BACKUP).exists():                          # the backup dir itself keeps refusing every resume; no receipt needed
        return _error(f"{BACKUP} left by an interrupted post-gen step (check-only never restores)")
    if not (kit / "stack13_kit.json").is_file():
        return _error("no stack13_kit.json (check-only never patches)")
    note = None
    if layer_budget is None:
        try:
            layer_budget = getattr(_load_plan(plan), "layer_budget", None) or {} if plan else {}
            note = None if plan else "no plan given: require_signal_m9 unknown, OT_CONS_SIGNAL_MAX advisory"
        except Exception as exc:
            layer_budget, note = {}, f"plan unreadable ({type(exc).__name__}): require_signal_m9 unknown, OT_CONS_SIGNAL_MAX advisory"
    try:
        rec = json.loads((kit / "stack13_kit.json").read_text())
        bad, out = checks(kit, rec.get("max_routing_layer") or "M9", layer_budget, runner)
    except Exception as exc:
        return _error(f"checks could not run: {type(exc).__name__}: {exc}")
    if note:
        out["plan_note"] = note
    if bad:
        return _write(kit, dict(out, verdict="FAIL", reason="stack13 kit fails (check-only): " + "; ".join(bad)))
    return _write(kit, dict(out, verdict="PRESENT", reason="stack13 kit checked after the fact (check-only receipt); checks pass"))


def _receipt(kit, ceil):
    """KIT/stack_ceiling.json (the ceiling the kit ended with, read from its config.mk); a write failure is no reason to refuse the kit"""
    import stack13
    try:
        stack13.write_ceiling_receipt(kit, ceil, "stack13_postgen")
    except (OSError, ValueError):
        pass


def ensure(kit, plan=None, tn=None, max_layer="M9", taps=None, layer_budget=None, runner=None, plan_opt_in=False,
           default_stack=False, low_reason=None, stack_off=False, cons_request=None, exceptions=None, defer_row=False):
    """-> {verdict: PRESENT | PATCHED | NOTREQ | FAIL | ERROR, reason, ...}.  taps / layer_budget: given (tests) or from the plan's type TN.
    FAIL (a definite failed check) is written to the receipt; ERROR (transient: the check could not run) is not, so the next attempt retries.
    LAYER-DEFAULT 12-17: the ceiling is judged by stack13.resolve (default M9; below M9 / OT_GEN_STACK13=0 / a plan stack_layers != 13 only with
    low_reason = the OT_ALLOW_LOW_STACK_REASON text, stack_off = OT_GEN_STACK13=0; M10 / M11 only with the plan's stack_exception).  A refusal is a
    definite FAIL.  default_stack: the row set no OT_GEN_STACK13 (the default stack applies).  KIT/stack_ceiling.json records the ceiling."""
    kit = Path(kit)
    if not (kit / "config.mk").is_file():
        return _error(f"no kit at {kit} (config.mk missing)")
    P = None
    try:
        import stack13
        if taps is None or layer_budget is None or plan_opt_in or default_stack:
            if not plan:
                raise ValueError("no --plan: the plan's taps / layer budget cannot be read")
            P = _load_plan(plan)
            layer_budget = layer_budget if layer_budget is not None else (getattr(P, "layer_budget", None) or {})
    except Exception as exc:
        return _error(f"plan unreadable: {type(exc).__name__}: {exc}")
    renv = {"OT_GEN_STACK13_MAX": max_layer}
    if cons_request:                                     # the row is a cons kit that asked this signal cap (OT_CONS_MAX_LAYER)
        renv.update({"OT_CONS_KIT": "1", "OT_CONS_MAX_LAYER": cons_request})
    if stack_off:
        renv["OT_GEN_STACK13"] = "0"
    if low_reason:
        renv.update({stack13.LOW_STACK_ENV: "1", stack13.LOW_STACK_REASON_ENV: low_reason})
    granted = None
    pending = None
    try:
        try:
            ceil = stack13.resolve(layer_budget, renv)
        except stack13.StackCeilingRefused as exc:
            # P9 12-18: M10 / M11 with no plan stack_exception is also admitted by a row of the exceptions file (the hold's reader), e.g. the
            # provisional row written from the M9 fail cite; the plan stays the first source
            if _n(max_layer) not in (10, 11) or (layer_budget or {}).get("stack_exception") is not None:
                raise
            granted, why = exception_grant(kit, max_layer, exceptions)
            if not granted and not defer_row:
                raise stack13.StackCeilingRefused(f"{exc} [no exceptions-file row either: {why}]") from exc
            if granted:
                layer_budget = dict(layer_budget or {}, stack_exception={
                    "max": max_layer, "reason": f"row {granted['unit']} of the exceptions file ({granted['counted']})"})
            else:
                # COORD 12-23 (the circle): the provisional row is bound to the kit's macro_place.tcl sha256, which only the GENERATED kit has, while generation refused
                # without the row.  With defer_row the kit is generated and checked, and the ceiling is NOT admitted: the receipt says "pending", and the admission hold
                # (ot_m12_hold, every place / route launch through ot-run) refuses the kit at its first launch step until a bound row exists.  Nothing is relaxed at launch.
                pending = {"max": max_layer, "why": why}
                layer_budget = dict(layer_budget or {}, stack_exception={"max": max_layer, "reason": "DEFERRED: no exceptions-file row yet; the admission hold refuses place / route until a bound row exists"})
            ceil = stack13.resolve(layer_budget, renv)
    except stack13.StackCeilingRefused as exc:
        return _write(kit, dict(verdict="FAIL", reason=f"routing ceiling refused (OWNER 12-17: default stack M1-M9): {exc}"))
    via_row = {"exception_row": dict(unit=granted["unit"], layer=granted["layer"], counted=granted["counted"], bind=granted["bind"],
                                                       file=granted["file"], file_sha256=granted["file_sha256"], from_snapshot=granted["from_snapshot"])} if granted else {}
    if pending:
        via_row = {"exception_row_pending": pending}
    if not ceil["wanted"]:
        _receipt(kit, ceil)
        return dict(verdict="NOTREQ", reason=f"low stack by the documented override ({'; '.join(ceil['asked'])}): {ceil['low_stack_reason']}")
    via = ("plan layer_budget.stack_layers = 13" if plan_opt_in else
           "default stack M1-M9 (OWNER 12-17)" if default_stack else "OT_GEN_STACK13=1")
    if (kit / BACKUP).is_dir():                          # an earlier run died mid-patch or mid-check: back to its pristine copy first
        try:
            names0 = PATCH_FILES + tuple(sorted(p.name for p in stack13.FILES.glob("stack13.*")))
            _restore(kit, names0, sorted(p.name for p in (kit / BACKUP).iterdir()))
        except OSError as exc:
            return _error(f"an earlier run's backup could not be restored: {exc}")
    present = (kit / "stack13_kit.json").is_file()
    # The generator can finish the layer stack before it emits a clamped
    # cons cap. Repair only the explicit request, never a resumed check_only.
    target = min((max_layer, cons_request), key=_n) if cons_request else None
    lift = target and _n(target) >= 9
    if lift:
        cfg = (kit / "config.mk").read_text()
        assignments = re.findall(r"(?m)^[ \t]*(?:override[ \t]+)?(?:export[ \t]+)?OT_CONS_SIGNAL_MAX[ \t]*[:?+]?=.*$", cfg)
        if len(assignments) > 1:
            return _write(kit, dict(verdict="FAIL", reason="ambiguous OT_CONS_SIGNAL_MAX assignments"))
    if present and lift:
        current = stack13.config_ceiling((kit / "config.mk").read_text())["cons_signal_max"]
        lift = current and _n(current) < _n(target)
    if present and not lift:
        try:
            bad, out = checks(kit, max_layer, layer_budget, runner)
        except Exception as exc:
            return _error(f"stack13 kit ({via}): checks could not run: {type(exc).__name__}: {exc}")
        if bad:
            return _write(kit, dict(out, verdict="FAIL", reason=f"stack13 kit ({via}) fails: " + "; ".join(bad)))
        _receipt(kit, ceil)
        return _write(kit, dict(out, **via_row, verdict="PRESENT", reason=f"the generator applied stack13 ({via}); checks pass"))
    names = PATCH_FILES + tuple(sorted(p.name for p in stack13.FILES.glob("stack13.*")))
    if (kit / "cons_kit.json").is_file():
        names += ("cons_kit.json",)
    try:
        had = _backup(kit, names)
    except OSError as exc:
        return _error(f"cannot back up the kit before the patch: {exc}")
    try:
        if present:
            rec = json.loads((kit / "stack13_kit.json").read_text())
        else:
            if taps is None:
                if not tn:
                    raise ValueError("no --type: the die clock tap pads cannot be listed")
                taps = stack13.taps_of(P, tn)
            rec = stack13.patch(kit, taps, max_layer)
        if lift and stack13.lift_cons_signal_max(kit, target):
            if stack13.config_ceiling((kit / "config.mk").read_text())["effective"] != target:
                raise ValueError(f"cons conversion did not reach {target}")
            rec = dict(rec, cons_signal_max_lifted=f"OT_CONS_SIGNAL_MAX -> {target} (the cons row asked {cons_request})")
        out = dict(die_reservation_removed=rec.get("die_reservation_removed"), clock_taps=rec.get("clock_taps"),
                   reset_pin_pads=rec.get("reset_pin_pads"), cons_signal_max_lifted=rec.get("cons_signal_max_lifted"))
        if not (kit / "stack13_kit.json").is_file():
            raise ValueError("stack13 patch returned but wrote no stack13_kit.json")
        bad, chk = checks(kit, max_layer, layer_budget, runner)
        out.update(chk)
    except Exception as exc:                             # any patch failure refuses the kit (fail closed)
        _restore(kit, names, had)
        why = f"stack13 patch failed ({via}): {type(exc).__name__}: {exc}; kit restored"
        # stack13's own refusals (ValueError: no pins, a layer it does not allow, superseded geometry) are definite; I/O and the rest transient
        return _write(kit, dict(verdict="FAIL", reason=why)) if type(exc) is ValueError else _error(why)
    if bad:
        _restore(kit, names, had)
        return _write(kit, dict(out, verdict="FAIL", reason=f"stack13 patched kit ({via}) fails: " + "; ".join(bad) + "; kit restored"))
    _finish_backup(kit)
    _receipt(kit, ceil)
    return _write(kit, dict(out, **via_row, verdict="PATCHED", reason=f"stack13 applied after gen ({via}); checks pass"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kit")
    ap.add_argument("--plan")
    ap.add_argument("--type", dest="tn")
    ap.add_argument("--max-layer", default="M9")
    ap.add_argument("--runner")
    ap.add_argument("--plan-opt-in", action="store_true", help="legacy: the row did not set OT_GEN_STACK13 (the plan decided)")
    ap.add_argument("--default-stack", action="store_true", help="the row did not set OT_GEN_STACK13: the default stack M1-M9 applies (OWNER 12-17)")
    ap.add_argument("--low-stack-reason", help="the row's OT_ALLOW_LOW_STACK_REASON (a ceiling below M9 is refused without it)")
    ap.add_argument("--cons-request", help="the row is a cons kit (OT_CONS_KIT=1) that asked this signal cap (OT_CONS_MAX_LAYER): M9+ lifts OT_CONS_SIGNAL_MAX")
    ap.add_argument("--exceptions", help="M10-M11-EXCEPTIONS.tsv read for an M10 / M11 ceiling the plan does not list (P9 12-18; default: the hold's path)")
    ap.add_argument("--defer-exception-row", action="store_true", help="M10 / M11 with no row yet: finish the kit, record the row as pending; the admission hold refuses place / route until a bound row exists")
    ap.add_argument("--stack-off", action="store_true", help="the row set OT_GEN_STACK13=0 (a low stack: needs --low-stack-reason)")
    ap.add_argument("--check-only", action="store_true", help="a kit with stack13_kit.json: check and write the receipt, never patch")
    a = ap.parse_args(argv)
    r = (check_only(a.kit, a.plan, runner=a.runner) if a.check_only
         else ensure(a.kit, a.plan, a.tn, a.max_layer, runner=a.runner, plan_opt_in=a.plan_opt_in,
                  default_stack=a.default_stack, low_reason=a.low_stack_reason, stack_off=a.stack_off, cons_request=a.cons_request, exceptions=a.exceptions, defer_row=a.defer_exception_row))
    keys = ("max_routing_layer", "die_reservation_removed", "clock_taps", "reset_pin_pads", "m9_cap_advisory", "runner_warning", "m9_reservation_note",
            "plan_note", "cons_signal_max_lifted", "exception_row", "exception_row_pending")
    print(f"STACK13_POSTGEN {r['verdict']} {a.kit}: {r['reason']}"
          + ("  " + json.dumps({k: r[k] for k in keys if k in r}) if r["verdict"] in ("PATCHED", "PRESENT") else ""), flush=True)
    return 3 if r["verdict"] in ("FAIL", "ERROR") else 0


if __name__ == "__main__":
    sys.exit(main())
