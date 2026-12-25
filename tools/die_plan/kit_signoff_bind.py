#!/usr/bin/env python3
"""Sign-off binding verifier for a kit (KIT-BIND 12-06): fail closed BEFORE a route / finish / sign-off run.

Measured defects it catches (12-05):
  * KV ec kits copied from detail_packmid had no sdc_lint.json / core.json / pins.json: signoff.py ran sdc_lint in derived mode,
    no per-corner FF virtual clock, hold_ff 'ff_ref_missing' -180.56 ps (-0.47 once the binding files were present).
  * serdes finish_arm.sh rsync --exclude '/merged_gds_drc*': the merged-GDS DRC modules were lost, signoff.json carried
    'merged_gds_drc NOT RUN' (ModuleNotFoundError) -- also in arm2i.
  * finish flows never ran output_net_identity.tcl: netlist_alias FAIL (alias_cycle).
  * the kit step merged_gds_drc.py kit answered NOT-REQUIRED when no gated view was bound, so a SIGNED record carried no merged-DRC check.
  * chain scripts hard-coded old core-pack tags <master>__<sha12> (corridor shas) that no longer match the bound view bytes.

check_kit(kit)      static, reads the kit directory only (never runs a tool except an import probe of merged_gds_drc)
check_record(rec)   post-hoc view of one signoff.json (used for the census of already-counted records)
Exit code 0 PASS, 1 FAIL (CLI).  Stdlib only; kit-stageable next to signoff.py.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

FF_FILES = ("sdc_lint.json", "pins.json")           # always
MDRC_MODULES = ("merged_gds_drc.py", "merged_gds_drc_pya.py", "merged_net_witness.py", "merged_net_witness_odb.py",
                "abstract_exact.py", "abstract_detail.py", "view_sources.py")
GEN_MEMORY = re.compile(r"(?:^|_)(?:sram|rom|dram|pma|phy|pll|cam)(?:_|\d|$)", re.I)    # generated macros: empty-allowed (= merged_gds_drc.GENERATED_MACRO)
TAG = re.compile(r"([A-Za-z_][\w$]*)__([0-9a-f]{12})\b")
FINISH_SCRIPT_GLOBS = ("*.sh",)
EXCLUDE_MDRC = re.compile(r"--exclude[= ]\s*['\"]?/?(?:\*\*/)?(?:merged_gds_drc(?:\*|\.py|_pya)|merged_net_witness|abstract_exact|abstract_detail|view_sources)", re.I)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def macro_name(lef):
    # KITBIND-FIX 12-06: a LEF PROPERTYDEFINITIONS block declares "MACRO width INTEGER ;" (ot_rom_*.lef): that is a property type, not the
    # cell, and it made a bogus hard core named "width" (merged_drc_required refused the gapped S81 column family)
    indef = False
    with open(lef, errors="replace") as fh:
        for ln in fh:
            if re.match(r"\s*PROPERTYDEFINITIONS\b", ln):
                indef = True
            elif re.match(r"\s*END\s+PROPERTYDEFINITIONS\b", ln):
                indef = False
            if indef:
                continue
            m = re.match(r"\s*MACRO\s+(\S+)", ln)
            if m:
                return m.group(1)
    return Path(lef).stem


def _cfg(kit):
    p = Path(kit) / "config.mk"
    return p.read_text(errors="replace") if p.is_file() else ""


def _jload(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _is_core_kit(kit):
    kit = Path(kit)
    fz = _jload(kit / "freeze.json") or {}
    ms = _jload(kit / "master_slice.json") or {}
    return ("core" in str(fz.get("schema", "")) or ms.get("kind") == "core"
            or (kit / "core.json").is_file() or (kit / "core_infra_plan.json").is_file())


def _finish_scripts(kit, extra=()):
    out = []
    for g in FINISH_SCRIPT_GLOBS:
        out += sorted(Path(kit).glob(g))
    out += [Path(x) for x in extra]
    return [p for p in out if p.is_file()]


def ff_binding(kit):
    kit = Path(kit)
    err = [f"missing {n}" for n in FF_FILES if not (kit / n).is_file()]
    # a core kit (freeze/master_slice/core_infra) must carry core.json: signoff.py reads the core latency / pin context from it
    if _is_core_kit(kit) and not (kit / "core.json").is_file():
        err.append("missing core.json (hard-core kit)")
    ctx = _jload(kit / "sdc_lint.json")
    cfg = _cfg(kit)
    m = re.findall(r"^\s*(?:override\s+)?export\s+OT_VCLK_FF\s*[:?]?=\s*(\S+)\s*$", cfg, re.M)
    ff_cfg = float(m[-1]) if m else None
    if ctx is not None:
        ins = ctx.get("insertion_ff_ps")
        if ins is None:
            err.append("sdc_lint.json has no insertion_ff_ps: FF hold is timed against the single TT vclk (ff_ref_missing)")
        elif ff_cfg is not None:
            unit = float(ctx.get("time_unit_ps") or 1.0)
            if abs(float(ins) - ff_cfg * unit) > 0.5:
                err.append(f"sdc_lint.json insertion_ff_ps {ins} != config.mk OT_VCLK_FF {ff_cfg} x {unit}")
    if ff_cfg is None:
        err.append("config.mk has no OT_VCLK_FF (no per-corner FF binding for the flow's FF hold repair)")
    return err


def hard_cores(kit):
    """macros/*.lef views that fill a hard core: a core GDS exists for exactly these LEF bytes, or the kit declares the master
    (config OT_MDRC_HARD_CORES regex, or serdes_final_bind.on 'core MASTER=GDS' lines).  Generated memories are not hard cores."""
    kit = Path(kit)
    mac = kit / "macros"
    lefs = sorted(mac.glob("*.lef")) if mac.is_dir() else []
    pats = []
    m = re.findall(r"^\s*export\s+OT_MDRC_HARD_CORES\s*[:?]?=\s*(\S+)\s*$", _cfg(kit), re.M)
    if m:
        pats.append(re.compile(m[-1]))
    declared = set()
    on = kit / "serdes_final_bind.on"
    if on.is_file():
        for ln in on.read_text().splitlines():
            if ln.startswith("core ") and "=" in ln:
                declared.add(ln[5:].split("=", 1)[0].strip())
    packs = [Path(x) for x in os.environ.get("OT_CORE_GDS_PACK", "").split(":") if x]
    if not packs:
        import glob
        packs = [Path(x) for x in sorted(glob.glob("/srv/opentallas-scratch*/claude/COREGDS-PACK"))]
    out = []
    for l in lefs:
        try:
            mn = macro_name(l)
            key = "%s__%s.gds" % (mn, sha256(l)[:12])
        except OSError:
            continue
        if (mn in declared or any(p.search(mn) for p in pats) or l.with_suffix(".gds").is_file()
                or any((d / key).is_file() for d in packs) or not GEN_MEMORY.search(mn)):
            out.append(mn)
    return out


def merged_drc_modules(kit):
    kit = Path(kit)
    mac = kit / "macros"
    if not (mac.is_dir() and any(mac.glob("*.lef"))):
        return []
    err = [f"missing {n} (signoff.py merged_gds_drc import fails -> NOT RUN)" for n in MDRC_MODULES if not (kit / n).is_file()]
    if not err:
        r = subprocess.run([sys.executable, "-I", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import merged_gds_drc",
                            str(kit)], capture_output=True, text=True, timeout=120)
        if r.returncode:
            err.append("import merged_gds_drc fails in the kit: " + (r.stderr.strip().splitlines() or ["?"])[-1][:200])
    return err


def merged_drc_required(kit):
    """a kit with a hard core must not leave the merged DRC to chance: it needs the modules AND a verdict.json step"""
    kit = Path(kit)
    hc = hard_cores(kit)
    if not hc:
        return []
    err = []
    cfg = _cfg(kit)
    if not (kit / "merged_gds_drc.py").is_file():
        err.append(f"hard core(s) {hc} bound but no merged_gds_drc.py in the kit")
    sh = [p for p in _finish_scripts(kit) if "merged_gds_drc" in p.read_text(errors="replace")]
    # LEAF-REG 12-06: a kit-wave / private-spec kit is W/gen/<item> and its runner is W/gen/run_kit.sh, BESIDE the kit dir (six stock S81
    # leaf probes on plan 33aebeb712 were refused here before synth although that runner runs merged_gds_drc); the sibling runner counts
    # when it names the merged DRC step
    up = kit.parent / "run_kit.sh"
    if not sh and up.is_file() and "merged_gds_drc" in up.read_text(errors="replace"):
        sh = [up]
    if not sh and not (kit / "run_kit.sh").is_file():
        err.append("hard core(s) %s bound but no staged script runs the merged DRC step" % hc)
    return err


def alias_step(kit, extra_scripts=()):
    kit = Path(kit)
    cfg = _cfg(kit)
    design = (re.search(r"^export\s+DESIGN_NAME\s*\??=\s*(\S+)", cfg, re.M) or [None, ""])[1]
    prior = [_jload(p) for p in kit.glob("signoff*/signoff.json")]
    prior_bad = any(((r or {}).get("checks") or {}).get("netlist_alias", {}).get("verdict") in ("FAIL", "NOT RUN") for r in prior)
    need = ("serdes" in design.lower()) or (kit / "serdes_final_bind.on").is_file() or prior_bad
    if not need:
        return []
    err = []
    if not (kit / "output_net_identity.tcl").is_file():
        err.append("output_net_identity.tcl is not staged (netlist_alias alias_cycle is never repaired)")
    runs = [p for p in _finish_scripts(kit, extra_scripts) if "output_net_identity" in p.read_text(errors="replace")
            or "serdes_final_bind" in p.read_text(errors="replace")]
    if not runs and not (kit / "serdes_final_bind.on").is_file():
        err.append("no staged finish script runs output_net_identity (set OT_SERDES_FINAL_BIND=1 in the gen env or add the step)")
    return err


def finish_excludes(kit, extra_scripts=()):
    err = []
    for p in _finish_scripts(kit, extra_scripts):
        for i, ln in enumerate(p.read_text(errors="replace").splitlines(), 1):
            if EXCLUDE_MDRC.search(ln):
                err.append(f"{p.name}:{i} strips merged-DRC modules/verdict from the kit copy: {ln.strip()[:120]}")
    return err


def view_shas(kit, expect=None, extra_scripts=()):
    """bound macros/*.lef bytes vs (a) expected master=sha12 pairs, (b) <master>__<sha12> tags in config.mk and the staged scripts"""
    kit = Path(kit)
    mac = kit / "macros"
    bound = {}
    for l in (sorted(mac.glob("*.lef")) if mac.is_dir() else []):
        try:
            bound.setdefault(macro_name(l), set()).add(sha256(l)[:12])
        except OSError:
            pass
    err = []
    for m, want in sorted((expect or {}).items()):
        if m not in bound:
            err.append(f"expected view {m}__{want} is not bound (no macros/*.lef for it)")
        elif want not in bound[m]:
            err.append(f"view {m}: bound sha12 {sorted(bound[m])} != expected {want}")
    files = [kit / "config.mk"] + _finish_scripts(kit, extra_scripts) + sorted(kit.glob("*.tcl")) + sorted(kit.glob("*.py"))[:0]
    for p in files:
        if not p.is_file():
            continue
        for i, ln in enumerate(p.read_text(errors="replace").splitlines(), 1):
            for mn, sh in TAG.findall(ln):
                if mn in bound and sh not in bound[mn]:
                    err.append(f"{p.name}:{i} hard-coded {mn}__{sh} but the bound view is {mn}__{'/'.join(sorted(bound[mn]))}")
    return err


def check_kit(kit, expect=None, extra_scripts=()):
    kit = Path(kit).resolve()
    checks = {}
    for name, fn in (("ff_binding", lambda: ff_binding(kit)), ("merged_drc_modules", lambda: merged_drc_modules(kit)),
                     ("merged_drc_required", lambda: merged_drc_required(kit)),
                     ("alias_step", lambda: alias_step(kit, extra_scripts)),
                     ("finish_excludes", lambda: finish_excludes(kit, extra_scripts)),
                     ("view_shas", lambda: view_shas(kit, expect, extra_scripts))):
        try:
            e = fn()
        except Exception as ex:  # noqa: BLE001 - fail closed
            e = [f"check could not run: {type(ex).__name__}: {ex}"]
        checks[name] = dict(verdict="FAIL" if e else "PASS", errors=e)
    issues = [f"{n}: {e}" for n, c in checks.items() for e in c["errors"]]
    return dict(schema="opentallas.kit_signoff_bind.v1", kit=str(kit), verdict="FAIL" if issues else "PASS",
                checks=checks, issues=issues)


def check_record(rec):
    """post-hoc: what a SIGNED/candidate record says about these defects -> list of (class, detail)"""
    ch = rec.get("checks") or {}
    out = []
    hf = ch.get("hold_ff") or {}
    if "ff_ref_missing" in json.dumps(hf) or hf.get("reason") == "ff_ref_missing":
        out.append(("ff_ref_missing", "hold_ff carries ff_ref_missing (no per-corner FF vclk binding)"))
    sl = (ch.get("sdc_lint") or rec.get("sdc_lint") or {}).get("verdict")
    if sl in ("FAIL", "NOT RUN", None):
        out.append(("sdc_lint", f"sdc_lint {sl}"))
    mg = ch.get("merged_gds_drc")
    kit = (rec.get("inputs") or {}).get("kit")
    if mg is not None and mg.get("verdict") != "PASS":
        out.append(("merged_drc_" + str(mg.get("verdict")).lower().replace(" ", "_"), str(mg.get("reason") or mg.get("problems"))[:160]))
    na = ch.get("netlist_alias")
    if na is not None and na.get("verdict") != "PASS":
        out.append(("netlist_alias", f"netlist_alias {na.get('verdict')}"))
    if mg is None and kit and Path(kit, "macros").is_dir():
        try:
            hc = hard_cores(kit)
        except Exception:  # noqa: BLE001
            hc = []
        if hc:
            out.append(("merged_drc_absent_hardcore", f"no merged_gds_drc check in the record; hard core(s) bound: {hc}"))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kit", type=Path)
    ap.add_argument("--expect", action="append", default=[], help="MASTER=SHA12 required bound view (repeat)")
    ap.add_argument("--script", action="append", default=[], help="extra finish/chain script outside the kit to scan (repeat)")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    exp = dict(x.split("=", 1) for x in a.expect)
    r = check_kit(a.kit, exp, a.script)
    if a.out:
        a.out.write_text(json.dumps(r, indent=1) + "\n")
    print("KIT_SIGNOFF_BIND", r["verdict"], "issues", len(r["issues"]))
    for i in r["issues"][:30]:
        print("  -", i)
    return int(r["verdict"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
