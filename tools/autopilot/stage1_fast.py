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

Never removed (RESEAT-GUARD-BUG 12-15): a step that changes the design -- placement / channel / station re-seat, repair,
ECO, any fix.  Skipping one does not move work to stage 2, it makes the run report an UNCHANGED BASELINE as a fix
result.  Three rules keep that from recurring:
  1. every HOOKS entry declares a group from OPTIONAL_GROUPS, so a fix step cannot be added to the table silently;
  2. a hook file that another tool chained a mandatory step into (# STAGE1-MANDATORY <tag>) keeps its whole code;
  3. apply names every FOREIGN GUARD -- a kit script outside SANCTIONED that skips itself under OT_S1 (a guard copied
     out of this tool into a fix step) -- in the advisory log, in KIT/stage1_fast.jsonl and with exit code 3.
KIT/stage1_fast.jsonl is the receipt of what did NOT run, one record per apply: guarded, kept (a mandatory step is
chained into that hook), foreign_guards.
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
RECEIPT = "stage1_fast.jsonl"     # one record per apply; .jsonl so kit_resume's AUTO_SKIP_RE never takes it for a kit input
DEFERRED = ".s1deferred"
ON = ('[file exists [file join [file dirname [file normalize [info script]]] ' + FLAG + ']] && '
      '[info exists ::env(OT_S1)] && $::env(OT_S1) ne ""')
# THE STEP CONTRACT (RESEAT-GUARD-BUG 12-15).  A step may be skipped in stage 1 ONLY when skipping it changes neither
# routability nor the stage-1 record, so its whole cost is stage-2 work (OWNER 12-06 rule 1).  Those are the groups
# below, and they are the only ones.  A step that CHANGES THE DESIGN -- placement or channel / station / frame re-seat,
# repair, ECO, any fix -- is mandatory: skipping it does not cost stage-2 work, it makes the run report an unchanged
# baseline as though the fix had run.  A mandatory step therefore never belongs in HOOKS (a group outside this table
# raises at import), and never inherits this tool's guard by being pasted into a fix script (see foreign_guards).
OPTIONAL_GROUPS = {
    "report": "report / census / check: no database edit at all",
    "reset": "reset-tree timing edit: stage-2 cost is reset recovery legs (multicycle allowed)",
    "affinity": "clock-leaf affinity grouping: stage-2 cost is more FF hold",
    "balance": "clock balancing: stage-2 cost is more FF hold",
}
# file -> (stage whose completion makes it moot, stub the callers need, group from OPTIONAL_GROUPS)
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
_UNCLASSIFIED = sorted(n for n, (_, _, g) in HOOKS.items() if g not in OPTIONAL_GROUPS)
if _UNCLASSIFIED:     # a fix step pasted into HOOKS stops the tool here instead of silently self-skipping in every kit
    raise ValueError("stage1_fast HOOKS outside OPTIONAL_GROUPS (a mandatory step is never skipped in stage 1): "
                     + ", ".join(_UNCLASSIFIED))
SCRIPTS = ("tapbal_grt.tcl",)     # run as the openroad script itself (make run RUN_SCRIPT=): top-level `return` is an error there
KEEP_BALANCE_RE = re.compile(r"^(dp_)?(col_h|ot_s81_spine)")
STAGE_DB = {"place": ("3_5_place_dp.odb", "3_place.odb"), "cts": ("4_cts.odb", "4_1_cts.odb"), "grt": ("5_1_grt.odb",), "route": ("5_2_route.odb", "5_route.odb")}
# A tool that chains MANDATORY work into one of the optional hooks above writes this marker into the file; the guard
# goes at the TOP of the file, so without it the chained step is skipped too (gen_phys.install_htree puts the arm-D
# clock trunk and its 4_cts.sdc write at the end of tapbal_grt.tcl; clk_rebal_adapt.py puts the TOOL-SINKLAT hunk into
# subtree_balance.tcl).  A marked file keeps its full code and is named in the receipt.
MANDATORY_MARK = "STAGE1-MANDATORY"
# markers a kit generated before the marker protocol carries instead, read only when the file has no mark: the column
# pre-GRT FF hold hook and the arm-D clock trunk (gen_phys.install_htree has written that comment since 12-04).  Each
# string must be one NO stock hook contains -- a token the stock file already carries would keep every kit's hook.
LEGACY_MANDATORY = {"tapbal_grt.tcl": ("S1-COL-PREGRT", "CLK-ARMD-ADOPT")}
# A mandatory step the kit CONFIG turns on, for the hook that carries it: the stock subtree_balance.tcl already handles
# sinklat_* cells, so only a kit whose config.mk names the sink-latency file is a CLK-REBAL kit whose rebalance is the
# point of the run (clk_rebal_adapt.py; it also writes the mark, this covers the kits adapted before it did).
KEEP_FOR_CONFIG = {"subtree_balance.tcl": ("OT_SINKLAT_FILE", "CLK-REBAL sink-latency rebalance (TOOL-SINKLAT)")}
# Scripts whose own OT_S1 self-skip is sanctioned: the optional hooks (this tool writes them), the repeat PG macro-reach
# check, and the post-GRT timing repairs / hold adapter that ARE stage 2 under the owner's stage rule and ship with the
# gate (tools/die_plan/core_*_repair.tcl, tools/grt_nonport_hold.tcl; stage1_resume.gate_core_hooks adds it to old kits).
SANCTIONED = frozenset(HOOKS) | {"pg_macro_reach.tcl", "core_final_repair.tcl", "core_drv_repair.tcl", "grt_nonport_hold.tcl"}
OT_S1_TEST = re.compile(r"\[info exists ::env\(OT_S1\)\]|\$::env\(OT_S1\)[ \t]*ne[ \t]*\"\"")
NEGATED = re.compile(r"!\s*\[info exists ::env\(OT_S1\)\]|\[info exists ::env\(OT_S1\)\][ \t]*(==[ \t]*0|eq[ \t]*\"?0)"
                     r"|\$::env\(OT_S1\)[ \t]*eq[ \t]*\"\"")      # the inverse: that script runs ONLY in stage 1
IF = re.compile(r"[ \t]*(\}[ \t]*)?(else)?if\b")                            # only an `if` can skip the script
LEAVE = re.compile(r"(return|exit)\b[^;{}]*$")                              # a statement that leaves the script
SAYS = re.compile(r"(#|puts\b|set\b)")                                      # a statement that only announces or sets a stub
COMMENT = re.compile(r";[ \t]*#.*$")                                        # a Tcl trailing comment, dropped before the scan
LEAVE_WINDOW = 8                                                            # lines after the test that may carry the leave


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


def guard(name, stub, group=""):
    leave = "exit 0" if name in SCRIPTS else "return"
    return "%s (tools/autopilot/stage1_fast.py)\nif {%s} {\n  puts \"STAGE1-FAST skip %s%s t=[clock seconds]\"\n%s  %s\n}\n%s\n" % (
        BEGIN, ON, name, " group=%s" % group if group else "", "  %s\n" % stub if stub else "", leave, END)


def mandatory_steps(name, text):
    """-> the mandatory steps another tool chained into this optional hook file (so the file is left alone).

    A tool that splices such a step in writes a '# STAGE1-MANDATORY <tag>' line (MANDATORY_MARK); a kit generated before
    the protocol carries only the step's own per-file marker (LEGACY_MANDATORY), which is read when no tag is there."""
    out = [ln.split(MANDATORY_MARK, 1)[1].strip(" :#-") or "(untagged)" for ln in text.splitlines() if MANDATORY_MARK in ln]
    return out or [m for m in LEGACY_MANDATORY.get(name, ()) if m in text]


def foreign_guards(kit):
    """-> ["<file>: <line>", ...] for every kit script that skips ITSELF under OT_S1 without a sanctioned reason.

    RESEAT-GUARD-BUG 12-15: this tool's guard was hand-copied (its [file exists stage1_fast.on] half dropped) into the
    generated channel_reseat_*.tcl fix steps, which are not hooks of any stage profile.  Routing focus runs every kit
    with OT_S1 set, so each of those fixes returned on its first line and the run reported the UNCHANGED baseline as a
    fix result.  The flow is about to source these scripts, so name every one of them: a step that fixes the design is
    never optional in stage 1, and only SANCTIONED scripts may skip themselves."""
    out = []
    for f in sorted(Path(kit).glob("*.tcl")):
        if f.name in SANCTIONED:
            continue
        try:
            text = f.read_text(errors="replace")
        except OSError:
            continue
        if not OT_S1_TEST.search(text):
            continue
        if BEGIN in text:
            # only the files above carry this tool's markers: in any other script the block itself is the copy
            out.append("%s: carries a copy of this tool's own %s block" % (f.name, BEGIN))
            continue
        lines = text.splitlines()
        for i, ln in enumerate(lines):
            if OT_S1_TEST.search(ln) and not NEGATED.search(ln) and _self_skip(lines, i):
                out.append("%s: %s" % (f.name, ln.strip()))
                break
    return out


def _self_skip(lines, i):
    """True when the OT_S1 test on line i is an `if` whose OWN block does nothing but say so and leave.

    Two things keep this off the many scripts that just READ OT_S1: the block is the `if`'s own (its end -- `}`,
    `} else {`, `} elseif ...` -- stops the scan), and its body may hold only comments, puts, set and the leave.  A
    block that calls anything else is a stage-1 BRANCH that does work and returns, not a step skipping itself."""
    first = COMMENT.sub("", lines[i])
    if not IF.match(first):
        return False
    k = i                                                # a condition wrapped over lines: join it back together
    while (not first.rstrip().endswith("{") and first.count("{") > first.count("}")
           and k + 1 < len(lines) and k - i < 3):
        k += 1
        first += " " + COMMENT.sub("", lines[k]).strip()
    open_at = first.rfind("{")
    if open_at < 0:
        return False
    tail = first[open_at + 1:].strip()
    if tail.endswith("}"):                               # one line: if {...} { ...; return }
        return _skip_body(tail[:-1].split(";"))
    body = [tail] if tail else []
    for ln in lines[k + 1:k + 1 + LEAVE_WINDOW]:
        text = COMMENT.sub("", ln)
        if text.lstrip().startswith("}"):
            break                                        # `}`, `} else {`, `} elseif ...`: this block ends here
        body += text.split(";")
    return _skip_body(body)


def _skip_body(statements):
    """True when the statements say something and leave, and do nothing else (the shape of a skip stub)"""
    left = False
    for s in statements:
        s = s.strip()
        if not s or s == "}":
            continue
        if LEAVE.match(s):
            left = True
        elif not SAYS.match(s):
            return False                                 # real work: a branch, not a skip
    return left


def strip_guard(text):
    """this tool's guard block removed (the same region kit_resume.py normalises away)"""
    return re.sub(r"(?ms)^[ \t]*%s\b.*?^[ \t]*%s[^\n]*\n?" % (re.escape(BEGIN), re.escape(END)), "", text)


def write_new(path, text):
    """new inode, like rewrite() but for a file that need not exist: a `cp -al` source kit is never written through"""
    tmp = path.with_name(path.name + ".s1tmp%d" % os.getpid())
    tmp.write_text(text)
    os.replace(tmp, path)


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


def config_mandatory(kit, name):
    """-> [reason] when the kit CONFIG turns on a mandatory step that lives in this hook (KEEP_FOR_CONFIG)"""
    var_reason = KEEP_FOR_CONFIG.get(name)
    if not var_reason:
        return []
    var, reason = var_reason
    on = re.search(r"(?m)^(?:override\s+)?export\s+%s\s*[:?]?=\s*\S" % re.escape(var), (Path(kit) / "config.mk").read_text())
    return ["%s (config %s)" % (reason, var)] if on else []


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
        # a stage-2/3 run sets no OT_S1, so no guard of this profile can fire in it and nothing is scanned
        return dict(kit=str(kit), step=current_step(kit), applied=[], kept=[], foreign_guards=[], note="stage 2/3 kit: unchanged")
    done, keep, applied, kept = done_stages(kit), keep_balance(kit, balance), [], []
    for name, (until, stub, group) in HOOKS.items():
        f = kit / name
        if not f.is_file():
            continue
        text = f.read_text()
        # a mandatory step chained into this optional hook keeps the WHOLE file: the guard sits above it (SIGN-S81
        # 12-07: the column pre-GRT FF hold hook lives at the end of tapbal_grt.tcl, so a column never loses that pass).
        # Read BEFORE every short-circuit below: a tool may chain the step in after an earlier apply guarded the file
        # (the launcher applies at every launch, and a kit is patched or cp -al copied between launches), and that
        # guard then has to come back out whatever this run would have done with the file.
        marks = mandatory_steps(name, text) or config_mandatory(kit, name)
        if name == "tapbal_grt.tcl" and not marks and is_column(kit):
            marks = ["column pre-GRT FF hold hook (SIGN-S81)"]
        if marks:
            if BEGIN in text:
                if not dry:
                    rewrite(f, strip_guard(text))
                marks.append("stale guard above it removed" if not dry else "stale guard above it, removed on apply")
            kept.append("%s: %s" % (name, "; ".join(marks)))
            continue
        if until in done or (group == "balance" and keep) or (group == "affinity" and keep_affinity(kit)) or BEGIN in text:
            continue      # nothing to ADD (the stage is past, the pass is kept, or the guard is already there)
        if not dry:
            rewrite(f, guard(name, stub, group) + text)
        applied.append(name)
    f = kit / "pg_macro_reach.tcl"
    if "place" not in done and f.is_file():
        text = f.read_text()
        marks = mandatory_steps("pg_macro_reach.tcl", text)
        if marks:
            if BEGIN in text:                      # as in the loop above: the guard inside the proc comes back out
                if not dry:
                    rewrite(f, strip_guard(text))
                marks.append("stale guard in it removed" if not dry else "stale guard in it, removed on apply")
            kept.append("pg_macro_reach.tcl: %s" % "; ".join(marks))
        m = None if marks else re.search(r"(?m)^proc ot_pg_macro_reach \{.*\} \{\n", text)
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
    foreign = foreign_guards(kit)
    if applied and not dry:
        write_new(kit / FLAG, "stage1_fast.py %s\n" % time.strftime("%Y-%m-%dT%H:%M:%S%z"))
    if (applied or kept or foreign) and not dry:
        # the receipt answers "which steps of this kit did not run?" from the kit itself: a stage-1 result that was
        # read as a fix result is checked against it without re-reading the flow logs
        # appended in place, NOT rewritten through a temp file: the flow of a running container appends its own
        # STAGE1-PROFILE lines here (tee -a), and `host --apply` runs beside it -- a rewrite would drop them
        with open(kit / "STAGE1_ADVISORY.log", "a") as fh:
            if applied:
                fh.write("STAGE1-FAST (balance %s): %s\n" % ("kept" if keep else "skipped", ", ".join(applied)))
            for k in kept:
                fh.write("STAGE1-FAST NOT skipped, a mandatory step is chained into it: %s\n" % k)
            for g in foreign:
                fh.write("STAGE1-FAST FOREIGN GUARD (a step this profile never sanctioned skips itself under OT_S1; "
                         "its result is the unchanged baseline, not a fix): %s\n" % g)
        rec = kit / RECEIPT
        write_new(rec, (rec.read_text() if rec.is_file() else "")      # appended through a temp file: a cp -al source keeps its own
                  + json.dumps(dict(at=time.strftime("%Y-%m-%dT%H:%M:%S%z"), kit=str(kit), step=current_step(kit),
                                    balance="kept" if keep else "skipped", guarded=applied, kept=kept,
                                    foreign_guards=foreign)) + "\n")      # kit: a record a cp -al copy inherited names its source
    return dict(kit=str(kit), step=current_step(kit), done=sorted(done), balance="kept" if keep else "skipped",
                applied=applied, kept=kept, foreign_guards=foreign)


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
    inner = ('source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; O6=$(ls /work/run/results/asap7/*/base/6_final.odb | tail -1); '
             'for L in /work/run/results/asap7/*/base/*.lef; do printf "read_db %s\\nwrite_abstract_lef -bloat_factor 0 %s\\n" $O6 /work/abstract_exact_b0.lef > /work/abstract_exact.tcl; '
             'openroad -no_init -exit /work/abstract_exact.tcl > /work/abstract_exact.log 2>&1 && { [ -f $L.blanket ] || cp $L $L.blanket; } && '
             '{ python3 -I /work/abstract_exact.py form --base $L.blanket --detail /work/abstract_exact_b0.lef --out $L --receipt /work/abstract_exact_receipt.json >> /work/abstract_exact.log 2>&1; ar=$?; '
             '[ $ar != 2 ] || cp $L.blanket $L; echo "ABSTRACT_EXACT rc $ar $L"; rm -f /work/abstract_exact_b0.lef; }; done')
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
        r = apply(args.kit, args.balance, args.dry_run)
        print("STAGE1-FAST " + json.dumps(r))
        for g in r.get("foreign_guards") or ():
            print("STAGE1-FAST FOREIGN GUARD %s" % g)
        return 3 if r.get("foreign_guards") else 0      # the launcher ignores the rc; a lane or a host sweep does not
    else:
        rc = 0
        for name, kit in running_kits():
            if args.match and not re.search(args.match, name + " " + kit):
                continue
            if not stage1_container(name):
                print("SKIP %s %s: not a stage-1 container (no OT_S1): use stage1_resume.py" % (name, kit))
                continue
            try:
                r = apply(kit, args.balance, dry=not args.apply)
                print("%s %-48s step=%-22s %s %s" % ("APPLIED" if args.apply else "WOULD", name, r.get("step"), ", ".join(r["applied"]) or "-", kit))
                for g in r.get("foreign_guards") or ():      # a stage-2/3 kit returns early, without the scan
                    print("  FOREIGN GUARD %s %s" % (name, g))
                    rc = 3
            except (OSError, SystemExit) as e:
                print("SKIP %s %s: %s" % (name, kit, e))
        return rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
