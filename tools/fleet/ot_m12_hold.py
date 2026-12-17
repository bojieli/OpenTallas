#!/usr/bin/env python3
"""OWNER 12-08 (OWNER-RULES-1206.md): 13-layer stack (stack13), M10 / M11 at 124 nm, M12 / M13 die PG / clock / reset.  Admission of a
new or restarted block build, by the kit's MAX_ROUTING_LAYER (ot-run and the autopilot):
  M9 or lower                            admitted
  M10 or above on any other tech         refused (80 nm M10 / M11, stack14: can never sign off)
  M10 / M11 on stack13                   only for a unit listed in ~/coord/lanes/M10-M11-EXCEPTIONS.tsv (M9 fix tried and failed)
  M12 or above on stack13                refused (die layers)
  a stack13 kit marked as a measurement  admitted: a LAYER_PROBE file in the kit, or OT_LAYER_PROBE=1
LAYER-DEFAULT 12-17 (OWNER: the default routing stack is M1-M9, M1-M8 is never attempted): a ROUTING build of a kit whose effective signal ceiling -- the lower of
config.mk MAX_ROUTING_LAYER (unset = the platform default M7) and OT_CONS_SIGNAL_MAX -- is below M9 is refused unless a low-stack reason is on record: the kit's
stack_ceiling.json low_stack_reason, or OT_ALLOW_LOW_STACK=1 + OT_ALLOW_LOW_STACK_REASON in the launching environment.  A routing build is a run_kit*.sh whose goal is
anything but synth / floorplan / place / geom / cts (NO goal = run_kit.sh's own default, route; case-insensitive; GOAL= / --goal= forms count), or a stage1_resume /
stage1_fast / run_route step.  The kit's own config.mk is judged, with or without a receipt; a kit that cannot be read (no config.mk here or on any named host)
is refused (HOLD-UNREADABLE).  There is no exemption: not a DIE-* lane path, not OT_HEAVY_PRIO.  Every route job of every path (autopilot submit, private chain,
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
    for h in (hosts or []):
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


RUNNER = re.compile(r"^run_kit\w*\.sh$")
ROUTE_STEP_TOOL = re.compile(r"^(?:stage1_(?:fast|resume)\w*\.py|run_route\w*\.(?:sh|py))$")
OPT_RUNNER = re.compile(r"^--?[\w-]*runner[\w-]*$", re.I)            # `--runner PATH`: an option that names a runner for another tool
# COORD ruling 12-17 (R79 S1): stage-2 ECO / sign-off repair of an ALREADY-ROUTED counted kit repairs a counted record on the kit's own stack and is not a fresh M8
# route: it is admitted by the low-stack hold.  EXPLICIT allow-list, derived from the sweep of the entry points that repair a routed database; nothing else is exempt.
#   entry tools (exact script basenames, run as a script: not `--runner X`, not `X.bak`, not `my_X`):
ECO_ENTRY_TOOLS = frozenset({"eco_loop.py", "hold_eco_internal_run.py", "capskew_eco_run.py", "eco2.py", "eco2_run.sh", "stage2_close.py", "pg_connectivity.py", "hold_eco.sh"})
#   unit / container names (full match): prd-s2eco-<name>-<pid> (hold_eco_internal_run.eco_container), so_<pid>_ff_<tag> / so_<pid>_pg_<tag> (sign-off containers)
ECO_UNIT_NAMES = (re.compile(r"^prd-s2eco-[A-Za-z0-9_.-]+-[0-9]+$"), re.compile(r"^so_[0-9]+_(?:ff|pg)_[A-Za-z0-9_.-]+$"))
NON_ROUTE_GOALS = {"synth", "floorplan", "place", "geom", "cts"}   # everything else (route, grt, finish, a typo, no goal at all) is a routing goal
ASAP7_DEFAULT_TOP = 7                     # MAX_ROUTING_LAYER unset: the ORFS asap7 platform default (kitless.py: "DRT defaulted to M7")
_SEP = {";", "&&", "||", "|", "&"}


def _tokens(cmd):
    """the command words, shell separators split off and quotes stripped (a `bash -c "a b; c"` payload is read like the words of the command)"""
    s = " ".join(map(str, cmd))
    for sep in (";", "&&", "||", "|"):
        s = s.replace(sep, " %s " % sep)
    return [t.strip("'\"()") for t in s.split() if t.strip("'\"()")]


def _goal_words(args, positional_goal):
    """-> the goal words a run_kit.sh invocation can mean: its positional goal (run_kit.sh: GOAL=${2:-route}, a default of ROUTE), plus every
    GOAL=x / --goal=x / --goal x form in the arguments (run_kit.sh ignores those, a hold must not rely on that), lower-cased"""
    words = [positional_goal if positional_goal is not None else "route"]
    for i, t in enumerate(args):
        m = re.fullmatch(r"(?i)(?:--)?goal=(.*)", t)
        if m:
            words.append(m.group(1))
        elif t.lower() == "--goal" and i + 1 < len(args):
            words.append(args[i + 1])
    return [w.strip().lower() for w in words]


def route_runs(cmd):
    """-> [(kit or None, routes)] for every runner the command names: run_kit*.sh KIT [GOAL] [MEM] [CPUS] (a missing goal is route, the runner's own
    default; case-insensitive; GOAL= / --goal= / --goal forms count), stage1_resume / stage1_fast / run_route steps (always routing)"""
    toks = _tokens(cmd)
    out = []
    for i, t in enumerate(toks):
        base = os.path.basename(t)
        if RUNNER.match(base) and not (i and OPT_RUNNER.match(toks[i - 1])):      # `--runner PATH` names a runner for another tool, it does not start one
            args = []
            for a_ in toks[i + 1:]:
                if a_ in _SEP:
                    break
                args.append(a_)
            pos = [x for x in args if not x.startswith("-") and "=" not in x]
            goals = _goal_words(args, pos[1] if len(pos) > 1 else None)
            out.append((pos[0] if pos else None, any(g not in NON_ROUTE_GOALS for g in goals)))
        elif ROUTE_STEP_TOOL.match(base) and not (i and OPT_RUNNER.match(toks[i - 1])):
            kit = next((a_ for a_ in toks[i + 1:] if a_ not in _SEP and a_.startswith("/")), None)
            out.append((kit, True))
    return out


def is_route(cmd):
    """True when the command routes: any runner of route_runs routes"""
    return any(r for _, r in route_runs(cmd))


def effective_ceiling(text):
    """-> (effective, MAX_ROUTING_LAYER, OT_CONS_SIGNAL_MAX) as numbers; effective = the lower of the two set ones, MAX_ROUTING_LAYER unset = the
    platform default M7 (a kit with no MAX_ROUTING_LAYER line is a M7 kit); (0, 0, 0) for no text"""
    if not (text or "").strip():
        return 0, 0, 0
    mx = top_layer(text)
    cs = CONS_SIGNAL.findall(text or "")
    cs = int(cs[-1]) if cs else 0
    return min(x for x in (mx or ASAP7_DEFAULT_TOP, cs or 99)), mx, cs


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


HOW_TO = ("To route it: (1) convert it to the default stack M1-M9 (a cons row that asked M9: m9apply.py KIT or regenerate; any other kit: regenerate with the default "
          "stack); (2) or record the reason a low stack is accepted: OT_ALLOW_LOW_STACK=1 OT_ALLOW_LOW_STACK_REASON='<owner-accepted reason>' in the environment that "
          "launches this ot-run, or the low_stack_reason field of KIT/stack_ceiling.json (gen writes it from the row's same two env vars); (3) the only exception above "
          "M9 is M1-M11 (plan layer_budget.stack_exception + a unit in lanes/M10-M11-EXCEPTIONS.tsv)")


def judge_low(text, path, where="", env=None, run=subprocess.run):
    """-> why a ROUTING build of this kit is not admitted for its effective signal ceiling, or ''"""
    eff, mx, cs = effective_ceiling(text)
    if not eff or eff >= FREE_TOP:
        return ""
    if low_stack_reason(path, where, env, run):
        return ""
    return ("HELD (LAYER-DEFAULT 12-17): the kit would route with effective signal ceiling M%d (config.mk MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s), below the "
            "default routing stack M1-M9: M1-M8 is never attempted. %s [%s]"
            % (eff, "M%d" % mx if mx else "unset (platform default M%d)" % ASAP7_DEFAULT_TOP, "M%d" % cs if cs else "unset", HOW_TO, path))


def fresh_restart_step(cmd):
    """True when the command runs stage1_resume / stage1_fast / run_route: a fresh route restart, never exempt (COORD ruling 12-17), whatever else it names"""
    toks = _tokens(cmd)
    return any(ROUTE_STEP_TOOL.match(os.path.basename(t)) and not (i and OPT_RUNNER.match(toks[i - 1])) for i, t in enumerate(toks))


def eco_entry(cmd):
    """-> the ECO allow-list entry the command is (a tool basename or a unit name), or ''.  A tool counts only as the script that is run (the word before it is
    not an option, so `eco_loop.py --runner X` style references and `--kit eco_loop.py` do not); a unit name counts only as a whole word that fully matches"""
    toks = _tokens(cmd)
    for i, t in enumerate(toks):
        if os.path.basename(t) in ECO_ENTRY_TOOLS and not (i and toks[i - 1].startswith("-") and not toks[i - 1].startswith("-I")):
            return os.path.basename(t)
        if any(r.match(t) for r in ECO_UNIT_NAMES):
            return t
    return ""


def routed_database(path, where="", run=subprocess.run):
    """True when the kit already holds a routed database (run/results/asap7/*/base/6_final.odb or 5_2_route.odb): an ECO repairs it, a fresh route does not exist yet.
    Read where the config was read (here, else over ssh on that host)"""
    pats = ("run/results/asap7/*/base/6_final.odb", "run/results/asap7/*/base/5_2_route.odb")
    if where == "local":
        return any(glob.glob(os.path.join(glob.escape(path), p_)) for p_ in pats)
    if where:
        try:
            q = shlex.quote(path)
            r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", where,
                     "for f in %s; do ls $f >/dev/null 2>&1 && echo ROUTED; done; true" % " ".join(q + "/" + p_ for p_ in pats)],
                    capture_output=True, text=True, timeout=20)
            return "ROUTED" in (r.stdout or "")
        except (OSError, subprocess.SubprocessError):
            return False
    return False


def low_refusal(d, cmd, hosts=(), run=subprocess.run, env=None):
    """-> why this ROUTING command is not admitted for the ceiling of its kit(s), or ''.  A routing command whose kit cannot be read (no config.mk here, on
    none of the named hosts, no kit directory at all) is REFUSED (HOLD-UNREADABLE), never admitted.  There is no exemption (die lanes included)."""
    runs = route_runs(cmd)
    if not any(r for _, r in runs):
        return ""
    env = os.environ if env is None else env
    eco = "" if fresh_restart_step(cmd) else eco_entry(cmd)
    kits = list(dict.fromkeys(k for k in [d] + [k for k, _ in runs] if k))
    seen, judged = [], 0
    for k in kits:
        text, _marked, where = read_config(k, hosts, run)
        if not text.strip():
            seen.append(k)
            continue
        judged += 1
        why = judge_low(text, k, where, env, run)
        if why and eco and routed_database(k, where, run):
            continue                      # an allow-listed ECO entry on a kit whose routed database exists (COORD ruling 12-17): admitted
        if why:
            return why
    if not judged:
        return ("HELD (LAYER-DEFAULT 12-17: HOLD-UNREADABLE): a routing build whose kit config.mk cannot be read is refused, never admitted. Looked at %s (here, and on host(s) "
                "%s); fix the path / ssh reachability, or pass --hosts naming the host that holds the kit. %s"
                % (", ".join(seen) or "no kit directory (no --dir, no kit argument)", ", ".join(hosts) or "none passed to ot-run", HOW_TO))
    return ""


DIE_LANES = re.compile(r"/claude/DIE-[A-Z0-9-]+(/|$)")       # DIE-QC, DIE-ASSEMBLY, DIE-S81-KV, DIE-S1-...


def die_chain(d, cmd):
    """die-level work (signals to M11, die clock / reset / power on M12-M13 by owner rule) is not a block build"""
    return any(DIE_LANES.search(k) for k in kit_dirs(d, cmd))


def refusal(d, cmd, hosts=(), die=False, run=subprocess.run, env=None, low_hosts=None):
    """-> why this job is not admitted, or ''.  The M10+ rules (die lanes and OT_HEAVY_PRIO die / plan jobs exempt, as before) and the LAYER-DEFAULT low-stack rule
    for routing builds (NO exemption: not a die lane, not OT_HEAVY_PRIO).  low_hosts = every host a kit may be read on for the low-stack rule (default: hosts)"""
    why = m12_refusal(d, cmd, hosts, die, run, env)
    return why or low_refusal(d, cmd, hosts if low_hosts is None else low_hosts, run, env)


def m12_refusal(d, cmd, hosts=(), die=False, run=subprocess.run, env=None):
    """-> why this job is not admitted by the M10+ rules, or ''"""
    if die or die_chain(d, cmd) or not is_build(cmd):
        return ""
    env = os.environ if env is None else env
    allowed = exceptions()
    for k in kit_dirs(d, cmd):
        text, marked, where = read_config(k, hosts, run)
        why = judge(text, k, allowed, marked or env.get("OT_LAYER_PROBE") == "1", where, env)
        if why:
            return why
    return ""


def main(argv=None):
    """explain what ot-run admission would say about a command, without launching anything:
      ot_m12_hold.py [--dir D] [--hosts h1,h2] [--env KEY=VAL ...] -- CMD...      prints ADMITTED or the HELD text; exit 0 admitted, 3 held"""
    import sys
    a = list(sys.argv[1:] if argv is None else argv)
    d, hosts, env = None, [], dict(os.environ)
    while a and a[0] != "--":
        t = a.pop(0)
        if t == "--dir":
            d = a.pop(0)
        elif t == "--hosts":
            hosts = [h for h in a.pop(0).split(",") if h]
        elif t == "--env":
            k, _, v = a.pop(0).partition("=")
            env[k] = v
    cmd = a[1:] if a[:1] == ["--"] else a
    why = refusal(d, cmd, hosts, env=env)
    print(why or "ADMITTED")
    return 3 if why else 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
