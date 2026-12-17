#!/usr/bin/env python3
"""OWNER 12-08 (OWNER-RULES-1206.md): 13-layer stack (stack13), M10 / M11 at 124 nm, M12 / M13 die PG / clock / reset.  Admission of a
new or restarted block build, by the kit's MAX_ROUTING_LAYER (ot-run and the autopilot):
  M9 or lower                            admitted
  M10 or above on any other tech         refused (80 nm M10 / M11, stack14: can never sign off)
  M10 / M11 on stack13                   only for a unit listed in ~/coord/lanes/M10-M11-EXCEPTIONS.tsv (M9 fix tried and failed)
  M12 or above on stack13                refused (die layers)
  a stack13 kit marked as a measurement  admitted: a LAYER_PROBE file in the kit, or OT_LAYER_PROBE=1
LAYER-DEFAULT 12-17 (OWNER: the default routing stack is M1-M9, M1-M8 is never attempted): a ROUTING build (goal grt / route / finish, stage1_resume,
stage1_fast, run_route) of a kit whose effective signal ceiling -- the lower of config.mk MAX_ROUTING_LAYER and OT_CONS_SIGNAL_MAX -- is below M9 is
refused unless a low-stack reason is on record: the kit's stack_ceiling.json low_stack_reason, or OT_ALLOW_LOW_STACK=1 + OT_ALLOW_LOW_STACK_REASON in
the launching environment.  The kit's own config.mk is judged, with or without a receipt: every route job of every path (autopilot submit, private chain,
stage1_resume, a lane's own command) passes ot-run admission.  Place / geom / cts builds are not held (a kit may be converted before it routes).
A LAYER_PROBE at the kit root OR under any gen/<run>/ of it marks the kit; neither place depends on the other, so a kit
with no gen/ level is marked by the root file alone.  Every stack13 hold names the paths it looked at and the host it
looked on, so a kit the lane believes is marked is never held without saying why.
Running jobs are untouched; record, sign-off and die-level steps are not builds."""
import glob
import json
import os
import re
import shlex
import subprocess

LAYER = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?MAX_ROUTING_LAYER\s*[:?]?=\s*M(\d+)\s*$", re.M)
TECH = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?TECH_LEF\s*[:?]?=\s*(\S+)\s*$", re.M)
BUILD = re.compile(r"run_kit\.sh|stage1_fast|stage1_resume|autobf|run_route|\bmake\b")
NOT_BUILD = re.compile(r"signoff|stage1_bf|backfill|short_scan|pg_connectivity|export|merged_gds|\.lyrdb")
CONS_SIGNAL = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?OT_CONS_SIGNAL_MAX\s*[:?]?=\s*M(\d+)\s*$", re.M)
ROUTE_GOALS = {"grt", "route", "finish"}
ROUTE_STEPS = re.compile(r"stage1_fast|stage1_resume|run_route")
LOW_STACK_RECEIPT = "stack_ceiling.json"
EXCEPTIONS = os.path.expanduser("~/coord/lanes/M10-M11-EXCEPTIONS.tsv")
FREE_TOP, EXCEPTION_TOP, PROBE_FILE = 9, 11, "LAYER_PROBE"
# where a kit may carry its measurement marker, relative to the kit dir: the kit root, or any gen/<run>/ under it.
# Both places count on their own -- a kit with no gen/ level at all is still marked by the root file.
PROBE_RELS = (PROBE_FILE, "gen/*/" + PROBE_FILE)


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


def probe_pats(path):
    """the marker paths of a kit, as glob patterns, in the order they are tried"""
    return [os.path.join(path, rel) for rel in PROBE_RELS]


def probe_marked(path):
    """True when a LAYER_PROBE marker exists at ANY of probe_pats: the kit root, or any gen/<run>/ under it.

    Each candidate is tested on its own, for the reason recorded in PATHPICK 2026-10-18 / ROOT-2130: one `ls A B` over
    both exits non-zero when EITHER is missing, and an unmatched `gen/*/` glob is handed to `ls` as a literal, so a
    single test over both answers "marked" only for the kit shape that carries the file in both places."""
    # the kit path is escaped so only the gen/*/ wildcard globs: a kit dir with * ? [ in its name never matches a sibling
    return any(os.path.exists(f) for rel in PROBE_RELS for f in glob.glob(os.path.join(glob.escape(path), rel)))


def probe_sh(path):
    """the same check as a remote shell command: `#OT_PROBE` on stdout when any marker exists, nothing when none does.
    The glob stays outside the quotes so the remote shell expands it; an unexpanded pattern fails `-e` and is not a
    marker, which is why the candidates are tested one at a time and not passed to a single `ls` (ROOT-2130).
    The sentinel starts with a newline: it follows `cat config.mk` on one stream, and a config.mk with no final newline
    would otherwise glue it onto its last line, where probe_in (one whole line) would not see it."""
    q = shlex.quote(path)
    return ("for p in %s; do [ -e \"$p\" ] && { printf '\\n#OT_PROBE\\n'; break; }; done"
            % " ".join("%s/%s" % (q, rel) for rel in PROBE_RELS))


def probe_in(out):
    """the marker sentinel on its own line of the remote output -- never a config.mk comment that quotes it"""
    return any(ln.strip() == "#OT_PROBE" for ln in (out or "").split("\n"))


def read_config(path, hosts, run=subprocess.run):
    """(config.mk text, probe-marked, where it was read) of the kit at path: here, else on the first named build host
    that has it.  `where` is "" when nothing was found, "local" here, or the host the config came from -- the host whose
    marker check applies, so a hold can say where it looked."""
    pats = [os.path.join(path, "config.mk"), os.path.join(path, "gen", "*", "config.mk")]
    for p in pats:
        for f in sorted(glob.glob(p)):
            try:
                with open(f, errors="replace") as fh:
                    text = fh.read()
            except OSError:
                continue
            return text, probe_marked(path), "local"
    for h in (hosts or [])[:2]:
        if h == "localhost":
            continue
        q = shlex.quote(path)
        try:
            r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", h,
                     "cat %s/config.mk %s/gen/*/config.mk 2>/dev/null; %s; true" % (q, q, probe_sh(path))],
                    capture_output=True, text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            continue
        if r.stdout:
            return r.stdout, probe_in(r.stdout), h
    return "", False, ""


def probe_why_not(path, where="", env=None):
    """what the probe check actually looked at, for a hold line.  A kit the lane believes is marked must never be held
    without saying where the marker was looked for and on which host, or the hold reads as a mystery (12-15: the
    marker path had been dead for a week behind a working OT_LAYER_PROBE=1)."""
    env = os.environ if env is None else env
    got = env.get("OT_LAYER_PROBE")
    return "no %s at %s%s, OT_LAYER_PROBE=%s" % (PROBE_FILE, " or ".join(probe_pats(path)),
                                                 " (checked %s)" % where if where else "", got if got else "unset")


def judge(text, path, allowed, probe=False, where="", env=None):
    """-> why a kit with this config is not admitted, or ''"""
    n = top_layer(text)
    if n <= FREE_TOP:
        return ""
    if not is_stack13(text):
        # the probe mark does not apply: no amount of measurement makes this tech sign off
        why = "MAX_ROUTING_LAYER = M%d on a tech that is not stack13 (80 nm M10/M11 or stack14): it can never sign off" % n
    elif probe:
        return ""
    elif n > EXCEPTION_TOP:
        why = "MAX_ROUTING_LAYER = M%d: M12 and M13 are die PG / clock / reset; %s" % (n, probe_why_not(path, where, env))
    elif not allowed & set(path.rstrip("/").split("/")):
        why = ("M%d on stack13 needs the unit in lanes/M10-M11-EXCEPTIONS.tsv (M9 fix tried and failed); a measurement "
               "run: %s" % (n, probe_why_not(path, where, env)))
    else:
        return ""
    return "HELD (OWNER 12-08): %s [%s]" % (why, path)


def is_route(cmd):
    """a build command that routes: run_kit.sh with goal grt / route / finish, or a route step (stage1_resume, stage1_fast, run_route)"""
    if not is_build(cmd):
        return False
    toks = {t.strip("'\";()") for t in " ".join(cmd).split()}
    return bool(toks & ROUTE_GOALS) or bool(ROUTE_STEPS.search(" ".join(cmd)))


def effective_ceiling(text):
    """-> (effective, MAX_ROUTING_LAYER, OT_CONS_SIGNAL_MAX) as numbers, the lower of the two set ones as effective (0 = none set)"""
    mx = top_layer(text)
    cs = CONS_SIGNAL.findall(text or "")
    cs = int(cs[-1]) if cs else 0
    return min((x for x in (mx, cs) if x), default=0), mx, cs


def low_stack_reason(path, where="", env=None, run=subprocess.run):
    """the recorded reason a kit may route below M9: OT_ALLOW_LOW_STACK=1 + a non-blank OT_ALLOW_LOW_STACK_REASON in the launching environment, else the
    kit's stack_ceiling.json low_stack_reason (read where the config was read: here, else over ssh on that host).  '' = none"""
    env = os.environ if env is None else env
    if str(env.get("OT_ALLOW_LOW_STACK", "")).strip() == "1" and str(env.get("OT_ALLOW_LOW_STACK_REASON", "")).strip():
        return str(env.get("OT_ALLOW_LOW_STACK_REASON")).strip()
    text = ""
    if where == "local":
        for f in [os.path.join(path, LOW_STACK_RECEIPT)] + sorted(glob.glob(os.path.join(glob.escape(path), "gen", "*", LOW_STACK_RECEIPT))):
            try:
                with open(f, errors="replace") as fh:
                    text = fh.read()
                break
            except OSError:
                continue
    elif where:
        try:
            r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", where,
                     "cat %s/%s 2>/dev/null; true" % (shlex.quote(path), LOW_STACK_RECEIPT)], capture_output=True, text=True, timeout=20)
            text = r.stdout
        except (OSError, subprocess.SubprocessError):
            return ""
    try:
        return str(json.loads(text).get("low_stack_reason") or "").strip() if text.strip() else ""
    except (ValueError, AttributeError):
        return ""


def judge_low(text, path, where="", env=None, run=subprocess.run):
    """-> why a ROUTING build of this kit is not admitted for its effective signal ceiling, or ''"""
    eff, mx, cs = effective_ceiling(text)
    if not eff or eff >= FREE_TOP:
        return ""
    if low_stack_reason(path, where, env, run):
        return ""
    return ("HELD (LAYER-DEFAULT 12-17): the kit would route with effective signal ceiling M%d (config.mk MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s), below the "
            "default routing stack M1-M9; M1-M8 is never attempted unless a reason is on record (stack_ceiling.json low_stack_reason, or OT_ALLOW_LOW_STACK=1 with "
            "OT_ALLOW_LOW_STACK_REASON=<reason>); a cons kit that asked M9 is converted by m9apply.py first [%s]"
            % (eff, "M%d" % mx if mx else "unset", "M%d" % cs if cs else "unset", path))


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
        text, marked, where = read_config(k, hosts, run)
        why = judge(text, k, allowed, marked or env.get("OT_LAYER_PROBE") == "1", where, env)
        if why:
            return why
        if text and is_route(cmd):
            why = judge_low(text, k, where, env, run)
            if why:
                return why
    return ""
