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
    """unit names allowed on M10 / M11 -- COLUMN 0 of each row; an unreadable list allows none.

    The file's header is `# unit<TAB>layer<TAB>reason<TAB>owner<TAB>counted<TAB>die<TAB>db_sha12`.  Until M11-EXC 12-17 this
    read column 1 (the LAYER: "M10" / "M12"), so judge() granted only a kit whose path had a component literally named
    M10 / M11 -- in practice no unit.
    A row grants only when it is an ARM row: layer (column 1) M10 or M11 and counted (column 4) starting with "arm", as
    tools/die_plan/m11_exception.py writes them from GRT + M9-pair evidence.  The 145 rows the file held on 12-17 are
    archived OLD-STACK databases (layer M12, or M10 on the superseded plan; counted / unrouted), not arms with an M9 fix
    tried; read by unit alone, 19 of them (kv3_hgi*, hd_lep0N, six QC tiles) would have admitted any new M10/M11 build of
    that name.  They keep granting nothing, as before this fix."""
    try:
        with open(path or EXCEPTIONS) as f:
            rows = [[c.strip() for c in ln.rstrip("\n").split("\t")] for ln in f if ln.strip() and not ln.startswith("#")]
    except OSError:
        return set()
    return {r[0] for r in rows if len(r) > 4 and r[0] and r[0] != "unit" and r[1] in ("M10", "M11") and r[4].startswith("arm")
            and grantable(r[0])}


# names that are never an exception unit: path components shared by many kits (judge() matches ANY component), and lane dirs
# (S81-DSDV-PREFLOOR, DIE-QC: upper-case dash names), which hold every kit of a lane
GENERIC_UNITS = frozenset({"gen", "run", "work", "srv", "home", "ubuntu", "claude", "tmp", "logs", "base", "asap7", "results",
                           "opentallas-scratch2", "hub-coord", "coord", "lanes", "evidence", "objects", "reports"})
LANE_DIR = re.compile(r"^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+$")


def grantable(name):
    """a name an exception row may grant: not generic, not a lane dir, no space or slash"""
    return bool(name) and name not in GENERIC_UNITS and not LANE_DIR.match(name) and not re.search(r"[\s/]", name)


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
# COORD ruling 12-17 (R79 S1) + round 5: stage-2 ECO / sign-off repair of an ALREADY-ROUTED counted kit repairs a counted record on the kit's own stack and is not a fresh
# M8 route.  The exemption is by the EXECUTABLE that is run (argv[0] after env / wrappers / `bash -c` / interpreter are resolved), never by a word anywhere in the command:
# a command is judged simple command by simple command, and every route-class command in a chain is held whatever ECO name sits next to it.  An allow-listed ECO
# executable starts no route itself (it starts its own docker job through ot-run, which is judged on its own command), so its arguments are data, not runners.
ECO_ENTRY_TOOLS = frozenset({"eco_loop.py", "hold_eco_internal_run.py", "capskew_eco_run.py", "eco2.py", "eco2_run.sh", "stage2_close.py", "pg_connectivity.py", "hold_eco.sh"})
# container names (prd-s2eco-<name>-<pid>, so_<pid>_ff_<tag>, so_<pid>_pg_<tag>) are DATA: a name is chosen by whoever launches, so it exempts nothing
NON_ROUTE_GOALS = {"synth", "floorplan", "place", "geom", "cts"}   # everything else (route, grt, finish, a typo, no goal at all) is a routing goal
ASAP7_DEFAULT_TOP = 7                     # MAX_ROUTING_LAYER unset: the ORFS asap7 platform default (kitless.py: "DRT defaulted to M7")
SHELLS = frozenset({"bash", "sh", "dash", "zsh", "ksh"})
INTERPRETER = re.compile(r"^(?:python[0-9.]*|perl|ruby|node)$")
WRAPPERS = frozenset({"env", "sudo", "nohup", "exec", "command", "time", "setsid", "nice", "ionice", "stdbuf", "timeout", "chrt", "taskset", "unbuffer", "flock"})
RESERVED = frozenset({"{", "}", "!", "if", "then", "else", "elif", "do", "while", "until"})
DATA_ONLY = frozenset({"echo", "printf", "true", ":", "cd", "export", "sleep"})       # print / no-op words: their arguments start nothing
ENV_ASSIGN = re.compile(r"^[A-Za-z_]\w*=\S*$")
REDIR_OP = r"[0-9]*(?:>>|>&|<&|&>|>|<)"
REDIR = re.compile("^" + REDIR_OP)
MAKE_ROUTE_TARGET = re.compile(r"(?:^|[_-])(?:grt|route|finish)(?:$|[_-])")


def _scan(s, i, close):
    """-> (simple commands, index after the scanned text).  A small shell word scanner: quotes, backslashes, `#` comments (only at the start of a word, outside
    quotes), the separators ; & | ( ) and newline, and every command substitution (also inside double quotes), whose commands are returned too"""
    cmds, words, n = [], [], len(s)
    cur = None

    def word_end():
        nonlocal cur
        if cur is not None:
            words.append(cur)
            cur = None

    def cmd_end():
        word_end()
        if words:
            cmds.append(list(words))
            words.clear()

    while i < n:
        c = s[i]
        if close and c == close:
            cmd_end()
            return cmds, i + 1
        if c in " \t":
            word_end()
            i += 1
        elif c in "\n;&|()":
            cmd_end()
            i += 1
        elif c == "#" and cur is None:
            j = s.find("\n", i)
            i = n if j < 0 else j
        elif c == "\\":
            if i + 1 < n and s[i + 1] != "\n":
                cur = (cur or "") + s[i + 1]
            i += 2
        elif c == "'":
            j = s.find("'", i + 1)
            j = n if j < 0 else j
            cur = (cur or "") + s[i + 1:j]
            i = j + 1
        elif c == '"':
            i += 1
            cur = cur or ""
            while i < n and s[i] != '"':
                if s[i] == "\\" and i + 1 < n:
                    cur += s[i + 1]
                    i += 2
                elif s[i] == "$" and s[i + 1:i + 2] == "(":
                    sub, i = _scan(s, i + 2, ")")
                    cmds.extend(sub)
                    cur += "SUBST"
                elif s[i] == "`":
                    j = s.find("`", i + 1)
                    j = n if j < 0 else j
                    cmds.extend(_scan(s[i + 1:j], 0, None)[0])
                    cur += "SUBST"
                    i = j + 1
                else:
                    cur += s[i]
                    i += 1
            i += 1
        elif c == "`":
            j = s.find("`", i + 1)
            j = n if j < 0 else j
            cmds.extend(_scan(s[i + 1:j], 0, None)[0])
            cur = (cur or "") + "SUBST"
            i = j + 1
        else:
            cur = (cur or "") + c
            i += 1
    cmd_end()
    return cmds, i


def simple_commands(cmd):
    """-> every simple command (a list of words) of an argv or of a shell string: compound commands, pipelines, subshells and command substitutions are split;
    comments, quotes and redirections are removed.  Text that follows a `#` is not a command; `route ; run_kit.sh X route` is two commands"""
    s = cmd if isinstance(cmd, str) else " ".join(shlex.quote(str(t)) for t in cmd)
    out = []
    for words in _scan(s, 0, None)[0]:
        w, skip = [], False
        for t in words:
            if skip:
                skip = False
            elif REDIR.match(t):
                skip = bool(re.fullmatch(REDIR_OP, t))
            else:
                w.append(t)
        while w and w[0] in RESERVED:
            w.pop(0)
        if w:
            out.append(w)
    return out


ENV_VALUE_OPTS = frozenset({"-u", "--unset", "-C", "--chdir", "-a", "--argv0"})    # env options that take the next word


def _exec_of(argv):
    """-> (argv from the executable word on, the NAME=value words skipped on the way, in command order): leading NAME=value words, and the wrappers env / sudo / nohup /
    timeout N / nice -n N ..., are skipped.  `env -i` (and `env -`) and `env -u OT_STAGE` / `--unset=OT_STAGE` leave an empty `OT_STAGE=` in the list at their place: the
    variable is gone from there on"""
    a = list(argv)
    assigns = []
    for _ in range(12):
        while a and ENV_ASSIGN.match(a[0]):
            assigns.append(a.pop(0))
        if a and os.path.basename(a[0]) in WRAPPERS:
            is_env = os.path.basename(a[0]) == "env"
            a.pop(0)
            while a and (a[0].startswith("-") or ENV_ASSIGN.match(a[0]) or re.fullmatch(r"[0-9.]+[smhd]?", a[0])):
                w = a.pop(0)
                if ENV_ASSIGN.match(w):
                    assigns.append(w)
                elif is_env and (w == "-" or w == "--ignore-environment" or re.fullmatch(r"-[a-zA-Z]*i[a-zA-Z]*", w)):
                    assigns.append("OT_STAGE=")              # the environment is emptied here
                elif is_env and w in ENV_VALUE_OPTS:
                    val = a.pop(0) if a else ""
                    if w in ("-u", "--unset") and val == "OT_STAGE":
                        assigns.append("OT_STAGE=")
                elif is_env and (w == "-uOT_STAGE" or w == "--unset=OT_STAGE"):
                    assigns.append("OT_STAGE=")
            continue
        break
    return a, assigns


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


def _runner_run(args):
    pos = [x for x in args if not x.startswith("-") and "=" not in x]
    goals = _goal_words(args, pos[1] if len(pos) > 1 else None)
    return pos[0] if pos else None, any(g not in NON_ROUTE_GOALS for g in goals)


def _make_run(a):
    kit, tgt, i = None, [], 1
    while i < len(a):
        t = a[i]
        if t in ("-C", "--directory") and i + 1 < len(a):
            kit, i = a[i + 1], i + 2
            continue
        if t.startswith("--directory="):
            kit = t.split("=", 1)[1]
        elif t.startswith("-C") and len(t) > 2:
            kit = t[2:]
        elif not t.startswith("-") and "=" not in t:
            tgt.append(t.lower())
        i += 1
    return (kit, True) if any(t in ("grt", "route", "finish") or MAKE_ROUTE_TARGET.search(t) for t in tgt) else None


CODE_FLAGS = {"python": ("-c",), "perl": ("-e", "-E"), "ruby": ("-e",), "node": ("-e", "--eval", "-p", "--print")}
RUNNER_NAME = re.compile(r"run_kit\w*\.sh|stage1_(?:fast|resume)\w*\.py|run_route\w*\.(?:sh|py)")
STRING_LITERAL = re.compile(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'")


def _inline_code(exe, opts, a, i):
    """the code string of `python -c CODE` / `perl -e CODE` / `ruby -e` / `node -e`, or None"""
    flags = next((f for k, f in CODE_FLAGS.items() if exe.startswith(k)), ())
    for j, o in enumerate(opts):
        if o in flags or (o.startswith("-c") and exe.startswith("python") and len(o) > 2):
            return o[2:] if o.startswith("-c") and len(o) > 2 else (a[j + 2] if j + 2 < len(a) else "")
    return None


def _code_runs(code, out):
    """a program text given on the command line (python -c / perl -e / ruby -e / node -e): it is not read as a program.  Every string literal that holds a command line is
    scanned as one, and a runner / route-step name anywhere in the text (a list form ["bash", "run_kit.sh", K, "route"], a concatenation, a format string) holds the command
    as a route, with the first absolute path literal as its kit.  NOT covered: a name built at run time (chr(), join, base64, environment), a file the code opens and runs"""
    lits = [m[1:-1] for m in STRING_LITERAL.findall(code)]
    named = bool(RUNNER_NAME.search(code))
    if not named:
        return
    seen = len(out)
    for lit in lits:
        if re.search(r"\s", lit) and RUNNER_NAME.search(lit):
            for sub in simple_commands(lit):
                _classify(sub, out, 1)
    if len(out) == seen:
        out.append((next((x for x in lits if x.startswith("/") and not RUNNER_NAME.search(os.path.basename(x))), None), True, False))


def _stage_after(exe, a, assigns, state):
    """OT_STAGE=2 as the shell the command runs in has it AFTER this command (the state the next command of the same payload starts from): an assignment-only command
    naming OT_STAGE, `export OT_STAGE=v` / `export -n OT_STAGE`, `unset OT_STAGE`, and `declare` / `typeset` / `local` / `readonly` / `eval` / `source` / `.` / `set`
    naming it clear (or set) it; a plain prefix assignment (`OT_STAGE=2 cmd`) lasts for that command only"""
    if exe == "":                                           # assignment-only command: `OT_STAGE=1`, `rc=$?`
        return False if any(x.startswith("OT_STAGE=") for x in assigns) else state
    if exe == "export":
        st, no_export = state, any(w == "-n" for w in a[1:])
        for w in a[1:]:
            if w.startswith("OT_STAGE="):
                st = w.split("=", 1)[1] == "2"
            elif w == "OT_STAGE" and no_export:
                st = False
        return st
    if exe == "unset":
        return False if any(w == "OT_STAGE" for w in a[1:]) else state
    if exe in ("declare", "typeset", "local", "readonly", "eval", "source", ".", "set", "builtin", "shopt", "read", "let", "printf", "getopts", "mapfile"):
        return False if any("OT_STAGE" in w for w in a[1:]) else state
    return state


def _classify(argv, out, depth=0, stage2=False):
    """append (kit or None, routes, stage2) for every route-class command in this simple command (stage2: it runs with OT_STAGE=2 and is `run_kit_stage1.sh`, the runner the
    stage-2 launcher queues) and RETURN the OT_STAGE=2 state the next command of the same payload starts from.  The executable decides: a run_kit*.sh runner (goal judged), a
    stage1_resume / stage1_fast / run_route step (always routing), `make` on a route target, a shell -c payload / script (recursed; the payload starts from the stage state
    of the shell that runs it and its own commands change it in order), an allow-listed ECO executable (arguments are data), echo / printf and friends (data).  A command word
    that holds white space (`env -S '...'`, a here-string, python -c 'os.system("...")') is a command line and is scanned as one.  Any other executable (docker, ssh, xargs,
    python -c, ot-run ...) is opaque: every runner or route step it names as an argument, and every argument that is itself a command string, counts, and the stage state does
    NOT pass through it (it may change the environment: not stage 2), so nothing is admitted for what it merely does not look like"""
    a, assigns = _exec_of(argv)
    exe = os.path.basename(a[0]) if a else ""
    state_after = _stage_after(exe, a, assigns, stage2)
    if not a:
        return state_after
    if depth > 6:
        out.append((None, True, False))                  # nested too deep to read: fail closed
        return state_after
    last = next((x for x in reversed(assigns) if x.startswith("OT_STAGE=")), None)       # the LAST assignment wins (prefix words and env words, in command order)
    if last is not None:
        stage2 = last.split("=", 1)[1] == "2"            # exactly "2": not 02, not 2x
    if re.search(r"\s", a[0]):                           # the executable word is itself a command line
        st = stage2
        for sub in simple_commands(a[0]):
            st = _classify(sub + a[1:], out, depth + 1, st)
        return state_after
    if exe in SHELLS or INTERPRETER.match(exe):
        opts, i = [], 1
        while i < len(a) and a[i].startswith("-"):
            opts.append(a[i])
            i += 1
        if exe in SHELLS and any(re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", o) for o in opts) and i < len(a):
            st = stage2
            for sub in simple_commands(a[i]):
                st = _classify(sub, out, depth + 1, st)
            return state_after
        code = _inline_code(exe, opts, a, i) if INTERPRETER.match(exe) else None
        if code is not None:
            _code_runs(code, out)
        elif not any(o in ("-c", "-e", "-m") or o.startswith("-c") for o in opts):
            if i < len(a):
                _classify(a[i:], out, depth + 1, stage2)  # a script: judged as the executable it is
            return state_after
        # inline code (python -c ...) and `-m module`: every argument is read below
    elif RUNNER.match(exe):
        kit, routes = _runner_run(a[1:])
        out.append((kit, routes, exe == "run_kit_stage1.sh" and stage2))
        return state_after
    elif ROUTE_STEP_TOOL.match(exe):
        out.append((next((x for x in a[1:] if x.startswith("/")), None), True, False))
        return state_after
    elif exe == "make":
        r = _make_run(a)
        if r:
            out.append(r + (False,))
        return state_after
    elif exe in ECO_ENTRY_TOOLS or exe in DATA_ONLY or exe in ("export", "unset"):
        return state_after
    for i, t in enumerate(a[1:], 1):                      # opaque executable: look at every argument, with no stage-2 state
        base = os.path.basename(t)
        if (RUNNER.match(base) or ROUTE_STEP_TOOL.match(base)) and not OPT_RUNNER.match(a[i - 1]):
            _classify(a[i:], out, depth + 1, False)
        elif re.search(r"[\s;&|`$]", t):
            st = False
            for sub in simple_commands(t):
                st = _classify(sub, out, depth + 1, st)
    return state_after


def route_runs_ex(cmd):
    """-> [(kit or None, routes, stage2)]: see route_runs; stage2 is True for `OT_STAGE=2 ... run_kit_stage1.sh` only (the last OT_STAGE assignment decides; the state
    follows export / unset / assignments in order inside one payload)"""
    out, st = [], False
    for sc in simple_commands(cmd):
        st = _classify(sc, out, 0, st)
    return out


def route_runs(cmd):
    """-> [(kit or None, routes)] for every runner the command names: run_kit*.sh KIT [GOAL] [MEM] [CPUS] (a missing goal is route, the runner's own
    default; case-insensitive; GOAL= / --goal= / --goal forms count), stage1_resume / stage1_fast / run_route steps (always routing), make on a route target.
    The command is split into simple commands first and each is judged by its executable (see _classify)"""
    return [(k, r) for k, r, _ in route_runs_ex(cmd)]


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


def _same_path(a, b):
    try:
        return os.path.realpath(str(a)) == os.path.realpath(str(b)) if os.path.exists(str(a)) else os.path.normpath(str(a)) == os.path.normpath(str(b))
    except (OSError, ValueError):
        return False


_PATH_WORD = r"[A-Za-z0-9_@%+=:,./-]+"
CANONICAL_STAGE2 = re.compile(r"OT_STAGE=2 bash (?P<runner>%s) (?P<kit>%s) route (?P<mem>[0-9]+) (?P<threads>[0-9]+); rc=\$\?; exit \$rc" % (_PATH_WORD, _PATH_WORD))


def canonical_stage2_kit(cmd):
    """-> the fork directory when the command is EXACTLY what `stage1_resume.plan(stage=2, mode="cts")` queues through ot-run (and stage2_close.affinity_fork launches), else None:
    argv ["bash", "-c", "OT_STAGE=2 bash <dir>/run_kit_stage1.sh <FORK> route <mem> <threads>; rc=$?; exit $rc"] with the runner sitting next to the fork directory.  Compared after
    collapsing runs of spaces / tabs; ONE simple command plus the two fixed tail words: no other operator, subshell, substitution, eval / source, variable other than the launcher's
    own `$?` / `$rc`, no extra word, no newline, no quoting (a path that needs quotes is not canonical: held).  The stage-2 scoped receipt is honoured for nothing else"""
    if not (isinstance(cmd, (list, tuple)) and len(cmd) == 3 and cmd[0] == "bash" and cmd[1] == "-c" and isinstance(cmd[2], str)):
        return None
    m = CANONICAL_STAGE2.fullmatch(re.sub(r"[ \t]+", " ", cmd[2].strip(" \t")))      # a newline / NUL / any other character is not in the pattern: no match
    if not m:
        return None
    kit = m.group("kit")
    if not kit.startswith("/") or m.group("runner") != os.path.dirname(kit.rstrip("/")) + "/run_kit_stage1.sh":
        return None
    return m.group("kit")


def low_stack_reason(path, where="", env=None, run=subprocess.run, stage2=None):
    """the recorded reason a kit may route below M9: OT_ALLOW_LOW_STACK=1 + a non-blank OT_ALLOW_LOW_STACK_REASON in the launching environment, else the
    kit's stack_ceiling.json low_stack_reason (read where the config was read: here, else over ssh on that host).  '' = none.
    A receipt that carries a `low_stack_scope` (the stage-2 sign-off launcher writes {"scope": "stage2", "path": FORK}) is honoured ONLY for that exact path and ONLY when the
    command is EXACTLY the stage-2 launcher command for that fork (stage2 = the fork directory canonical_stage2_kit() read out of the command; anything else, whatever
    state of OT_STAGE it would run with, is no reason: a denylist of shell state forms is never complete); for a route / finish / stage-1 resume / a copy of the directory it is no reason"""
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
        rec = json.loads(text) if text.strip() else {}
        r = rec.get("low_stack_reason")
        scope = rec.get("low_stack_scope")
        if scope is not None and not (stage2 and isinstance(scope, dict) and scope.get("scope") == "stage2" and isinstance(scope.get("path"), str)
                                      and _same_path(path, scope["path"]) and _same_path(stage2, scope["path"])):
            return ""                                        # scoped to a stage-2 sign-off of one path: not a licence for anything else
        return r.strip() if isinstance(r, str) else ""      # a corrupt receipt (not JSON, not an object, a non-string reason) is no recorded reason
    except (ValueError, AttributeError):
        return ""


HOW_TO = ("To route it: (1) convert it to the default stack M1-M9 (a cons row that asked M9: m9apply.py KIT or regenerate; any other kit: regenerate with the default "
          "stack); (2) or record the reason a low stack is accepted: OT_ALLOW_LOW_STACK=1 OT_ALLOW_LOW_STACK_REASON='<owner-accepted reason>' in the environment that "
          "launches this ot-run, or the low_stack_reason field of KIT/stack_ceiling.json (gen writes it from the row's same two env vars); (3) the only exception above "
          "M9 is M1-M11 (plan layer_budget.stack_exception + a unit in lanes/M10-M11-EXCEPTIONS.tsv)")


def judge_low(text, path, where="", env=None, run=subprocess.run, stage2=None):
    """-> why a ROUTING build of this kit is not admitted for its effective signal ceiling, or ''"""
    eff, mx, cs = effective_ceiling(text)
    if not eff or eff >= FREE_TOP:
        return ""
    if low_stack_reason(path, where, env, run, stage2):
        return ""
    return ("HELD (LAYER-DEFAULT 12-17): the kit would route with effective signal ceiling M%d (config.mk MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s), below the "
            "default routing stack M1-M9: M1-M8 is never attempted. %s [%s]"
            % (eff, "M%d" % mx if mx else "unset (platform default M%d)" % ASAP7_DEFAULT_TOP, "M%d" % cs if cs else "unset", HOW_TO, path))


def low_refusal(d, cmd, hosts=(), run=subprocess.run, env=None):
    """-> why this ROUTING command is not admitted for the ceiling of its kit(s), or ''.  A routing command whose kit cannot be read (no config.mk here, on
    none of the named hosts, no kit directory at all) is REFUSED (HOLD-UNREADABLE), never admitted.  There is no exemption (die lanes included)."""
    runs = route_runs_ex(cmd)
    if not any(r for _, r, _s in runs):
        return ""
    env = os.environ if env is None else env
    # a scoped (stage-2 sign-off) receipt may apply only to the canonical launcher command; the OT_STAGE state machine is a tripwire here (it can only ADD a hold: if it does
    # not read the canonical command as the stage-2 runner, nothing is admitted)
    stage2 = canonical_stage2_kit(cmd) if all(s2 for _, r, s2 in runs if r) else None
    kits = list(dict.fromkeys(k for k in [d] + [k for k, _, _s in runs] if k))
    seen, judged = [], 0
    for k in kits:
        text, _marked, where = read_config(k, hosts, run)
        if not text.strip():
            seen.append(k)
            continue
        judged += 1
        why = judge_low(text, k, where, env, run, stage2)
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
