#!/usr/bin/env python3
"""stage1_fast.py -- STAGE1-SPEED 12-07: remove from a kit's stage-1 path the steps that change neither routability nor the stage-1 record.
Works on a kit that is already RUNNING (hooks are read when the flow reaches them): nothing is stopped, restarted or re-bound.

    python3 -I stage1_fast.py check KIT                          foreign-guard findings, rc 3 when there are any (LAUNCH_CHECK refuses)
    python3 -I stage1_fast.py apply KIT [--balance auto|skip|keep] [--dry-run]
    python3 -I stage1_fast.py host [--apply] [--match REGEX]     every running dpkit-* container of THIS host (read-only without --apply)
    python3 -I stage1_fast.py off KIT                            full flow again (guards stay, inert)
    python3 -I stage1_fast.py abstract KIT [--image IMG]         the exact-abstract view deferred by apply (die planning needs it; any time later)

Explicit --balance keep restores prior balance skips only after checking the generated guard for each hook.
It does not rerun any completed step. A later apply with auto or skip can disable balancing again.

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
  2. a hook file that another tool chained a mandatory step into (# STAGE1-MANDATORY <tag>) keeps its whole code, and
     so does every optional hook that runs it;
  3. a FOREIGN GUARD -- kit flow code reading OT_S1 in a line no shipped copy of that file carries -- refuses the launch
     (`check`, LAUNCH_CHECK in the launchers: FAIL_PREFLOOR STAGE1-FOREIGN-GUARD, exit 10) when it is a hand-written
     script or sits in a hook carrying mandatory / chained-in work; an edited shipped hook is recorded only (EDITED HOOK).
     A check that cannot run (CHECK_ERROR, no tools tree, no python) launches, and the advisory log says it did not run.
     The scan reads EXECUTABLE KIT SOURCES, never documentation (THE SCOPE RULE below): a marker quoting OT_S1 in prose
     is not a guard.  It refuses a kit in which it found NO source at all, and reports the size of every input it read.
KIT/stage1_fast.jsonl is the receipt of what did NOT run, one record per apply / refusal: guarded, kept, foreign_guards,
and `scanned` -- what the scan examined, per input, with its size.
"""
import argparse
import collections
import fnmatch
import json
import hashlib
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
# clock trunk and its 4_cts.sdc write at the end of tapbal_grt.tcl).  A marked file keeps its full code, and so does
# every optional hook that sources it (tapbal_grt.tcl runs tap_balance / subtree_balance again) and every optional hook
# that sources a file none of its shipped copies does (extra_runs: a tool that never heard of the marker).
MANDATORY_MARK = re.compile(r"STAGE1-MANDATORY\b(.*)$", re.I)
# markers a kit generated before the marker protocol carries instead, read only when the file has no mark: the column
# pre-GRT FF hold hook and the arm-D clock trunk (gen_phys.install_htree has written that comment since 12-04).  Each
# string must be one NO stock hook contains -- a token the stock file already carries would keep every kit's hook.
LEGACY_MANDATORY = {"tapbal_grt.tcl": ("S1-COL-PREGRT", "CLK-ARMD-ADOPT")}
# THE FOREIGN-GUARD RULE (RESEAT-GUARD-BUG 12-15).  Inside a stage-1 build every script that READS OT_S1 can skip
# itself, and a skip guard can be spelled in more ways than any pattern lists (unbraced return, `global env`, catch,
# helper procs, alias variables, error, switch, ...).  So the rule is not "looks like a guard" but "is accounted for":
# every line of kit flow code that reads OT_S1 must be a line the SHIPPED source of that file carries (the tools tree
# this tool runs from, indexed by file name), or a guard this tool wrote itself into one of its own hooks.  Anything
# else is a finding, in two tiers:
#   REFUSE  -- a file NO shipped source exists for (a hand-written fix script: the reseat bug), a copy of this tool's
#              block outside its own hooks, or a shipped hook that carries mandatory / chained-in work (a skip there
#              takes that work with it);
#   RECORD  -- any other edited shipped hook: only the hook's own shipped work can change, and shipped work is the
#              stage profile's to choose (stage-1 optional or stage-2), never a design fix the run would claim.
# Full-line comments are not reads (a repaired script keeps a note that says its guard was removed).  Calibrated on
# 1,200 real kits (12-15: 300 each on the hub, epyc10, epyc9, epyc7): refused = exactly the 5 kits carrying a live
# copied reseat guard.  OT_STAGE is not a finding: the flow container never receives it (RUN_KIT passes OT_S1 only).
OT_S1_TOKEN = re.compile(r"OT_S1(?![A-Za-z0-9_])")
# exporting is not reading: `OT_S1=1` / `-e OT_S1=...` as a word (not `$OT_S1=` in a test), Tcl `set ::env(OT_S1) VALUE`
# (one argument is a read), Python `environ["OT_S1"] = ...` (not `==`)
OT_S1_SET = re.compile(r"(?<![$\w{])OT_S1=(?!=)|\bset\s+::env\(OT_S1\)[ \t]+(?=[^\s\]}])|environ\[[\"']OT_S1[\"']\]\s*=(?!=)")
COPY_SHARE = 0.5      # a kit file is a copy of a shipped file of that name when >= this share of its code lines are shipped
SUBSTANTIVE = 12      # ... counting only code lines at least this long
CODE_SUFFIXES = {".tcl", ".sh", ".bash", ".py", ".mk", ".sdc"}          # what the flow executes; data files are not scanned
SCAN_SKIP_DIRS = {"__pycache__", ".git", "fail_prev", "resume_src", "stale_reports"}
RUN_SKIP_DIRS = {"results", "logs", "reports", "objects"}               # ORFS output under KIT/run (the rest of run/ is scanned)
# the launchers themselves: they set OT_S1 for the container and choose the stage profile's steps, outside the flow.  A
# shell script is one when it starts a container or an ot-run job (by what it does, never by its name: run_kit_fix.sh)
# ... judged on the COMMANDS of its code lines (quoted text and comments removed), never on a word anywhere in the file
LAUNCH_CMD = re.compile(r"(?:^|[;&|({]\s*)(?:\w+=\S*\s+)*(?:(?:exec|nohup|setsid|time|timeout\s+\S+)\s+)*"
                        r"(?:docker\s+run\b|\S*ot-run\b|python3?\s+(?:-\S+\s+)*\S*ot-run\b)")
QUOTED = re.compile(r"\"(?:\\.|[^\"\\])*\"|'[^']*'")
# OT_S1 reads that kits written by fleet tools outside this repo carry (accounted for in that file only): the S81 column
# pre-GRT FF hold hook (SIGN-S81 S1-COL-PREGRT 12-07) turns stage-1 work ON in tapbal_grt.tcl
LEGACY_READS = {"tapbal_grt.tcl": frozenset({
    'if {[info exists ::env(OT_S1)] && $::env(OT_S1) ne "" && [string match col_h* [regsub {^dp_} $::env(DESIGN_NAME) {}]]'})}
SOURCE_ROOTS = ("tools", "physical/common_flow", "physical/die_plan")    # relative to the checkout this file sits in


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


# the second PG macro-reach check is guarded INSIDE its proc (place stage only), not at the top of the file
PG_BLOCK = ('%s\n  if {$stage eq "place" && [file exists [file join $dir %s]] && [info exists ::env(OT_S1)] && $::env(OT_S1) ne ""} {\n'
            '    puts "STAGE1-FAST skip OT_PG_MACRO_REACH place (checked at floorplan)"; return\n  }\n%s\n' % (BEGIN, FLAG, END))


def guard(name, stub, group=""):
    leave = "exit 0" if name in SCRIPTS else "return"
    return "%s (tools/autopilot/stage1_fast.py)\nif {%s} {\n  puts \"STAGE1-FAST skip %s%s t=[clock seconds]\"\n%s  %s\n}\n%s\n" % (
        BEGIN, ON, name, " group=%s" % group if group else "", "  %s\n" % stub if stub else "", leave, END)


def mandatory_steps(name, text):
    """-> the mandatory steps another tool chained into this optional hook file (so the file is left alone).

    A tool that splices such a step in writes a '# STAGE1-MANDATORY <tag>' line (any case); a kit generated before the
    protocol carries only the step's own per-file marker (LEGACY_MANDATORY), which is read when no tag is there."""
    out = [m.group(1).strip(" :#-") or "(untagged)" for m in map(MANDATORY_MARK.search, text.splitlines()) if m]
    return out or [m for m in LEGACY_MANDATORY.get(name, ()) if m in text]


GUARD_BLOCK = re.compile(r"(?ms)^[ \t]*%s\b.*?^[ \t]*%s[^\n]*\n?" % (re.escape(BEGIN), re.escape(END)))


def strip_guard(text):
    """this tool's guard block removed (the same region kit_resume.py normalises away); a BEGIN without END stays"""
    return GUARD_BLOCK.sub("", text)


_SOURCES = {}     # file name -> [paths in SOURCE_ROOTS]
_SHIPPED = {}     # file name -> [(Counter of OT_S1-reading lines, set of code lines) for every shipped copy]


def _index():
    """file name -> shipped paths (every copy under SOURCE_ROOTS of the tree this file sits in; tests excluded)"""
    if not _SOURCES:
        root = Path(__file__).resolve().parents[2]
        for r in SOURCE_ROOTS:
            for dp, dirs, files in os.walk(root / r):
                dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
                for f in files:
                    if not (f.startswith("test_") and f.endswith(".py")):
                        _SOURCES.setdefault(f, []).append(os.path.join(dp, f))
        _SOURCES.setdefault("", [])
    return _SOURCES


def _copies(name):
    if name not in _SHIPPED:
        out = []
        for p in _index().get(name, ()):
            try:
                t = Path(p).read_text(errors="replace")
            except OSError:
                continue
            out.append((collections.Counter(reads(t)), set(code_lines(t))))
        _SHIPPED[name] = out
    return _SHIPPED[name]


def shipped_lines(name):
    """the OT_S1-reading lines the shipped copies called `name` carry"""
    return set().union(*(set(c) for c, _ in _copies(name))) if name else (_index() and set())


def code_lines(text):
    """stripped lines that are code: not blank, not a full-line comment"""
    return [s for s in (ln.strip() for ln in text.splitlines()) if s and not s.startswith("#")]


def reads(text):
    """the stripped code lines of `text` that READ OT_S1 (a line that only exports it does not)"""
    return [s for s in code_lines(text) if "OT_S1" in s and OT_S1_TOKEN.search(OT_S1_SET.sub("", s))]


def is_shipped_copy(name, text):
    """is this text a copy of a shipped file of that name (the identity rule of unaccounted)"""
    return unaccounted(name, strip_guard(text))[0]


def unaccounted(name, body):
    """-> (is_copy, extra, lines of that copy): is the kit file a COPY of a shipped file of that name (>= COPY_SHARE of its code lines are
    that copy's), and its OT_S1 reads that copy does not carry, counted (a shipped line repeated with a new body is
    extra).  Not a copy of anything -- a hand-written script that merely shares a name -- and every read is extra."""
    kit_reads = [ln for ln in reads(body) if ln not in LEGACY_READS.get(name, frozenset())]
    # identity rests on the OTHER code: the reads are what is in question (a shipped gate line pasted into a hand-written
    # script proves nothing), and `}` / `return` / `} else {` prove no copying
    all_reads = set(reads(body))
    code = [ln for ln in code_lines(body) if len(ln) >= SUBSTANTIVE and ln not in all_reads]
    best = None
    for counts, lines in _copies(name):
        if not code or sum(1 for ln in code if ln in lines) / len(code) < COPY_SHARE:
            continue
        seen, extra = collections.Counter(), []
        for ln in kit_reads:
            seen[ln] += 1
            if seen[ln] > counts.get(ln, 0):
                extra.append(ln)
        if best is None or len(extra) < len(best[0]):
            best = (extra, lines)
    return (False, kit_reads, set()) if best is None else (True, best[0], best[1])


def own_blocks(name):
    """the BEGIN..END blocks this tool writes into `name` (with and without the group= field of older guards)"""
    if name == "pg_macro_reach.tcl":
        return {PG_BLOCK}
    until, stub, group = HOOKS[name]
    return {guard(name, stub, group), guard(name, stub)}


def _named_in_config(kit):
    """kit-relative paths config.mk names as /work/<path>: the flow sources those whatever their suffix"""
    try:
        cfg = (Path(kit) / "config.mk").read_text(errors="replace")
    except OSError:
        return set()
    return {os.path.normpath(m) for m in re.findall(r"/work/([^\s'\"$()]+)", cfg)}


# THE SCOPE RULE (FOREIGNGUARD-SCOPE 12-16).  The scan reads EXECUTABLE KIT SOURCES.  It is not a token search over the
# kit: a kit's hand-written EVIDENCE_ONLY marker quoted its runner's forwarding list -- "(OT_FLOW_TAG, OT_S1,
# OT_LAYOUT_RENDER, OT_GRT_RESID_MAX, OT_GRT_TRANSITION_MODE) and" -- as PROSE, and the generated-code tier below read
# that sentence as a hand-written fix script: FAIL_PREFLOOR STAGE1-FOREIGN-GUARD on a legitimate run (12-16 13:19).  A
# sentence cannot skip a step; only code the flow runs can.  So a kit file is in scope when, and ONLY when:
#   1. it has a flow code suffix (CODE_SUFFIXES) -- the languages the flow executes; or
#   2. it is config.mk, or a /work/<path> config.mk names (ORFS sources those whatever their suffix); or
#   3. its first two bytes are `#!` -- a script, whatever it is called; or
#   4. an execute bit is set on it and it is text -- something chmod +x'd it in order to run it; or
#   5. (the generated-code tier only, _text_files) a REACHED CODE LINE NAMES IT, or GLOBS / LISTS A DIRECTORY THAT HOLDS IT
#      (code_globs: `[glob /work/fixes/*]`, `[glob /work/*.fix]`, `os.listdir`), so a writer or `eval [read ...]` can turn
#      its text into code: the template case.  A glob names no file, so a glob's own pattern is the scope: `*.fix` admits
#      a.fix and not EVIDENCE_ONLY.  A full-line comment is not a code line, so prose never admits a file.
# Everything else is OUT OF SCOPE WHATEVER TOKEN IT CARRIES: documentation, markers (EVIDENCE_ONLY, do_not_promote),
# receipts, JSON records, logs, reports, netlists, LEF/DEF/libs.  Rules 1-4 judge the FILE; rule 5 is the only admission
# that depends on other files, and it needs the kit's own code to name this one.  To disagree: rules 1-4 are
# executable_source() and CODE_SUFFIXES, rule 5 is code_names() and _text_files().
def executable_source(p, fn, rel, named):
    """THE SCOPE RULE, rules 1-4: is this file an executable kit source -- something the flow runs AS CODE?"""
    if p.suffix.lower() in CODE_SUFFIXES or fn == "config.mk":
        return True
    if rel in named and not p.suffix:                # a hook config.mk names without a suffix; never its .sv / .lef inputs
        return True
    if p.suffix:
        return False
    try:
        with open(p, "rb") as fh:
            head = fh.read(2048)
        if head[:2] == b"#!":
            return True
        # the execute bit: an extensionless fix script someone chmod +x'd is kit code even with no shebang.  Text only --
        # a binary dropped in a kit is not a source this tool can read, and decoding it would only invent lines.
        return bool(os.stat(p).st_mode & 0o111) and b"\0" not in head
    except OSError:
        return False


def is_launcher(path, text):
    """a shell script that STARTS a container or an ot-run job (a command of its code, not a word in a comment or a
    string): it sets OT_S1 for the flow it launches and runs outside that flow"""
    if Path(path).suffix.lower() not in (".sh", ".bash", ""):
        return False
    return any(LAUNCH_CMD.search(QUOTED.sub('""', ln)) for ln in code_lines(text))


def _kit_files(kit):
    """-> ({rel: path} of the kit's flow-executable files, [rel of files / directories that could not be read])"""
    kit, named, files, unreadable = Path(kit), _named_in_config(kit), {}, []

    def onerror(e):
        unreadable.append(Path(e.filename).relative_to(kit).as_posix() if e.filename else str(e))
    # a fix kept behind a symlinked directory (KIT/fixes -> elsewhere) is the kit's code too: links are followed, each real
    # directory once (a link loop or a second link to the same tree is walked one time)
    seen = {os.path.realpath(kit)}
    for dp, dirs, fns in os.walk(kit, onerror=onerror, followlinks=True):
        skip = SCAN_SKIP_DIRS | (RUN_SKIP_DIRS if Path(dp) == kit / "run" else set())
        keep = []
        for d in sorted(dirs):
            real = os.path.realpath(os.path.join(dp, d))
            if d not in skip and real not in seen:
                seen.add(real)
                keep.append(d)
        dirs[:] = keep
        for fn in sorted(fns):
            p = Path(dp) / fn
            rel = p.relative_to(kit).as_posix()
            if (fn.startswith("test_") and fn.endswith(".py")) or not executable_source(p, fn, rel, named):
                continue
            files[rel] = p
    return files, unreadable


LITERAL_NAME = re.compile(r"(?<![$\w.-])[A-Za-z0-9_][\w.-]*\.(?:tcl|sh|py|bash)\b")
# `source` in COMMAND position (line start, after ; [ { list uplevel eval), on the line with quoted text removed: never the
# word inside a regexp, an option (-source), a file name (source.odb) or a message
TCL_SOURCE = re.compile(r"(?:^|[;\[{]|\blist|\buplevel(?:\s+#?\d+)?|\beval)\s*source\s+(.*)")
SH_SOURCE = re.compile(r"(?:^|[;&|]\s*)(?:source|\.)\s+\S")
ENV_TARGET = re.compile(r"\$(?:::)?env\(")          # `source $::env(X)`: X is a config.mk variable, whose /work file is a root


LITERAL_VARS = re.compile(r"(?:^|[;{\[]\s*)(?:set|foreach)\s+(\w+)\s+(.*)")


# constructs that pick files at RUN time, anywhere in a reached file (round 4): a glob (Tcl / Python), make $(wildcard /
# $(shell, a path pattern (/x/*.tcl), and `eval [read ...]`.  Any of them on a line the shipped text of that file does not
# carry makes the file "may run anything" -- the reachability walk then reaches every file of the kit.
DYNAMIC = re.compile(r"\bglob\b|\$\((?:wildcard|shell)\b|\beval\s+\[read\b")          # used on assignments too
GLOB_WORD = re.compile(r"\bglob\b")
# Python chooses files by CALLING a glob (glob.glob / iglob / Path.glob / rglob); `import glob` chooses nothing
PY_GLOB_CALL = re.compile(r"\b(?:i?glob|r?glob)\s*\(")
MAKE_DYN = re.compile(r"\$\((?:wildcard|shell)\b")
EVAL_READ = re.compile(r"\beval\s+\[read\b")
# a path pattern that selects CODE: *.tcl / *.sh / *.py, or a whole directory (`/work/fixes/*`).  Never a library or result
# pattern (`asap7sc7p5t_*RVT_*.lib`, `base/1_*.v`), and never inside quoted text in Tcl / shell (`string match "*x/*"`)
CODE_GLOB = re.compile(r"\*[\w.-]*\.(?:tcl|sh|bash|py)\b|/\*(?=[\s\"');]|$)")
RUNS_TOOL = re.compile(r"\b(?:openroad|tclsh|python3?|bash|sh)\b")
# `python3 -c` / `python3 -` (a heredoc) run code too: whatever the inline code chooses at run time (round 5)
SH_TOOL_CMD = re.compile(r"(?:^|[;&|]\s*|\b(?:do|then|else|exec)\s+)(?:openroad|tclsh|python3?|bash|sh)\b")
PY_SPAWN = re.compile(r"\b(?:subprocess\.\w+|os\.system|os\.exec\w*|Popen)\s*\(")
TCL_EXEC = re.compile(r"\bexec\s+(?:openroad|tclsh|python3?|bash|sh)\b")
# Python that runs a file it chose at run time: runpy, exec / compile of an opened file
# Python running or importing code it computed (round 6): exec / import_module / __import__ on a non-literal argument, and
# a glob function bound to another name (`find = glob.glob`, `from glob import glob as g`) whose calls the CALL rule misses
PY_EXEC = re.compile(r"(?<![\w.])exec\s*\(\s*[^'\"\s)]|\bimport_module\s*\(\s*[^'\"\s)]|\b__import__\s*\(\s*[^'\"\s)]")
PY_GLOB_ALIAS = re.compile(r"=\s*(?:glob\.)?i?glob\b(?!\s*\()|\bfrom\s+glob\s+import\b.*\bas\b")
PY_RUNS_FILE = re.compile(r"\brunpy\.run_\w+\s*\(|\bexec\s*\(\s*(?:compile\s*\()?\s*open\s*\(|\bexecfile\s*\(")


CODE_EXT = {"tcl", "sh", "bash", "py"}
PATTERN_SPLIT = re.compile(r"[\s\"')\[\];,]+")
DYN_HINT = ("*", "?", "glob", "$(", "eval", "exec", "openroad", "tclsh", "python", "bash", "sh", "runpy", "import")


# inline Python: `python3 -c "CODE"` (CODE judged by the Python rules) and `python3 - ... <<END` (its heredoc body is)
PY_INLINE = re.compile(r"\bpython3?\b(?:\s+-[A-Za-z]+)*\s+-c\s+(\"(?:\\.|[^\"\\])*\"|'[^']*')")
PY_HEREDOC = re.compile(r"\bpython3?\b[^<]*\s-(?:\s[^<]*)?<<-?\s*['\"]?(\w+)['\"]?")


def selects_code(line, kit=None):
    """can a glob / wildcard on this line select a file that is RUN: a pattern ending in a code extension, a bare `*`
    (a whole directory), or no `*` at all (an opaque pattern in a variable).  `*.lib*`, `*.log`, `*.odb` select data."""
    patterns = [tok for tok in PATTERN_SPLIT.split(line) if "*" in tok or "?" in tok]
    if not patterns:
        return True
    # a pattern rooted OUTSIDE the kit (`/srv/opentallas-scratch*/claude/COREGDS-PACK`) cannot select a kit file; /work,
    # the kit's own host path or an alias of it (`/./work`, `//work`, a symlink), relative and variable patterns can
    patterns = [tok for tok in patterns if not outside_kit(tok, kit)]
    for tok in patterns:
        tail = tok[min(i for i in (tok.find("*"), tok.find("?")) if i >= 0):]
        if "." not in tail:
            return True                                                 # no extension to judge by: a whole directory
        ext = tail.rsplit(".", 1)[1]
        # a wildcard in the extension itself may match code (`*.t?l`, `r*.tc*`, round 5): only a fixed data extension
        # (`*.log`, `*.odb`) proves the pattern selects data
        if any(c in ext for c in "*?[") or ext.lower() in CODE_EXT:
            return True
    return False


def outside_kit(tok, kit):
    """is this absolute pattern's fixed directory (up to its first wildcard) outside the kit, after normalising it
    (`/./work`, `//work`) and resolving links against the kit's real path"""
    if not tok.startswith("/"):
        return False
    cut = min(i for i in (tok.find("*"), tok.find("?"), tok.find("[")) if i >= 0) if any(c in tok for c in "*?[") else len(tok)
    d = tok[:cut].rsplit("/", 1)[0] or "/"
    if "$" in d:
        return False                                  # a variable in the path: cannot tell, so it may be the kit
    d = os.path.normpath("/" + d.lstrip("/"))
    if d == "/work" or d.startswith("/work/"):
        return False
    if kit is None:
        return True
    real_kit, real_d = os.path.realpath(kit), os.path.realpath(d)
    inside = lambda x, k: x == k or x.startswith(k.rstrip("/") + "/")
    return not (inside(real_d, real_kit) or inside(d, os.path.normpath(str(kit))))


TCL_LISTS_FILES = re.compile(r"\bexec\b|\bls\b")     # a Tcl path pattern selects files only via glob (above) or exec ls


def dynamic_line(path, line, launcher=False, kit=None):
    """does this code line choose what runs at run time: a glob, make $(wildcard / $(shell, a path pattern selecting code,
    `eval [read ...]`, or openroad / tclsh / python started on an argument that is not a literal file name
    (`openroad -exit $f`, `bash /work/fixes/$f`, `subprocess.call(['openroad', '-exit', f])`, `python3 -c` / `python3 -`
    inline code), or Python running a file it opened (runpy, exec(open(...)))"""
    if not any(h in line for h in DYN_HINT):
        return False
    suffix = Path(path).suffix.lower()
    bare = QUOTED.sub('""', line)
    if suffix == ".py":
        return (bool(PY_GLOB_CALL.search(line)) and selects_code(line, kit)) or (
            bool(PY_SPAWN.search(line)) and bool(RUNS_TOOL.search(line)) and not LITERAL_NAME.search(line)) or (
            bool(PY_RUNS_FILE.search(line)) and not LITERAL_NAME.search(line)) or bool(PY_GLOB_ALIAS.search(line)) or (
            bool(PY_EXEC.search(line)) and not LITERAL_NAME.search(line))
    if suffix == ".mk" or Path(path).name == "config.mk":
        return bool(MAKE_DYN.search(line) and selects_code(line, kit)) or bool(CODE_GLOB.search(line))
    if suffix in (".sh", ".bash"):
        # a launcher starts tools on the HOST by variable (`python3 -I "$S1F" apply`): outside the flow, so only its
        # path patterns count
        if CODE_GLOB.search(bare):
            return True
        if launcher or not SH_TOOL_CMD.search(bare) or LITERAL_NAME.search(line):
            return False
        inline = PY_INLINE.search(line)               # `python3 -c "CODE"`: the code is visible -- judge it as Python
        if inline:
            code = inline.group(1)[1:-1]
            return any(dynamic_line(Path("inline.py"), s, kit=kit) for s in re.split(r";|\\n|\n", code))
        return True
    if suffix in (".tcl", ""):
        return ((bool(GLOB_WORD.search(bare)) and selects_code(line, kit)) or bool(EVAL_READ.search(bare))
                or (bool(CODE_GLOB.search(bare)) and bool(TCL_LISTS_FILES.search(bare)))      # not `string match /x/* $f`
                or (bool(TCL_EXEC.search(bare)) and not LITERAL_NAME.search(line)))
    return False


def literal_vars(text):
    """Tcl variables a file sets (set / foreach) from an expression holding a literal file name: `set ioh [file join ...
    io_hold.tcl]`.  A `source $ioh` then targets that literal, which is already an edge of the reachability walk."""
    good, bad = set(), set()
    for ln in code_lines(text):
        for var, rest in LITERAL_VARS.findall(ln):
            # from a literal file name, or from a config.mk variable (`foreach hook $::env(OT_CORE_PRE_FLOORPLAN_TCL)`:
            # its /work files are roots already) -- and EVERY assignment so: one glob / computed assignment anywhere
            # (`set f [lindex [glob ...] 0]`, `foreach f [concat lit [glob ...]]`) leaves the variable unresolved
            head = rest.split(";", 1)[0]
            if (LITERAL_NAME.search(rest) or ENV_TARGET.search(head)) and not DYNAMIC.search(rest):
                good.add(var)
            else:
                bad.add(var)
    return good - bad


def unresolved_source(path, line, resolved=frozenset()):
    """a `source` whose target is not a literal file name (`source $f`, a glob): it may source anything"""
    if "source" not in line and not line.lstrip().startswith("."):
        return False
    suffix = Path(path).suffix.lower()
    if suffix in (".tcl", ""):                           # "" = a file config.mk names: ORFS sources it as Tcl
        m = TCL_SOURCE.search(QUOTED.sub('""', line))
        if not m:
            return False
        target = m.group(1).split(";", 1)[0]             # the source command's own argument, not the next command
        if "info script" in target:                      # it sources itself
            return False
        if re.search(r"\bglob\b", line):
            return True
        tvars = set(re.findall(r"\$(?:\{)?(\w+)", target)) - {"env"}
        if tvars and tvars <= set(resolved):             # every variable in the target was set from a literal name
            return False
        return not LITERAL_NAME.search(target) and not ENV_TARGET.search(target)
    if suffix in (".sh", ".bash"):
        return bool(SH_SOURCE.search(line)) and not LITERAL_NAME.search(line)
    return False                                         # python / make do not source Tcl
ABS_PATH = re.compile(r"(?<![\w$])(/(?!work/)[^\s\"'\]}{;]+\.(?:tcl|sh|py|bash))\b")


def reachable(kit, files, texts):
    """-> (set of kit-relative paths the flow can reach, {absolute path: text} of files OUTSIDE the kit it reaches).

    Roots: every /work/<path> config.mk names (the ORFS hook chain) and every /work/<path> a launcher beside or inside
    the kit runs.  Edges, conservatively: a /work/<path>, a literal file name or an absolute path on a code line of a
    reached file.  A `source` whose target is not literal (`source $f`, a glob) may source ANYTHING: then every file is
    reachable.  A file nothing reaches cannot skip anything, so its findings are recorded, not refused."""
    kit = Path(kit)
    by_name = {}
    for rel in files:
        by_name.setdefault(os.path.basename(rel), set()).add(rel)
    roots = set(_named_in_config(kit)) | {"config.mk"}       # make reads config.mk itself
    for c in list(kit.parent.glob("run_kit*.sh")) + list(kit.glob("run_kit*.sh")):
        try:
            roots |= {os.path.normpath(m) for m in re.findall(r"/work/([^\s'\"$()\\;]+)", c.read_text(errors="replace"))}
        except OSError:
            pass
    roots |= {rel for rel, p in files.items() if texts.get(rel) is not None and is_launcher(p, texts[rel])}
    seen, outside, todo = set(), {}, [r for r in roots if r in files or os.path.basename(r) in by_name]
    todo = [r if r in files else sorted(by_name[os.path.basename(r)])[0] for r in todo]
    while todo:
        rel = todo.pop()
        if rel in seen:
            continue
        seen.add(rel)
        text = texts.get(rel)
        if text is None:
            try:
                text = texts[rel] = files[rel].read_text(errors="replace") if rel in files else ""
            except OSError:
                continue
        path = files[rel] if rel in files else Path(rel)
        resolved = literal_vars(text) if "source" in text else set()
        shipped = None
        launcher = is_launcher(path, text)
        heredoc = None
        for ln in code_lines(text):
            chk, starter = path, False
            if heredoc is not None:
                if ln == heredoc:
                    heredoc = None
                    continue
                chk = Path("inline.py")               # a python heredoc's body: judged as Python
            elif path.suffix.lower() in (".sh", ".bash") and PY_HEREDOC.search(ln):
                heredoc = PY_HEREDOC.search(ln).group(1)
                starter = True                         # it runs exactly the visible body below: no choice on this line
            # a `source $var` whose variable the file sets ONLY from literal names targets those literals (edges below).
            # A dynamic source, or any run-time file choice (dynamic_line), may run anything -- unless the line is one
            # the SHIPPED text of this file carries word for word (a shipped mechanism: a copy's own lines, never lines
            # added to it)
            if not starter and (unresolved_source(chk, ln, resolved) or dynamic_line(chk, ln, launcher, kit)):
                if shipped is None:
                    shipped = set().union(*(lines for _, lines in _copies(path.name)))
                if ln not in shipped:
                    return set(files), outside
            for m in re.findall(r"/work/([^\s'\"$()\]};]+)", ln):
                todo += sorted(by_name.get(os.path.basename(os.path.normpath(m)), ()))
            for m in LITERAL_NAME.findall(ln):
                todo += sorted(by_name.get(m, ()))
            for m in ABS_PATH.findall(ln):
                p = Path(m)
                if p.is_file() and not str(p.resolve()).startswith(str(kit.resolve()) + os.sep) and str(p) not in outside:
                    try:
                        outside[str(p)] = p.read_text(errors="replace")
                    except OSError:
                        pass
    return seen, outside


def _leaves(lines, i):
    """does the OT_S1 read on lines[i] skip the script: an `if` whose own block (or one-line body) returns, exits or
    errors -- a GUARD, as opposed to a read that only sets a mode"""
    first = lines[i]
    if re.match(r"\s*(\}\s*)?(else)?if\b", first) is None:
        return False
    if re.search(r"(?:^|[;{]|\})\s*(?:return|exit|error)\b|\}\s*(?:return|exit|error)\b|\s(?:return|exit)\s*$", first):
        return True
    depth = first.count("{") - first.count("}")
    for ln in lines[i + 1:i + 40]:
        if depth <= 0:
            return False
        if re.match(r"\s*(return|exit|error)\b", ln):
            return True
        depth += ln.count("{") - ln.count("}")
    return False


# a reached line that turns TEXT into code at run time: Tcl `eval [read ...]`, or any language writing a .tcl / .sh / .py
MAKES_CODE = re.compile(r"\beval\s+\[read\b"
                        r"|\bopen\s*\(?[^)\n]*\.(?:tcl|sh|py)\b[^)\n]*[,\s]\s*['\"]?[wa]\b"
                        r"|\.(?:tcl|sh|py)['\"]\s*\)\s*\.write_(?:text|bytes)\s*\("
                        r"|>>?\s*\S*\.(?:tcl|sh|py)\b|\btee\s+(?:-a\s+)?\S*\.(?:tcl|sh|py)\b")
TEXT_SKIP = {RECEIPT, "STAGE1_ADVISORY.log", "FAIL_PREFLOOR", FLAG}          # this tool's own records name OT_S1
# record / data / HDL suffixes, excluded from the generated-code tier even when a reached code line names them: the flow
# names its own logs and reports all the time (`> /work/x.log`), and a stage-1 log quotes OT_S1 by construction.  This is
# a SECOND filter, not the scope rule -- rule 5 of THE SCOPE RULE is what admits a file in the first place.
TEXT_SKIP_SUFFIXES = {".log", ".jsonl", ".json", ".rpt", ".md", ".rst", ".html", ".odb", ".gz", ".lef", ".def", ".lib",
                      ".v", ".sv", ".gds", ".oas"}


def makes_code(path, line):
    if not any(h in line for h in ("eval", "open", "write", ">", "tee")):
        return False
    return bool(MAKES_CODE.search(line))


# a file name a code line mentions: every path-like token, and its last segment (`/work/fixes/x` names `fixes/x` and
# `x`).  Deliberately generous within a code line -- being scanned costs nothing, not being scanned costs a skipped fix
# -- and it is the CODE LINES that scope it: a note, a header comment or a marker names nothing.
PATH_TOKEN = re.compile(r"[A-Za-z0-9_.+-]+(?:/[A-Za-z0-9_.+-]+)*")


def code_names(text):
    """THE SCOPE RULE, rule 5: the file names the CODE lines of this text mention (full-line comments are not code)"""
    out = set()
    for ln in code_lines(text):
        for tok in PATH_TOKEN.findall(ln):
            out.add(tok)
            if "/" in tok:
                out.add(tok.rsplit("/", 1)[-1])
                out.add(tok.split("/", 1)[1])        # `work/fixes/x` as the kit-relative `fixes/x`
    return out


# a code line that GLOBS or LISTS a directory names no file, and still hands every file in it to the code that reads them
# (`foreach f [glob /work/fixes/*] { source $f }`, `eval [read [open $f]]` over a glob).  Static names are the narrowing;
# this is the case it must not narrow (PR #106 review, reproduced against foreign_guards): the glob's own pattern is the scope,
# so `[glob /work/*.fix]` admits a.fix and not EVIDENCE_ONLY, and `[glob /work/fixes/*]` admits the whole directory.
GLOB_TOKEN = re.compile(r"[A-Za-z0-9_.+/-]*[*?][A-Za-z0-9_.+*?/-]*")
DIR_TOKEN = re.compile(r"(?<![A-Za-z0-9_.+*?/-])/?[A-Za-z0-9_.+-]+(?:/[A-Za-z0-9_.+-]+)+(?![A-Za-z0-9_.+*?/-])")   # a path with no wildcard in it
LISTS_DIR = re.compile(r"\bglob\b|\brglob\b|\bls\b|\bfind\b|\blistdir\b|\biterdir\b|\bscandir\b|\bwalk\b")


def _kit_relative(tok):
    """a /work/<path> or kit-relative name as the kit-relative path; None for an absolute path outside the kit"""
    if tok.startswith("/work/"):
        tok = tok[len("/work/"):]
    elif tok.startswith("/"):
        return None
    while tok.startswith("./"):
        tok = tok[2:]
    return tok


VAR_REF = re.compile(r"\$\{[A-Za-z_]\w*\}|\$::env\(\w+\)|\$[A-Za-z_]\w*")
VAR_ASSIGN = re.compile(r"""^(?:set\s+(\w+)\s+|(\w+)=)["']?([^\s"'$\[]+)["']?$""")
PATH_VAR = re.compile(r"(?<=[\w./-])(?:\$\{[A-Za-z_]\w*\}|\$::env\(\w+\)|\$[A-Za-z_]\w*)|(?:\$\{[A-Za-z_]\w*\}|\$::env\(\w+\)|\$[A-Za-z_]\w*)(?=[\w./-])")
FILE_JOIN = re.compile(r"\[file join ([^\]]+)\]")


PY_LITERAL_ASSIGN = re.compile(r"""^\s*(\w+)\s*=\s*(?:Path\(|os\.path\.join\()?\s*['"](/work[^'"]*)['"]((?:\s*,\s*['"][^'"]*['"])*)\s*\)?\s*$""")


PY_NAME = re.compile(r"""(?<![\w.$'"/])(\w+)\b(?!\s*=[^=])""")
PY_DIV_ASSIGN = re.compile(r"""^\s*(\w+)\s*=\s*(?:Path\()?\s*['"](/work[^'"]*)['"]\s*\)?((?:\s*/\s*['"][^'"]*['"])+)\s*$""")


def _py_literals_substituted(lines):
    """PR #106 round 7: the Python spelling of `set d /work/fixes` / `d=/work/fixes`.  `d = '/work/fixes'` (also Path('/work/..'),
    os.path.join('/work', 'fixes'), `Path('/work') / 'fixes'`) is substituted into every LATER use of `d` in the file, also through
    a second variable (`base = Path('/work'); d = base / 'fixes'`), so `os.listdir(d)`, `os.walk(d)`, `Path(d).glob('*')`,
    `glob.glob(os.path.join(d, '*'))`, `d.rglob('*')`, `glob.glob(d + '/*')` read as the /work directory they list.

    LIMITS, each LAUNCHES a kit whose loader main refused (PR #106 follow-up, stated and pinned by tests): a directory held in a
    name that is never assigned a /work literal or an environment value -- `d = sys.argv[1]` then `os.listdir(d)`; `run =
    sys.argv[1:]` then `os.listdir('.')`; a function parameter (`Path(kd).glob('*')`, which the stale kit_contract.py does in every
    generated kit, so counting it would bring the 12-16 false refusals back).  A lister that takes sys.argv / os.environ DIRECTLY
    on the line (`os.scandir(sys.argv[1])`) does count (reads_unnamed).  Also a known limit (it existed on main): a same-line chain
    `a = '/work'; d = os.path.join(a, 'fixes')` is not resolved -- only a whole-line assignment is."""
    known, out = {}, []
    for ln in lines:
        # ONE pass over the line's identifiers, however many names are tracked (a file with thousands of path constants took
        # seconds with one regex per name); same rule as before: a whole identifier not preceded by `. $ ' " /` and not assigned
        sub = PY_NAME.sub(lambda m: known.get(m.group(1), m.group(1)), ln) if known else ln
        m = PY_LITERAL_ASSIGN.match(sub)
        d = PY_DIV_ASSIGN.match(sub)
        if m or d:
            m = m or d
            parts = [m.group(2).rstrip("/")] + [a.strip("/") for a in re.findall(r"""['"]([^'"]*)['"]""", m.group(3) or "")]
            known[m.group(1)] = "'%s'" % "/".join(p for p in parts if p)
        out.append(sub if not (m or d) else ln)
    return out


def _expanded_lines(text):
    """the code lines of `text` with variables resolved as far as the file itself says: `set d /work/fixes` / `d=/work/fixes`
    (a literal, whole-line assignment) is substituted; any other variable reference becomes `*` (it may be anything), and
    `[file join a b]` becomes `a/b`.  So `glob $d/*` is `glob /work/fixes/*` when the file sets d, and `glob */*` when it does
    not; `source /work/fixes/${n}_fix` is `/work/fixes/*_fix`.  (PR #106 re-review: a directory or a file name held in a variable
    named nothing, and the kit launched.)  A name a Python line builds (os.path.join, f-string) is not a `$var`: reads_unnamed() admits every text file for it."""
    known, lines = {}, _py_literals_substituted(code_lines(text))
    for ln in lines:
        m = VAR_ASSIGN.match(ln)
        if m:
            known[m.group(1) or m.group(2)] = m.group(3)

    def sub(m):
        name = m.group(0).lstrip("$").strip("{}")
        return known.get(name, "*")
    for ln in lines:
        # inside [file join ...] every argument is a path part, so every variable there is a wildcard
        ln = FILE_JOIN.sub(lambda m: "/".join(VAR_REF.sub(sub, a) for a in m.group(1).split()), ln)
        # elsewhere only a variable that is PART of a path word counts (`$d/*`, `${n}_fix`); a bare `$f` names no path
        ln = PATH_VAR.sub(sub, ln)
        yield ln


def _strip_star_dirs(rel):
    while rel.startswith("*/"):
        rel = rel[2:]
    return rel


NOT_FILES = re.compile(r"\blsearch\b|\bstring\s+match\b|\bregexp\b|\bregsub\b|\blsort\b.*-glob|\bswitch\b|^\s*def\s|\blambda\b")
PY_GLOBISH = re.compile(r"\.r?glob\(|\bglob\.glob\(|\bos\.path\.join\(|\bPath\(")


def code_globs(text):
    """THE SCOPE RULE, rule 5 for a directory: the fnmatch patterns (kit-relative) of the files a CODE line globs or lists.
    `glob /work/fixes/*` -> fixes/* ; `glob /work/*.fix` -> *.fix ; `os.listdir('/work/fixes')` -> fixes/* .  A wildcard
    with no name in it (`*`, `/*`) counts only on a line that lists a directory, so `expr {$a * $b}` admits nothing."""
    out = set()
    for ln in _expanded_lines(text):
        if NOT_FILES.search(ln):
            continue                                              # `lsearch -glob`, `string match`, `regexp`: a pattern over a list or a string
        lists = bool(LISTS_DIR.search(ln))
        for tok in GLOB_TOKEN.findall(ln):
            rel = _kit_relative(tok)
            if rel is None:
                continue
            rel = _strip_star_dirs(rel)
            if re.fullmatch(r"\*{2,}/?", rel):                     # `**kw`, `**opts`: not a pattern
                continue
            if re.fullmatch(r"[*?]/?", rel) and PY_GLOBISH.search(ln) and "/work" not in ln:
                continue                                           # `kit/'rtl').rglob('*')`: a Python listing of a directory this rule cannot tie to /work
            if lists or ("/" in rel and re.search(r"[A-Za-z0-9_.+]", rel)):    # `$w*h`, `*_*`, a regex: not a path, not on a listing line
                out.add(rel)
        if lists:
            for tok in DIR_TOKEN.findall(ln):
                rel = _kit_relative(tok)
                if rel:
                    out.add(rel.rstrip("/") + "/*")
    return out


# THE UNNAMED-READ FALLBACK (PR #106 round 3).  A code line that reads files it cannot NAME -- `for f in *` after a `cd`, a Python
# f-string / os.path.join / `+` path -- hands every file of some directory to the code that reads them, and neither
# code_names nor code_globs can say which.  Main scanned every text file, so a narrowing that gives up here would launch a kit
# main refused.  On such a line the scope is every text file ("being scanned costs nothing, not being scanned costs a skipped fix").
FOR_STAR = re.compile(r"\bfor\s+\w+\s+in\s+(?:[^;]*\s)?\*(?=\s|;|$)")
PY_LISTER = re.compile(r"\blistdir\b|\biterdir\b|\bscandir\b|\bglob\b|\brglob\b|\bwalk\b|\bfind\b|\bls\b")
PY_READER = re.compile(r"\bopen\(|\bread_text\b|\bread_bytes\b|" + PY_LISTER.pattern)   # a word that lists or reads: a bare `Path(x) / y` or a prefix strip does neither
ENV_ASSIGN = re.compile(r"^\s*(\w+)\s*=.*(?:\benviron\b|\bgetenv\b)")
ENV_WORD = re.compile(r"\benviron\b|\bgetenv\b|\bsys\.argv\b")
PY_COMPUTED = re.compile(r"""\bf['"]|os\.path\.join|\bjoinpath\b|\.format\(|['"]\s*%\s|['"]\s*\+|\+\s*['"]|\bPath\([^)]*\)\s*/""")


CD_LINE = re.compile(r"\b(?:cd|pushd)\s+\S")


def reads_unnamed(text, env_only=False):
    """-> the first CODE line of `text` that reads files by a name or pattern this scope rule cannot resolve (see above), else ''.
    Narrow on purpose (PR #106 round 4: 11 of 18 real kits were falsely refused when any computed path counted): `for f in *`
    counts after a `cd` / `pushd` (or when the line itself names /work), and a Python computed path counts only on a line that
    names /work -- the kit's own directory is the thing an unnamed read can hand over."""
    cd_seen, env_vars = False, set()
    for ln in _py_literals_substituted(code_lines(text)):
        m = ENV_ASSIGN.match(ln)
        if m:
            env_vars.add(m.group(1))
        if CD_LINE.search(ln):
            cd_seen = True
        if not env_only and FOR_STAR.search(ln) and (cd_seen or "/work" in ln):
            return ln.strip()
        if not env_only and "/work" in ln and PY_READER.search(ln) and PY_COMPUTED.search(ln):
            return ln.strip()
        # a directory taken from the environment is as unnamed as a computed one: it may be the kit's own
        for call in re.findall(r"\b(?:listdir|scandir|iterdir|glob|rglob|walk)\(([^)]*)\)?", ln):
            if ENV_WORD.search(call) or any(re.search(r"\b%s\b" % re.escape(v), call) for v in env_vars):
                return ln.strip()
    return ""


_SHIPPED_HASHES = {}


def shipped_identical(path):
    """a file byte-identical to a shipped tool of the same name (a kit-copied env_provenance.py / kit_contract.py): its
    `os.path.join` lines are the tool's own, not a kit loader.  The fallback never fires on such a copy (PR #106 round 4: it fired
    on 12 of 18 real generated kits and brought back the 12-16 false refusal)."""
    p = Path(path)
    if not _SHIPPED_HASHES:
        for name, paths in _index().items():
            for q in paths:
                try:
                    _SHIPPED_HASHES.setdefault(name, set()).add(hashlib.sha256(Path(q).read_bytes()).hexdigest())
                except OSError:
                    pass
        _SHIPPED_HASHES.setdefault("", set())
    try:
        return hashlib.sha256(p.read_bytes()).hexdigest() in _SHIPPED_HASHES.get(p.name, ())
    except OSError:
        return False


def _own_names(path, text):
    """code_names, but for an unchanged shipped tool only the tokens that look like a file (a `/` or a suffix): its docstring
    words (`NOTE`, `FAIL`) are prose, and naming them would put every marker file of the kit back in scope"""
    names = code_names(text)
    return {n for n in names if "/" in n or "." in n} if shipped_identical(path) else names


def unnamed_read_trigger(path, text):
    """the line that makes this REACHED file a loader of unnamed files, or ''.  Needs a /work or writer context (the kit's own
    scripts name /work; a stdlib helper that only joins paths does not) and a file that is not a shipped tool unchanged."""
    if shipped_identical(path):
        return ""
    env = reads_unnamed(text, env_only=True)        # a lister fed from the environment / argv is no stdlib helper: no /work gate
    if env:
        return env
    if "/work" not in text and not any(makes_code(path, ln) for ln in code_lines(text)):
        return ""
    return reads_unnamed(text)


def _admitted(rel, fn, named, globs):
    return rel in named or fn in named or any(fnmatch.fnmatchcase(rel, g) or fnmatch.fnmatchcase(fn, g) for g in globs)


def _text_files(kit, files, record, named, globs=()):
    """THE SCOPE RULE, rule 5 -- the generated-code tier.  -> [(rel, path, text)] of the kit's non-source text files
    that a REACHED CODE LINE NAMES (so a writer or `eval [read ...]` can turn their text into code) and that mention
    OT_S1.  A text file the kit's own code never names is documentation, not a template: it is not scanned, whatever
    token it carries (FOREIGNGUARD-SCOPE 12-16, the EVIDENCE_ONLY marker)."""
    kit, out = Path(kit), []
    for dp, dirs, fns in os.walk(kit):
        skip = SCAN_SKIP_DIRS | (RUN_SKIP_DIRS if Path(dp) == kit / "run" else set())
        dirs[:] = sorted(d for d in dirs if d not in skip)
        for fn in sorted(fns):
            p = Path(dp) / fn
            rel = p.relative_to(kit).as_posix()
            if rel in files or fn in TEXT_SKIP or p.suffix.lower() in TEXT_SKIP_SUFFIXES:
                continue
            if not _admitted(rel, fn, named, globs):
                continue                             # named or globbed by no reached code line: prose, a marker, a record
            try:
                if p.stat().st_size > 4_000_000:
                    continue
                data = p.read_bytes()
            except OSError:
                record.append("%s: could not be read, so it was NOT checked" % rel)
                continue
            if b"OT_S1" in data and b"\0" not in data:
                out.append((rel, p, data.decode(errors="replace")))
    return out


def scan(kit, sizes=None):
    """-> (refuse, record): kit flow code that reads OT_S1 in a line no shipped copy of that file carries.

    RESEAT-GUARD-BUG 12-15: this tool's guard was hand-copied (its [file exists stage1_fast.on] half dropped) into the
    channel_reseat_*.tcl fix steps.  Routing focus runs every kit with OT_S1 set, so each of those fixes returned on its
    first line and the run reported the UNCHANGED baseline as a fix result.  Any read of OT_S1 can be a skip, so every
    read must be accounted for; THE FOREIGN-GUARD RULE above says which findings refuse the launch and which are only
    recorded.  Scans the whole kit (sub-directories and KIT/run too, not ORFS output), every file the flow can execute,
    and the files outside the kit that its reachable code sources by absolute path.  A finding in a file nothing
    reaches (reachable()) is recorded, not refused: it cannot skip anything.

    What is in scope is THE SCOPE RULE above, not "every file that holds the token".  `sizes`, when a list is passed,
    is filled with one entry PER EXAMINED INPUT (file, scope, bytes, code_lines, ot_s1_reads): a scoped scan has to say
    how much it actually read, or it cannot be told from a scan that read nothing."""
    kit, refuse, record = Path(kit), [], []
    _index()                                             # the shipped sources ...
    if Path(__file__).name not in _SOURCES:              # ... must at least hold this file itself
        raise RuntimeError("no shipped tools tree beside %s: nothing to account OT_S1 reads against" % Path(__file__).resolve())
    files, unreadable = _kit_files(kit)
    record += ["%s: could not be read, so it was NOT checked" % u for u in unreadable]
    if not files:
        # THE VACUOUS-CHECK RULE.  Scoping that finds NOTHING cannot tell "no foreign guard in this kit" from "this kit
        # was never scanned", and launching on it would read an unexamined kit as a clean one.  Every kit the flow can
        # run carries at least config.mk, so zero sources means the kit or the scope rule is broken: refuse, loudly.
        refuse.append("%s: NO EXECUTABLE KIT SOURCE was found to scan (not even config.mk), so NOTHING was examined and "
                      "no OT_S1 read in this kit is accounted for" % kit)
        return refuse, record
    texts = {}
    for rel, p in files.items():
        try:
            data = p.read_bytes()
        except OSError:
            record.append("%s: could not be read, so it was NOT checked" % rel)
            continue
        texts[rel] = data.decode(errors="replace")
    live, outside = reachable(kit, files, texts)
    fallbacks = {}                                       # file -> the line that opened the unnamed-read fallback
    items = [(rel, files[rel], texts[rel], rel in live, "source") for rel in sorted(texts)]
    items += [(path, Path(path), text, True, "outside") for path, text in sorted(outside.items())]
    # a reached file that evals text it reads, or writes a code file, can run a guard kept in a TEXT file (a template):
    # then the text files that reached code NAMES are scanned as live code too (THE SCOPE RULE, rule 5).  Text files no
    # code line names are documentation and stay out: that is the whole difference from scanning the kit's prose.
    if any(makes_code(files[rel], ln) for rel in live if rel in texts for ln in code_lines(texts[rel])):
        named, globs = set(), set()
        for rel in live:
            if rel in texts:
                named |= _own_names(files[rel], texts[rel])
                if not shipped_identical(files[rel]):          # a shipped tool's regex literals are not kit globs
                    globs |= code_globs(texts[rel])
                trig = unnamed_read_trigger(files[rel], texts[rel])
                if trig:
                    globs.add("*")
                    fallbacks[rel] = trig
        for path, text in outside.items():
            named |= _own_names(path, text)
            if not shipped_identical(path):
                globs |= code_globs(text)
            trig = unnamed_read_trigger(path, text)
            if trig:
                globs.add("*")
                fallbacks[path] = trig
        record += ["%s: reads files it cannot name (%s), so EVERY text file of the kit was scanned" % (k, v[:100]) for k, v in sorted(fallbacks.items())]
        items += [(rel, path, text, True, "named-text") for rel, path, text in _text_files(kit, files, record, named, globs)]
    for rel, p, text, is_live, scope in items:
        if sizes is not None:
            # THE VACUOUS-CHECK RULE: per INPUT, not per run -- every input this scan read, and how much of it
            try:
                nbytes = p.stat().st_size
            except OSError:
                nbytes = len(text)
            sizes.append(dict(file=rel, scope=scope, live=bool(is_live), bytes=nbytes,
                              code_lines=len(code_lines(text)), ot_s1_reads=len(reads(text)), fallback=fallbacks.get(rel, "")))
        if "OT_S1" not in text or is_launcher(p, text):
            continue
        fn = p.name
        own = fn in HOOKS or fn == "pg_macro_reach.tcl"            # where this tool writes its own guard (a nested
        #                                                            copy of a kit carries it in the same files)
        hit = None
        if BEGIN in text and not own:
            hit = "%s: carries a copy of this tool's own %s block" % (rel, BEGIN)
        body = strip_guard(text) if own else text
        if hit is None and BEGIN in body:
            hit = "%s: a %s block without its %s line" % (rel, BEGIN, END)
        if hit is None and own and any(b not in own_blocks(fn) for b in GUARD_BLOCK.findall(text)):
            hit = "%s: a %s block this tool did not write" % (rel, BEGIN)
        soft = None
        if hit is None:
            is_copy, extra, shipped = unaccounted(fn, body)
            chained = extra_runs(fn, body) if is_copy and fn.endswith(".tcl") else []
            if extra:
                if not is_copy:
                    hit = "%s: %s" % (rel, extra[0])                  # not a copy of a shipped file: a hand-written script
                elif mandatory_steps(fn, body) or chained:
                    hit = "%s: %s (in a hook that carries %s)" % (
                        rel, extra[0], "a mandatory step" if mandatory_steps(fn, body) else "chained-in " + ", ".join(chained))
                else:
                    # an edited shipped hook.  A GUARD (a read that leaves the script) above code the shipped text does
                    # not have skips that code: refused.  A read that only sets a mode changes the hook's own work.
                    lines = body.splitlines()
                    guards = [i for i, ln in enumerate(lines) if ln.strip() in extra and _leaves(lines, i)]
                    added = _added_code(lines, guards, shipped)
                    if guards and added:
                        hit = "%s: %s (a guard above code no shipped copy has: %s)" % (rel, extra[0], added[0][:80])
                    else:
                        soft = "%s: %s" % (rel, extra[0])
            elif chained and not own and reads(body):
                # a shipped STAGE-2 gate (core_final_repair.tcl ...) skips itself in stage 1 by design; a fix chained into
                # it is skipped with it.  (A chained optional hook is kept instead -- apply does that.)
                hit = "%s: runs %s, which its own shipped stage-1 gate skips" % (rel, ", ".join(chained))
        if hit is not None:
            if is_live:
                refuse.append(hit)
            else:
                record.append(hit + " -- NOT REACHED from any config-named chain, so it cannot skip anything")
        elif soft is not None:
            record.append(soft)
    return refuse, record


def _added_code(lines, guards, shipped):
    """code lines (not comments, not the guards' own blocks) the closest shipped copy does not carry"""
    inside = set()
    for i in guards:
        depth = lines[i].count("{") - lines[i].count("}")
        inside.add(i)
        j = i + 1
        while depth > 0 and j < len(lines):
            inside.add(j)
            depth += lines[j].count("{") - lines[j].count("}")
            j += 1
    return [s for n, ln in enumerate(lines) if n not in inside
            for s in [ln.strip()] if s and not s.startswith("#") and s not in shipped and s not in ("}", "{")]


def foreign_guards(kit):
    """-> the findings that refuse the launch (scan()'s first tier)"""
    return scan(kit)[0]


SOURCED = re.compile(r"[\w.-]+\.tcl")
_SHIPPED_RUNS = {}


def runs(text):
    """the .tcl files a Tcl text sources (names on non-comment lines that `source`)"""
    out = set()
    for ln in text.splitlines():
        s = ln.strip()
        if s and not s.startswith("#") and re.search(r"\bsource\b", s):
            out.update(SOURCED.findall(s))
    return out


def extra_runs(name, text):
    """-> files a kit copy of an optional hook runs that NO shipped copy of it runs: work another tool chained in.

    A tool that does not know the STAGE1-MANDATORY protocol (or predates it) can still chain a fix step into a hook by a
    `source` line; the guard at the top of the hook would skip that step too.  Such a hook is kept, as if marked."""
    if name not in _SHIPPED_RUNS:
        shipped_lines(name)                              # builds the name index
        shipped = set()
        for p in _SOURCES.get(name, ()):
            try:
                shipped |= runs(Path(p).read_text(errors="replace"))
            except OSError:
                pass
        _SHIPPED_RUNS[name] = shipped
    return sorted(runs(strip_guard(text)) - _SHIPPED_RUNS[name] - {name})


def sources(text, name):
    """does this Tcl text run `name` (named on a line that is not a full-line comment)?"""
    pat = re.compile(r"(?<![\w.])%s(?![\w])" % re.escape(name))
    return any(pat.search(ln) for ln in text.splitlines() if not ln.lstrip().startswith("#"))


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


def keep_affinity(kit):
    """leaf_affinity stays in stage 1 only when asked for by name, or when rck_am_cohort.tcl (which errors without it) is on"""
    return bool(re.search(r"(?m)^(?:override\s+)?export\s+(OT_LEAF_AFFINITY|OT_S81_RCK_AM_COHORT)\s*[:?]?=\s*1\s*$", (Path(kit) / "config.mk").read_text()))


def early_record(kit):
    """does the runner beside the kit write the stage-1 record before the abstract steps (gen_phys since 12-07)?"""
    for c in (Path(kit).parent / "run_kit_stage1.sh", Path(kit).parent / "run_kit.sh"):
        if c.is_file() and "stage1.early" in c.read_text():
            return True
    return False


def _balance_restores(kit, texts, marks):
    """Validate every stale balance guard before changing the first hook."""
    restore = {}
    for name, text in texts.items():
        if HOOKS[name][2] != "balance" or (BEGIN not in text and END not in text):
            continue
        blocks = GUARD_BLOCK.findall(text)
        # Mandatory adapters may prepend a marker. Their existing unguard path
        # handles that case after this same exact guard check.
        if (len(blocks) != 1 or blocks[0] not in own_blocks(name)
                or text.count(BEGIN) != 1 or text.count(END) != 1
                or (name not in marks and not text.startswith(blocks[0]))
                or not strip_guard(text).strip() or (kit / name).read_bytes() != text.encode()):
            raise SystemExit(f"STAGE1-FAST REFUSED: cannot verify prior balance guard in {name}")
        if name not in marks:
            restore[name] = text[len(blocks[0]):]
    return restore


def apply(kit, balance="auto", dry=False):
    kit = Path(kit).resolve()
    if not (kit / "config.mk").is_file():
        raise SystemExit("STAGE1-FAST REFUSED: %s has no config.mk" % kit)
    stage = (kit / "stage").read_text().split()[:1] if (kit / "stage").is_file() else []
    if (os.environ.get("OT_STAGE") or (stage[0] if stage else "1")) in ("2", "3"):
        # a stage-2/3 run sets no OT_S1, so no guard of this profile can fire in it and nothing is scanned
        return dict(kit=str(kit), step=current_step(kit), applied=[], kept=[], foreign_guards=[], note="stage 2/3 kit: unchanged")
    done, keep, applied, kept = done_stages(kit), keep_balance(kit, balance), [], []
    texts = {n: (kit / n).read_text() for n in HOOKS if (kit / n).is_file()}
    # a mandatory step chained into an optional hook keeps the WHOLE file: the guard sits above it (SIGN-S81 12-07: the
    # column pre-GRT FF hold hook lives at the end of tapbal_grt.tcl, so a column never loses that pass).  Read BEFORE
    # every short-circuit below: a tool may chain the step in after an earlier apply guarded the file (the launcher
    # applies at every launch, and a kit is patched or cp -al copied between launches), and that guard then has to come
    # back out whatever this run would have done with the file.
    marks = {}
    for name, text in texts.items():
        m = mandatory_steps(name, text)
        if not m:
            chained = extra_runs(name, text)
            m = ["runs %s, which no shipped copy of it runs (chained in)" % ", ".join(chained)] if chained else []
        if name == "tapbal_grt.tcl" and not m and is_column(kit):
            m = ["column pre-GRT FF hold hook (SIGN-S81)"]
        if m:
            marks[name] = m
    grew = True
    while grew:        # ... and so does every optional hook that RUNS a kept one: its guard would stop that run too
        grew = False
        for name, text in texts.items():
            calls = sorted(k for k in marks if k != name and sources(strip_guard(text), k))
            if name not in marks and calls:
                marks[name] = ["runs %s, which carries a mandatory step" % ", ".join(calls)]
                grew = True

    restore = _balance_restores(kit, texts, marks) if balance == "keep" else {}

    def unguard(f, text, m, where):
        """take this tool's guard out of a kept file; say so only when it really came out"""
        if BEGIN not in text:
            return
        new = strip_guard(text)
        if BEGIN in new:                           # BEGIN without END: nothing can be cut safely (a foreign-guard finding)
            m.append("its guard has no END line and could NOT be removed")
            return
        if not dry:
            rewrite(f, new)
        m.append(("stale guard %s it removed" if not dry else "stale guard %s it, removed on apply") % where)

    for name, (until, stub, group) in HOOKS.items():
        if name not in texts:
            continue
        f, text = kit / name, texts[name]
        if name in marks:
            m = list(marks[name])
            unguard(f, text, m, "above")
            kept.append("%s: %s" % (name, "; ".join(m)))
            continue
        if name in restore:
            if not dry:
                rewrite(f, restore[name])
            continue
        if until in done or (group == "balance" and keep) or (group == "affinity" and keep_affinity(kit)) or BEGIN in text:
            continue      # nothing to ADD (the stage is past, the pass is kept, or the guard is already there)
        if not dry:
            rewrite(f, guard(name, stub, group) + text)
        applied.append(name)
    f = kit / "pg_macro_reach.tcl"
    if "place" not in done and f.is_file():
        text = f.read_text()
        marks_pg = mandatory_steps("pg_macro_reach.tcl", text)
        if re.search(r"(?m)^[ \t]*export[ \t]+OT_GUNIT_BF_PG[ \t]*:?=[ \t]*1[ \t]*(?:#.*)?$",
                     (kit / "config.mk").read_text()):
            marks_pg.append("OT_GUNIT_BF_PG")
        if marks_pg:
            unguard(f, text, marks_pg, "in")      # as in the loop above: the guard inside the proc comes back out
            kept.append("pg_macro_reach.tcl: %s" % "; ".join(marks_pg))
        m = None if marks_pg else re.search(r"(?m)^proc ot_pg_macro_reach \{.*\} \{\n", text)
        if m and BEGIN not in text:
            ins = PG_BLOCK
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
    scanned = []
    try:
        foreign, edited = scan(kit, scanned)   # also names a kept hook whose guard could not be removed (BEGIN without END)
    except Exception as e:                 # the guards above are written either way; say the check did not run
        foreign, edited = [], ["CHECK DID NOT RUN (%s: %s)" % (type(e).__name__, e)]
    if applied and not dry:
        write_new(kit / FLAG, "stage1_fast.py %s\n" % time.strftime("%Y-%m-%dT%H:%M:%S%z"))
    if (applied or kept or restore or foreign or edited) and not dry:
        # the receipt answers "which steps of this kit did not run?" from the kit itself: a stage-1 result that was
        # read as a fix result is checked against it without re-reading the flow logs
        advise(kit, (["STAGE1-FAST (balance %s): %s" % ("kept" if keep else "skipped", ", ".join(applied))] if applied else [])
               + ["STAGE1-FAST restored balance hook %s" % n for n in restore]
               + ["STAGE1-FAST NOT skipped, a mandatory step is chained into it: %s" % k for k in kept]
               + [FOREIGN_LINE % g for g in foreign] + [EDITED_LINE % g for g in edited])
        append_record(kit, dict(at=time.strftime("%Y-%m-%dT%H:%M:%S%z"), kit=str(kit), step=current_step(kit),
                                balance="kept" if keep else "skipped", guarded=applied, kept=kept, restored_balance=list(restore),
                                foreign_guards=foreign, edited_hooks=edited,      # kit: a record a cp -al copy inherited names its source
                                scanned=scanned))                                 # per-input sizes (THE VACUOUS-CHECK RULE)
    return dict(kit=str(kit), step=current_step(kit), done=sorted(done), balance="kept" if keep else "skipped",
                applied=applied, kept=kept, restored_balance=list(restore), foreign_guards=foreign, edited_hooks=edited)


FOREIGN_LINE = ("STAGE1-FAST FOREIGN GUARD (kit code reads OT_S1 in a line no shipped source carries: it can skip a step in "
                "stage 1, and the launcher refuses the kit): %s")
EDITED_LINE = ("STAGE1-FAST EDITED HOOK (a shipped hook reads OT_S1 in a line its shipped source does not; only its own shipped "
               "work can change, so the kit is launched): %s")


def advise(kit, lines):
    """append lines to KIT/STAGE1_ADVISORY.log -- in place, NOT through a temp file: the flow of a running container
    appends its own STAGE1-PROFILE lines (tee -a) and `host --apply` runs beside it.  Never raises."""
    if not lines:
        return True
    try:
        with open(Path(kit) / "STAGE1_ADVISORY.log", "a", errors="replace") as fh:
            fh.write("".join(ln + "\n" for ln in lines))
        return True
    except OSError as e:
        print("STAGE1-FAST advisory log NOT written (%s): %s" % (kit, e), file=sys.stderr)
        return False


def append_record(kit, rec):
    """append one JSON line to KIT/stage1_fast.jsonl through a new inode (a cp -al source keeps its own receipt).
    Never raises: an unwritable kit, a full disk or an old receipt that is not UTF-8 costs the record, never the
    decision the record describes.  -> True when written."""
    p = Path(kit) / RECEIPT
    tmp = p.with_name(p.name + ".s1tmp%d" % os.getpid())
    try:
        old = p.read_bytes() if p.is_file() else b""
        if old and not old.endswith(b"\n"):
            old += b"\n"
        tmp.write_bytes(old + (json.dumps(rec) + "\n").encode())
        os.replace(tmp, p)
        return True
    except (OSError, ValueError) as e:
        try:
            tmp.unlink()
        except OSError:
            pass
        print("STAGE1-FAST receipt NOT written (%s): %s" % (p, e), file=sys.stderr)
        return False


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
             'if [ -n "$O6" ] && AE_CUTS_ODB=$O6 AE_CUTS_OUT=/work/abstract_exact_cuts.json openroad -python -no_init -exit /work/abstract_exact.py > /work/abstract_exact_cuts.log 2>&1; '
             'then AC="--cuts /work/abstract_exact_cuts.json"; else echo "ABSTRACT_EXACT cut export failed: the views get no cut OBS (/work/abstract_exact_cuts.log)"; fi; '
             'for L in /work/run/results/asap7/*/base/*.lef; do printf "read_db %s\\nwrite_abstract_lef -bloat_factor 0 %s\\n" $O6 /work/abstract_exact_b0.lef > /work/abstract_exact.tcl; '
             'openroad -no_init -exit /work/abstract_exact.tcl > /work/abstract_exact.log 2>&1 && { [ -f $L.blanket ] || cp $L $L.blanket; } && '
             '{ python3 -I /work/abstract_exact.py form --base $L.blanket --detail /work/abstract_exact_b0.lef --out $L --receipt /work/abstract_exact_receipt.json $AC >> /work/abstract_exact.log 2>&1; ar=$?; '
             '[ $ar != 2 ] || cp $L.blanket $L; echo "ABSTRACT_EXACT rc $ar $L"; rm -f /work/abstract_exact_b0.lef; }; done')
    return subprocess.call(["docker", "run", "--rm", "-u", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/work" % kit, image, "bash", "-c", inner])


def check(kit, sizes=None):
    """-> (refuse, record) of a kit's scan, recorded in its receipt and advisory log when there are any.
    The decision is the scan's: a record that cannot be written never turns a refusal into a launch.
    `sizes`, when a list is passed, is filled with scan()'s per-input inventory and goes into the receipt."""
    kit = Path(kit).resolve()
    refuse, record = scan(kit, sizes)
    if refuse or record:
        try:
            advise(kit, [FOREIGN_LINE % g for g in refuse] + [EDITED_LINE % g for g in record])
            append_record(kit, dict(at=time.strftime("%Y-%m-%dT%H:%M:%S%z"), kit=str(kit), step=current_step(kit),
                                    check="refused" if refuse else "launched", foreign_guards=refuse, edited_hooks=record,
                                    scanned=sizes if sizes is not None else []))
        except Exception as e:                     # the record is best effort; the decision above stands
            print("STAGE1-FAST check record NOT written (%s): %s" % (kit, e), file=sys.stderr)
    return refuse, record


# THE LAUNCH REFUSAL, for a launcher that runs a stage-1 build (gen_phys RUN_KIT carries the same lines for the kits it
# writes; stage1_resume.plan uses this one).  rc 3 = findings: the kit is NOT launched, because the run would report an
# unchanged baseline as the result of a step that never ran.  OT_S1_FOREIGN_OK=1 launches anyway, on the record.
# Any other rc (no python, a check that crashed: CHECK_ERROR) launches as before -- the check must never be the thing that
# stops a kit -- but the advisory log then says the check did NOT run, so the result is not read as checked.
CHECK_ERROR = 4
LAUNCH_CHECK = ('python3 -I {s1f} check {kit}; S1C=$?; if [ $S1C = 3 ]; then if [ "${{OT_S1_FOREIGN_OK:-0}}" = 1 ]; then '
                'echo "STAGE1-FAST FOREIGN GUARD launched anyway (OT_S1_FOREIGN_OK=1)" | tee -a {kit}/STAGE1_ADVISORY.log; else '
                'echo "FAIL_PREFLOOR STAGE1-FOREIGN-GUARD: kit code reads OT_S1 in a line no shipped source carries, so a step can '
                'skip itself and the run would report the unchanged baseline as its result (stage1_fast.jsonl names the lines; '
                'OT_S1_FOREIGN_OK=1 launches anyway)" | tee -a {kit}/FAIL_PREFLOOR; exit 10; fi; elif [ $S1C != 0 ]; then '
                'echo "STAGE1-FAST CHECK DID NOT RUN (rc $S1C): foreign guards were NOT checked for this launch" '
                '| tee -a {kit}/STAGE1_ADVISORY.log; fi')
# the same, for a launcher whose stage1_fast.py path may not exist (gen_phys RUN_KIT points at rt/current)
LAUNCH_CHECK_IF_PRESENT = ('if [ -f {s1f} ]; then ' + LAUNCH_CHECK + '; else echo "STAGE1-FAST CHECK DID NOT RUN ({s1f} '
                           'missing): foreign guards were NOT checked for this launch" | tee -a {kit}/STAGE1_ADVISORY.log; fi')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check").add_argument("kit")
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
    elif args.cmd == "check":
        sizes = []
        try:
            refuse, record = check(args.kit, sizes)
        except Exception as e:                     # the scan itself failed: say so loudly, and let the launcher record it
            print("STAGE1-FAST CHECK DID NOT RUN (%s: %s): foreign guards were NOT checked" % (type(e).__name__, e))
            return CHECK_ERROR
        # THE VACUOUS-CHECK RULE: say what was examined, per input, so a scan that read nothing cannot pass for a clean one
        for s in sizes:
            print("STAGE1-FAST SCANNED %s scope=%s live=%d bytes=%d code_lines=%d ot_s1_reads=%d"
                  % (s["file"], s["scope"], s["live"], s["bytes"], s["code_lines"], s["ot_s1_reads"]))
        print("STAGE1-FAST SCANNED %d input(s), %d code line(s), %d byte(s)"
              % (len(sizes), sum(s["code_lines"] for s in sizes), sum(s["bytes"] for s in sizes)))
        for g in refuse:
            print("STAGE1-FAST FOREIGN GUARD %s" % g)
        for g in record:
            print("STAGE1-FAST EDITED HOOK %s" % g)
        return 3 if refuse else 0
    elif args.cmd == "abstract":
        return abstract(args.kit, args.image)
    elif args.cmd == "apply":
        r = apply(args.kit, args.balance, args.dry_run)
        print("STAGE1-FAST " + json.dumps(r))
        for g in r.get("foreign_guards") or ():
            print("STAGE1-FAST FOREIGN GUARD %s" % g)
        return 3 if r.get("foreign_guards") else 0      # the launcher refuses through `check` (LAUNCH_CHECK), not this rc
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
