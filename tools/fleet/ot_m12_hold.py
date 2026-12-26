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
import calendar
import glob
import json
import os
import re
import shlex
import socket
import subprocess
import sys
import time

LAYER = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?MAX_ROUTING_LAYER\s*[:?]?=\s*M(\d+)\s*(?:#.*)?$", re.M)
TECH = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?TECH_LEF\s*[:?]?=\s*(\S+)\s*(?:#.*)?$", re.M)
BUILD = re.compile(r"run_kit\.sh|stage1_fast|stage1_resume|autobf|run_route|\bmake\b")
NOT_BUILD = re.compile(r"signoff|stage1_bf|backfill|short_scan|pg_connectivity|export|merged_gds|\.lyrdb")
CONS_SIGNAL = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?OT_CONS_SIGNAL_MAX\s*[:?]?=\s*M(\d+)\s*(?:#.*)?$", re.M)
LOW_STACK_RECEIPT = "stack_ceiling.json"
EXCEPTIONS = os.path.expanduser("~/coord/lanes/M10-M11-EXCEPTIONS.tsv")
# A build host has no hub ledger (its ~/coord is a stub): the hub timer (tools/fleet/m11_ledger_push.py) writes a SNAPSHOT of it here, with a meta file naming its
# sha256 and the write time.  The readers use the hub ledger when it exists, else a snapshot that verifies; anything else = no rows = held (fail closed).
SNAPSHOT = os.path.expanduser("~/.local/state/ot-m11/EXCEPTIONS.snapshot.tsv")
SNAPSHOT_META = SNAPSHOT + ".meta.json"
SNAPSHOT_MAX_AGE_S = 2 * 3600
SNAPSHOT_SKEW_S = 60            # a host clock up to a minute behind the hub still accepts a fresh snapshot
HUB_HOSTNAME = "tolerant-swine"
NO_LEDGER = "/nonexistent/M10-M11-EXCEPTIONS.tsv"   # what the readers open when no trusted ledger exists: no rows
DEFAULT_EXCEPTIONS = EXCEPTIONS  # the shipped hub path: a file there is trusted only on the hub itself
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


def exceptions(path=None, now=None):
    """unit names allowed on M10 / M11 -- COLUMN 0 of each row; an unreadable list allows none.

    The file's header is `# unit<TAB>layer<TAB>reason<TAB>owner<TAB>counted<TAB>die<TAB>db_sha12`.  Until M11-EXC 12-17 this
    read column 1 (the LAYER: "M10" / "M12"), so judge() granted only a kit whose path had a component literally named
    M10 / M11 -- in practice no unit.
    A row grants only when it is an ARM row: layer (column 1) M10 or M11 and counted (column 4) starting with "arm", as
    tools/die_plan/m11_exception.py writes them from GRT + M9-pair evidence.  The 145 rows the file held on 12-17 are
    archived OLD-STACK databases (layer M12, or M10 on the superseded plan; counted / unrouted), not arms with an M9 fix
    tried; read by unit alone, 19 of them (kv3_hgi*, hd_lep0N, six QC tiles) would have admitted any new M10/M11 build of
    that name.  They keep granting nothing, as before this fix."""
    rows = exception_rows(path, now)
    # a row with a bind (written by m11_exception.py since P9: provisional AND full) grants only the kit it names; only the older rows with no bind grant by
    # unit name (grandfathered).  A same-placement confirm from another kit therefore re-admits nothing by name (follow-up review 12-19).
    g = Grants(r["unit"] for r in rows if r["bind"] is None)
    g.bound = [r for r in rows if r["bind"] is not None]
    g.note = ledger_note(now) if not path else ""
    return g


class Grants(set):
    """the unit names an exceptions file grants by path component, plus .bound: the unexpired PROVISIONAL rows, which grant only the one kit they name"""
    bound = ()
    note = ""


PROVISIONAL_MARK = "basis=PROVISIONAL"
OWNER_UNROUTED = "basis=OWNER-M11-UNROUTED"
BOUND_BASES = (PROVISIONAL_MARK, OWNER_UNROUTED)     # arm rows that grant only their bound kit and only until their expiry (OWNER 12-21: unrouted types)
PROVISIONAL_MAX_S = 48 * 3600 + 300
BIND = re.compile(r"\[bind ([^\]]*)\]\s*$")      # the bind is the LAST token of the reason, and the only `[bind` in it


def parse_bind(reason):
    """the machine-readable binding of a row written by m11_exception.py add --provisional: `[bind kit=PATH sha=SHA256 expires=UTC]` -> dict, or None"""
    reason = reason or ""
    m = BIND.search(reason)
    if not m or reason.count("[bind") != 1:                 # R2 review 12-19: a bind injected through free text sits before the writer's own; refuse any second one
        return None
    d = dict(w.split("=", 1) for w in m.group(1).split() if "=" in w)
    return d if d.get("kit", "").startswith("/") and d.get("sha") else None


def _expired(bind, now):
    """True when the bind has an expiry that has passed or one that cannot be read (fail closed); a bind with no expiry never expires"""
    if "expires" not in bind:
        return False
    t = time.time() if now is None else now
    try:
        e = calendar.timegm(time.strptime(bind["expires"], "%Y-%m-%dT%H:%M:%SZ"))
    except ValueError:
        return True
    # the 48 h cap is the writer's, but a row is data a copy can carry: an expiry farther away than the cap (plus 5 min of clock slack) is no expiry at
    # all and is refused (#362 review: expires=2099 on a forged provisional row)
    return e <= t or e - t > PROVISIONAL_MAX_S


def snapshot_ok(path=None, meta=None, now=None):
    """-> (True, "") when the snapshot file's bytes hash to the sha256 its meta names and the meta was written less than SNAPSHOT_MAX_AGE_S ago (and not in
    the future); else (False, why).  Integrity against corruption and staleness, not against a writer with the same uid (see m11_ledger_push.py)"""
    import hashlib
    path, meta = path or SNAPSHOT, meta or (path + ".meta.json" if path else SNAPSHOT_META)
    try:
        m = json.load(open(meta))
        data = open(path, "rb").read()
        age = (time.time() if now is None else now) - calendar.timegm(time.strptime(m["written_utc"], "%Y-%m-%dT%H:%M:%SZ"))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return False, "no verifiable snapshot (%s)" % type(exc).__name__
    if m.get("sha256") != hashlib.sha256(data).hexdigest():
        return False, "snapshot bytes do not match the sha256 of its meta"
    if m.get("source") != HUB_HOSTNAME:
        # the pusher records the hostname it ran on: a snapshot not pushed from the hub (a manual `push` on a host, a copy) is not the hub's.  Spoofable like the other
        # hostname checks (a pusher run under `unshare -r -u` + `hostname tolerant-swine`): it catches the mistake, not the intent
        return False, "snapshot meta source %r is not the hub (%s)" % (m.get("source"), HUB_HOSTNAME)
    if not -SNAPSHOT_SKEW_S <= age <= SNAPSHOT_MAX_AGE_S:
        return False, "snapshot is %d s old (limit %d s)" % (age, SNAPSHOT_MAX_AGE_S)
    return True, ""


def ledger_path(path=None, now=None):
    """the exceptions file the readers use: an explicit path; else the hub ledger when this host has it; else the verified snapshot; else the (absent) hub
    path, i.e. no rows.  Never a snapshot that fails snapshot_ok."""
    if path:
        return path
    if os.path.isfile(EXCEPTIONS) and (EXCEPTIONS != DEFAULT_EXCEPTIONS or socket.gethostname() == HUB_HOSTNAME):
        return EXCEPTIONS               # a file at the shipped hub path counts only on the hub itself: on a build host it is a lane's own file (untrusted)
    return SNAPSHOT if snapshot_ok(SNAPSHOT, SNAPSHOT_META, now)[0] else NO_LEDGER


def ledger_note(now=None):
    """why a build host has no usable exception rows, for the HELD line: '' when the hub ledger or a verified snapshot is in use"""
    if os.path.isfile(EXCEPTIONS) and (EXCEPTIONS != DEFAULT_EXCEPTIONS or socket.gethostname() == HUB_HOSTNAME):
        return ""
    ok, why = snapshot_ok(SNAPSHOT, SNAPSHOT_META, now)
    if ok:
        return ""
    local = " (a file at %s is ignored off the hub)" % EXCEPTIONS if os.path.isfile(EXCEPTIONS) and EXCEPTIONS == DEFAULT_EXCEPTIONS else ""
    return "exception ledger: no hub ledger here and %s%s" % (why, local)


def row_key(r):
    """what a ledger row is the LAST row of.  An unrouted ARM row (basis=OWNER-M11-UNROUTED: the arm, its renewal, its strike) is decided per (unit, bound kit dir, macro_place sha256), so a
    unit can hold several bound arms (OWNER 12-21: plan of record, growth, halo events) and a strike or a renewal touches only its own.  Every other row (M9 provisional, full, struck, counted) is
    decided per UNIT as before: a full confirm of another kit ends an earlier provisional row (L2), and an arm row never decides a unit's own row."""
    b = parse_bind(r[2]) if len(r) > 2 else None
    arm = len(r) > 4 and (OWNER_UNROUTED in r[4] or r[2].startswith(OWNER_UNROUTED))      # the reason STARTS with the basis: free text elsewhere in it is not a class
    return (r[0], b["kit"].rstrip("/"), b["sha"]) if (b and arm) else (r[0], "", "")


def exception_rows(path=None, now=None):
    """the ARM rows of the exceptions file that grant (layer M10 / M11, counted starting "arm", a grantable unit), as dicts
    unit / layer / reason / counted / provisional / bind.  P9 12-18: ONE reader for the hold (exceptions) and for tools/die_plan/stack13_postgen.py.
    The file is APPEND-ONLY and the LAST row of a unit decides: a later `struck` row (counted does not start with "arm") or a later full row
    supersedes an earlier provisional one; since OWNER 12-21 "the last row" is the last row of a (unit, bound kit, macro_place sha256), so a unit can hold several bound arms.  A PROVISIONAL row (counted `arm (not counted; basis=PROVISIONAL)`) grants only while its
    `[bind ... expires=UTC]` has not passed (48 h from the writer) and only the kit it names; one with no readable bind grants nothing.
    An unreadable file grants none."""
    try:
        used = ledger_path(path, now)
        with open(used) as f:
            rows = [[c.strip() for c in ln.rstrip("\n").split("\t")] for ln in f if ln.strip() and not ln.startswith("#")]
    except OSError:
        return []
    last = {}
    for r in rows:
        if len(r) > 4 and r[0] and r[0] != "unit":
            if r[4].startswith("counted"):
                continue            # m11_exception.py add --supersede --counted (COORD 12-19): the COUNTED row grants the old-stack exception (tally_marks); the unit's admission row stays the last one here
            last[row_key(r)] = r
    if used == SNAPSHOT:
        # a snapshot grants BOUND rows only: a row with no bind grants by unit name, which a forged host copy could use for any kit; the older unbound rows are
        # honoured on the hub (where the ledger is) and, as before this change, not on a build host
        last = {k: r for k, r in last.items() if parse_bind(r[2]) is not None}
    out = []
    for r in last.values():
        if not (r[1] in ("M10", "M11") and r[4].startswith("arm") and grantable(r[0])):
            continue
        prov = any(b in r[4] for b in BOUND_BASES)
        bind = parse_bind(r[2])
        if prov and (bind is None or "expires" not in bind or _expired(bind, now)):
            continue
        out.append(dict(unit=r[0], layer=r[1], reason=r[2], counted=r[4], provisional=prov, bind=bind))
    return out


MACRO_TCL = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?MACRO_PLACEMENT_TCL\s*[:?]?=\s*(\S+)\s*$", re.M)


def macro_sha(kit, text=None, where="local", run=subprocess.run):
    """sha256 of the kit's fixed macro placement file (config.mk MACRO_PLACEMENT_TCL, /work/ = the kit; same reading as m11_exception.macro_sha), read from the kit
    dir here, else on `where` (the host read_config found the kit on).  None for anything unreadable: a make expression, no file, no host (fail closed)."""
    import hashlib
    kit = str(kit).rstrip("/")
    if text is None:
        try:
            with open(os.path.join(kit, "config.mk"), errors="replace") as fh:
                text = fh.read()
        except OSError:
            return None
    found = MACRO_TCL.findall(text)
    if not found or "$" in found[-1]:
        return None
    f = found[-1]
    f = os.path.join(kit, f[len("/work/"):]) if f.startswith("/work/") else (f if f.startswith("/") else os.path.join(kit, f))
    try:
        with open(f, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()
    except OSError:
        pass
    if where and where != "local":
        try:
            r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", where, "sha256sum %s" % shlex.quote(f)], capture_output=True, text=True, timeout=20)
            w = (r.stdout or "").split()
            return w[0] if r.returncode == 0 and w and re.fullmatch(r"[0-9a-f]{64}", w[0]) else None
        except (OSError, subprocess.SubprocessError):
            return None
    return None


def _bound_rows_for(path, bound):
    """the provisional rows whose bound kit this job path names: exactly its kit dir, or the arm dir above gen/ whose gen/ holds ONLY that kit (checked on disk; a
    directory that cannot be listed here admits nothing)"""
    p = str(path).rstrip("/")
    out = []
    for r in bound:
        k = r["bind"]["kit"].rstrip("/")
        if p == k:
            out.append(r)
        elif os.path.basename(os.path.dirname(k)) == "gen" and p == os.path.dirname(os.path.dirname(k)):
            try:
                if os.listdir(os.path.dirname(k)) == [os.path.basename(k)]:
                    out.append(r)
            except OSError:
                pass
    return out


def bound_match(path, bound, text=None, where="local"):
    """does a provisional row bind the job path (_bound_rows_for) AND does the kit's macro placement still have the sha256 the row is bound to?  A row with another
    sha, a macro_place.tcl changed after the row was written, or a placement that cannot be read admits nothing (COORD 12-23, PR-REVIEW-2 on the deferred M11 row)"""
    for r in _bound_rows_for(path, bound):
        got = macro_sha(r["bind"]["kit"], text, where)
        if got and got == r["bind"].get("sha"):
            return True
    return False


def bound_why(path, bound, text=None, where="local"):
    """'' or the text that names the sha a bound row expects and the one the kit has (for the HELD message)"""
    out = []
    for r in _bound_rows_for(path, bound):
        got = macro_sha(r["bind"]["kit"], text, where)
        if not (got and got == r["bind"].get("sha")):
            out.append("row %s is bound to macro_place sha256 %s but the kit has %s" % (r.get("unit"), r["bind"].get("sha"), got or "an unreadable placement"))
    return "; ".join(out)


def admits(allowed, path, text=None, where="local"):
    """a kit path is granted by a unit-name component (full rows, as before) or by a provisional row bound to exactly this kit with the kit's macro placement sha"""
    return bool(allowed & set(str(path).rstrip("/").split("/"))) or bound_match(path, getattr(allowed, "bound", ()), text, where)


# names that are never an exception unit: path components shared by many kits (judge() matches ANY component), and lane dirs
# (S81-DSDV-PREFLOOR, DIE-QC: upper-case dash names), which hold every kit of a lane
GENERIC_UNITS = frozenset({"gen", "run", "work", "srv", "home", "ubuntu", "claude", "tmp", "logs", "base", "asap7", "results",
                           "opentallas-scratch2", "hub-coord", "coord", "lanes", "evidence", "objects", "reports",
                           "kit"})      # P9 review 12-19: the live arm layout is .../<arm>/kit/gen/<type>; `kit` names every kit of every arm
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


def stack13_windows(path, n, where="local"):
    """OWNER 12-23 "up to M11 is no longer an exception": M10 / M11 on stack13 are admitted WITHOUT a unit row when the kit's own pdn.tcl carries the
    STACK13 keepout block (the PG via-stack windows the die's M12 / M13 stacks land on, stack13.keepout_tcl) for every layer up to M<n>.  Read here only: a kit on
    another host is read over ssh (one `cat` of pdn.tcl and stack13_kit.json of the judged folder: the single folder with a config.mk, as locally); an unreadable ssh / file,
    a block that names fewer layers (its windows stop below M<n>) are all False (fail closed: the row path stays)."""
    if where != "local":
        return _stack13_windows_remote(path, n, where)
    d, _why = judged_kit_dir(path)
    return bool(d) and _stack13_windows_in(d, n)


REMOTE_SEP = "\n#OT_STACK13_SEP\n"


def _stack13_windows_remote(path, n, host):
    """the same proof for a kit on ANOTHER host (QC-REBUILD-2 12-23: the kit lives on epyc10, the hold runs on the hub and answered HELD for a kit that is ADMITTED when read locally)"""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", host or ""):
        return False
    q = shlex.quote(path)
    sh = ("cd %s 2>/dev/null || exit 3; d=.; if [ ! -f config.mk ]; then set -- gen/*/config.mk; [ $# -eq 1 ] && [ -f \"$1\" ] || exit 4; d=$(dirname \"$1\"); fi; "
          "cat \"$d/pdn.tcl\" || exit 5; printf '%s'; cat \"$d/stack13_kit.json\" || exit 6" % (q, REMOTE_SEP.replace("\n", "\\n")))
    try:
        r = subprocess.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", host, sh], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return False
    if r.returncode != 0 or REMOTE_SEP not in r.stdout:
        return False
    pdn, kit = r.stdout.split(REMOTE_SEP, 1)
    return _stack13_proof(pdn, kit, n)


def judged_kit_dir(path):
    """(dir, why): the folder whose config.mk read_config reads for this launch dir -- path itself when it has a config.mk, else its single gen/<name>/ with one.
    The windows must be proven in exactly that folder.  Several gen folders and none named (no config.mk at the root): (None, why), refused (PR-REVIEW-4 on #928)."""
    if os.path.isfile(os.path.join(path, "config.mk")):
        return path, ""
    gens = sorted(os.path.dirname(f) for f in glob.glob(os.path.join(path, "gen", "*", "config.mk")))
    if len(gens) == 1:
        return gens[0], ""
    if len(gens) > 1:
        return None, "%d kit folders under %s/gen (%s) and none named: set --dir to the exact gen folder" % (len(gens), path, ", ".join(os.path.basename(g) for g in gens))
    return None, "no config.mk in %s or its gen/*" % path


def _stack13_windows_in(d, n):
    try:
        with open(os.path.join(d, "pdn.tcl"), errors="replace") as fh:
            t = fh.read()
        with open(os.path.join(d, "stack13_kit.json"), errors="replace") as fh:
            k = fh.read()
    except OSError:
        return False
    return _stack13_proof(t, k, n)


def _stack13_proof(t, kit_json, n):
    """pdn.tcl text + stack13_kit.json text: the STACK13 block names every layer M8..M<n> and the kit's own record reaches the layer (COORD 12-23)"""
    blk = re.search(r"^# STACK13 BEGIN\b.*?^# STACK13 END\b", t, re.M | re.S)
    if not blk:
        return False
    try:                                     # the kit's own stack13 record must reach the layer too (COORD 12-23: stack13_kit.json max_routing_layer)
        got = _layer_n(json.loads(kit_json).get("max_routing_layer"))
    except (ValueError, AttributeError):
        return False
    if not got or got < n:
        return False
    want = {"M%d" % k for k in range(8, n + 1)}
    return any(want <= set(g.split()) for g in re.findall(r"\{([^{}]*)\}", blk.group(0)))     # a layer list naming every layer M8..M<n> (a longer list also proves a lower layer)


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
    elif not admits(allowed, path, text, where) and not stack13_windows(path, n, where):
        _bw = bound_why(path, getattr(allowed, "bound", ()), text, where)
        _jd, _jwhy = judged_kit_dir(path)
        if not _jd and where == "local" and _jwhy.startswith(tuple("0123456789")):
            return "HELD (OWNER 12-08): M%d on stack13: %s [%s]" % (n, _jwhy, path)
        why = ("M%d on stack13 needs the unit in lanes/M10-M11-EXCEPTIONS.tsv (M9 fix tried and failed); a measurement "
               "run: %s%s%s%s" % (n, probe_why_not(path, where, env), "; " + allowed.note if getattr(allowed, "note", "") else "", "; " + _bw if _bw else "",
                               "; the kit's macro_place sha256 is %s (a row binds to it)" % (macro_sha(path, text, where) or "unreadable")))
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


class _Run(tuple):
    """(kit, routes, stage2) of one runner command; .runner = the runner word as the command wrote it (the file the launcher executes)"""
    def __new__(cls, items, runner=None):
        self = super().__new__(cls, items)
        self.runner = runner
        return self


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
        out.append(_Run((kit, routes, exe == "run_kit_stage1.sh" and stage2), a[0]))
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


def pending_m9apply(path, where="", run=subprocess.run):
    """True when the kit's stack_ceiling.json says pending_m9apply (a conversion to M1-M9 is owed), read where the config was read.  Diagnosis only: it never admits"""
    text = ""
    try:
        if where == "local":
            with open(os.path.join(path, LOW_STACK_RECEIPT), errors="replace") as fh:
                text = fh.read()
        elif where:
            text = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", where, "cat %s/%s 2>/dev/null; true" % (shlex.quote(path), LOW_STACK_RECEIPT)],
                       capture_output=True, text=True, timeout=20).stdout
        return bool(text.strip()) and json.loads(text).get("pending_m9apply") is True
    except (OSError, ValueError, AttributeError, subprocess.SubprocessError):
        return False


M9APPLY_NOTE = ("conversion owed (pending_m9apply): run rt/current/tools/die_plan/m9apply.py KIT before the route job; the driver of an rt older than 4d9666d07699 does not "
                "convert, and ot-run judges every job with the hold of rt/current whatever OT_TOOLSTALE_RT pins. ")

HOW_TO = ("To route it: (1) convert it to the default stack M1-M9 (a cons row that asked M9: m9apply.py KIT or regenerate; any other kit: regenerate with the default "
          "stack); (2) or record the reason a low stack is accepted: OT_ALLOW_LOW_STACK=1 OT_ALLOW_LOW_STACK_REASON='<owner-accepted reason>' in the environment that "
          "launches this ot-run, or the low_stack_reason field of KIT/stack_ceiling.json (gen writes it from the row's same two env vars); (3) the only exception above "
          "M9 is M1-M11 (plan layer_budget.stack_exception + a unit in lanes/M10-M11-EXCEPTIONS.tsv)")


OVERRIDE_VARS = ("MAX_ROUTING_LAYER", "OT_CONS_SIGNAL_MAX")
MAKE_WORD = re.compile(r"(?:^|[\s'\"`(;&|=/])g?make(?=$|[\s'\"`;)&|])")
MAKE_ASSIGN = re.compile(r"(?<![\w$])(MAX_ROUTING_LAYER|OT_CONS_SIGNAL_MAX)\s*[:?]{0,2}=\s*(\S*)")
MAKE_VALUE = re.compile(r"^[\"'\\]*M(\d+)[\"'\\;)]*$")
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1")
PRINT_WORDS = frozenset({"echo", "printf"})


def _runner_lines(text):
    """-> [(lineno, logical line)] of the lines of a runner script that can run a command: backslash continuations joined, comment lines, echo / printf lines and heredoc
    bodies dropped, a trailing ` # comment` (outside quotes) cut"""
    out, tag, buf, first = [], None, "", 0
    for no, raw in enumerate((text or "").split("\n"), 1):
        if tag is not None:
            if raw.strip() == tag:
                tag = None
            continue
        if not buf:
            first = no
        if raw.rstrip().endswith("\\"):
            buf += raw.rstrip()[:-1] + " "
            continue
        line, buf = buf + raw, ""
        st = line.strip()
        h = HEREDOC.search(st)
        if h:
            tag = h.group(2)
        if not st or st.startswith("#") or st.split(None, 1)[0] in PRINT_WORDS:
            continue
        for m in re.finditer(r"\s#", st):
            if st[:m.start()].count('"') % 2 == 0 and st[:m.start()].count("'") % 2 == 0:
                st = st[:m.start()]
                break
        out.append((first, st))
    return out


def make_overrides(text):
    """-> {var: [(value or None, lineno)]} for MAX_ROUTING_LAYER / OT_CONS_SIGNAL_MAX assigned on a `make` command line of a runner script (value None = a
    value that is not a literal M<n>: $VAR, ${...}, empty).  Only a line that runs make counts; comments, echo / printf lines and heredoc bodies do not"""
    found = {}
    for no, st in _runner_lines(text):
        if not MAKE_WORD.search(st):
            continue
        for m in MAKE_ASSIGN.finditer(st):
            v = MAKE_VALUE.match(m.group(2))
            found.setdefault(m.group(1), []).append((int(v.group(1)) if v else None, no))
    return found


def read_runner(runner, d, where, hosts, run=subprocess.run):
    """-> the text of the runner script the command executes ('' when it cannot be read).  The path is the one the command names (a relative word is relative to the
    job's --dir, where ot-run cd's); a bare name with no --dir is unknown: nothing is read.  Read where the kit config was read (here or over ssh)"""
    if not runner:
        return ""
    path = runner if runner.startswith("/") else (os.path.join(d, runner) if d else "")
    if not path:
        return ""
    if where == "local":
        try:
            with open(path, errors="replace") as fh:
                return fh.read()
        except OSError:
            return ""
    for h in ([where] if where else list(hosts or [])):
        if h in ("", "localhost"):
            continue
        try:
            r = run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", h, "cat %s 2>/dev/null; true" % shlex.quote(path)],
                    capture_output=True, text=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            continue
        if r.stdout:
            return r.stdout
    return ""


_OWN_DIR = re.compile(r"""\$\((?:cd\s+"?)?(?:\$\()?(?:dirname\s+)(?:--\s+)?"?\$(?:0|\{0\}|BASH_SOURCE|\{BASH_SOURCE(?:\[0\])?\})"?\)(?:"?\s*(?:&&|;)\s*pwd(?:\s+-P)?\s*\))?""")
_VAR = re.compile(r"""\$(?:(\d)|\{(\w+)(?::?-([^}]*))?\}|([A-Za-z_]\w*))""")
_ASSIGN_IN = re.compile(r"""(?:(?<=^)|(?<=[\s;&(]))([A-Za-z_]\w*)=("[^"\n]*"|'[^'\n]*'|[^\s;&|()]*)""")
_FOR_IN = re.compile(r"(?:^|[;\s])for\s+([A-Za-z_]\w*)\s+in\s+([^;\n]*)")
WRAP_DEPTH = 4
WRAP_MAX = 40


def expand_script(text, path, args):
    """the text of a script with the values it gives its variables itself put in, in order: NAME=value, $1 and ${1:-x} from the arguments, $(dirname "$0").  `for X in a b` gives one text
    per word.  What it cannot know stays as it is written.  Comment lines are dropped."""
    lines = [_OWN_DIR.sub(lambda m: os.path.dirname(path) or ".", ln) for ln in text.replace("\\\n", " ").splitlines() if not ln.lstrip().startswith("#")]
    base = dict({str(i): str(v) for i, v in enumerate(args, 1)}, **{"0": path})
    loops = [(m.group(1), m.group(2)) for m in _FOR_IN.finditer("\n".join(lines))]

    def pass_over(fixed):
        known = dict(base)

        def value(m):
            name = m.group(1) or m.group(2) or m.group(4)
            if known.get(name) and re.search(r"[\"'`\\\n]", known[name]):
                return m.group(0)                          # put in, such a value would shift the quotes of the line
            if known.get(name):
                return known[name]
            return m.group(3) if m.group(3) is not None else m.group(0)
        out = []
        for ln in lines:
            done, pos = "", 0
            for m in _ASSIGN_IN.finditer(ln):
                done += _VAR.sub(value, ln[pos:m.start()])
                raw = m.group(2)
                # a value whose closing quote stands on a later line (V='import sys ...) is only its first word here: written back with a quote added it
                # turned every quote behind it round, and the rest of the script was read as nested commands (S81-STREET 12-26: 800 "runs" in a plan script)
                whole = len(raw) > 1 and raw[0] in "\"'" and raw[-1] == raw[0]
                val = raw[1:-1] if whole else raw
                val = val if raw[:1] == "'" else _VAR.sub(value, val)
                if whole or raw[:1] not in ("'", '"'):
                    known[m.group(1)] = val
                else:
                    known.pop(m.group(1), None)                # not known in full: stays as it is written
                known.update(fixed)
                done += m.group(1) + "=" + (raw[0] + val + raw[0] if whole else val)
                pos = m.end()
            for x, v in fixed.items():
                if re.search(r"(?:^|[;\s])for\s+%s\s" % x, ln):
                    known[x] = v
            out.append(done + _VAR.sub(value, ln[pos:]))
        return "\n".join(out)
    first = pass_over({})
    texts = [first]
    for m in _FOR_IN.finditer(first):
        texts += [pass_over({m.group(1): w}) for w in m.group(2).split()[:WRAP_MAX] if "$" not in w]
    return texts if loops else texts[:1]


TEXT_ONLY = frozenset("[ [[ test grep egrep fgrep tee date exit return shift true false : sha256sum stat ls wc head tail cut tr sort uniq flock mkdir touch if then else fi".split())
_FUNC = re.compile(r"(?m)^[ \t]*(?:function[ \t]+)?([A-Za-z_][\w-]*)[ \t]*\(\)[ \t]*\{(.*)")


def text_functions(text):
    """the functions a script defines whose body only prints, tests or ends (`stop(){ say "STOP $*"; exit 2; }`): what the script passes them is text, no command.  A function that
    runs anything else, its own arguments included, is not in the set"""
    body = {}
    for m in _FUNC.finditer(text):
        b = m.group(2)
        if b.count("}") > b.count("{"):
            b = b[:b.rindex("}")]                          # on one line
        else:
            end = re.compile(r"(?m)^[ \t]*\}").search(text, m.end())
            b += text[m.end():end.start() if end else len(text)]
        body[m.group(1)] = None if m.group(1) in body else [_exec_of(c)[0] for c in simple_commands(b)]       # defined twice: unknown
    ok = set()
    while True:
        more = {f for f, cs in body.items() if f not in ok and cs is not None and all(not c or c[0] in ok or os.path.basename(c[0]) in TEXT_ONLY or os.path.basename(c[0]) in DATA_ONLY for c in cs)}
        if not more:
            return ok
        ok |= more


def script_runs(text):
    """route_runs_ex() of a script's text without the words that only look like a runner (12-25, KV-PV: a generation script was refused because a message and a grep named run_kit.sh):
    arguments of printing functions, tests and text tools, and commands behind an `ot-run` of the script itself: that call is judged on its own when it runs"""
    out, st, quiet = [], False, text_functions(text)
    for sc in simple_commands(text):
        exe = os.path.basename((_exec_of(sc)[0] or [""])[0])
        if exe not in quiet and exe not in TEXT_ONLY and exe != "ot-run":
            st = _classify(sc, out, 0, st)
    return out


def called_scripts(cmd):
    """-> [(path, arguments)] of every script file the command executes that is no runner, route step or ECO tool by its name: `bash x.sh`, `./x.sh`, `source x.sh`, also inside `bash -c`"""
    out = []

    def one(argv, depth):
        a, _ = _exec_of(argv)
        if not a or depth > 6:
            return
        exe = os.path.basename(a[0])
        if exe in SHELLS or exe in ("source", "."):
            i = 1
            code = False
            while i < len(a) and a[i].startswith("-"):
                code = code or bool(re.fullmatch(r"-[a-zA-Z]*c[a-zA-Z]*", a[i]))
                i += 1
            if code:
                for sub in simple_commands(a[i]) if i < len(a) else []:
                    one(sub, depth + 1)
                return
            a = a[i:]
            if not a:
                return
            exe = os.path.basename(a[0])
        elif not a[0].endswith(".sh"):
            return
        if not (RUNNER.match(exe) or ROUTE_STEP_TOOL.match(exe) or exe in ECO_ENTRY_TOOLS):
            out.append((a[0], a[1:]))
    for sc in simple_commands(cmd):
        one(sc, 0)
    return out


def paths_in(texts):
    """the absolute paths named in the texts, in order (docker's `-v "KIT":/work` too: the container's own path is not one of the host)"""
    out = []
    for t in texts:
        out += [w.rstrip("/") for w in re.split(r"""[\s"'=:;,()<>|&]+""", t) if w.startswith("/") and w.count("/") > 2]
    return list(dict.fromkeys(out))


def wrapped_runs(d, cmd, hosts=(), run=subprocess.run):
    """-> (route_runs_ex() of what the scripts named by the command run themselves, the paths those scripts name).  WRAPPER 12-25: `ot-run ... -- bash engc_grt.sh` was admitted with a ceiling of M6, because the runner stood
    in the script and not in the command.  A script that cannot be read is said on stderr and holds nothing (nothing shows that it routes)."""
    runs, texts, seen, todo = [], [" ".join(map(str, cmd))], set(), [(p, a, 0) for p, a in called_scripts(cmd)]
    while todo and len(seen) < WRAP_MAX:
        path, args, depth = todo.pop(0)
        if (path, tuple(args)) in seen:
            continue
        seen.add((path, tuple(args)))
        text = read_runner(path, d, "", hosts, run) if "$" not in path else ""
        full = path if path.startswith("/") else os.path.join(d or "", path)
        if not text and os.path.isfile(full):
            text = read_runner(path, d, "local", (), run)
        if not text:
            sys.stderr.write("ot-run: LAYER-DEFAULT: the script %s could not be read: a routing step in it is not checked against the layer ceiling\n" % path)
            continue
        for t in expand_script(text, full, args):
            texts.append(t)
            runs += [r for r in script_runs(t) if tuple(r) not in {tuple(x) for x in runs}]
            if depth < WRAP_DEPTH:
                todo += [(p, a, depth + 1) for p, a in called_scripts(t)]
    return runs, paths_in(texts)


def _config_forces(text, var):
    """True when config.mk assigns var with make's `override` directive: a make command line cannot change it"""
    return bool(re.search(r"^\s*override\s+(?:export\s+)?%s\s*[:?]?=" % var, text or "", re.M))


def ceiling_decision(text, runner_text="", runner=""):
    """-> dict: eff (effective signal ceiling, 0 = unreadable config), mx / cs (config.mk values, 0 = unset), ov_mx / ov_cs (the make-line overrides applied, 0 = none),
    bad (why the overrides cannot be read, '' = fine), source, line (the one decision line).  effective = min(MAX_ROUTING_LAYER or the platform default M7,
    OT_CONS_SIGNAL_MAX or none), each variable taken from the runner's make line when it has one (a make command-line variable beats config.mk, unless config.mk says
    `override`)"""
    eff0, mx, cs = effective_ceiling(text)
    found = make_overrides(runner_text) if runner_text else {}
    ov, bad, notes = {}, [], []
    for var in OVERRIDE_VARS:
        vals = found.get(var, [])
        if not vals:
            continue
        if _config_forces(text, var):
            notes.append("%s ignored: config.mk has `override %s`" % (var, var))
            continue
        nums = {v for v, _ in vals}
        where = ", ".join("%s:%d" % (runner, n) for _, n in vals)
        if None in nums:
            bad.append("%s on a make line of %s is not a literal M<n>" % (var, where))
        elif len(nums) > 1:
            bad.append("conflicting %s overrides %s (%s)" % (var, "/".join("M%d" % n for n in sorted(nums)), where))
        else:
            ov[var] = (nums.pop(), where)
    ov_mx = ov.get("MAX_ROUTING_LAYER", (0, ""))[0]
    ov_cs = ov.get("OT_CONS_SIGNAL_MAX", (0, ""))[0]
    eff = eff0
    if eff0 and (ov_mx or ov_cs):
        eff = min(ov_mx or mx or ASAP7_DEFAULT_TOP, ov_cs or cs or 99)
    used = [w for _, w in ov.values()]
    source = "runner make line (%s)" % "; ".join(used) if used else "config.mk"

    def fmt(n, unset):
        return "M%d" % n if n else unset
    line = ("ceiling: config.mk MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s; make-line override MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s; effective M%d; source %s%s"
            % (fmt(mx, "unset (default M%d)" % ASAP7_DEFAULT_TOP), fmt(cs, "unset"), fmt(ov_mx, "none"), fmt(ov_cs, "none"), eff, source,
               ("; " + "; ".join(notes + bad)) if (notes or bad) else ""))
    return {"eff": eff, "mx": mx, "cs": cs, "ov_mx": ov_mx, "ov_cs": ov_cs, "bad": "; ".join(bad), "source": source, "line": line}


LAST_DECISIONS = []       # ceiling_decision lines of the last low_refusal call whose runner overrides (or fails to state) the ceiling; ot-run prints them when the job is admitted


def judge_low(text, path, where="", env=None, run=subprocess.run, stage2=None, runner_text="", runner=""):
    """-> why a ROUTING build of this kit is not admitted for its effective signal ceiling, or ''.  The ceiling is config.mk plus the make-line overrides of the runner
    script the command executes (runner_text read from `runner`)"""
    dec = ceiling_decision(text, runner_text, runner)
    eff = dec["eff"]
    if dec["ov_mx"] or dec["ov_cs"] or dec["bad"]:
        LAST_DECISIONS.append("LAYER-DEFAULT " + dec["line"] + " [%s]" % path)
    if not eff or (eff >= FREE_TOP and not dec["bad"]):
        return ""
    if low_stack_reason(path, where, env, run, stage2):
        return ""
    if dec["bad"]:
        return "HELD (LAYER-DEFAULT 12-17): the effective signal ceiling cannot be read: %s. %s. %s [%s]" % (dec["bad"], dec["line"], HOW_TO, path)
    note = M9APPLY_NOTE if pending_m9apply(path, where, run) else ""
    return ("HELD (LAYER-DEFAULT 12-17): " + note + "the kit would route with effective signal ceiling M%d (config.mk MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s; make-line override "
            "MAX_ROUTING_LAYER %s, OT_CONS_SIGNAL_MAX %s; source %s), below the default routing stack M1-M9: M1-M8 is never attempted. %s [%s]"
            % (eff, "M%d" % dec["mx"] if dec["mx"] else "unset (platform default M%d)" % ASAP7_DEFAULT_TOP, "M%d" % dec["cs"] if dec["cs"] else "unset",
               "M%d" % dec["ov_mx"] if dec["ov_mx"] else "none", "M%d" % dec["ov_cs"] if dec["ov_cs"] else "none", dec["source"], HOW_TO, path))


def low_refusal(d, cmd, hosts=(), run=subprocess.run, env=None):
    """-> why this ROUTING command is not admitted for the ceiling of its kit(s), or ''.  A routing command whose kit cannot be read (no config.mk here, on
    none of the named hosts, no kit directory at all) is REFUSED (HOLD-UNREADABLE), never admitted.  There is no exemption (die lanes included)."""
    runs, named = route_runs_ex(cmd), []
    if not any(r for _, r, _s in runs):
        more, named = wrapped_runs(d, cmd, hosts, run)
        runs = runs + more
    if not any(r for _, r, _s in runs):
        return ""
    env = os.environ if env is None else env
    # a scoped (stage-2 sign-off) receipt may apply only to the canonical launcher command; the OT_STAGE state machine is a tripwire here (it can only ADD a hold: if it does
    # not read the canonical command as the stage-2 runner, nothing is admitted)
    stage2 = canonical_stage2_kit(cmd) if all(s2 for _, r, s2 in runs if r) else None
    kits = list(dict.fromkeys(k for k in [d] + [k for k, _, _s in runs] if k))
    del LAST_DECISIONS[:]
    seen, judged = [], 0
    if named and not any(read_config(k, hosts, run)[0].strip() for k in kits):      # a kit mounted into a container, or named in a way expand_script() does not follow
        kits += [k for k in named if k not in kits and os.path.basename(k) != "config.mk"][:WRAP_MAX]
    for k in kits:
        text, _marked, where = read_config(k, hosts, run)
        if not text.strip():
            seen.append(k)
            continue
        judged += 1
        # the runner script(s) the command executes for this kit: each is judged with its own make-line overrides (none named = config.mk alone)
        runners = list(dict.fromkeys(getattr(rr, "runner", None) for rr in runs if rr[1] and (rr[0] or d) == k and getattr(rr, "runner", None))) or [None]
        for rn in runners:
            rtext = read_runner(rn, d, where, hosts, run) if rn else ""
            why = judge_low(text, k, where, env, run, stage2, rtext, rn or "")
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


GRT_0021 = re.compile(r"\[INFO GRT-0021\] Max routing layer:\s*(\S+?)\.?\s*$", re.M)
FINDING_FILE = "GRT_LAYER_FINDING.json"


def effective_layer(kit):
    """-> dict(layer = effective MAX_ROUTING_LAYER as a number (0 = none stated / unreadable), config, override, source, bad) for a kit directory on this host: config.mk
    plus the make-line override of KIT/run_kit.sh (the runner of the kit; the one that ran is not recorded after the fact).  One function for the admission hold, the sign-off
    gate (legacy_gate.grt_layer_check) and the run-time GRT-0021 check"""
    kit = str(kit)
    try:
        with open(os.path.join(kit, "config.mk"), errors="replace") as fh:
            text = fh.read()
    except OSError:
        return {"layer": 0, "config": 0, "override": 0, "source": "no config.mk", "bad": ""}
    rtext, rpath = "", os.path.join(kit, "run_kit.sh")
    try:
        with open(rpath, errors="replace") as fh:
            rtext = fh.read()
    except OSError:
        pass
    dec = ceiling_decision(text, rtext, rpath)
    if dec["bad"]:
        return {"layer": 0, "config": dec["mx"], "override": 0, "source": dec["source"], "bad": dec["bad"]}
    return {"layer": dec["ov_mx"] or dec["mx"], "config": dec["mx"], "override": dec["ov_mx"],
            "source": dec["source"] if dec["ov_mx"] else "config.mk", "bad": ""}


def grt_layer_finding(kit):
    """-> a finding dict when the FIRST GRT-0021 `Max routing layer` of the kit's 5_1_grt.log is not the effective MAX_ROUTING_LAYER, else None (also None when there is no log
    or no stated layer: nothing to compare).  GRT keeps the layer baked into the floorplan ODB, so a make-line / config.mk layer that never reached the router is otherwise
    silent.  Flag only: it never stops a run"""
    eff = effective_layer(kit)
    logs = sorted(glob.glob(os.path.join(glob.escape(str(kit)), "run", "logs", "asap7", "*", "base", "5_1_grt.log")))
    if not logs:
        return None
    try:
        with open(logs[-1], errors="replace") as fh:
            got = GRT_0021.findall(fh.read())
    except OSError:
        return None
    if eff["bad"]:
        return {"finding": "GRT-LAYER-UNREADABLE", "why": "the effective layer cannot be read: " + eff["bad"], "log": logs[-1], "grt_0021": got[0] if got else None}
    if not eff["layer"]:
        return None
    if not got:
        return {"finding": "GRT-LAYER-NO-LINE", "why": "%s has no GRT-0021 Max routing layer line" % logs[-1], "log": logs[-1], "effective": "M%d" % eff["layer"]}
    if got[0] != "M%d" % eff["layer"]:
        return {"finding": "GRT-LAYER-MISMATCH", "log": logs[-1], "effective": "M%d" % eff["layer"], "grt_0021": got[0], "config": eff["config"], "override": eff["override"],
                "source": eff["source"],
                "why": "first GRT-0021 Max routing layer %s != effective M%d (config.mk %s, make-line override %s; source %s): the router did not get the layer the kit asked for "
                       "(the ODB keeps the floorplan layer)" % (got[0], eff["layer"], "M%d" % eff["config"] if eff["config"] else "unset", "M%d" % eff["override"] if eff["override"] else "none", eff["source"])}
    return None


def _file_sha(path):
    import hashlib
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _clean_values(kit):
    """-> (effective layer number, first GRT-0021 layer text) when a GRT log WAS compared and agrees, else None: a stated, readable effective layer, a 5_1_grt.log with a GRT-0021
    line, and the first one equal to it.  A vanished log, an unstated layer or an unreadable override is not 'clean'"""
    eff = effective_layer(kit)
    if eff["bad"] or not eff["layer"]:
        return None
    logs = sorted(glob.glob(os.path.join(glob.escape(str(kit)), "run", "logs", "asap7", "*", "base", "5_1_grt.log")))
    if not logs:
        return None
    try:
        with open(logs[-1], errors="replace") as fh:
            got = GRT_0021.findall(fh.read())
    except OSError:
        return None
    return (eff["layer"], got[0]) if got and got[0] == "M%d" % eff["layer"] else None


def _compared_clean(kit):
    return _clean_values(kit) is not None


CHECKED_FILE = "GRT_LAYER_CHECKED.json"


def grt_layer_checked(kit):
    """-> the record of a kit whose GRT layer WAS checked (a finding of any kind, or a clean comparison), else None (no log / no stated layer = not checked).  This is the evidence the
    hub findings table is written from (tools/autopilot/grt_layer_table.py): finding = clean | GRT-LAYER-MISMATCH | GRT-LAYER-NO-LINE | GRT-LAYER-UNREADABLE"""
    # A kit-wide check cannot select between multiple designs. Keep the existing
    # diagnostic behavior separate and only publish an unambiguous comparison.
    def snapshot():
        logs = glob.glob(os.path.join(glob.escape(str(kit)), "run", "logs", "asap7", "*", "base", "5_1_grt.log"))
        if len(logs) != 1:
            return None
        log = logs[0]
        configs = {name: _file_sha(os.path.join(kit, name)) for name in ("config.mk", "run_kit.sh")
                   if os.path.isfile(os.path.join(kit, name))}
        return dict(log=log, log_rel=os.path.relpath(log, kit), log_sha256=_file_sha(log),
                    log_mtime_ns=os.stat(log).st_mtime_ns, config_shas=configs)

    before = snapshot()
    if not before:
        return None
    f = grt_layer_finding(kit)
    if f:
        rec = {"finding": f["finding"], "effective": f.get("effective") or "", "grt_0021": f.get("grt_0021") or ""}
    else:
        c = _clean_values(kit)
        rec = {"finding": "clean", "effective": "M%d" % c[0], "grt_0021": c[1]} if c else None
    # A GRT-only diagnostic is useful locally. Export only a comparison
    # captured alongside a stable final database, never a later replacement.
    if rec:
        design = before["log_rel"].split(os.sep)[3]
        final = os.path.join(kit, "run", "results", "asap7", design, "base", "6_final.odb")
        if os.path.islink(final):
            rec["final_odb_why"] = "6_final.odb is a symlink"
        elif not os.path.isfile(final):
            rec["final_odb_why"] = "6_final.odb did not exist when the check ran (the wrapped make stopped at GRT)"
        else:
            st = os.stat(final)
            if st.st_mtime_ns < before["log_mtime_ns"]:
                rec["final_odb_why"] = "6_final.odb is older than the GRT log (not made by this run)"
            else:
                digest = _file_sha(final)
                now = os.stat(final)
                if os.path.samestat(st, now) and st.st_ctime_ns == now.st_ctime_ns:
                    rec["final_odb_sha256"] = digest
                else:
                    rec["final_odb_why"] = "6_final.odb changed while it was hashed"
    if rec and before == snapshot():
        return dict(rec, **before, log_mtime=before["log_mtime_ns"] / 1e9)
    return None


def write_finding(kit):
    """print a loud OT_GRT_LAYER_FINDING line and write KIT/GRT_LAYER_FINDING.json for a finding; -> the finding or None.  Never raises.  The record is written to a new file and
    renamed over the name (a symlink named GRT_LAYER_FINDING.json is replaced, its target is never written); an earlier finding is removed only by a run that was compared and is
    clean (a vanished log is not a clean run: the finding stays)"""
    try:
        f = grt_layer_finding(kit)
        path = os.path.join(str(kit), FINDING_FILE)
        rec = grt_layer_checked(kit)                          # None = not checked: no CHECKED record is written (a stale one is not refreshed either)
        if rec:
            try:
                _write_json_atomic(os.path.join(str(kit), CHECKED_FILE), dict(rec, schema="opentallas.grt_layer_checked.v1", checked="yes",
                                                                              utc=time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())))
            except OSError as e:
                print("OT_GRT_LAYER_FINDING WRITE-ERROR %s: %s (the checked record is NOT written)" % (CHECKED_FILE, e))
        if f:
            print("OT_GRT_LAYER_FINDING %s: %s" % (f["finding"], f["why"]))
            try:
                _write_json_atomic(path, dict(f, schema="opentallas.grt_layer_finding.v1"))
            except OSError as e:                              # e.g. the name is a directory: the finding stands, loudly not recorded
                print("OT_GRT_LAYER_FINDING WRITE-ERROR %s: %s (the finding above is NOT recorded)" % (path, e))
        elif _compared_clean(kit):
            try:
                os.remove(path)                                # a clean run replaces an earlier run's finding: a stale M8 finding must not survive an M9 re-run (a link is removed, not followed)
            except FileNotFoundError:
                pass
        return f
    except Exception as e:                                   # a flag, never a stop
        print("OT_GRT_LAYER_FINDING CHECK-ERROR %s: %s" % (type(e).__name__, e))
        return None


def _write_json_atomic(path, obj):
    """write obj as JSON to a fresh temp file of the same directory (tempfile.mkstemp: O_EXCL, a planted name or symlink is never followed) and rename it over `path` (a symlink
    at `path` is replaced, its target untouched).  The temp file is removed when the rename fails (e.g. `path` is a directory), and the error is raised"""
    import tempfile
    fd, tmp = tempfile.mkstemp(prefix=os.path.basename(path) + ".tmp", dir=os.path.dirname(path) or ".")
    try:
        with os.fdopen(fd, "w") as fh:
            json.dump(obj, fh, indent=1)
            fh.write("\n")
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


ACCEPT_FILE = "GRT_LAYER_ACCEPTED.json"
ALLOW_ENV = "OT_ALLOW_LAYER_MISMATCH"


def _layer_n(text):
    m = re.fullmatch(r"M(\d+)", str(text or "").strip())
    return int(m.group(1)) if m else 0


def _accepted(kit, f):
    """-> the recorded reason when KIT/GRT_LAYER_ACCEPTED.json accepts THIS mismatch (same GRT-0021 layer and effective layer), else ''.  A resume after the override does not re-trip"""
    try:
        with open(os.path.join(str(kit), ACCEPT_FILE)) as fh:
            rec = json.load(fh)
        if rec.get("grt_0021") == f.get("grt_0021") and rec.get("effective") == f.get("effective") and str(rec.get("reason", "")).strip():
            return str(rec["reason"]).strip()
    except (OSError, ValueError, AttributeError):
        pass
    return ""


def accept_mismatch(kit, f, reason, how):
    """record the reason a GRT-0021 layer below the effective one is accepted (written to a new file and renamed over the name)"""
    _write_json_atomic(os.path.join(str(kit), ACCEPT_FILE),
                       {"schema": "opentallas.grt_layer_accept.v1", "grt_0021": f.get("grt_0021"), "effective": f.get("effective"), "reason": reason.strip(), "how": how,
                        "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime())})


def grt_layer_gate(kit, env=None):
    """the pre-detailed-route hold (COORD 12-17: default routing M1-M9, never M8; a global route that really ran below the layer the kit asked for must not spend hours of
    detail route first).  -> (rc, text): rc 3 = HOLD, only for a real MISMATCH whose GRT-0021 layer is BELOW the effective layer; everything else prints (advisory) and continues:
    no finding (silent), NO-LINE / UNREADABLE (a log without GRT-0021 may be a legitimate early state), a router layer ABOVE the effective one.  Exemptions, each recorded: a recorded
    low-stack reason of the kit, an accepted M10-M11 exception unit (effective M10 / M11, GRT at M9 or above), OT_ALLOW_LAYER_MISMATCH=<reason> (a non-blank reason is recorded in
    KIT/GRT_LAYER_ACCEPTED.json; a blank value is no override), an earlier acceptance of the same mismatch.  Writes the finding file"""
    env = os.environ if env is None else env
    f = grt_layer_finding(kit)
    path = os.path.join(str(kit), FINDING_FILE)
    if not f:
        return 0, ""
    try:
        _write_json_atomic(path, dict(f, schema="opentallas.grt_layer_finding.v1"))
    except OSError as e:
        print("OT_GRT_LAYER_FINDING WRITE-ERROR %s: %s (the finding below is NOT recorded)" % (path, e))
    head = "OT_GRT_LAYER_GATE %s: %s" % (f["finding"], f["why"])
    if f["finding"] != "GRT-LAYER-MISMATCH":
        return 0, head + " (advisory: detailed route continues)"
    got, eff = _layer_n(f.get("grt_0021")), _layer_n(f.get("effective"))
    if not got or not eff:
        return 0, head + " (advisory: a layer is not M<n>; detailed route continues)"
    if got >= eff:
        return 0, head + " (advisory: the router ran at or above the layer the kit asked for)"
    why = _accepted(kit, f)
    if why:
        return 0, head + " (accepted earlier: %s)" % why
    low = low_stack_reason(str(kit), "local", env)
    if low:
        return 0, head + " (accepted: the kit records a low-stack reason: %s)" % low
    if eff in (EXCEPTION_TOP - 1, EXCEPTION_TOP) and got >= FREE_TOP and admits(exceptions(), kit):
        return 0, head + " (accepted: M10-M11 exception unit, router at M%d)" % got
    if eff in (EXCEPTION_TOP - 1, EXCEPTION_TOP) and got >= FREE_TOP and stack13_windows(str(kit), eff, "local"):
        return 0, head + " (accepted: M10-M11 on a stack13 kit with proven windows, OWNER 12-23 no longer an exception, router at M%d)" % got
    reason = str(env.get(ALLOW_ENV, "")).strip()
    if reason:
        try:
            accept_mismatch(kit, f, reason, "env " + ALLOW_ENV)
        except OSError as e:                              # an unrecorded override is no override: the hold stands, loudly
            return 3, "OT_GRT_LAYER_HOLD GRT-LAYER-MISMATCH: %s: %s is set but the acceptance cannot be recorded in %s (%s); detailed route refused" % (f["why"], ALLOW_ENV, ACCEPT_FILE, e)
        return 0, head + " (accepted by %s: %s; recorded in %s)" % (ALLOW_ENV, reason, ACCEPT_FILE)
    return 3, ("OT_GRT_LAYER_HOLD GRT-LAYER-MISMATCH: %s: the global route ran at M%d, below the layer the kit asked for (M%d): detailed route refused before it starts.  To go on: regenerate / "
               "re-floorplan with the layer set (the ODB keeps the floorplan layer), or accept it with a reason: %s='<reason>' in the environment of the launch, or "
               "`ot_m12_hold.py grt-layer-accept KIT '<reason>'`" % (f["why"], got, eff, ALLOW_ENV))


def main(argv=None):
    """explain what ot-run admission would say about a command, without launching anything:
      ot_m12_hold.py [--dir D] [--hosts h1,h2] [--env KEY=VAL ...] -- CMD...      prints ADMITTED or the HELD text; exit 0 admitted, 3 held"""
    import sys
    a = list(sys.argv[1:] if argv is None else argv)
    if a[:1] == ["grt-layer-gate"] and len(a) == 2:         # ot_m12_hold.py grt-layer-gate KIT: sourced at the top of detail_route.tcl; exit 3 = hold
        rc, text = grt_layer_gate(a[1])
        if text:
            print(text)
        return rc
    if a[:1] == ["grt-layer-accept"] and len(a) >= 2:       # ot_m12_hold.py grt-layer-accept KIT REASON...: record the reason the mismatch of this kit's log is accepted
        f = grt_layer_finding(a[1])
        if not f or f.get("finding") != "GRT-LAYER-MISMATCH" or not " ".join(a[2:]).strip():
            print("grt-layer-accept: nothing to accept (no MISMATCH finding for %s) or a blank reason" % a[1])
            return 2
        try:
            accept_mismatch(a[1], f, " ".join(a[2:]), "grt-layer-accept")
        except OSError as e:
            print("grt-layer-accept: cannot record the acceptance in %s: %s" % (os.path.join(a[1], ACCEPT_FILE), e))
            return 2
        print("GRT_LAYER_ACCEPTED recorded in %s: %s" % (os.path.join(a[1], ACCEPT_FILE), " ".join(a[2:]).strip()))
        return 0
    if a[:1] == ["grt-layer"] and len(a) == 2:              # ot_m12_hold.py grt-layer KIT: the run-time GRT-0021 check (grt183_make.sh, after a successful GRT); exit 0 always
        write_finding(a[1])
        return 0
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
    for n in LAST_DECISIONS:
        print(n)
    print(why or "ADMITTED")
    return 3 if why else 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
