#!/usr/bin/env python3
"""OWNER 12-08 (OWNER-RULES-1206.md): 13-layer stack (stack13), M10 / M11 at 124 nm, M12 / M13 die PG / clock / reset.  Admission of a
new or restarted block build, by the kit's MAX_ROUTING_LAYER (ot-run and the autopilot):
  M9 or lower                            admitted
  M10 or above on any other tech         refused (80 nm M10 / M11, stack14: can never sign off)
  M10 / M11 on stack13                   only for a unit listed in ~/coord/lanes/M10-M11-EXCEPTIONS.tsv (M9 fix tried and failed)
  M12 or above on stack13                refused (die layers)
  a stack13 kit marked as a measurement  admitted: a LAYER_PROBE file in the kit, or OT_LAYER_PROBE=1
Running jobs are untouched; record, sign-off and die-level steps are not builds."""
import glob
import os
import re
import shlex
import subprocess

LAYER = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?MAX_ROUTING_LAYER\s*[:?]?=\s*M(\d+)\s*$", re.M)
TECH = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?TECH_LEF\s*[:?]?=\s*(\S+)\s*$", re.M)
BUILD = re.compile(r"run_kit\.sh|stage1_fast|stage1_resume|autobf|run_route|\bmake\b")
NOT_BUILD = re.compile(r"signoff|stage1_bf|backfill|short_scan|pg_connectivity|export|merged_gds|\.lyrdb")
EXCEPTIONS = os.path.expanduser("~/coord/lanes/M10-M11-EXCEPTIONS.tsv")
FREE_TOP, EXCEPTION_TOP, PROBE_FILE = 9, 11, "LAYER_PROBE"


def top_layer(text):
    """the last MAX_ROUTING_LAYER assignment of a config.mk, as a number (0 = none)"""
    found = LAYER.findall(text or "")
    return int(found[-1]) if found else 0


def is_stack13(text):
    found = TECH.findall(text or "")
    return bool(found) and os.path.basename(found[-1]) == "stack13.lef"


def exceptions(path=None):
    """unit names allowed on M10 / M11; an unreadable list allows none"""
    try:
        with open(path or EXCEPTIONS) as f:
            rows = [ln.rstrip("\n").split("\t") for ln in f if ln.strip() and not ln.startswith("#")]
    except OSError:
        return set()
    return {r[1] for r in rows if len(r) > 1 and r[1] != "unit"}


def is_build(cmd):
    s = " ".join(cmd)
    return bool(BUILD.search(s)) and not NOT_BUILD.search(s)


def kit_dirs(d, cmd):
    """directories whose config.mk can be this job's: --dir and every absolute path the command names"""
    out = [d] if d else []
    for tok in " ".join(cmd).split():
        tok = tok.strip("'\";()")
        if tok.startswith("/"):
            out.append(tok if not os.path.splitext(tok)[1] else os.path.dirname(tok))
    return list(dict.fromkeys(out))[:8]


def read_config(path, hosts, run=subprocess.run):
    """(config.mk text, probe-marked) of the kit at path: here, else on the first named build host that has it"""
    pats = [os.path.join(path, "config.mk"), os.path.join(path, "gen", "*", "config.mk")]
    for p in pats:
        for f in sorted(glob.glob(p)):
            try:
                with open(f, errors="replace") as fh:
                    return fh.read(), os.path.exists(os.path.join(os.path.dirname(f), PROBE_FILE))
            except OSError:
                pass
    for h in (hosts or [])[:2]:
        if h == "localhost":
            continue
        q = shlex.quote(path)
        try:
            r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", h,
                     "cat %s/config.mk %s/gen/*/config.mk 2>/dev/null; ls %s/%s %s/gen/*/%s >/dev/null 2>&1 && echo '#OT_PROBE'; true"
                     % (q, q, q, PROBE_FILE, q, PROBE_FILE)], capture_output=True, text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            continue
        if r.stdout:
            return r.stdout, "#OT_PROBE" in r.stdout
    return "", False


def judge(text, path, allowed, probe=False):
    """-> why a kit with this config is not admitted, or ''"""
    n = top_layer(text)
    if n <= FREE_TOP:
        return ""
    if not is_stack13(text):
        why = "MAX_ROUTING_LAYER = M%d on a tech that is not stack13 (80 nm M10/M11 or stack14): it can never sign off" % n
    elif probe:
        return ""
    elif n > EXCEPTION_TOP:
        why = "MAX_ROUTING_LAYER = M%d: M12 and M13 are die PG / clock / reset" % n
    elif not allowed & set(path.rstrip("/").split("/")):
        why = "M%d on stack13 needs the unit in lanes/M10-M11-EXCEPTIONS.tsv (M9 fix tried and failed); a measurement run: LAYER_PROBE" % n
    else:
        return ""
    return "HELD (OWNER 12-08): %s [%s]" % (why, path)


DIE_LANES = re.compile(r"/claude/DIE-[A-Z0-9-]+(/|$)")       # DIE-QC, DIE-ASSEMBLY, DIE-S81-KV, DIE-S1-...


def die_chain(d, cmd):
    """die-level work (signals to M11, die clock / reset / power on M12-M13 by owner rule) is not a block build"""
    return any(DIE_LANES.search(k) for k in kit_dirs(d, cmd))


def refusal(d, cmd, hosts=(), die=False, run=subprocess.run, env=None):
    """-> why this job is not admitted, or ''"""
    if die or die_chain(d, cmd) or not is_build(cmd):
        return ""
    env = os.environ if env is None else env
    allowed = exceptions()
    for k in kit_dirs(d, cmd):
        text, marked = read_config(k, hosts, run)
        why = judge(text, k, allowed, marked or env.get("OT_LAYER_PROBE") == "1")
        if why:
            return why
    return ""
