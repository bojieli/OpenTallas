#!/usr/bin/env python3
"""stage1_fast.py -- STAGE1-SPEED 12-07: remove from a kit's stage-1 path the steps that change neither routability nor the stage-1 record.
Works on a kit that is already RUNNING (hooks are read when the flow reaches them): nothing is stopped, restarted or re-bound.

    python3 -I stage1_fast.py apply KIT [--balance auto|skip|keep] [--dry-run]
    python3 -I stage1_fast.py host [--apply] [--match REGEX]     every running dpkit-* container of THIS host (read-only without --apply)
    python3 -I stage1_fast.py off KIT                            full flow again (guards stay, inert)
    python3 -I stage1_fast.py abstract KIT [--image IMG]         the exact-abstract view deferred by apply (die planning needs it; any time later)

Removed (each only while the stage that runs it is not complete):
  CTS   subtree / tap / forwarded-clock / rck balancing and the GRT-RC tap pre-pass     stage-2 cost: clock not balanced -> more FF hold
        (--balance auto keeps them on S81 columns and spines: their open stage-2 item is cross-tap hold)
  CTS   leaf_affinity (zero-logic register pairs onto one clock leaf; LEAF-AFF-DEFER 12-08: ran > 6 h on QC su_c)   stage-2 cost: more FF hold
        (kept when config.mk exports OT_LEAF_AFFINITY = 1, or OT_S81_RCK_AM_COHORT = 1, whose hook needs it)
  CTS   reset-tree timing edit (rst_tree)                                               stage-2 cost: reset recovery legs (multicycle allowed)
  all   cell census, post-CTS timing report, per-tap insertion report, forwarded-clock slew stop      reports / timing stop: no cost
  place second PG macro-reach check (the PDN is unchanged since the floorplan check; the stage-1 record checks PG again)
  route exact-abstract view BEFORE the record (runners without the early record only)    cost: run `abstract` before die planning uses the view
Guards act ONLY inside a stage-1 build (env OT_S1 non-empty): a stage-2 run or any other tool that sources the hooks gets the full code.\nkit_resume ignores the guards, so no checkpoint is invalidated.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

BEGIN, END = "# STAGE1-FAST-BEGIN", "# STAGE1-FAST-END"
FLAG = "stage1_fast.on"
DEFERRED = ".s1deferred"
ON = ('[file exists [file join [file dirname [file normalize [info script]]] ' + FLAG + ']] && '
      '[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""')
# file -> (stage whose completion makes it moot, stub the callers need, group)
HOOKS = {
    "cell_census.tcl": ("grt", "proc ot_cell_census {args} {}", "report"),
    "cts_post_report.tcl": ("cts", "", "report"),
    "tap_insertion.tcl": ("cts", "", "report"),
    "cland_fclk_slew.tcl": ("cts", "proc ot_cfs_check {args} {}", "report"),
    "rst_tree.tcl": ("cts", "", "reset"),
    "leaf_affinity.tcl": ("cts", "", "affinity"),
    "subtree_balance.tcl": ("grt", "namespace eval ::stb { variable added 0 }", "balance"),
    "tap_balance.tcl": ("grt", "set ::tb_added 0; set ::tb_target 0", "balance"),
    "fwdclk_balance.tcl": ("cts", "", "balance"),
    "rck_balance.tcl": ("cts", "", "balance"),
    "tapbal_grt.tcl": ("grt", "", "balance"),
    "tap_balance_grt.tcl": ("grt", "", "balance"),
}
SCRIPTS = ("tapbal_grt.tcl",)     # run as the openroad script itself (make run RUN_SCRIPT=): top-level `return` is an error there
KEEP_BALANCE_RE = re.compile(r"^(dp_)?(col_h|ot_s81_spine)")
STAGE_DB = {"place": ("3_5_place_dp.odb", "3_place.odb"), "cts": ("4_cts.odb", "4_1_cts.odb"), "grt": ("5_1_grt.odb",), "route": ("5_2_route.odb", "5_route.odb")}


def done_stages(kit):
    out = set()
    for base in Path(kit).glob("run/results/asap7/*/base"):
        for st, names in STAGE_DB.items():
            if any((base / n).is_file() for n in names):
                out.add(st)
    return out


def current_step(kit):
    logs = sorted(Path(kit).glob("run/logs/asap7/*/base/[1-6]_*.log"), key=lambda p: p.stat().st_mtime)
    return logs[-1].name.replace(".tmp.log", "").replace(".log", "") if logs else "-"


def guard(name, stub):
    leave = "exit 0" if name in SCRIPTS else "return"
    return "%s (tools/autopilot/stage1_fast.py)\nif {%s} {\n  puts \"STAGE1-FAST skip %s t=[clock seconds]\"\n%s  %s\n}\n%s\n" % (
        BEGIN, ON, name, "  %s\n" % stub if stub else "", leave, END)


def rewrite(path, text):
    """new inode (a hardlinked checkpoint source is never written through), old mtime kept (make rebuilds nothing)"""
    st = path.stat()
    tmp = path.with_name(path.name + ".s1tmp%d" % os.getpid())
    tmp.write_text(text)
    os.chmod(tmp, st.st_mode)
    os.utime(tmp, ns=(st.st_atime_ns, st.st_mtime_ns))
    os.replace(tmp, path)


def is_column(kit):
    names = [Path(kit).name] + re.findall(r"(?m)^export DESIGN_NAME\s*=\s*(\S+)", (Path(kit) / "config.mk").read_text())
    return any(re.match(r"(dp_)?col_h", n) for n in names)


def keep_balance(kit, mode):
    if mode != "auto":
        return mode == "keep"
    cfg = (Path(kit) / "config.mk").read_text()
    if re.search(r"(?m)^export OT_TAP_CORE_DIRECT\s*=\s*1", cfg):      # the balance pass then re-roots hard-core clocks: not a pure delay edit
        return True
    names = [Path(kit).name] + re.findall(r"(?m)^export DESIGN_NAME\s*=\s*(\S+)", cfg)
    return any(KEEP_BALANCE_RE.match(n) for n in names)


def keep_affinity(kit):
    """leaf_affinity stays in stage 1 only when asked for by name, or when rck_am_cohort.tcl (which errors without it) is on"""
    return bool(re.search(r"(?m)^(?:override\s+)?export\s+(OT_LEAF_AFFINITY|OT_S81_RCK_AM_COHORT)\s*[:?]?=\s*1\s*$", (Path(kit) / "config.mk").read_text()))


def early_record(kit):
    """does the runner beside the kit write the stage-1 record before the abstract steps (gen_phys since 12-07)?"""
    for c in (Path(kit).parent / "run_kit_stage1.sh", Path(kit).parent / "run_kit.sh"):
        if c.is_file() and "stage1.early" in c.read_text():
            return True
    return False


def apply(kit, balance="auto", dry=False):
    kit = Path(kit).resolve()
    if not (kit / "config.mk").is_file():
        raise SystemExit("STAGE1-FAST REFUSED: %s has no config.mk" % kit)
    stage = (kit / "stage").read_text().split()[:1] if (kit / "stage").is_file() else []
    if (os.environ.get("OT_STAGE") or (stage[0] if stage else "1")) in ("2", "3"):
        return dict(kit=str(kit), applied=[], note="stage 2/3 kit: unchanged")
    done, keep, applied = done_stages(kit), keep_balance(kit, balance), []
    for name, (until, stub, group) in HOOKS.items():
        f = kit / name
        if until in done or not f.is_file() or (group == "balance" and keep) or (group == "affinity" and keep_affinity(kit)):
            continue
        text = f.read_text()
        if BEGIN in text:
            continue
        # SIGN-S81 12-07: the column pre-GRT FF hold hook lives at the end of tapbal_grt.tcl: never skip that step on a column
        if name == "tapbal_grt.tcl" and ("S1-COL-PREGRT" in text or is_column(kit)):
            continue
        if not dry:
            rewrite(f, guard(name, stub) + text)
        applied.append(name)
    f = kit / "pg_macro_reach.tcl"
    if "place" not in done and f.is_file():
        text = f.read_text()
        m = re.search(r"(?m)^proc ot_pg_macro_reach \{.*\} \{\n", text)
        if m and BEGIN not in text:
            ins = ('%s\n  if {$stage eq "place" && [file exists [file join $dir %s]] && [info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n'
                   '    puts "STAGE1-FAST skip OT_PG_MACRO_REACH place (checked at floorplan)"; return\n  }\n%s\n' % (BEGIN, FLAG, END))
            if not dry:
                rewrite(f, text[:m.end()] + ins + text[m.end():])
            applied.append("pg_macro_reach.tcl:place")
    ax = kit / "abstract_exact.py"
    log = kit / "abstract_exact.log"
    routed = [p.stat().st_mtime for p in kit.glob("run/results/asap7/*/base/6_final.odb")]
    started = bool(routed and log.is_file() and log.stat().st_mtime >= max(routed))
    if ax.is_file() and not early_record(kit) and not started:
        if not dry:
            os.replace(ax, str(ax) + DEFERRED)
        applied.append("abstract_exact (deferred)")
    if applied and not dry:
        (kit / FLAG).write_text("stage1_fast.py %s\n" % time.strftime("%Y-%m-%dT%H:%M:%S%z"))
        with open(kit / "STAGE1_ADVISORY.log", "a") as fh:
            fh.write("STAGE1-FAST (balance %s): %s\n" % ("kept" if keep else "skipped", ", ".join(applied)))
    return dict(kit=str(kit), step=current_step(kit), done=sorted(done), balance="kept" if keep else "skipped", applied=applied)


def off(kit):
    kit = Path(kit).resolve()
    (kit / FLAG).unlink(missing_ok=True)
    d = kit / ("abstract_exact.py" + DEFERRED)
    if d.is_file():
        os.replace(d, kit / "abstract_exact.py")


def running_kits():
    names = subprocess.run(["docker", "ps", "--format", "{{.Names}}"], capture_output=True, text=True).stdout.split()
    for n in names:
        if not n.startswith("dpkit-"):
            continue
        r = subprocess.run(["docker", "inspect", n, "--format", '{{range .Mounts}}{{if eq .Destination "/work"}}{{.Source}}{{end}}{{end}}'], capture_output=True, text=True)
        if r.stdout.strip():
            yield n, r.stdout.strip()


def stage1_container(name):
    r = subprocess.run(["docker", "inspect", name, "--format", "{{range .Config.Env}}{{println .}}{{end}}"], capture_output=True, text=True)
    return any(ln.startswith("OT_S1=") and ln != "OT_S1=" for ln in r.stdout.splitlines())


def abstract(kit, image):
    kit = Path(kit).resolve()
    off(kit)
    inner = ('source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; O6=$(ls /work/run/results/asap7/*/base/6_final.odb | tail -1); AC=; '
             'if AE_CUTS_ODB=$O6 AE_CUTS_OUT=/work/abstract_exact_cuts.json openroad -python -no_init -exit /work/abstract_exact.py > /work/abstract_exact_cuts.log 2>&1; '
             'then AC="--cuts /work/abstract_exact_cuts.json"; else echo "ABSTRACT_EXACT cut export failed: the views get no cut OBS (/work/abstract_exact_cuts.log)"; fi; '
             'for L in /work/run/results/asap7/*/base/*.lef; do printf "read_db %s\\nwrite_abstract_lef -bloat_factor 0 %s\\n" $O6 /work/abstract_exact_b0.lef > /work/abstract_exact.tcl; '
             'openroad -no_init -exit /work/abstract_exact.tcl > /work/abstract_exact.log 2>&1 && { [ -f $L.blanket ] || cp $L $L.blanket; } && '
             '{ python3 -I /work/abstract_exact.py form --base $L.blanket --detail /work/abstract_exact_b0.lef --out $L --receipt /work/abstract_exact_receipt.json $AC >> /work/abstract_exact.log 2>&1; ar=$?; '
             '[ $ar != 2 ] || cp $L.blanket $L; echo "ABSTRACT_EXACT rc $ar $L"; rm -f /work/abstract_exact_b0.lef; }; done; rm -f /work/abstract_exact_cuts.json')
    return subprocess.call(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/work" % kit, image, "bash", "-c", inner])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("apply")
    a.add_argument("kit")
    h = sub.add_parser("host")
    h.add_argument("--apply", action="store_true")
    h.add_argument("--match", default="")
    for p in (a, h):
        p.add_argument("--balance", choices=("auto", "skip", "keep"), default="auto")
    a.add_argument("--dry-run", action="store_true")
    sub.add_parser("off").add_argument("kit")
    b = sub.add_parser("abstract")
    b.add_argument("kit")
    b.add_argument("--image", default="openroad/orfs:asap7lock")
    args = ap.parse_args(argv)
    if args.cmd == "off":
        off(args.kit)
    elif args.cmd == "abstract":
        return abstract(args.kit, args.image)
    elif args.cmd == "apply":
        print("STAGE1-FAST " + json.dumps(apply(args.kit, args.balance, args.dry_run)))
    else:
        for name, kit in running_kits():
            if args.match and not re.search(args.match, name + " " + kit):
                continue
            if not stage1_container(name):
                print("SKIP %s %s: not a stage-1 container (no OT_S1): use stage1_resume.py" % (name, kit))
                continue
            try:
                r = apply(kit, args.balance, dry=not args.apply)
                print("%s %-48s step=%-22s %s %s" % ("APPLIED" if args.apply else "WOULD", name, r.get("step"), ", ".join(r["applied"]) or "-", kit))
            except (OSError, SystemExit) as e:
                print("SKIP %s %s: %s" % (name, kit, e))
    return 0


if __name__ == "__main__":
    sys.exit(main())
