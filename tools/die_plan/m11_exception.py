#!/usr/bin/env python3
"""m11_exception: append one evidenced row to lanes/M10-M11-EXCEPTIONS.tsv (M11-EXC, COORD 12-17).

OWNER 12-08: a stack13 kit routes on M10 / M11 only when its unit is listed in lanes/M10-M11-EXCEPTIONS.tsv (the M9 fix was
tried and failed); tools/fleet/ot_m12_hold.py is the admission hold that reads it.  Nothing in the repo wrote that file:
lanes/OLD-STACK.tsv (tools/die_plan/layers_measured.py) lists counted archived databases, never a stack13 M11 ARM.  This tool
is the writer for arms, and it writes a row only from evidence it reads itself:

    m11_exception.py add --kit K --host H --m9-kit K9 [--m9-host H9] --m9-fail-cite PATH:LINE [--m9-fail-host HC] --coord-ref ID [--unit U] [--owner O] [--die D]
                         [--db SHA12] [--file PATH] [--dry-run]

It REFUSES (exit 2, one `REFUSED (<code>): ...` line) unless all of these hold:
  (a) STACK13      the kit config.mk's last MAX_ROUTING_LAYER is M10 or M11 (ot_m12_hold.LAYER), and it carries a
                   `# STACK13 BEGIN` .. `# STACK13 END` block whose TECH_LEF is stack13.lef, which is also the last
                   TECH_LEF of the file (ot_m12_hold.is_stack13)
  (b) GRT-LOG      run/logs/asap7/*/base/5_1_grt.log (else 5_1_grt.tmp.log) exists
      GRT-STALE    and routed THIS config: the log is newer than config.mk, or (COORD 12-17) config.mk differs from a
                   config.mk.pre-armsetting-* snapshot older than the log ONLY by `# ARM-SETTING` comment + `export KEY = VAL`
                   pairs on keys outside PROTECTED (check_fresh); every excluded line and the sha256 of the set go in the row
      GRT-LAYER    and its last `[INFO GRT-0021] Max routing layer: Mn` names the config.mk layer
  (c) GRT-CONG     after that line, `[INFO GRT-0096] Final congestion report:` is followed by a table with a `Total` line
  (d) M9-PAIR      the M9 comparison kit has MAX_ROUTING_LAYER = M9 and a macro placement file with the SAME sha256; both
                   kits set MACRO_PLACEMENT_TCL to a fixed file, and the M10/M11 kit's file is not newer than its GRT log
                   and the same PLACE_DENSITY (a mismatch names both values); AND, for a full row, SAME BASE: the cited M9 run
                   routed the M11 kit's own placed database (sha256 of 4_cts.odb equal in both kits, the M9 kit's not newer
                   than the cited log; the cite must be a log of the M9 kit) -- a route-only M9 GRT re-run on a copy of it.
                   M9 resume.json must start at GRT with floorplan through CTS reused, predate or match the log, and have
                   no newer stage 1-4 outputs. The last GRT-0021 must name M9. Both CTS hashes go in the row.
  (e) M9-FAIL      COORD 12-17: --m9-fail-cite PATH:LINE proves M9 FAILED on that placement: a GRT-0096 line of the M9 kit's
                   own 5_1_grt[.tmp].log whose Total overflow is > 999 (or, for a provisional row, a lanes/CANCEL-DESIGN-FAIL.tsv row
                   whose host and type are the M9 kit's, stage 5_1_grt, overflow > 999); newer than the M9 config.mk.  A FULL row
                   cannot be cited by a CANCEL row: it is not a log of the M9 kit, so the same-base rule (d) refuses it
  UNIT / DUP       the unit is the arm dir or the kit dir (see below), and no row of the file already has it in column 0

OWNER WAIVER (S81-LEAF-OVF 12-18, OWNER "go with M11 immediately" for t72; COORD-authorised): an M9 GRT that the kit's own
overflow stop ends (exit 21) before the hub watchdog cancels it leaves neither a GRT-0096 report nor a CANCEL-DESIGN-FAIL row, so (e)
has nothing to cite.  `--owner-waiver "OWNER MM-DD"` replaces (e), and ONLY (e), by (e') and two hub-side proofs (#287 review: a
free-text flag proved nothing, so the writer now checks what the flag names):
  (e') M9-STOP     --m9-stop-cite PATH:LINE and --m9-stop-overflow N: PATH is the M9 kit's own newest GRT log; LINE is its LAST
                   `[INFO GRT-913x] OT congestion iteration i/n: 2D overflow X` line, X == N and X > 999, no GRT-0096 report after
                   it (the run stopped; a finished run is cited with --m9-fail-cite), the last GRT-0021 before it names M9, and the
                   log is newer than the M9 config.mk; AND the kit's runner log KIT/run_grt.log shows WHY it stopped: its last
                   OT_GRT_STOP line is `OT_GRT_STOP grt_overflow: stage rc N -> 21 (no re-run)` (the overflow gate of
                   grt183_make.sh, not an OOM, a manual stop or a lost host), its last congestion iteration before that marker is
                   byte-equal to the cited line (same run), and it is not older than the cited GRT log.
  REF              the flag value is ONLY the pinned form `OWNER MM-DD`, and the HUB's OWNER-RULES-1206.md must hold (anywhere in the
                   file: it is append-only, an entry does not age out) a one-line entry `- YYYY-MM-DD OWNER ...` of that date with a
                   sentence that ALLOWS M10 / M11 (`go with M10|M11`, `M10|M11 is allowed`, `M10-M11 allowed`) and no allowing
                   sentence of it, nor any of the two sentences before and after it, carries a negation or a deferral / condition (not / never
                   / no / forbid / hold / stop / wait / later / but / once / after / if / until / unless ...).  This FAILS CLOSED: a future legitimate
                   entry that words the allowance with such a word is refused, so its author words it plainly (`go with M11 for <unit>`)
  AUTH             and the HUB's lanes/M11-WAIVER-AUTH.tsv (append-only, written by COORD, never by this tool) must hold a row
                   `unit, m9_cite, m9_log_sha256, m9_ot_unit, expiry_utc, ref` for THIS unit, THIS --m9-stop-cite string, THIS ref and
                   THIS sha256 of the cited log, whose expiry has not passed.  The row's m9_ot_unit is bound to the M9 kit by its ot-run
                   status record (bind_unit, as the CANCEL-DESIGN-FAIL path does).  One use per unit: DUP refuses a second row.
  HUB              The rules and waiver ledger stay on the pinned hub. The ot-run record also defaults to the hub.
                   --launch-host may select a different ot-run client, only one of LAUNCH_HOSTS (the hub and the fleet build hosts). Its record must identify that machine's short
                   hostname, which can differ from its SSH alias. All waiver files use absolute paths.
  LIMIT            honestly: a lane that runs as the hub's uid can append to ANY hub ledger, this one included (no per-lane identity
                   exists in this system, and a secret the verifier must read is not a boundary either).  The control is DETECTIVE: the
                   row records the sha256 of the authorisation line, the line number, and the hub commit that introduced that line
                   (git log -S of the ledger; `none` when it is uncommitted), and COORD audits every waiver row against the ledger
                   (hourly).  This is NOT an access control.
Every other check (a)-(d), UNIT and DUP still applies.  The row is LABELLED: counted `arm (not counted; basis=OWNER-WAIVER)`
(still an ARM row, so ot_m12_hold grants it, and still not counted by tally_marks) and its reason starts
`basis=OWNER-WAIVER ref=<REF>; M9 stop evidence <path:line>`, and names the authorisation row (line, sha256, hub commit), the bound unit
and the sha256 of the cited GRT log and of run_grt.log, so count / audit tools can tell a waiver from an evidenced M9 failure.
Without --owner-waiver nothing changes.

PROVISIONAL ROW (P9 12-18, R84; reviews 12-19): `add --provisional "OWNER MM-DD" --unit U [--write]` writes the row BEFORE the M11 kit has run, from the
M9 failure alone: (a) STACK13, (d) the M9 pair with the SAME macro placement sha256 and density, (e) --m9-fail-cite, and the pinned owner ref against
the hub's OWNER-RULES.  It skips (b)/(c): the M11 kit has no GRT yet.  --unit is required and is the arm dir or kit dir of --kit (never `kit`).
The row is counted `arm (not counted; basis=PROVISIONAL)` and ends in `[bind kit=PATH sha=SHA256 expires=UTC]`, the LAST token of its reason (the
writer refuses `[bind` anywhere else; the readers take only a last, single bind): the hold (ot_m12_hold.exceptions) admits only that kit dir (or the
arm dir whose gen/ holds only it) and stack13_postgen (--exceptions FILE, the same reader) grants only that kit while its macro placement still has the
bound sha256, for 48 h.  The ledger is append-only: a later full `add` (the kit's own GRT, same macro_place sha256) or `strike --unit U --why TEXT --write`
appends a row and the last row of a unit decides; a .bak-m11exc copy is taken first.  A struck or provisional sha256 cannot be re-added as provisional
under another token or in a copied arm dir.  A provisional row is never a count.
  --legacy-m12-sha256 SHA256 is opt-in for a distinct provisional M11 arm beside one historical counted M12 type.
  Use the full OLD-STACK.tsv database SHA and the matching --die. Save stdout from the dry run. Only after COORD
  approves that exact row, repeat with --write --reviewed-row FILE. The reviewed expiry is preserved. This does
  not authorize a write, grant the type, count a new database or alter the old M12 row.
  SSH / RACE       a host that cannot be read, or a file changed by another writer during the append, writes nothing

ADMISSION TOKEN.  ot_m12_hold.judge() admits a kit when ANY component of its path equals a listed unit, and
ot_m12_hold.exceptions() grants only ARM rows (layer M10/M11, counted "arm ..."), which is what this tool writes.  The
default token is the arm directory, the component above gen/ (e.g. c1x_t6.m11b for .../c1x_t6.m11b/gen/dsdv_slice_c1x_C__t6):
it is in the judged path whether the lane launches the arm root or gen/<unit>, and it admits that arm only.  --unit may
instead name the kit directory (dsdv_slice_c1x_C__t6), which admits every stack13 M10/M11 kit of that unit on every host.
No other token is accepted: a generic component (gen, run, a home dir) would admit every M10/M11 kit.

The row is written in the header's column order (unit, layer, reason, owner, counted, die, db_sha12): reason holds the
evidence (GRT-0021 path:line, GRT-0096 Total resource/demand/usage H/V/total path:line, macro placement sha256, the M9 kit
and its GRT Total if it has one, the coord ref); counted is `arm (not counted)`; db_sha12 is `-` until a routed DB exists.
The append is atomic (temp file + rename, under a flock of the directory); the bytes of every existing row are kept as they
are.  Read-only on the build hosts: the kit is read locally, else over `ssh HOST`."""
import argparse
import calendar
import csv
import fcntl
import glob as globmod
import hashlib
import importlib.util
import json
import os
import re
import shlex
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def _load_hold():
    """tools/fleet/ot_m12_hold.py, the admission hold this tool writes for: beside this file (a flat tool copy) or in ../fleet"""
    here = Path(__file__).resolve().parent
    for p in (here / "ot_m12_hold.py", here.parent / "fleet" / "ot_m12_hold.py"):
        if p.is_file():
            spec = importlib.util.spec_from_file_location("ot_m12_hold", p)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            return m
    raise ImportError("ot_m12_hold.py not found beside %s or in ../fleet" % here)


HOLD = _load_hold()
COLUMNS = ("unit", "layer", "reason", "owner", "counted", "die", "db_sha12")
STACK13_BLOCK = re.compile(r"^# STACK13 BEGIN\b.*?^# STACK13 END\b", re.M | re.S)
MACRO_TCL = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?MACRO_PLACEMENT_TCL\s*[:?]?=\s*(\S+)\s*$", re.M)
GRT_LAYER = re.compile(r"^\[INFO GRT-0021\] Max routing layer: (M\d+)")      # anchored: a quoted / commented line is not the tool's
GRT_CONG = "[INFO GRT-0096] Final congestion report:"
TOTAL = re.compile(r"^Total\s+(\d+)\s+(\d+)\s+([\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)\s*$")
GRT_LOGS = ("run/logs/asap7/*/base/5_1_grt.log", "run/logs/asap7/*/base/5_1_grt.tmp.log")
# the hub's own watchdog cancel table: a CANCEL-DESIGN-FAIL cite must resolve to one of these on its host, never any readable file
HUB_CANCEL = ("~/coord/lanes/CANCEL-DESIGN-FAIL.tsv", "/srv/opentallas-scratch2/claude/hub-coord/lanes/CANCEL-DESIGN-FAIL.tsv")
# ot-run's status records on the launching host: {"unit": "oth-...", "cmd": "... --hosts H ... run_kit.sh KIT grt ..."}
OT_STATUS_DIR = "~/.local/state/ot-status"
DENSITY = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?PLACE_DENSITY\s*[:?]?=\s*(\S+)\s*$", re.M)
OVERFLOW = re.compile(r"overflow (\d+)(?:\s*->\s*(\d+))?")
M9_FAIL_GATE = 999                  # COORD 12-17: an M9 overflow above this is a failed M9 route
M9_STOP = re.compile(r"^\[INFO GRT-913[02]\] OT congestion iteration (\d+)/(\d+): 2D overflow (\d+) ")   # anchored: the tool's own line
STOP_MARK = re.compile(r"^OT_GRT_STOP grt_overflow: stage rc -?\d+ -> 21 \(no re-run\)$")   # grt183_make.sh's overflow-stop line
RUN_GRT_LOG = "run_grt.log"             # the stage runner log beside config.mk (run_kit.sh: the grt183_make.sh output)
WAIVER_REF = re.compile(r"^OWNER (\d{2})-(\d{2})$")           # the only form --owner-waiver takes
HUB_HOST, HUB_HOSTNAME = "intel2", "tolerant-swine"         # the hub (ssh alias, its own hostname): rules and waiver ledger stay here
# ABSOLUTE paths only: a `~` would expand from the CALLER's $HOME, and HOME=/tmp/x would bring a fake rules file / ledger / status dir
HUB_OWNER_RULES = ("/srv/opentallas-scratch2/claude/hub-coord/OWNER-RULES-1206.md",)
HUB_WAIVER_AUTH = ("/srv/opentallas-scratch2/claude/hub-coord/lanes/M11-WAIVER-AUTH.tsv",)
HUB_OT_STATUS = "/home/ubuntu/.local/state/ot-status"
LAUNCH_OT_STATUS = HUB_OT_STATUS
AUTH_COLUMNS = ("unit", "m9_cite", "m9_log_sha256", "m9_ot_unit", "expiry_utc", "ref")
HOST_OK = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")             # used with fullmatch: a trailing newline is not a host name
ALLOW = re.compile(r"\bgo with M1[01]\b|\bM1[01] (?:is )?allowed\b|\bM10-M11 allowed\b", re.I)
NEG_WINDOW = 2                       # sentences each side of the allowing one; NOT the whole entry (the real 12-18 entry ends in `never requested` / `not`)
NEGATION = re.compile(r"\b(?:not|never|no|none|cannot|\w+n['’]t|without|against|hold|stop|wait|later|but|once|after|if|until|forbid\w*|den(?:y|ied)|disallow\w*|prohibit\w*|refus\w*|ban(?:ned)?|bar(?:red)?|reject\w*|unless|except|yet)\b", re.I)
WAIVER_BASIS = "basis=OWNER-WAIVER"
WAIVER_COUNTED = "arm (not counted; %s)" % WAIVER_BASIS
PROVISIONAL_BASIS = HOLD.PROVISIONAL_MARK          # P9 12-18: a row written before the M11 kit's own GRT exists
PROVISIONAL_HOURS = 48                              # a provisional row grants for at most this long (UTC expiry in its [bind ...])
PROVISIONAL_COUNTED = "arm (not counted; %s)" % PROVISIONAL_BASIS
# OWNER 12-21 "go with M11 for all unrouted types": an arm row for a type that has NO routed stage-1 record yet, so it has no M9 pair to show.  Counts nothing (arm rows never count);
# bound to its kit and 48 h like a provisional row (ot_m12_hold.BOUND_BASES makes the hold enforce that).
UNROUTED_BASIS = "basis=OWNER-M11-UNROUTED"
UNROUTED_COUNTED = "arm (not counted; %s)" % UNROUTED_BASIS
STRUCK_COUNTED = "struck (not counted; basis=PROVISIONAL-STRUCK)"   # no longer starts with "arm": the hold and postgen grant nothing
ARM_LABEL = "# ARM-SETTING"
ARM_EXPORT = re.compile(r"^\s*export\s+([A-Za-z_]\w*)\s*=\s*\S.*$")
ASSIGN_KEY = re.compile(r"^\s*(?:override\s+)?(?:export\s+)?([A-Za-z_]\w*)\s*[:?+]?=")
# never excludable by an ARM-SETTING label: they define the layer stack GRT routed on and the placement the M9 pair is judged on
PROTECTED = frozenset({"MAX_ROUTING_LAYER", "MIN_ROUTING_LAYER", "TECH_LEF", "KLAYOUT_TECH_FILE", "KLAYOUT_DRC_FILE", "RCX_RULES",
                       "PLACE_DENSITY", "MACRO_PLACEMENT_TCL", "MAKE_TRACKS", "CORE_AREA", "DIE_AREA", "CORE_UTILIZATION",
                       "ROUTING_LAYER_ADJUSTMENT", "PDN_TCL", "IO_CONSTRAINTS"})
TABLE_SPAN = 40                     # lines after GRT-0096 in which the Total row must appear (the real table is ~15)


def _now():
    return time.time()


class Refused(Exception):
    def __init__(self, code, msg):
        super().__init__("REFUSED (%s): %s" % (code, msg))
        self.code = code


class Fs:
    """read-only access to one kit: local when host is '' / localhost, else over ssh"""

    def __init__(self, host="", run=subprocess.run):
        self.host = "" if host in (None, "", "localhost") else host
        if self.host and not HOST_OK.fullmatch(self.host):
            raise Refused("SSH", "host %r is not a plain host name (^[A-Za-z0-9][A-Za-z0-9._-]*$): it would reach ssh as an option" % host)
        self.run = run

    def where(self, path):
        return "%s:%s" % (self.host, path) if self.host else path

    def _ssh(self, cmd):
        try:
            r = self.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "--", self.host, cmd],
                         capture_output=True, timeout=120)
        except (OSError, subprocess.SubprocessError) as e:
            raise Refused("SSH", "cannot read %s: %s" % (self.host, e))
        if r.returncode == 255:
            raise Refused("SSH", "ssh %s failed (rc 255): %s" % (self.host, (r.stderr or b"")[-200:]))
        return r.returncode, r.stdout if isinstance(r.stdout, bytes) else (r.stdout or "").encode()

    def read(self, path):
        """bytes, or None when absent"""
        if not self.host:
            try:
                return Path(path).read_bytes()
            except OSError:
                return None
        rc, out = self._ssh("cat %s" % shlex.quote(path))
        return out if rc == 0 else None

    def mtime(self, path):
        if not self.host:
            try:
                return os.stat(path).st_mtime
            except OSError:
                return None
        rc, out = self._ssh("stat -c %%Y %s" % shlex.quote(path))
        try:
            return float(out.decode().strip()) if rc == 0 else None
        except ValueError:
            return None

    def sha256(self, path):
        """sha256 hex of an existing file on this host, or None (absent).  A placed database is ~0.5-1 GB: hashed by sha256sum on the host that holds it, never read through ssh"""
        if not self.host:
            try:
                h = hashlib.sha256()
                with open(path, "rb") as fh:
                    for chunk in iter(lambda: fh.read(1 << 20), b""):
                        h.update(chunk)
                return h.hexdigest()
            except OSError:
                return None
        try:
            r = self.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", "--", self.host, "nice -n 19 sha256sum -- %s" % shlex.quote(path)],
                         capture_output=True, timeout=1800)
        except (OSError, subprocess.SubprocessError) as e:
            raise Refused("SSH", "cannot hash %s on %s: %s" % (path, self.host, e))
        if r.returncode == 255:
            raise Refused("SSH", "ssh %s failed (rc 255): %s" % (self.host, (r.stderr or b"")[-200:]))
        out = (r.stdout if isinstance(r.stdout, str) else (r.stdout or b"").decode(errors="replace")).split()
        return out[0] if r.returncode == 0 and out and re.fullmatch(r"[0-9a-f]{64}", out[0]) else None

    def _remote_path(self, path):
        """a path for a remote shell: a leading ~/ becomes "$HOME"/ (expanded by the remote shell), the rest is quoted"""
        return '"$HOME"/' + shlex.quote(path[2:]) if path.startswith("~/") else shlex.quote(path)

    def realpath(self, path):
        """the resolved path of an EXISTING file or dir on this host, or None"""
        if not self.host:
            p = os.path.expanduser(path)
            return os.path.realpath(p) if os.path.exists(p) else None
        rc, out = self._ssh("realpath -e -- %s" % self._remote_path(path))
        got = out.decode(errors="replace").strip()
        return got if rc == 0 and got else None

    def grep_json(self, text, d):
        """(path, bytes) of every *.json directly in d on this host that contains `text` literally"""
        if not self.host:
            out = []
            for f in sorted(globmod.glob(os.path.join(globmod.escape(os.path.expanduser(d)), "*.json"))):
                try:
                    b = Path(f).read_bytes()
                except OSError:
                    continue
                if text.encode() in b:
                    out.append((f, b))
            return out
        # find -exec, not a */*.json glob: the hub's ot-status holds >100k records, past the argument-list limit
        rc, out = self._ssh("find %s -maxdepth 1 -name '*.json' -type f -exec grep -lF -- %s {} + 2>/dev/null; true"
                            % (self._remote_path(d), shlex.quote(text)))
        files = [ln for ln in out.decode(errors="replace").split("\n") if ln]
        return [(f, self.read(f) or b"") for f in files]

    def line_origin(self, path, line):
        """the hub commit that first added `line` to the git-tracked file `path` (git log -S, oldest), or 'none'"""
        d, f = os.path.dirname(path), os.path.basename(path)
        cmd = "git -C %s log --format=%%H -S%s -- %s 2>/dev/null | tail -n 1" % (
            self._remote_path(d) if self.host else shlex.quote(os.path.expanduser(d)), shlex.quote(line), shlex.quote(f))
        if self.host:
            _, out = self._ssh(cmd)
        else:
            out = subprocess.run(["sh", "-c", cmd], capture_output=True).stdout
        return out.decode(errors="replace").strip() or "none"

    def glob(self, pattern_rel, root):
        """files matching root/pattern_rel (only the pattern globs, not the root)"""
        if not self.host:
            return sorted(globmod.glob(os.path.join(globmod.escape(root), pattern_rel)))
        rc, out = self._ssh("for p in %s/%s; do [ -f \"$p\" ] && printf '%%s\\n' \"$p\"; done; true"
                            % (shlex.quote(root), pattern_rel))
        return sorted(ln for ln in out.decode(errors="replace").split("\n") if ln)


def is_cong(line):
    """a GRT-0096 final congestion report line as the tool writes it: at the start of the line, never a quoted or commented copy"""
    return line.startswith(GRT_CONG)


def kit_text(fs, kit):
    raw = fs.read(os.path.join(kit, "config.mk"))
    if raw is None:
        raise Refused("NO-CONFIG", "no config.mk at %s" % fs.where(os.path.join(kit, "config.mk")))
    return raw.decode(errors="replace")


def check_stack13(text, where):
    """(a) -> 'M10' / 'M11'"""
    eff, n, cs = HOLD.effective_ceiling(text)
    if n not in (10, 11):
        raise Refused("STACK13", "%s MAX_ROUTING_LAYER is %s, not M10 or M11" % (where, "M%d" % n if n else "unset"))
    if eff != n:
        raise Refused("STACK13", "%s routes at M%d, not M%d: OT_CONS_SIGNAL_MAX = M%d caps the signal layers" % (where, eff, n, cs))
    blocks = STACK13_BLOCK.findall(text)
    if not blocks or not any(HOLD.is_stack13(b) for b in blocks):
        raise Refused("STACK13", "%s has no '# STACK13 BEGIN' .. '# STACK13 END' block with TECH_LEF stack13.lef" % where)
    if not HOLD.is_stack13(text):
        raise Refused("STACK13", "%s: the last TECH_LEF of the file is not stack13.lef (a later line overrides the block)" % where)
    return "M%d" % n


def grt_log(fs, kit):
    """the newest of every 5_1_grt.log / 5_1_grt.tmp.log under the kit (a rerun's tmp log beats an older final log)"""
    found = [f for pat in GRT_LOGS for f in fs.glob(pat, kit)]
    if not found:
        raise Refused("GRT-LOG", "no %s under %s" % (" or ".join(GRT_LOGS), fs.where(kit)))
    return max(found, key=lambda f: (fs.mtime(f) or 0, f.endswith(".tmp.log")))


def grt_total(lines, start):
    """the first GRT-0096 at or after line index `start` and its Total row -> (cong_lineno, total_lineno, numbers) or None"""
    for i in range(start, len(lines)):
        if is_cong(lines[i]):
            for j in range(i + 1, min(len(lines), i + 1 + TABLE_SPAN)):
                m = TOTAL.match(lines[j].strip())
                if m:
                    return i + 1, j + 1, m.groups()
                if is_cong(lines[j]):
                    break
            return None
    return None


def assignments(text):
    """the routing-relevant lines of a config.mk: EVERY non-blank, non-comment line, whitespace-normalised, in order.
    Every export can be read by a flow script (GRT, placement, the pre/post GRT hooks read OT_* names), so no export is
    assumed irrelevant; comments are not read by make and do not count (the STACK13 markers are checked on their own)."""
    return [" ".join(ln.split()) for ln in (text or "").split("\n") if ln.strip() and not ln.lstrip().startswith("#")]


def arm_settings(text, where):
    """the ARM-SETTING-labelled pairs of a config.mk -> [(comment line, export line, key)].  A pair is a `# ARM-SETTING ...`
    comment IMMEDIATELY followed by one `export KEY = VAL` line; any other shape is refused (a label must never hide a line
    it does not sit directly on).  A label on a protected key (layer stack, placement) is refused: never excludable."""
    lines = (text or "").split("\n")
    out = []
    for i, ln in enumerate(lines):
        if not ln.lstrip().startswith(ARM_LABEL):
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        m = ARM_EXPORT.match(nxt)
        if not m:
            raise Refused("GRT-STALE", "%s line %d: an ARM-SETTING label not followed by one 'export KEY = VAL' line (%r)"
                          % (where, i + 1, nxt[:80]))
        if m.group(1) in PROTECTED:
            raise Refused("GRT-STALE", "%s line %d: ARM-SETTING on %s, which is never excludable (layer stack / placement "
                          "the GRT run and the M9 pair are judged on)" % (where, i + 2, m.group(1)))
        out.append((ln.rstrip(), nxt.rstrip(), m.group(1)))
    return out


def check_fresh(fs, kit, log, text):
    """(b) GRT-STALE: did the GRT run route THIS config? -> evidence text for the row.
    1. file time: the GRT log is newer than config.mk -> fresh.
    2. else content: a snapshot kit/config.mk.pre-armsetting-* whose mtime predates the GRT log (so its content is what the
       run read) must equal the current config.mk once the ARM-SETTING pairs are removed from the current file and the lines
       of their keys from the snapshot.  No such snapshot: the content at GRT time cannot be proven -> refused."""
    cfg = os.path.join(kit, "config.mk")
    cfg_t, log_t = fs.mtime(cfg), fs.mtime(log)
    if log_t is None:
        raise Refused("GRT-STALE", "no mtime for %s" % fs.where(log))
    if cfg_t is not None and log_t > cfg_t:
        return "config.mk mtime %d < GRT log mtime %d" % (cfg_t, log_t)
    pairs = arm_settings(text, fs.where(cfg))
    head = "%s (mtime %s) is not newer than config.mk (mtime %s)" % (fs.where(log), log_t, cfg_t)
    if not pairs:
        raise Refused("GRT-STALE", "%s and config.mk has no ARM-SETTING lines: it did not route this config" % head)
    snaps = [(fs.mtime(f), f) for f in fs.glob("config.mk.pre-armsetting-*", kit)]
    snaps = sorted((t, f) for t, f in snaps if t is not None and t < log_t)
    if not snaps:
        raise Refused("GRT-STALE", "%s, and no config.mk.pre-armsetting-* older than the GRT log proves what it routed" % head)
    snap_t, snap = snaps[-1]
    raw = fs.read(snap)
    keys = {k for _, _, k in pairs}
    excluded = {" ".join(e.split()) for _, e, _ in pairs}
    now = [a for a in assignments(text) if a not in excluded]
    then = [a for a in assignments(raw.decode(errors="replace")) if not (ASSIGN_KEY.match(a) and ASSIGN_KEY.match(a).group(1) in keys)]
    if now != then:
        diff = [a for a in now if a not in then][:2] + ["-" + a for a in then if a not in now][:2]
        raise Refused("GRT-STALE", "%s, and beyond its ARM-SETTING lines config.mk differs from %s (mtime %d, what the GRT run "
                      "read): %s" % (head, fs.where(snap), snap_t, "; ".join(diff) or "line order"))
    blob = "\n".join("%s\n%s" % (c, e) for c, e, _ in pairs) + "\n"
    return ("config.mk mtime %s >= GRT log mtime %s; content equals %s (mtime %d, sha256 %s) except %d ARM-SETTING line(s) "
            "[%s] excluded-set sha256 %s" % (cfg_t, log_t, fs.where(snap), snap_t, hashlib.sha256(raw).hexdigest(), len(pairs),
                                             " | ".join("%s / %s" % (c, e) for c, e, _ in pairs), hashlib.sha256(blob.encode()).hexdigest()))


def last_grt_layer(lines):
    """(index, 'Mn') of the last anchored GRT-0021 line, or None"""
    hits = [(i, m.group(1)) for i, ln in enumerate(lines) for m in [GRT_LAYER.match(ln)] if m]
    return hits[-1] if hits else None


def check_grt(fs, kit, layer, text=""):
    """(b) + (c) -> (log path, GRT-0021 line, GRT-0096 line, Total line, Total numbers, freshness evidence)"""
    log = grt_log(fs, kit)
    fresh = check_fresh(fs, kit, log, text)
    raw = fs.read(log)
    lines = (raw or b"").decode(errors="replace").split("\n")
    hits = last_grt_layer(lines)
    if not hits:
        raise Refused("GRT-LAYER", "%s has no '[INFO GRT-0021] Max routing layer:' line" % fs.where(log))
    i21, got = hits
    if got != layer:
        raise Refused("GRT-LAYER", "%s:%d GRT-0021 Max routing layer is %s, config.mk says %s" % (fs.where(log), i21 + 1, got, layer))
    tot = grt_total(lines, i21 + 1)
    if tot is None:
        raise Refused("GRT-CONG", "%s has no '%s' with a Total row after GRT-0021 (line %d)" % (fs.where(log), GRT_CONG, i21 + 1))
    return log, i21 + 1, tot[0], tot[1], tot[2], fresh


def check_grt_gate(fs, kit):
    """COUNT-AUDIT 12-21 (R99 item 2): "GRT total <= 999" was read by no count gate.  A COUNTED row (the unit's exported run counts) is refused when the Total overflow of the LAST
    `[INFO GRT-0096] Final congestion report` of the kit's own GRT log is above M9_FAIL_GATE (999: a count at exactly 999 passes); no report, or a last report without a Total row, is refused
    too.  -> the overflow.  Counted rows already written are not re-checked."""
    log = grt_log(fs, kit)
    lines = (fs.read(log) or b"").decode(errors="replace").split("\n")
    last = max((i for i, ln in enumerate(lines) if is_cong(ln)), default=None)
    tot = grt_total(lines, last) if last is not None else None
    if tot is None:
        raise Refused("GRT-GATE", "%s has no GRT-0096 final congestion report with a Total row: a counted row needs the run's last report" % fs.where(log))
    over = int(tot[2][5])
    if over > M9_FAIL_GATE:
        raise Refused("GRT-GATE", "%s:%d the LAST GRT-0096 Total overflow is %d, above the gate %d: a run that did not close GRT is not counted" % (fs.where(log), tot[1], over, M9_FAIL_GATE))
    return over


def macro_sha(fs, kit, text):
    """(sha256, where, path) of the kit's macro placement file: config.mk MACRO_PLACEMENT_TCL, /work/ = the kit.  Unset or a
    make expression is refused: a kit with no fixed placement file has no placement to compare."""
    found = MACRO_TCL.findall(text)
    if not found or "$" in found[-1]:
        raise Refused("M9-PAIR", "%s: MACRO_PLACEMENT_TCL is %s, so there is no fixed macro placement to compare"
                      % (fs.where(os.path.join(kit, "config.mk")), "a make expression" if found else "unset"))
    p = found[-1]
    if p.startswith("/work/"):
        p = os.path.join(kit, p[len("/work/"):])
    elif not p.startswith("/"):
        p = os.path.join(kit, p)
    raw = fs.read(p)
    return (hashlib.sha256(raw).hexdigest() if raw is not None else None), fs.where(p), p


def density(text):
    """the last PLACE_DENSITY assignment of a config.mk, as written ('' = unset)"""
    found = DENSITY.findall(text or "")
    return found[-1] if found else ""


def same_density(a, b):
    try:
        return float(a) == float(b)
    except ValueError:
        return a == b


def check_m9(fs9, kit9, sha, where, text):
    """(d) the M9 kit is the same placement at M9 -> (M9 config.mk text, M9 config.mk mtime).
    cite: the M9 failure cite (PATH:LINE).  The M9 kit's macro placement file must be OLDER than the evidence of the failure -- the cited log when it is a file of
    the M9 kit, else the M9 config.mk: a macro_place.tcl edited (a comment appended) in a copy of a struck kit and its M9 pair changes the sha256 and would
    open a fresh row from the same M9 evidence (follow-up review 12-19)."""
    text9 = kit_text(fs9, kit9)
    eff, n, cs = HOLD.effective_ceiling(text9)
    if n != 9:
        raise Refused("M9-PAIR", "M9 kit %s MAX_ROUTING_LAYER is %s, not M9" % (fs9.where(kit9), "M%d" % n if n else "unset"))
    if eff != 9:
        raise Refused("M9-PAIR", "M9 kit %s routes at M%d, not M9: OT_CONS_SIGNAL_MAX = M%d caps the signal layers"
                      % (fs9.where(kit9), eff, cs))
    sha9, where9, _ = macro_sha(fs9, kit9, text9)
    if sha9 is None:
        raise Refused("M9-PAIR", "M9 kit has no macro placement file at %s" % where9)
    if sha9 != sha:
        raise Refused("M9-PAIR", "macro placement differs: %s sha256 %s, M9 %s sha256 %s" % (where, sha, where9, sha9))
    d, d9 = density(text), density(text9)
    if not same_density(d, d9):
        raise Refused("M9-PAIR", "PLACE_DENSITY differs: arm %s, M9 kit %s (%s): not the same placement"
                      % (d or "unset", d9 or "unset", fs9.where(kit9)))
    return text9, fs9.mtime(os.path.join(kit9, "config.mk"))


M9_RECEIPT = "grt_run_receipt.json"      # written by physical/common_flow/grt183_make.sh when a make chain starts (never by this writer)
M9_RECEIPT_SCHEMA = "opentallas.grt_run_receipt.v2"
M9_WRAPPER_STAMP = "M9-RECEIPT 12-19"    # the comment the receipt-writing wrapper carries: a kit whose grt183_make.sh has it is a new-wrapper kit


FLOW_REFRESH_LOG = "flow_refresh.jsonl"      # tools/autopilot/kit_flow_refresh.py appends one record per non-dry refresh {t, stage, replaced: [{file, ...}], ...}
TZ_OFFSET = {"UTC": 0, "GMT": 0, "PST": -8 * 3600, "PDT": -7 * 3600}


def blob12(data):
    """the first 12 hex digits of the git blob id of DATA: what tools/autopilot/kit_flow_refresh.py records as a replaced file's `old` / `new`"""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:12]


WRAPPER_BLOBS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grt183_make_blobs.txt")


def known_wrapper_blobs():
    """the git blob ids (12 hex) of every committed version of physical/common_flow/grt183_make.sh (regenerate: git log over the path, rev-parse <commit>:<path>)"""
    try:
        with open(WRAPPER_BLOBS) as fh:
            known = {ln.strip() for ln in fh if ln.strip()}
    except OSError as e:
        raise Refused("M9-PAIR", "the table of committed grt183_make.sh versions %s cannot be read (%s): no kit wrapper can be shown to be a real version" % (WRAPPER_BLOBS, e))
    if not known:
        raise Refused("M9-PAIR", "the table of committed grt183_make.sh versions %s is empty: no kit wrapper can be shown to be a real version" % WRAPPER_BLOBS)
    return known


def flow_refresh_of_wrapper(fs9, kit9, wrapper):
    """-> epoch time of the LATEST flow_refresh.jsonl record that replaced grt183_make.sh in this kit AND can be tied to the file the kit has now, else None.
    The refresher (kit_flow_refresh.refresh) writes, per replaced file, {file, src, old, new}: `new` is the git blob id (12 hex) of the bytes it wrote.  A record counts only if
    (1) the kit's CURRENT wrapper is a real committed version (its blob id is in grt183_make_blobs.txt), so a hand-edited wrapper never gets the label, and (2) the record has
    a dict item whose file basename is exactly grt183_make.sh with `new` = that blob id.  The rt dir is NOT consulted: rt versions are pruned routinely and honest records
    would be refused (review of #383).  Residual, stated: a same-uid lane can touch an UNEDITED real wrapper and echo a record; the row label and the dry-diff audit are the
    control.  Records with a time that cannot be read (an unknown zone name) count as absent."""
    raw = fs9.read(os.path.join(kit9, FLOW_REFRESH_LOG))
    want = blob12(wrapper)
    if want not in known_wrapper_blobs():
        return None
    best = None
    for ln in (raw.decode(errors="replace").split("\n") if raw else []):
        try:
            rec = json.loads(ln)
            hit = [r for r in rec.get("replaced") or [] if isinstance(r, dict) and os.path.basename(str(r.get("file"))) == "grt183_make.sh"]
            if not hit or any(r.get("new") != want for r in hit):      # EVERY item naming grt183_make.sh must carry the wrapper's blob id: one forged item refuses the record
                continue
            day, clock, zone = str(rec["t"]).split()
            t = calendar.timegm(time.strptime(day + " " + clock, "%Y-%m-%d %H:%M:%S")) - TZ_OFFSET[zone]
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
        best = t if best is None or t > best else best
    return best


def _utc(t):
    return calendar.timegm(time.strptime(t, "%Y-%m-%dT%H:%M:%SZ"))


PLACED_DB = "4_cts.odb"     # what 5_1_grt.log reads (`read_db .../4_cts.odb`): the base placed database a GRT run routes


def placed_db(kit):
    return os.path.join(kit, "run/results/asap7/dp_%s/base/%s" % (os.path.basename(kit.rstrip("/")), PLACED_DB))


GRT_CMD_ITERS = re.compile(r"-congestion_iterations\s+(\d+)")
GRT_ITER_LINE = re.compile(r"OT congestion iteration \d+/(\d+)")
GRT_DEFAULT_ITERS = 30      # OpenROAD's default when the global_route command line has no -congestion_iterations


def grt_iterations(fs, log):
    """-> the number of congestion iterations the GRT run behind LOG was started with, or None when the log shows neither its global_route command line nor an
    `OT congestion iteration k/N` line.  The command line wins (the LAST `global_route` line of the log: a clock-only pass precedes the signal pass); a command line without
    -congestion_iterations means OpenROAD's default."""
    raw = fs.read(log)
    if raw is None:
        return None
    last_cmd, last_n = None, None
    for ln in raw.decode(errors="replace").splitlines():
        if ln.startswith("global_route "):
            m = GRT_CMD_ITERS.search(ln)
            last_cmd = int(m.group(1)) if m else GRT_DEFAULT_ITERS
        else:
            m = GRT_ITER_LINE.search(ln)
            if m:
                last_n = int(m.group(1))
    return last_cmd if last_cmd is not None else last_n


def check_m9_resume(fs, kit, log):
    """Check the launch record and reject upstream rewrites even during the GRT run."""
    path = os.path.join(kit, "resume.json")
    raw = fs.read(path)
    try:
        rec = json.loads(raw or b"")
    except (ValueError, RecursionError):
        raise Refused("M9-PAIR", "missing or invalid GRT resume record %s" % fs.where(path))
    # Legacy route-only plans (e.g. t7) list the physical stages only.
    physical = ["floorplan", "place", "cts"]
    if (not isinstance(rec, dict) or rec.get("schema") != "opentallas.kw_stage_resume.v1"
            or rec.get("start") != "grt" or rec.get("reused_steps") not in (physical, ["synth"] + physical)):
        raise Refused("M9-PAIR", "%s must start at grt and reuse floorplan through cts" % fs.where(path))

    # Compare on the kit host, preserving subsecond timestamps and following relay links.
    # A single scan avoids one ssh invocation per ORFS result. Check the record against
    # the cited log too, so a newly installed resume cannot explain an old run.
    cmd = ["find", "-L", path, "-newer", log, "-print"]
    scan = ["find", "-L", os.path.join(kit, "run"), "-maxdepth", "5", "-path", "*/asap7/*/base/[1-4]_*", "-newer", path, "-print"]
    for args, reference in ((cmd, log), (scan, path)):
        if fs.host:
            rc, out = fs._ssh(shlex.join(args))
        else:
            try:
                proc = subprocess.run(args, capture_output=True, timeout=120)
            except (OSError, subprocess.SubprocessError) as exc:
                raise Refused("M9-PAIR", "cannot check %s: %s" % (fs.where(path), exc))
            rc, out = proc.returncode, proc.stdout
        if rc:
            raise Refused("M9-PAIR", "cannot verify M9 stage timestamps at %s" % fs.where(kit))
        if out:
            raise Refused("M9-PAIR", "%s is newer than %s" % (out.decode(errors="replace").splitlines()[0], fs.where(reference)))

    lines = (fs.read(log) or b"").decode(errors="replace").splitlines()
    layers = [line for line in lines if line.startswith("[INFO GRT-0021]")]
    if not layers or layers[-1].rstrip() != "[INFO GRT-0021] Max routing layer: M9":
        raise Refused("M9-PAIR", "%s: last GRT-0021 must show M9" % fs.where(log))
    return "GRT reusing CTS, resume.json sha256 " + hashlib.sha256(raw).hexdigest()


def check_m9_same_base(fs, kit, fs9, kit9, cite, log11):
    """-> a note for the row.  OWNER rule 'M9 cite from ONE build of the SAME placement' (KV-PVPC gap 12-19): the macro_place sha and the density do not make two builds
    the same: M9 and M11 change tracks/RC at the floorplan, so their 3_place / 4_cts databases differ (v4n o11c vs m9pair7: 3_place ecebd3ab vs 52f81b03).  The cited M9 run
    must have routed the M11 kit's OWN placed database: sha256(4_cts.odb) of the two kits is equal, and the M9 kit's 4_cts.odb is not newer than the cited log (a log
    cannot have read a database written after it).  A route-only M9 GRT re-run on a copy of the M11 kit's 4_cts.odb passes; a full M9 build does not.  Same-uid
    forgeable (copy the database in, `touch -r`), stated."""
    p11, p9 = placed_db(kit), placed_db(kit9)
    s11, s9 = fs.sha256(p11), fs9.sha256(p9)
    for where, sh in ((fs.where(p11), s11), (fs9.where(p9), s9)):
        if sh is None:
            raise Refused("M9-PAIR", "no placed database %s: the M9 cite cannot be shown to come from the same placement build as the M11 kit" % where)
    if s11 != s9:
        raise Refused("M9-PAIR", "the M9 kit's placed database %s (sha256 %s) is not the M11 kit's %s (sha256 %s): the M9 failure was measured on another floorplan/placement/CTS "
                      "build.  Cite a route-only M9 GRT run (max routing layer M9) on a copy of the M11 kit's own %s" % (fs9.where(p9), s9[:12], fs.where(p11), s11[:12], PLACED_DB))
    cpath = (cite or "").rpartition(":")[0]
    if not cpath.startswith(kit9.rstrip("/") + "/"):
        raise Refused("M9-PAIR", "the cite %r is not a file of the M9 kit %s: only a log of that kit can show it read the placed database (a CANCEL-DESIGN-FAIL row or a log "
                      "elsewhere cannot), so the same-base rule cannot be checked.  Cite the M9 kit's own 5_1_grt.log" % (cite, kit9))
    d_t, c_t = fs9.mtime(p9), fs9.mtime(cpath)
    if d_t is None or c_t is None or d_t > c_t:
        raise Refused("M9-PAIR", "the M9 kit's %s (mtime %s) is newer than the cited log %s (mtime %s): the log cannot have read it" % (PLACED_DB, d_t, fs9.where(cpath), c_t))
    # R86 P20 (the t7 case: M9 ran 10 congestion iterations, the M11 kit 15): the same placed database routed with another iteration count is not the same experiment.
    # The count is read from each run's own log (the global_route command line), not from a config that may have changed since.
    if not log11:         # MANDATORY (review of #402): a caller that omits the M11 kit's GRT log must not skip the check silently, on any path (the owner-waiver path included)
        raise Refused("M9-PAIR", "the M11 kit's own GRT log is not known: the number of congestion iterations of the pair cannot be compared")
    i9, i11 = grt_iterations(fs9, cpath), grt_iterations(fs, log11)
    if i9 is None or i11 is None:
        raise Refused("M9-PAIR", "the number of congestion iterations of %s is not shown by its log (no global_route command line, no `OT congestion iteration k/N` line): "
                      "the pair cannot be shown to use the same GRT settings" % (fs9.where(cpath) if i9 is None else fs.where(log11)))
    if i9 != i11:
        raise Refused("M9-PAIR", "the M9 run used -congestion_iterations %d (%s) but the M11 kit's own GRT used %d (%s): not the same GRT settings, the M9 result is not "
                      "comparable.  Re-run the M9 GRT with -congestion_iterations %d" % (i9, fs9.where(cpath), i11, fs.where(log11), i11))
    resume = check_m9_resume(fs9, kit9, cpath)
    return "same base %s sha256 %s; M9 %s sha256 %s; same congestion iterations %d; %s" % (
        PLACED_DB, s11, PLACED_DB, s9, i11, resume)


def check_m9_macro_age(fs9, kit9, cfg9_t, cite, resume_ok=False):
    """-> a note for the row.  The cite is bound to what the M9 run itself recorded: <M9 kit>/grt_run_receipt.json, written by grt183_make.sh when the make chain
    started.  WITH a receipt: schema v2 with every field the wrapper writes; max_routing_layer M9; `floorplan_present` false (the receipt was taken before the
    floorplan consumed the placement: a resume-time receipt proves nothing about consumption); the first-written sha equals the kit's macro placement NOW and no
    `later` entry names another one (the placement changed after the run started); cmd is a make chain; the cited log (a file of the kit) was written at or after
    the receipt's written_utc.  WITHOUT one: refused when the kit's own grt183_make.sh carries the receipt stamp and is NOT newer than the cited evidence (a deleted receipt must not reopen the
    mtime rule); a kit whose wrapper copy is newer than the cited log (refreshed after the M9 run) or whose wrapper predates the receipt falls back to the older rule
    (macro placement file OLDER than the evidence of the failure), and the row carries a label saying which."""
    text9 = kit_text(fs9, kit9)
    sha9, _where, mp9 = macro_sha(fs9, kit9, text9)
    cpath = (cite or "").rpartition(":")[0]
    in_kit = cpath.startswith(kit9.rstrip("/") + "/")
    rpath = os.path.join(kit9, M9_RECEIPT)
    raw = fs9.read(rpath)
    if raw is not None:
        try:
            rec = json.loads(raw.decode())
            assert rec["schema"] == M9_RECEIPT_SCHEMA and rec["by"] == "grt183_make.sh"
            rsha, rlay, rutc, rcmd, rfp, later = (rec["macro_place_sha256"], rec["max_routing_layer"], rec["written_utc"], rec["cmd"], rec["floorplan_present"],
                                                  rec["later"])
            assert isinstance(later, list) and isinstance(rfp, bool) and isinstance(rcmd, str)
            r_t = _utc(rutc)
        except (ValueError, KeyError, AssertionError, UnicodeDecodeError, TypeError, AttributeError):
            raise Refused("M9-PAIR", "%s is not a readable GRT run receipt (schema v2: by, macro_place_sha256, max_routing_layer, written_utc, cmd, floorplan_present, later)"
                          % fs9.where(rpath))
        if rlay != "M9":
            raise Refused("M9-PAIR", "the M9 kit's GRT run receipt says max_routing_layer %s, not M9" % rlay)
        if "make" not in rcmd:
            raise Refused("M9-PAIR", "the M9 kit's GRT run receipt was taken by %r, not by a make chain" % rcmd[:60])
        if rfp and not resume_ok:
            raise Refused("M9-PAIR", "the M9 kit's GRT run receipt was taken after the floorplan already existed (a resume): it cannot show which placement the floorplan consumed")
        if not rsha or rsha != sha9:
            raise Refused("M9-PAIR", "the M9 kit's macro placement %s has sha256 %s but its GRT run receipt says the run routed %s: the failure was not measured "
                          "on this placement" % (fs9.where(mp9), sha9, rsha))
        changed = [x for x in later if not isinstance(x, dict) or x.get("macro_place_sha256") != rsha]
        if changed:
            raise Refused("M9-PAIR", "the M9 kit's GRT run receipt records %d later invocation(s) that saw another macro placement: it changed after the run started" % len(changed))
        lt = fs9.mtime(cpath) if in_kit else None
        if in_kit and (lt is None or lt < r_t):
            raise Refused("M9-PAIR", "the cited M9 log %s (mtime %s) is older than the GRT run receipt (written_utc %s): it is an earlier run's log"
                          % (fs9.where(cpath), lt, rutc))
        return "m9 run receipt sha256 %s" % rsha
    wpath = os.path.join(kit9, "grt183_make.sh")
    wrapper = fs9.read(wpath)
    ev_t = fs9.mtime(cpath) if in_kit else cfg9_t
    label = "m9 receipt none (kit wrapper predates it; mtime rule)"
    if wrapper is None or M9_WRAPPER_STAMP not in wrapper.decode(errors="replace"):
        # the older rule needs a wrapper that really predates the receipt: a missing wrapper, or one with its stamp comment edited out (rm receipt + edit, 2 commands, review of
        # #383), is not a committed version in the table and gets no label
        if wrapper is None or blob12(wrapper) not in known_wrapper_blobs():
            raise Refused("M9-PAIR", "the M9 kit's grt183_make.sh %s is not a committed version of physical/common_flow/grt183_make.sh (%s): without a receipt the older mtime rule "
                          "applies only to an unedited older wrapper" % (fs9.where(wpath), "missing" if wrapper is None else "blob %s is not in the table" % blob12(wrapper)))
    if wrapper is not None and M9_WRAPPER_STAMP in wrapper.decode(errors="replace"):
        # the kit has the receipt-writing wrapper and no receipt.  Normal case (the wrapper was in the kit when the M9 run happened): a deleted receipt, refused.
        # Only when the wrapper copy is NEWER than the cited log -- a flow refresh dropped the new wrapper into a kit AFTER its M9 failure, so that run could not have
        # written a receipt -- is a LABELLED fallback allowed (the dry diff shows the label; COORD audits it before any write).
        w_t = fs9.mtime(wpath)
        if not in_kit:
            raise Refused("M9-PAIR", "the M9 kit has the receipt-writing grt183_make.sh but no %s, and the cite is a CANCEL-DESIGN-FAIL row, which cannot show the wrapper was "
                          "refreshed after the M9 run (the wrapper mtime would be compared with the config, not the run): cite the M9 kit's own GRT log after a full M9 "
                          "re-run from floorplan" % M9_RECEIPT)
        if w_t is None or ev_t is None or not w_t > ev_t:
            retry = ("a GRT-only M9 run on the M11 kit's own CTS database" if resume_ok else
                     "a full M9 re-run from floorplan (a GRT-only re-run records a resume receipt, which is refused)")
            raise Refused("M9-PAIR", "the M9 kit has the receipt-writing grt183_make.sh (mtime %s, not newer than the cited evidence, mtime %s) but no %s: a deleted receipt "
                          "does not reopen the mtime rule.  Re-run M9: %s" % (w_t, ev_t, M9_RECEIPT, retry))
        # a refresh leaves a record: the kit's flow_refresh.jsonl must name a replacement of grt183_make.sh made after the cited log (a plain `touch` leaves none).  The
        # refresher writes one record per non-dry call (best effort on a write error), so an honest refresh has it; its time is printed in the row for the audit
        f_t = flow_refresh_of_wrapper(fs9, kit9, wrapper)
        if f_t is None or not f_t > ev_t:
            raise Refused("M9-PAIR", "the M9 kit's grt183_make.sh is newer than the cited log but %s has no record of a refresh that replaced it after the log (%s): "
                          "a touch is not a refresh" % (FLOW_REFRESH_LOG, "no such record" if f_t is None else "latest at %s, log at %s" % (f_t, ev_t)))
        label = "m9 receipt none (wrapper refreshed after log; mtime rule) [flow_refresh record at epoch %d]" % f_t
    mp_t = fs9.mtime(mp9)
    if mp_t is None or ev_t is None or mp_t > ev_t:
        raise Refused("M9-PAIR", "the M9 kit's macro placement %s (mtime %s) is newer than the evidence of its failure (mtime %s): the failure was not measured "
                      "on this placement" % (fs9.where(mp9), mp_t, ev_t))
    return label


def overflow_of(text):
    """the overflow a watchdog DESIGN-FAIL text reports: 'overflow A -> B' -> B, 'overflow A at round N' -> A"""
    m = OVERFLOW.search(text or "")
    return int(m.group(2) or m.group(1)) if m else None


def check_m9_fail(fs9, kit9, cfg9_t, cite, fs_cite):
    """(e) COORD 12-17: a citation that M9 FAILED on this placement -> its evidence text.  Either a GRT-0096 line of the M9 kit's
    own GRT log whose Total overflow is > M9_FAIL_GATE, or a lanes/CANCEL-DESIGN-FAIL.tsv row for the M9 kit's host and type
    whose overflow is > M9_FAIL_GATE.  Both must postdate the M9 config.mk."""
    if not cite:
        raise Refused("M9-FAIL", "no --m9-fail-cite PATH:LINE: an M10/M11 exception needs the M9 kit's failure on record "
                      "(its GRT-0096 Total > %d, or its CANCEL-DESIGN-FAIL row)" % M9_FAIL_GATE)
    path, _, ln = cite.rpartition(":")
    if not path or not ln.isdigit() or int(ln) < 1:
        raise Refused("M9-FAIL", "--m9-fail-cite %r is not PATH:LINE" % cite)
    ln = int(ln)
    kit9_types = os.path.basename(kit9)
    if path.startswith(kit9 + "/"):                          # the M9 kit's own GRT log, read where the kit is
        real, real_kit = fs9.realpath(path), fs9.realpath(kit9)
        if real is None or real_kit is None or not real.startswith(real_kit.rstrip("/") + "/"):
            raise Refused("M9-FAIL", "%s resolves to %s, not inside the M9 kit %s" % (fs9.where(path), real, real_kit))
        newest = grt_log(fs9, kit9)
        if fs9.realpath(newest) != real:
            raise Refused("M9-FAIL", "%s is not the M9 kit's newest GRT log (%s): cite the run that failed last"
                          % (fs9.where(path), fs9.where(newest)))
        raw = fs9.read(path)
        if raw is None:
            raise Refused("M9-FAIL", "cannot read %s" % fs9.where(path))
        lines = raw.decode(errors="replace").split("\n")
        if ln > len(lines) or not is_cong(lines[ln - 1]):
            raise Refused("M9-FAIL", "%s:%d is not a '%s' line" % (fs9.where(path), ln, GRT_CONG))
        last = max(i for i, x in enumerate(lines) if is_cong(x)) + 1
        if ln != last:
            raise Refused("M9-FAIL", "%s:%d is not the log's LAST GRT-0096 report (line %d): a later run superseded it"
                          % (fs9.where(path), ln, last))
        l21 = last_grt_layer(lines)
        if l21 is None or l21[1] != "M9":
            raise Refused("M9-FAIL", "%s: the last GRT-0021 Max routing layer is %s, not M9" % (fs9.where(path), l21 and l21[1]))
        tot = grt_total(lines, ln - 1)                       # ln is a GRT-0096 line, so tot is that report's table or None
        if tot is None:
            raise Refused("M9-FAIL", "%s:%d has no Total row in its congestion table" % (fs9.where(path), ln))
        over = int(tot[2][5])
        if over <= M9_FAIL_GATE:
            raise Refused("M9-FAIL", "%s:%d M9 GRT Total overflow %d is not above the gate %d: M9 did not fail"
                          % (fs9.where(path), tot[1], over, M9_FAIL_GATE))
        log_t = fs9.mtime(path)
        if cfg9_t is None or log_t is None or not log_t > cfg9_t:
            raise Refused("M9-FAIL", "%s (mtime %s) is not newer than the M9 config.mk (mtime %s)" % (fs9.where(path), log_t, cfg9_t))
        return "M9 failed: GRT-0096 %s:%d Total overflow %d (H/V/total %s/%s/%s) %s:%d" % (
            fs9.where(path), ln, over, tot[2][3], tot[2][4], tot[2][5], fs9.where(path), tot[1])
    real = fs_cite.realpath(path)                            # a watchdog row: the HUB's lanes/CANCEL-DESIGN-FAIL.tsv only
    hub = {r for r in (fs_cite.realpath(h) for h in HUB_CANCEL) if r}
    if real is None or real not in hub:
        raise Refused("M9-FAIL", "%s resolves to %s, not the hub's lanes/CANCEL-DESIGN-FAIL.tsv (%s)"
                      % (fs_cite.where(path), real, ", ".join(sorted(hub)) or "none on this host"))
    raw = fs_cite.read(path)
    if raw is None:
        raise Refused("M9-FAIL", "cannot read %s" % fs_cite.where(path))
    lines = raw.decode(errors="replace").split("\n")
    if ln > len(lines):
        raise Refused("M9-FAIL", "%s has %d lines, no line %d" % (fs_cite.where(path), len(lines), ln))
    f = lines[ln - 1].split("\t")
    where = "%s:%d" % (fs_cite.where(path), ln)
    if len(f) < 8 or "DESIGN-FAIL" not in f[7]:
        raise Refused("M9-FAIL", "%s is not a CANCEL-DESIGN-FAIL row (t, unit, host, type, plan, stage, age_h, evidence ...)" % where)
    host9 = fs9.host or socket.gethostname()
    if f[2] != host9 or f[3] != kit9_types:
        raise Refused("M9-FAIL", "%s is host %s type %s, the M9 kit is host %s type %s" % (where, f[2], f[3], host9, kit9_types))
    if f[5] != "5_1_grt":
        raise Refused("M9-FAIL", "%s is stage %s, not 5_1_grt" % (where, f[5]))
    over = overflow_of(f[7])
    if over is None or over <= M9_FAIL_GATE:
        raise Refused("M9-FAIL", "%s overflow %s is not above the gate %d" % (where, over, M9_FAIL_GATE))
    try:
        t = float(f[0])
    except ValueError:
        t = None
    if cfg9_t is None or t is None or not t > cfg9_t:
        raise Refused("M9-FAIL", "%s (time %s) is not after the M9 config.mk (mtime %s): it failed another config" % (where, t, cfg9_t))
    bound = bind_unit(fs_cite, f[1], kit9, f[2])
    return "M9 failed: %s %s %s overflow %d (%s); unit bound to the M9 kit by %s" % (where, f[1], f[5], over, clean(f[7])[:160], bound)


def check_m9_stop(fs9, kit9, cfg9_t, cite, overflow):
    """(e') OWNER WAIVER: the M9 kit's own GRT run was STOPPED by its overflow stop -> (evidence text, sha256 of the cited log).  The cited line is read and
    verified here; nothing is taken from the caller but its location and the number it must show."""
    if not cite:
        raise Refused("WAIVER-EVIDENCE", "--owner-waiver needs --m9-stop-cite PATH:LINE (the M9 kit's last 'OT congestion iteration' "
                      "line) and --m9-stop-overflow N")
    want = str(overflow or "").replace(",", "")
    if not want.isdigit():
        raise Refused("WAIVER-EVIDENCE", "--m9-stop-overflow %r is not a number" % (overflow,))
    want = int(want)
    path, _, ln = cite.rpartition(":")
    if not path or not ln.isdigit() or int(ln) < 1:
        raise Refused("WAIVER-EVIDENCE", "--m9-stop-cite %r is not PATH:LINE" % cite)
    ln = int(ln)
    real, real_kit = fs9.realpath(path), fs9.realpath(kit9)
    if real is None or real_kit is None or not real.startswith(real_kit.rstrip("/") + "/"):
        raise Refused("WAIVER-EVIDENCE", "%s resolves to %s, not inside the M9 kit %s" % (fs9.where(path), real, real_kit))
    newest = grt_log(fs9, kit9)
    if fs9.realpath(newest) != real:
        raise Refused("WAIVER-EVIDENCE", "%s is not the M9 kit's newest GRT log (%s)" % (fs9.where(path), fs9.where(newest)))
    raw = fs9.read(path)
    if raw is None:
        raise Refused("WAIVER-EVIDENCE", "cannot read %s" % fs9.where(path))
    lines = raw.decode(errors="replace").split("\n")
    where = "%s:%d" % (fs9.where(path), ln)
    m = M9_STOP.match(lines[ln - 1]) if ln <= len(lines) else None
    if not m:
        raise Refused("WAIVER-EVIDENCE", "%s is not an '[INFO GRT-913x] OT congestion iteration i/n: 2D overflow X' line" % where)
    got = int(m.group(3))
    if got != want:
        raise Refused("WAIVER-EVIDENCE", "%s shows 2D overflow %d, --m9-stop-overflow says %d" % (where, got, want))
    if got <= M9_FAIL_GATE:
        raise Refused("WAIVER-EVIDENCE", "%s 2D overflow %d is not above the gate %d: M9 did not fail" % (where, got, M9_FAIL_GATE))
    later = [i + 1 for i in range(ln, len(lines)) if M9_STOP.match(lines[i]) or is_cong(lines[i])]
    if later:
        raise Refused("WAIVER-EVIDENCE", "%s is not where the run stopped: line %d is a later iteration or a final GRT-0096 report "
                      "(a finished M9 run is cited with --m9-fail-cite)" % (where, later[0]))
    l21 = last_grt_layer(lines[:ln])
    if l21 is None or l21[1] != "M9":
        raise Refused("WAIVER-EVIDENCE", "%s: the GRT-0021 Max routing layer before it is %s, not M9" % (where, l21 and l21[1]))
    log_t = fs9.mtime(path)
    if cfg9_t is None or log_t is None or not log_t > cfg9_t:
        raise Refused("WAIVER-EVIDENCE", "%s (mtime %s) is not newer than the M9 config.mk (mtime %s)" % (fs9.where(path), log_t, cfg9_t))
    marker = check_stop_marker(fs9, kit9, lines[ln - 1], log_t)
    return ("M9 stopped by the overflow stop: %s iteration %s/%s 2D overflow %d (GRT-0021 M9 at line %d); cited log sha256 %s; %s" % (
        where, m.group(1), m.group(2), got, l21[0] + 1, hashlib.sha256(raw).hexdigest(), marker), hashlib.sha256(raw).hexdigest())


def check_stop_marker(fs9, kit9, cited, log_t):
    """#287 review: WHY the run stopped.  A run killed by OOM, by hand or by a lost host also ends with no GRT-0096 after its last
    iteration; only the kit's own overflow stop prints, in the stage runner log KIT/run_grt.log (physical/common_flow/grt183_make.sh:
    `echo "OT_GRT_STOP $gstop: stage rc $rc -> 21 (no re-run)"` with gstop=grt_overflow from an OT_GRT_OVERFLOW_ABORT class line),
    STOP_MARK.  It must be the runner log's LAST OT_GRT_STOP line, and that log must be the SAME run as the cited GRT log: its last
    congestion-iteration line is byte-equal to the cited one (2D overflow, H / V split, max, edges, delta), it comes before the marker,
    and the runner log is not older than the GRT log.  -> evidence text"""
    runlog = os.path.join(kit9, RUN_GRT_LOG)
    raw = fs9.read(runlog)
    if raw is None:
        raise Refused("WAIVER-EVIDENCE", "no %s: the overflow-stop marker (OT_GRT_STOP grt_overflow ... -> 21) cannot be read, so "
                      "nothing shows the run was stopped by its overflow gate (OOM, a manual stop or a lost host look the same)"
                      % fs9.where(runlog))
    rl = raw.decode(errors="replace").split("\n")
    stops = [i for i, x in enumerate(rl) if x.startswith("OT_GRT_STOP ")]
    if not stops or not STOP_MARK.match(rl[stops[-1]].rstrip()):
        raise Refused("WAIVER-EVIDENCE", "%s has no 'OT_GRT_STOP grt_overflow: stage rc N -> 21 (no re-run)' as its last OT_GRT_STOP "
                      "line (%s): the run was not stopped by its overflow gate" % (fs9.where(runlog), rl[stops[-1]].strip() if stops else "none"))
    mark = stops[-1]
    iters = [i for i, x in enumerate(rl[:mark]) if M9_STOP.match(x)]
    if not iters or rl[iters[-1]].rstrip() != cited.rstrip():
        raise Refused("WAIVER-EVIDENCE", "%s: the last congestion iteration before its stop marker (%s) is not the cited line: "
                      "another run" % (fs9.where(runlog), rl[iters[-1]].strip()[:120] if iters else "none"))
    run_t = fs9.mtime(runlog)
    if run_t is None or log_t is None or run_t < log_t:
        raise Refused("WAIVER-EVIDENCE", "%s (mtime %s) is older than the cited GRT log (mtime %s): another run" % (fs9.where(runlog), run_t, log_t))
    return "stop marker %s:%d '%s' (run_grt.log sha256 %s)" % (fs9.where(runlog), mark + 1, rl[mark].strip(),
                                                              hashlib.sha256(raw).hexdigest())


def hub_fs(run):
    """the pinned hub: local when this runs on it (or HUB_HOST is empty), else ssh to HUB_HOST; never a caller-chosen host"""
    return Fs("" if not HUB_HOST or socket.gethostname() == HUB_HOSTNAME else HUB_HOST, run)


def hub_read(fs_hub, candidates, what):
    """(path, bytes) of the HUB's copy of a file: the first candidate that resolves on the hub host (constants, never caller input)"""
    for c in candidates:
        real = fs_hub.realpath(c)
        raw = fs_hub.read(real) if real else None
        if raw is not None:
            return fs_hub.where(real), raw
    raise Refused("OWNER-WAIVER", "cannot read the hub's %s (%s): a waiver is verified against it" % (what, ", ".join(candidates)))


def check_owner_ref(fs_hub, ref, flag="--owner-waiver", code="OWNER-WAIVER", require=None):
    """the pinned `OWNER MM-DD` must name a one-line entry of the hub's OWNER-RULES file (searched whole: it is append-only) with an
    ALLOWING sentence for M10 / M11 that carries no negation; `require` (a compiled regex): the allowing sentence must also match it (--owner-unrouted: the order names
    the unrouted types, so the 12-18 "go with M11 immediately for all these types" entry, which did not waive the M9 pair, passes nowhere on that path)"""
    m = WAIVER_REF.match(ref or "")
    if not m:
        raise Refused(code, "%s %r is not the pinned form 'OWNER MM-DD' (e.g. 'OWNER 12-21')" % (flag, ref))
    where, raw = hub_read(fs_hub, HUB_OWNER_RULES, "OWNER-RULES file")
    yr = time.gmtime(_now()).tm_year
    pat = re.compile(r"^- (?:%d|%d)-%s-%s OWNER\b" % (yr, yr - 1, m.group(1), m.group(2)))      # an entry of this year or last (a 12-xx order used in January); not any year
    seen = 0
    for x in raw.decode(errors="replace").split("\n"):
        if not pat.match(x):
            continue
        seen += 1
        sents = [t for t in re.split(r"[.!?]+", x) if t.strip()]
        for i, sent in enumerate(sents):                 # the allowing sentence and the NEG_WINDOW before / after it carry no negation
            if ALLOW.search(sent) and (require is None or require.search(sent)) and not any(NEGATION.search(sents[j]) for j in range(max(0, i - NEG_WINDOW), min(len(sents), i + NEG_WINDOW + 1))):
                return "%s entry '%s'" % (where, x[:60])
    raise Refused(code, "%s has %s for %s with a sentence that allows M10 / M11 (go with M11 / M11 is allowed / M10-M11 allowed)%s "
                  "and no negation: %r names nothing the hub allows %s" % (where, "%d entries" % seen if seen else "no entry", m.group(0),
                                                                          " that names %s" % require.pattern if require is not None else "", ref, flag))


def check_waiver_auth(fs_hub, unit, cite, ref, log_sha):
    """COORD's authorisation row in the hub's lanes/M11-WAIVER-AUTH.tsv for this unit + M9 cite + cited-log sha256 + ref, not expired
    -> (ot unit, text with the line's sha256 and the hub commit that introduced it: the DETECTIVE control, see LIMIT)"""
    where, raw = hub_read(fs_hub, HUB_WAIVER_AUTH, "M11-WAIVER-AUTH.tsv")
    text = raw.decode(errors="replace")
    first = text.split("\n", 1)[0]
    cols = tuple(c.strip() for c in first.lstrip("#").split("\t"))
    if not first.startswith("#") or cols != AUTH_COLUMNS:
        raise Refused("WAIVER-AUTH", "%s header is %s, expected %s" % (where, list(cols), list(AUTH_COLUMNS)))
    now, expired = _now(), []
    for i, ln in enumerate(text.split("\n")[1:], 2):
        f = [c.strip() for c in ln.split("\t")]
        if (not ln.strip() or ln.startswith("#") or len(f) < len(AUTH_COLUMNS) or f[0] != unit or f[1] != cite or f[5] != ref
                or f[2] != log_sha):
            continue
        try:
            exp = calendar.timegm(time.strptime(f[4], "%Y-%m-%dT%H:%M:%SZ"))
        except ValueError:
            raise Refused("WAIVER-AUTH", "%s:%d expiry %r is not YYYY-MM-DDTHH:MM:SSZ" % (where, i, f[4]))
        if exp <= now:
            expired.append(f[4])
            continue
        if not re.match(r"^oth-[A-Za-z0-9._-]+$", f[3]):
            raise Refused("WAIVER-AUTH", "%s:%d m9_ot_unit %r is not an ot-run unit id" % (where, i, f[3]))
        real = fs_hub.realpath(HUB_WAIVER_AUTH[0]) or fs_hub.realpath(HUB_WAIVER_AUTH[1]) or ""
        origin = fs_hub.line_origin(real, ln) if real else "none"
        return f[3], "authorisation %s:%d (unit %s, cite %s, cited log sha256 %s, ot unit %s, expires %s; line sha256 %s; hub commit %s)" % (
            where, i, unit, cite, log_sha, f[3], f[4], hashlib.sha256(ln.encode()).hexdigest(), origin)
    raise Refused("WAIVER-AUTH", "%s has no unexpired row for unit %s, M9 cite %s, cited log sha256 %s and ref %s%s: COORD appends it" % (
        where, unit, cite, log_sha, ref, " (expired: %s)" % ", ".join(expired) if expired else ""))


def bind_unit(fs, unit, kit9, host9, status_dir=None, *, launch_node=None):
    """prove the cancelled unit ran THIS M9 kit: ot-run's status record of the unit (on the launching host, normally the hub) names it
    as its unit and its command names the M9 kit dir as an argument and the M9 host in --hosts.  No such record: refused.
    TOOLFIX-B 12-21: fs is the host the unit was LAUNCHED from (the hub by default; --launch-host names another one); the record's sha256 is in the answer."""
    seen = []
    status_dir = status_dir or OT_STATUS_DIR
    for f, b in fs.grep_json(unit, status_dir):
        try:
            j = json.loads(b.decode(errors="replace"))
        except ValueError:
            continue
        if not isinstance(j, dict) or j.get("unit") != unit:
            continue
        if launch_node is not None and (j.get("kind") != "run" or j.get("host") != launch_node):
            continue
        try:
            toks = shlex.split(str(j.get("cmd", "")))
        except ValueError:
            toks = []
        hosts = {h for i, t in enumerate(toks[:-1]) if t == "--hosts" for h in toks[i + 1].split(",")}
        dirs = {os.path.normpath(t) for t in toks if t.startswith("/")}
        seen.append(fs.where(f))
        if os.path.normpath(kit9) in dirs and host9 in hosts:
            node = ", launcher " + launch_node if launch_node is not None else ""
            return "%s (unit %s, --hosts %s, kit %s%s, record sha256 %s)" % (
                fs.where(f), unit, host9, kit9, node, hashlib.sha256(b).hexdigest()[:12])
    raise Refused("M9-FAIL", "cannot bind unit %s to the M9 kit %s on %s: no ot-run status record in %s names both%s"
                  % (unit, kit9, host9, fs.where(status_dir), " (records: %s)" % ", ".join(seen) if seen else ""))


def header_columns(text):
    """the column names of the file's '# unit<TAB>...' header; refuse a file whose header is not the known layout"""
    first = text.split("\n", 1)[0]
    if not first.startswith("#"):
        raise Refused("HEADER", "first line is not a '# unit<TAB>layer...' header")
    cols = [c.strip().split()[0] if c.strip() else "" for c in first.lstrip("#").split("\t")]
    if tuple(cols) != COLUMNS:
        raise Refused("HEADER", "header columns are %s, expected %s" % (cols, list(COLUMNS)))
    return cols


def existing_units(text):
    return {ln.split("\t")[0].strip() for ln in text.split("\n") if ln.strip() and not ln.startswith("#")}


def clean(s):
    return re.sub(r"[\t\r\n]+", " ", str(s)).strip()


def unit_tokens(kit):
    """the admission tokens a row may use, the default first: the arm dir (the component above gen/, which is in the
    path ot-run judges whether the lane launches the arm root or gen/<unit>) and the kit dir itself"""
    parts = [c for c in kit.split("/") if c]
    if len(parts) < 3 or parts[-2] != "gen":
        return []                                    # not a single kit dir: a lane or arm dir would admit every kit under it
    return [t for t in dict.fromkeys((parts[-3], parts[-1])) if not re.search(r"\s", t) and HOLD.grantable(t)]


def bind_text(kit, sha, expires=None):
    """the `[bind kit=PATH sha=SHA256 [expires=UTC]]` segment the readers (ot_m12_hold.parse_bind, stack13_postgen) compare; it is the LAST token of the reason"""
    if not kit.startswith("/") or re.search(r"[\s\[\]]", kit):
        raise Refused("BIND", "kit path %r is not an absolute path without whitespace, '[' or ']': a row is bound to exactly one kit dir" % kit)
    return "[bind kit=%s sha=%s%s]" % (kit, sha, " expires=" + expires if expires else "")


def with_bind(reason, bind):
    """reason + the writer's own bind as its LAST token.  Refuses when ANY text before it (coord-ref, notes, quoted config.mk lines, cites, paths) holds
    a `[bind`: the readers take only the last token and exactly one `[bind`, and this keeps a caller from forging it (R2 review 12-19)"""
    if "[bind" in reason:
        raise Refused("BIND", "free text carries '[bind': refused (a bind is written by this tool only)")
    return reason + " " + bind


def provisional_row(args, fs, fs9, kit9, unit, layer, text):
    """P9 12-18: the row for an M11 arm that has not run yet: checks (a) (d) (e) and the owner ref, no GRT of its own"""
    if getattr(args, "owner_waiver", None) is not None:
        raise Refused("PROVISIONAL", "--provisional with --owner-waiver: use one or the other")
    kit = args.kit.rstrip("/")
    sha, where, _mp = macro_sha(fs, kit, text)
    if sha is None:
        raise Refused("M9-PAIR", "kit has no macro placement file at %s" % where)
    _, cfg9_t = check_m9(fs9, kit9, sha, where, text)
    m9 = check_m9_fail(fs9, kit9, cfg9_t, args.m9_fail_cite, Fs(args.m9_fail_host, fs9.run))
    m9 += "; " + check_m9_macro_age(fs9, kit9, cfg9_t, args.m9_fail_cite)
    rule = check_owner_ref(hub_fs(fs9.run), args.provisional.strip())
    expires = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(_now() + PROVISIONAL_HOURS * 3600))
    reason = ("%s ref=%s (%s); PROVISIONAL until the M11 kit's own GRT confirms it (add without --provisional) or it is struck, at most %d h; "
              "stack13 %s arm vs M9 comparison kit; macro_place sha256 %s; M9 kit %s (%s); coord-ref %s"
              % (PROVISIONAL_BASIS, clean(args.provisional), rule, PROVISIONAL_HOURS, layer, sha, fs9.where(kit9), m9, args.coord_ref))
    reason = with_bind(reason, bind_text(kit, sha, expires))
    vals = {"unit": unit, "layer": layer, "reason": reason, "owner": args.owner or "-", "counted": PROVISIONAL_COUNTED,
            "die": args.die or "-", "db_sha12": args.db or "-"}
    return [clean(vals[c]) for c in COLUMNS]


UNROUTED_WORD = re.compile(r"\bunrouted\s+types?\b", re.I)
# OWNER 12-23 "all of the remaining fixes ... using up to M11 (no longer an exception)": signal routing up to M11 is the default for every remaining fix, also for a type that ALREADY has a
# stage-1 record (no M9 pair, no waiver).  Pinned: only these refs take that path; the entry must exist in the hub OWNER-RULES file and say "up to M11".  M12 / M13 are still refused
# (unrouted_row accepts M11 only, check_stack13 refuses the rest); the row stays an ARM row bound to kit + placement + 48 h, counts nothing.
REPAIR_REFS = frozenset({"OWNER 12-23"})
REPAIR_WORD = re.compile(r"\bup to M11\b", re.I)


def check_owner_repair_ref(fs_hub, ref):
    """-> the OWNER-RULES entry text of a pinned REPAIR_REFS ref: a one-line entry of that date, `OWNER` in the first words, containing "up to M11", else refused (fail closed)"""
    m = WAIVER_REF.match(ref or "")
    if not m or ref not in REPAIR_REFS:
        raise Refused("UNROUTED", "%r is not a pinned owner reference for M11 on a routed type (%s)" % (ref, ", ".join(sorted(REPAIR_REFS))))
    where, raw = hub_read(fs_hub, HUB_OWNER_RULES, "OWNER-RULES file")
    yr = time.gmtime(_now()).tm_year
    pat = re.compile(r"^- (?:%d|%d)-%s-%s OWNER\b" % (yr, yr - 1, m.group(1), m.group(2)))
    for x in raw.decode(errors="replace").split("\n"):
        if pat.match(x) and REPAIR_WORD.search(x):
            q = re.search(r'"([^"]{10,300})"', x)                 # the owner's own words go into the row (COORD 12-23)
            return "%s entry '%s'%s" % (where, x[:60], " quote \"%s\"" % q.group(1) if q else "")
    raise Refused("UNROUTED", "%s has no entry for %s that says 'up to M11': %r names nothing the hub allows" % (where, m.group(0), ref))


def tally_unrouted_check(hub, die, tokens, allow_routed=False):
    """OWNER 12-21: POSITIVE evidence from the hub STAGE1-TALLY that the unit is a tally unit WITHOUT a stage-1 record: the tally must spell `die` (exactly: S81 / KV / QC / HEAD ...), hold at
    least one row of that die for one of `tokens`, and every such row must say stage1 `no`.  A row `yes` refuses (names its record); anything else (no row, another die spelling, a blank
    or other stage1 value, a header-only or unreadable or malformed tally) refuses too: fail closed, never 'no row found = fine'."""
    raw = hub.read(HUB_TALLY)
    if not raw:
        raise Refused("UNROUTED", "cannot read the hub tally %s: whether the unit already has a stage-1 record is unknown (fail closed)" % HUB_TALLY)
    try:
        rd = csv.DictReader((ln for ln in raw.decode().splitlines() if not ln.startswith("#")), delimiter="\t")
        if not {"unit", "die", "stage1"} <= set(rd.fieldnames or ()):
            raise ValueError("no unit / die / stage1 columns")
        rows = list(rd)
    except (ValueError, csv.Error, UnicodeDecodeError) as e:
        raise Refused("UNROUTED", "the hub tally is malformed (%s): fail closed" % e) from e
    dies = sorted({r.get("die") for r in rows if r.get("die")})
    if die not in dies:
        raise Refused("UNROUTED", "--die %r is no die of the hub tally (it spells: %s): the die is matched exactly" % (die, ", ".join(dies) or "none: the tally has no rows"))
    mine = [r for r in rows if r.get("die") == die and r.get("unit") in tokens]
    if not mine:
        raise Refused("UNROUTED", "the hub tally has no %s row for %s: --unit / the kit dir name a tally unit, or the type is not in the tally yet (fail closed)" % (die, " / ".join(sorted(tokens))))
    if allow_routed:                                   # OWNER 12-23: the unit must still be a tally unit of this die (fail closed), its stage1 value does not matter
        return mine
    yes = [r for r in mine if (r.get("stage1") or "").strip() == "yes"]
    if yes:
        raise Refused("UNROUTED", "%s/%s already has a stage-1 record in the hub tally (record %s, stage1 yes): an unrouted-type arm is for types without one; "
                      "use the M9 pair rows (add / --provisional) for it" % (yes[0].get("die"), yes[0].get("unit"), str(yes[0].get("record"))[:12]))
    odd = [r for r in mine if (r.get("stage1") or "").strip() != "no"]
    if odd:
        raise Refused("UNROUTED", "the hub tally row of %s/%s says stage1 %r, not 'no': fail closed" % (odd[0].get("die"), odd[0].get("unit"), odd[0].get("stage1")))
    return mine


def unrouted_row(args, fs, kit, unit, tokens, layer, text):
    """OWNER 12-21: the arm row of an UNROUTED type's M11 kit.  Checks: the kit is stack13 at M11 (layer, from check_stack13), the unit has no stage-1 record in the hub tally,
    the OWNER-RULES entry named by the reference allows M11, the kit has a macro placement to bind.  SKIPS the M9 pair and the M9 failure cite (there is no M9 kit).  Counted column
    `arm (not counted; basis=OWNER-M11-UNROUTED)`, last reason token = [bind kit=... sha=... expires=<48 h>]."""
    if layer != "M11":
        raise Refused("UNROUTED", "the kit is stack13 at %s: --owner-unrouted is for M11 arms only" % layer)
    if not args.die:
        raise Refused("UNROUTED", "--die is required (the tally is read by die and unit)")
    ref = args.owner_unrouted.strip()
    hub = hub_fs(fs.run)
    repair = ref in REPAIR_REFS
    rule = check_owner_repair_ref(hub, ref) if repair else check_owner_ref(hub, ref, flag="--owner-unrouted", code="UNROUTED", require=UNROUTED_WORD)
    tally_unrouted_check(hub, args.die, set(tokens), allow_routed=repair)
    sha, where, _mp = macro_sha(fs, kit, text)
    if sha is None:
        raise Refused("UNROUTED", "kit has no macro placement file at %s to bind the row to" % where)
    expires = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(_now() + PROVISIONAL_HOURS * 3600))
    reason = ("%s ref=%s (%s); %s; stack13 %s arm; M9 pair and M9 failure cite not required; at most %d h, this kit only; coord-ref %s"
              % (UNROUTED_BASIS, clean(ref), rule, "type with a stage-1 record allowed by %s (M11 is the default for remaining fixes)" % ref if repair else "no routed stage-1 record in the hub tally",
                 layer, PROVISIONAL_HOURS, args.coord_ref))
    if getattr(args, "renew", False):
        reason += "; RENEWAL (same kit, same macro_place sha256, tally still stage1 no)"
    reason = with_bind(reason, bind_text(kit, sha, expires))
    vals = {"unit": unit, "layer": layer, "reason": reason, "owner": args.owner or "-", "counted": UNROUTED_COUNTED, "die": args.die, "db_sha12": args.db or "-"}
    return [clean(vals[c]) for c in COLUMNS]


COUNTED_TEXT = "counted (M11 exception: strict M9 pair, own 6_final.odb)"      # starts with `counted`: tally_marks.m10_m11_exceptions reads it; ot_m12_hold.exception_rows does not (arm rows only)
FINAL_DB = "6_final.odb"


HUB_TALLY = "/srv/opentallas-scratch2/claude/hub-coord/lanes/STAGE1-TALLY.tsv"


def relay_final(src, dst, hub, kit, log, mp, unit, die):
    """Verify a routed export on another host against the original arm and the published Stage 1 tally."""
    if unit != os.path.basename(kit) or not dst.host or dst.host == src.host:
        raise Refused("RELAY", "need a different destination host and the exact kit unit")
    base = os.path.dirname(placed_db(kit))
    for path in [os.path.join(kit, "config.mk"), log, mp] + [
            os.path.join(base, name + ext) for name in ("4_cts", "5_1_grt") for ext in (".odb", ".sdc")]:
        digest = src.sha256(path)
        if not digest or digest != dst.sha256(path):
            raise Refused("RELAY", "source and destination need identical " + path)
    raw = dst.read(os.path.join(kit, "stage1/signoff.json"))
    tally = hub.read(HUB_TALLY)
    if not raw or not tally:
        raise Refused("RELAY", "missing destination Stage 1 record or hub tally")
    try:
        rows = csv.DictReader((ln for ln in tally.decode().splitlines() if not ln.startswith("#")), delimiter="\t")
        found = [r for r in rows if r["unit"] == unit and r["die"] == die]
        record_sha = hashlib.sha256(raw).hexdigest()
        if len(found) != 1 or found[0]["stage1"] != "yes" or found[0]["record"] != record_sha:
            raise Refused("RELAY", "need a unique hub Stage 1 row matching the exported record")
        record = json.loads(raw)
        inputs = record["inputs"]
        final = os.path.join(base, FINAL_DB)
        db = found[0]["odb_sha256"]
        if not (record["stage"] == 1 and record["name"] == "dp_" + unit and record["max_layer_used"] == "M11"
                and inputs["kit"] == kit and inputs["odb"] == final and inputs["odb_sha256"] == db
                and re.fullmatch(r"[a-f0-9]{64}", db) and dst.sha256(final) == db):
            raise Refused("RELAY", "Stage 1 record, layer, kit or full database digest mismatch")
    except (ValueError, TypeError, KeyError, csv.Error) as e:
        raise Refused("RELAY", "malformed Stage 1 evidence: %s" % e) from e
    return db, record_sha


def counted_args(args, fs, kit, unit, relay_db=None):
    """--counted: -> the sha256 of the M11 kit's own 6_final.odb, or None when --counted is not given.  A COUNTED exception grants (tally_marks.granted, rule #259) only a row whose
    counted column starts `counted`, die is set, layer is M11 and db_sha12 is a prefix of the COUNTED database's sha: so --db must be 12 lower-case hex digits and equal the first 12
    of the kit's own 6_final.odb (a database the writer hashes itself, never a sha the caller types).  Only with --supersede (a counted row replaces an arm row of the same unit)."""
    if not getattr(args, "counted", False):
        return None
    if not getattr(args, "supersede", False):
        raise Refused("COUNTED", "--counted needs --supersede: a counted row is appended over the unit's arm row, never written as a first row")
    if getattr(args, "owner_waiver", None) is not None or getattr(args, "provisional", None) is not None:
        raise Refused("COUNTED", "--counted with --owner-waiver / --provisional: a waiver or provisional row is not the strict pair and counts nothing (review of #421)")
    if not re.fullmatch(r"[0-9a-f]{12}", args.db or ""):
        raise Refused("COUNTED", "--counted needs --db <12 lower-case hex digits> (the first 12 of the M11 kit's 6_final.odb sha256): %r" % (args.db,))
    if (args.die or "").strip() in ("", "-"):
        raise Refused("COUNTED", "--counted needs --die: a counted row with no die is a wildcard")
    final = os.path.join(kit, "run/results/asap7/dp_%s/base/%s" % (os.path.basename(kit.rstrip("/")), FINAL_DB))
    h = relay_db if relay_db is not None else fs.sha256(final)
    if h is None:
        raise Refused("COUNTED", "no %s: the M11 kit has no exported database to count (%s)" % (FINAL_DB, fs.where(final)))
    if not h.startswith(args.db):
        raise Refused("COUNTED", "--db %s is not the M11 kit's own %s (sha256 %s): a counted exception names the database it counts" % (args.db, FINAL_DB, h[:12]))
    return h


# TOOLFIX-B 12-21 (review B2): the hosts an M9 unit can be launched from: the hub (alias or own host name) and the build hosts.  Nothing else is contacted or read.
def _fleet_hosts():
    """the host names of tools/autopilot/auto_export.py HOSTS, read as a literal from that file (not imported: it pulls in the whole exporter).  A file or literal
    that cannot be read gives (): then only the hub names are launch hosts (fail closed)"""
    import ast
    here = Path(__file__).resolve().parent
    if here.name != "die_plan" or here.parent.name != "tools":
        return ()
    source = here.parent / "autopilot" / "auto_export.py"
    try:
        if source.resolve() != source:
            return ()
        tree = ast.parse(source.read_text())
        # Read only unambiguous top-level constants. Standalone copies
        # without the matching exporter retain just the pinned hub.
        def names(key):
            writes = [n for n in ast.walk(tree) if isinstance(n, ast.Name)
                      and n.id == key and isinstance(n.ctx, (ast.Store, ast.Del))]
            if len(writes) != 1:
                raise ValueError(key)
            for stmt in tree.body:
                if isinstance(stmt, ast.Assign) and stmt.targets == writes:
                    hosts = ast.literal_eval(stmt.value)
                    if (isinstance(hosts, tuple) and hosts and
                            all(isinstance(h, str) and re.fullmatch(r"(?:intel|epyc)[1-9][0-9]*", h) for h in hosts)
                            and len(set(hosts)) == len(hosts)):
                        return hosts
            raise ValueError(key)

        active = names("HOSTS")
        retired = names("TERMINATED_HOSTS")
        return () if set(active).intersection(retired) else active
    except (OSError, RuntimeError, SyntaxError, ValueError, TypeError):
        return ()


LAUNCH_HOSTS = frozenset(_fleet_hosts()) | {HUB_HOST, HUB_HOSTNAME}      # the exporter's fleet list plus the hub names (epyc11/12 are terminated and not in it)


def launch_fs(args, fs_hub, run, fs_launch=None):
    """Resolve the client identity used by tools/fleet/ot_status.py:host()."""
    host = getattr(args, "launch_host", None)
    if host is None:
        return fs_hub, HUB_OT_STATUS, None
    if not HOST_OK.fullmatch(host):
        raise Refused("SSH", "--launch-host must be a plain host name")
    if host not in LAUNCH_HOSTS:       # localhost, loopback, a laptop, any other name: never believed
        raise Refused("LAUNCH-HOST", "--launch-host %s is not a fleet host (%s)" % (host, ", ".join(sorted(LAUNCH_HOSTS))))
    local = socket.gethostname()
    selected = Fs("" if host in (local, local.split(".")[0]) else host, run)
    if fs_launch is not None:
        if fs_launch.host != selected.host:
            raise Refused("SSH", "launch reader does not match --launch-host")
        selected = fs_launch
    if selected.host:
        rc, raw = selected._ssh("uname -n")
        local = raw.decode(errors="replace").removesuffix("\n")
        if rc or not HOST_OK.fullmatch(local):
            raise Refused("SSH", "cannot identify ot-run client on %s" % selected.host)
    return selected, LAUNCH_OT_STATUS, local.split(".")[0]


def build_row(args, fs=None, fs9=None, fs_launch=None):
    """every check, in order (a) (b) (c) (d) -> the row's values in COLUMNS order"""
    unr = getattr(args, "owner_unrouted", None) is not None
    if getattr(args, "renew", False) and not unr:
        raise Refused("RENEW", "--renew goes with --owner-unrouted (the only row class that renews)")
    if unr:                                              # OWNER 12-21: no M9 kit exists: every flag of the M9 / waiver / counted paths is refused rather than half-honoured
        bad = [f for f in ("provisional", "owner_waiver", "m9_fail_cite", "m9_stop_cite", "final_host", "legacy_m12_sha256", "launch_host") if getattr(args, f, None)]
        bad += [f for f in ("counted", "supersede") if getattr(args, f, False)]
        if bad:
            raise Refused("UNROUTED", "--owner-unrouted does not combine with: %s" % ", ".join("--" + b.replace("_", "-") for b in bad))
    kit, kit9 = args.kit.rstrip("/"), (args.m9_kit or "").rstrip("/")
    fs = fs or Fs(args.host)
    fs9 = fs9 or Fs(args.m9_host if args.m9_host is not None else args.host)
    if getattr(args, "launch_host", None) is not None and getattr(args, "owner_waiver", None) is None:
        raise Refused("OWNER-WAIVER", "--launch-host requires --owner-waiver")
    final_host = getattr(args, "final_host", None)
    if final_host is not None and (not getattr(args, "counted", False) or getattr(args, "provisional", None) is not None):
        raise Refused("RELAY", "--final-host requires a counted full row")
    tokens = unit_tokens(kit)
    if not tokens:
        raise Refused("UNIT", "%s is not a kit directory <arm>/gen/<unit> with a grantable name: a row for a lane or arm dir "
                      "would admit every M10/M11 kit under it" % kit)
    if (getattr(args, "provisional", None) is not None or unr) and not args.unit:
        raise Refused("UNIT", "--provisional / --owner-unrouted needs --unit, exactly one of %s: a provisional row is bound to this one kit, never to a default token" % ", ".join(tokens))
    unit = args.unit or tokens[0]
    if unit not in tokens:
        raise Refused("UNIT", "unit %r is not the arm dir or the kit dir of %s (allowed: %s): judge() admits every kit whose "
                      "path has the token as a component, so a generic component (gen, run, a home dir) would admit "
                      "every M10/M11 kit" % (unit, kit, ", ".join(tokens)))
    text = kit_text(fs, kit)
    layer = check_stack13(text, fs.where(os.path.join(kit, "config.mk")))
    if unr:
        return unrouted_row(args, fs, kit, unit, tokens, layer, text)
    if getattr(args, "provisional", None) is not None:
        return provisional_row(args, fs, fs9, kit9, unit, layer, text)
    log, l21, l96, ltot, tot, fresh = check_grt(fs, kit, layer, text)
    sha, where, mp = macro_sha(fs, kit, text)
    if sha is None:
        raise Refused("M9-PAIR", "kit has no macro placement file at %s" % where)
    mp_t, log_t = fs.mtime(mp), fs.mtime(log)
    if mp_t is None or log_t is None or mp_t > log_t:
        raise Refused("GRT-STALE", "%s (mtime %s) is newer than %s (mtime %s): the GRT run did not route this placement"
                      % (where, mp_t, fs.where(log), log_t))
    _, cfg9_t = check_m9(fs9, kit9, sha, where, text)
    waiver = getattr(args, "owner_waiver", None)
    if waiver is not None:
        waiver = waiver.strip()
        if args.m9_fail_cite:
            raise Refused("OWNER-WAIVER", "--owner-waiver with --m9-fail-cite: an M9 failure on record needs no waiver; use one or the other")
        m9, log_sha = check_m9_stop(fs9, kit9, cfg9_t, args.m9_stop_cite, args.m9_stop_overflow)
        fs_hub = hub_fs(fs9.run)                               # the PINNED hub (not --m9-fail-host): its OWNER-RULES and ledger
        rule = check_owner_ref(fs_hub, waiver)
        ot_unit, auth = check_waiver_auth(fs_hub, unit, args.m9_stop_cite, waiver, log_sha)
        fs_bind, bind_dir, launch_node = launch_fs(args, fs_hub, fs9.run, fs_launch)
        m9 += "; owner ref %s; %s; unit bound to the M9 kit by %s" % (rule, auth, bind_unit(fs_bind, ot_unit, kit9, fs9.host or socket.gethostname(), bind_dir, launch_node=launch_node))
        base = check_m9_same_base(fs, kit, fs9, kit9, args.m9_stop_cite, log11=log)   # route-only M9 on the M11 kit's own placed database; a resume receipt is fine then
        m9 += "; " + check_m9_macro_age(fs9, kit9, cfg9_t, args.m9_stop_cite, resume_ok=True) + "; " + base
    else:
        m9 = check_m9_fail(fs9, kit9, cfg9_t, args.m9_fail_cite, Fs(args.m9_fail_host, fs9.run))
        base = check_m9_same_base(fs, kit, fs9, kit9, args.m9_fail_cite, log11=log)
        m9 += "; " + check_m9_macro_age(fs9, kit9, cfg9_t, args.m9_fail_cite, resume_ok=True) + "; " + base
    reason = ("stack13 %s arm vs M9 comparison kit; GRT freshness: %s; GRT-0021 Max routing layer %s %s:%d; GRT-0096 %s:%d Total "
              "resource %s demand %s usage %s%% H/V/total %s/%s/%s %s:%d; macro_place sha256 %s; M9 kit %s (%s); coord-ref %s"
              % (layer, fresh, layer, fs.where(log), l21, fs.where(log), l96, tot[0], tot[1], tot[2], tot[3], tot[4], tot[5],
                 fs.where(log), ltot, sha, fs9.where(kit9), m9, args.coord_ref))
    if waiver is not None:
        reason = "%s ref=%s; M9 stop evidence %s; %s" % (WAIVER_BASIS, clean(waiver), args.m9_stop_cite, reason)
    relay_db = None
    label = COUNTED_TEXT
    if final_host is not None:
        if layer != "M11":
            raise Refused("RELAY", "only M11 arms can use --final-host")
        dst = Fs(final_host, fs.run)
        relay_db, record_sha = relay_final(fs, dst, hub_fs(fs.run), kit, log, mp, unit, args.die)
        label += " final-host=%s record=%s" % (dst.host, record_sha)
    counted = counted_args(args, fs, kit, unit, relay_db)
    if counted:
        check_grt_gate(fs, kit)                                  # COUNT-AUDIT R99: a counted row needs the exported run's own last GRT-0096 Total overflow <= M9_FAIL_GATE
        reason = reason.replace("; coord-ref ", "; counted on 6_final.odb sha256 %s; coord-ref " % counted, 1)
    reason = with_bind(reason, bind_text(kit, sha))
    vals = {"unit": unit, "layer": layer, "reason": reason, "owner": args.owner or "-",
            "counted": label if counted else WAIVER_COUNTED if waiver is not None else "arm (not counted)",
            "die": args.die or "-", "db_sha12": args.db or "-"}
    return [clean(vals[c]) for c in COLUMNS]


def _rows_of(old):
    """data rows (lists of columns) of the file bytes, in file order"""
    return [ln.split("\t") for ln in old.decode(errors="replace").split("\n") if ln.strip() and not ln.startswith("#")]


def _last(rows, unit):
    """the LAST row of a unit (the ledger is append-only and the last row decides), or None"""
    hit = [r for r in rows if r and r[0].strip() == unit]
    return hit[-1] if hit else None


def _is_arm(row):
    """an unrouted ARM row (written by --owner-unrouted, its renewal or its strike): decided per (unit, kit, placement), never the unit's own row"""
    return row is not None and len(row) > 4 and (UNROUTED_BASIS in row[4] or row[2].startswith(UNROUTED_BASIS))       # the reason STARTS with the basis (free text in --why / --coord-ref can carry it anywhere else)


def _last_unit(rows, unit):
    """the last row of the unit that is NOT an unrouted arm row: the row supersede / a plain full add / a confirm judge (M1: an unrouted arm under the type name must never
    block the counted path of the unit's full row, struck or not)"""
    hit = [r for r in rows if r and r[0].strip() == unit and not _is_arm(r)]
    return hit[-1] if hit else None


def _bind_of(row):
    return HOLD.parse_bind(row[2]) if len(row) > 2 else None


def _key(row):
    """(unit, kit dir, macro_place sha256) of a row: the identity of ONE bound arm of a unit (OWNER 12-21: several arms per unrouted type)"""
    b = _bind_of(row)
    return (row[0].strip(), b["kit"].rstrip("/"), b["sha"]) if b else (row[0].strip(), "", "")


def _last_key(rows, key):
    """the last row of one arm (unit + kit + placement), or None"""
    hit = [r for r in rows if len(r) > 4 and r[0].strip() == key[0] and _key(r) == key]
    return hit[-1] if hit else None


def _kind(row):
    """provisional / struck / full / None of a row's counted column"""
    if row is None or len(row) < 5:
        return None
    c = row[4].strip()
    return "provisional" if (c.startswith("arm") and (PROVISIONAL_BASIS in c or UNROUTED_BASIS in c)) else "struck" if c.startswith("struck") else "full"


def _sha(row):
    """the macro_place sha256 a row is bound to (its `[bind ...]` token), or None"""
    b = HOLD.parse_bind(row[2]) if row is not None and len(row) > 2 else None
    return b.get("sha") if b else None


_SHAPE = re.compile(r"^(?P<pre>.*macro_place sha256 [0-9a-f]{64}; )M9 kit (?P<m9>.*); coord-ref (?P<ref>[^\[]*?)(?P<bind> \[bind .*\])?$")


_BASE = re.compile(r"same base 4_cts\.odb sha256 ([0-9a-f]{64})")
_COUNTED_NOTE = re.compile(r"; counted on 6_final\.odb sha256 ([0-9a-f]{64})")


def old_base_sha(old, fs):
    """the 4_cts.odb sha256 an existing row was written against: the `same base` note of a row written since #398, else (an older row) the sha256 of the 4_cts.odb of the M11 kit its
    reason names (its GRT cite path), hashed now; None when neither can be had"""
    m = _BASE.search(old[2])
    if m:
        return m.group(1)
    a = _PAIR_M11.search(old[2])
    return fs.sha256(placed_db(a.group(2))) if a else None


def supersede_row(old, new, path="the ledger", fs=None):
    """-> NEW with a `; supersedes row sha256 <12>` note (placed after the M9 segment, before coord-ref; the bind stays last).  COORD ruling 12-19 (KV-PV-REBUILD, kv3_pv_v2e):
    a full row's M9 cite is replaced by APPENDING a new full row.  Refused unless the unit's last row exists and is a FULL row (a provisional or struck row is confirmed / reopened
    by a plain full `add`), both rows have the writer's shape, every column except the reason is equal, the reason is equal outside the `M9 kit ...` segment (M11 GRT cite,
    freshness, macro_place sha256, coord-ref, bind), and the M9 segment actually differs.  The strict check of the NEW cite ran in build_row."""
    if old is None:
        raise Refused("SUPERSEDE", "%s has no row for unit %s: nothing to supersede (use a plain add)" % (path, new[0]))
    if _kind(old) != "full":
        raise Refused("SUPERSEDE", "the last row of %s is %s: only a FULL row is superseded (a provisional row is confirmed, a struck one reopened, by a plain full `add`)" % (new[0], _kind(old)))
    if len(old) != len(COLUMNS) or len(new) != len(COLUMNS):
        raise Refused("SUPERSEDE", "the old row of %s has %d columns, the new one %d (the ledger has %d)" % (new[0], len(old), len(new), len(COLUMNS)))
    mo, mn = _SHAPE.match(old[2]), _SHAPE.match(new[2])
    if not mo or not mn:
        raise Refused("SUPERSEDE", "the reason of the %s row is not in the writer's shape (macro_place sha256; M9 kit ...; coord-ref ...): not superseded" % ("old" if not mo else "new"))
    cn = _COUNTED_NOTE.search(new[2])
    counted = new[4].startswith("counted")
    if counted != bool(cn):
        raise Refused("SUPERSEDE", "the counted column and the `counted on 6_final.odb` note of %s disagree" % new[0])
    if counted:
        # COUNTED grant (COORD 12-19): only the counted / die / db_sha12 columns change, from an ARM row of the unit (or, for a re-export on a NEW database, from an earlier counted row
        # of ANOTHER database); the strict pair ran in build_row; the base must be the one the old row was written against
        if not (old[4].startswith("arm") or (old[4].startswith("counted") and old[6] != new[6])):
            raise Refused("COUNTED", "the last row of %s is %s (db %s): a counted row replaces an ARM row, or an earlier counted row of ANOTHER database (a re-export with a new db sha needs "
                          "its own fresh --counted row)" % (new[0], old[4][:40], old[6]))
        if not cn.group(1).startswith(new[6]) or not re.fullmatch(r"[0-9a-f]{12}", new[6]):
            raise Refused("COUNTED", "db_sha12 %r of %s is not the prefix of the counted 6_final.odb sha256" % (new[6], new[0]))
        if new[5].strip() in ("", "-"):
            raise Refused("COUNTED", "a counted row of %s needs a die" % new[0])
        nb, ob = _BASE.search(new[2]), (old_base_sha(old, fs) if fs is not None else None)
        if not nb or not ob or nb.group(1) != ob:
            raise Refused("COUNTED", "the 4_cts.odb base of the new row (%s) is not the one the old row of %s was written against (%s): another build is not superseded by a counted row"
                          % ((nb.group(1)[:12] if nb else "none"), new[0], (ob or "unknown")[:12]))
        free = (4, 5, 6)
    else:
        free = ()
    for i in range(len(old)):
        if i != 2 and i not in free and old[i] != new[i]:
            raise Refused("SUPERSEDE", "column %d of %s differs (%r -> %r): only the M9 cite may change" % (i, new[0], old[i][:60], new[i][:60]))
    if counted and old[5] not in ("-", "") and old[5] != new[5]:
        raise Refused("SUPERSEDE", "the die of %s changes (%r -> %r): a counted row keeps the old row's die" % (new[0], old[5], new[5]))
    # Host snapshots ignore unbound rows. Adding the writer's bind would grant host admission.
    if HOLD.parse_bind(old[2]) is None:
        raise Refused("SUPERSEDE", "legacy unbound or malformed row for %s: adding a bind changes host admission and needs a separate COORD decision" % new[0])
    for part in ("pre", "ref", "bind"):
        if (mo.group(part) or "") != (mn.group(part) or ""):
            raise Refused("SUPERSEDE", "the reason of %s differs outside its M9 cite (%s): %r -> %r" % (new[0], part, (mo.group(part) or "")[-80:], (mn.group(part) or "")[-80:]))
    # The previous append's audit marker is outside the cite emitted by build_row.  A COUNTED old row ends its M9 segment with the counted note, so the $-anchored strip below does not
    # apply to it; that is harmless: the replay check is skipped for a counted NEW row (its point is the database), and a non-counted new row over a counted old row is refused above
    # (the counted column differs), so a counted old row never reaches this comparison with a non-counted new one.
    m9n = _COUNTED_NOTE.sub("", mn.group("m9"))
    old_cite = re.sub(r"; supersedes row sha256 [0-9a-f]{12}$", "", mo.group("m9"))
    if old_cite == m9n and not counted:
        raise Refused("SUPERSEDE", "the new M9 cite of %s is identical to the old one: nothing to supersede" % new[0])
    digest = hashlib.sha256("\t".join(old).encode()).hexdigest()[:12]
    out = list(new)
    note = "; counted on 6_final.odb sha256 %s" % cn.group(1) if counted else ""
    out[2] = "%sM9 kit %s; supersedes row sha256 %s%s; coord-ref %s%s" % (mn.group("pre"), m9n, digest, note, mn.group("ref"), mn.group("bind") or "")
    return out


def legacy_m12_arm(path, rows, row, pin, dry_run, reviewed):
    """Under the append lock, allow only an unused arm beside a single historical M12 type."""
    bind = HOLD.parse_bind(row[2])
    kit = bind["kit"] if bind else ""
    arm, typ = Path(kit).parent.parent.name, Path(kit).name
    if (not re.fullmatch(r"[0-9a-f]{64}", pin) or row[1] != "M11" or row[4] != PROVISIONAL_COUNTED
            or row[5] in ("", "-") or row[6] != "-" or row[0] != arm or arm == typ
            or unit_tokens(kit) != [arm, typ] or os.path.normpath(kit) != kit):
        raise Refused("LEGACY", "need a full OLD-STACK SHA256, a distinct M11 arm --unit, --die and no --db")
    hits = [r for r in rows if r[0].strip() == typ]
    if (len(hits) != 1 or len(hits[0]) != len(COLUMNS) or hits[0][:2] != [typ, "M12"]
            or hits[0][4:] != ["counted at stage 1 (cited db)", row[5], pin[:12]] or "[bind" in hits[0][2]):
        raise Refused("LEGACY", "expected one unbound counted M12 row matching type, die and database")
    for r in rows:
        prior = HOLD.parse_bind(r[2]) if len(r) > 2 else None
        if prior and {arm, typ}.intersection(unit_tokens(prior["kit"])):
            raise Refused("DUP", "arm or type already has a bound row under another token")
    stack = _rows_of(_read(os.path.join(os.path.dirname(path), "OLD-STACK.tsv")))
    candidates = [r for r in stack if r[0].startswith(pin[:12]) or (len(r) > 2 and r[2] == typ)]
    if candidates != [[pin, row[5], typ, "M12"]]:
        raise Refused("LEGACY", "ambiguous or missing exact OLD-STACK.tsv database, die, type and M12 layer")
    row = list(row)
    digest = hashlib.sha256("\t".join(hits[0]).encode()).hexdigest()
    note = "legacy M12 type %s db sha256 %s row sha256 %s" % (typ, pin, digest)
    row[2] = row[2].replace(" [bind ", "; " + note + " [bind ")
    if not dry_run:
        # Bind the write to the byte-exact dry run. Time spent awaiting review uses up the original lease.
        preview = _read(reviewed)
        match = re.search(rb" expires=(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ)\]\t", preview)
        if not match:
            raise Refused("LEGACY", "missing reviewed expiry")
        expiry = match[1].decode()
        try:
            deadline = calendar.timegm(time.strptime(expiry, "%Y-%m-%dT%H:%M:%SZ"))
        except (ValueError, OverflowError):
            raise Refused("LEGACY", "invalid reviewed expiry")
        if time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(deadline)) != expiry or not 0 < deadline - _now() <= PROVISIONAL_HOURS * 3600:
            raise Refused("LEGACY", "expired or extended provisional lease")
        row[2] = row[2].rsplit(" expires=", 1)[0] + " expires=" + expiry + "]"
        if preview != ("DRY-RUN " + "\t".join(row) + "\n").encode():
            raise Refused("LEGACY", "freshly checked row differs from the reviewed dry run")
    return row


def append_row(path, row, dry_run=False, mode="full", also=(), fs=None, legacy_m12=None, reviewed=None):
    """APPEND one row atomically (flock, content-match RACE check, mode kept, a .bak-m11exc-<UTC> copy of the file first); the existing bytes are
    the prefix of the new file, nothing is rewritten or erased (P9 review 12-19).  The last row of a unit decides, so a later row supersedes.
      mode full         the unit has no row, or its last row is provisional / struck (a full row confirms or reopens it, the earlier rows stay)
      mode provisional  neither the unit nor any unit in ALSO (the kit's other admission tokens) has any row: a provisional row is never renewed, and a
                        struck token can never be re-added under another token of the same kit. The explicit legacy M12 pin permits only
                        a single historical type record alongside a new arm.
      mode unrouted     OWNER 12-21: one bound ARM row per (unit, kit dir, macro_place sha256); refused only for the same arm, or the same kit + placement under another token of the kit
      mode renew        the unit's live unrouted arm row of this kit and placement is renewed for another 48 h (unlimited)
      mode strike       the arm's last row is provisional: the struck row is its copy with counted STRUCK_COUNTED
      mode supersede    the unit's last row is a FULL row; the new full row may differ from it only in its M9 cite (see supersede_row): it is appended with a
                        `; supersedes row sha256 <12>` note, the old line is never edited, and the last row decides from then on"""
    path = os.path.realpath(path)                 # a symlinked lanes file keeps its link; the target is replaced
    d = os.path.dirname(path)
    dfd = os.open(d, os.O_RDONLY)
    try:
        fcntl.flock(dfd, fcntl.LOCK_EX)
        try:
            old = Path(path).read_bytes()
        except OSError as e:
            raise Refused("NO-FILE", "cannot read %s: %s" % (path, e))
        header_columns(old.decode(errors="replace"))
        rows = _rows_of(old)
        last = _last(rows, row[0])
        if mode in ("supersede", "full"):
            last = _last_unit(rows, row[0])                                   # M1: unrouted arm rows of the unit never count as its last row here
        if mode == "provisional":
            sha = _sha(row)
            # a struck or earlier provisional kit COPIED to a new arm dir keeps its macro_place sha256: it inherits the strike / the spent 48 h (R2 review 12-19)
            reused = [r[0] for r in rows if len(r) > 4 and _kind(r) in ("provisional", "struck") and sha and _sha(r) == sha]
            if reused:
                raise Refused("DUP", "%s already has a provisional / struck row (%s) bound to the same macro_place sha256 %s: a copy of that kit inherits it; "
                              "only a full `add` with its own GRT reopens the unit" % (path, ", ".join(sorted(set(reused))), sha))
            if legacy_m12 is not None:
                row = legacy_m12_arm(path, rows, row, legacy_m12, dry_run, reviewed)
                also = ()  # Only the historical type was matched. The arm itself must be unused.
            seen = [u for u in (row[0], *also) if _last(rows, u) is not None]
            if seen:
                raise Refused("DUP", "%s already has a row for %s (%s): a provisional row is neither renewed nor re-added under another token of the "
                              "kit; a struck unit is reopened only by a full `add` with the kit's own GRT" % (path, ", ".join(seen), _kind(_last(rows, seen[0]))))
        elif mode == "unrouted":
            # OWNER 12-21: a unit can hold several bound arm rows, one per (kit dir, macro_place sha256): plan of record, x-only growth, two-axis growth, halo events.  Only the SAME arm
            # (unit + kit + placement) is a duplicate: renew it, or strike it (a strike forbids that arm only, never another kit of the unit)
            twin = sorted({r[0].strip() for r in rows if len(r) > 4 and _bind_of(r) and r[0].strip() != row[0].strip() and _key(r)[1:] == _key(row)[1:]})
            if twin:                                                          # L1: a kit has two tokens (arm dir, type): the same kit + placement under the other token is the same arm
                raise Refused("DUP", "%s already has a row for kit %s and macro_place sha256 %s under %s: the same kit and placement is one arm whatever its token (a strike stays a strike; "
                              "renew or strike it under that token)" % (path, _key(row)[1], _key(row)[2][:12], ", ".join(twin)))
            same = _last_key(rows, _key(row))
            if same is not None:
                raise Refused("DUP", "%s already has a row for %s bound to kit %s and macro_place sha256 %s (%s): that arm is renewed with --renew, struck with `strike --kit`; "
                              "a NEW kit or placement of the unit gets its own row" % (path, row[0], _key(row)[1], _key(row)[2][:12], _kind(same)))
        elif mode == "renew":
            # OWNER 12-21: only the unit's own unrouted arm row of THIS kit and placement renews (expired or not); the new row is appended (the old stays).  No limit on renewals: each
            # one re-runs every check of the first row (the tally still says stage1 no, the OWNER-RULES entry, M11 stack13)
            same = _last_key(rows, _key(row))
            if same is None or _kind(same) != "provisional" or UNROUTED_BASIS not in same[4]:
                raise Refused("RENEW", "%s has no live unrouted arm row (basis=OWNER-M11-UNROUTED) for %s bound to kit %s and macro_place sha256 %s (%s): a renewal keeps the same kit and "
                              "placement; a new kit or placement is a new row (`add --owner-unrouted` without --renew)" % (path, row[0], _key(row)[1], _key(row)[2][:12], _kind(same) or "absent"))
            row = list(row)
            row[2] = row[2].replace(" [bind ", "; renews row sha256 %s [bind " % hashlib.sha256("\t".join(same).encode()).hexdigest()[:12], 1)
        elif mode == "supersede":
            row = supersede_row(last, row, path, fs)
        elif mode == "strike":
            last = _last_key(rows, _key(row)) or last                     # the arm the struck copy is bound to; one arm's strike leaves the unit's other arms alone
            if _kind(last) != "provisional":
                raise Refused("STRIKE", "the last row of the arm %s is %s: only a provisional row is struck" % (row[0], _kind(last) or "absent"))
        elif last is not None and _kind(last) == "full":
            raise Refused("DUP", "%s already has a row for unit %s" % (path, row[0]))
        elif last is not None and _kind(last) in ("provisional", "struck") and _sha(last) and _sha(last) != _sha(row):
            raise Refused("CONFIRM", "the last row of %s is %s and bound to macro_place sha256 %s; this full row is bound to %s: a full `add` from a different "
                          "placement does not confirm or reopen it" % (row[0], _kind(last), _sha(last), _sha(row)))
        line = ("\t".join(row) + "\n").encode()
        new = old + (b"" if not old or old.endswith(b"\n") else b"\n") + line
        if dry_run:
            return line.decode()
        st = os.stat(path)
        bak = "%s.bak-m11exc-%s-%d" % (path, time.strftime("%Y%m%dT%H%M%SZ", time.gmtime(_now())), time.time_ns() % 10**6)
        fd, tmp = tempfile.mkstemp(dir=d, prefix=".m11exc.", suffix=".tmp")
        try:
            with open(bak, "xb") as f:
                f.write(old)
            with os.fdopen(fd, "wb") as f:
                f.write(new)
                f.flush()
                os.fsync(f.fileno())
            os.chmod(tmp, st.st_mode & 0o7777)
            if Path(path).read_bytes() != old:    # a writer that does not take our lock (hand edit, hub sync)
                raise Refused("RACE", "%s changed while the row was being written; nothing written, run again" % path)
            os.replace(tmp, path)
        except BaseException:
            if os.path.exists(tmp):
                os.unlink(tmp)
            raise
        return line.decode()
    finally:
        os.close(dfd)


def strike_row(path, unit, why, dry_run=False, kit=None, sha=None):
    """P9: strike a unit's PROVISIONAL row by APPENDING its copy with counted STRUCK_COUNTED and ` | STRUCK: why` (the provisional row stays in the
    file as the record; the last row decides, so the hold and stack13_postgen grant nothing afterwards).  OWNER 12-21: a unit can hold several bound arms; `kit` names the one to
    strike (without it the unit's only live arm; several: refused, naming them); a strike forbids that arm only"""
    if not why.strip():
        raise Refused("STRIKE", "--why is empty: a struck row names its reason")
    raw = _read(path)
    header_columns(raw.decode(errors="replace"))
    rows = _rows_of(raw)
    arms = {}
    for r in rows:
        if len(r) > 4 and r[0].strip() == unit and _bind_of(r):
            arms[_key(r)] = r                                                  # the last row of each arm (kit + placement)
    live = {k: r for k, r in arms.items() if _kind(r) == "provisional"}
    want = os.path.normpath(os.path.abspath(kit)) if kit else None
    if sha is not None:
        sha = sha.lower()
    if sha and not kit:
        raise Refused("STRIKE", "--sha names a placement of ONE kit: give --kit with it (without --kit the sha was ignored)")
    if sha is not None and not re.fullmatch(r"[0-9a-f]{6,64}", sha):
        raise Refused("STRIKE", "--sha %r is not a hex prefix (6-64) of the macro_place sha256" % sha)
    if want:
        pick = [r for k, r in live.items() if os.path.normpath(k[1]) == want and (not sha or k[2].startswith(sha))]
        if len(pick) != 1:
            raise Refused("STRIKE", "%s has %d live bound arm(s) of %s on kit %s%s%s" % (path, len(pick), unit, want, " with macro_place sha256 %s..." % sha if sha else "",
                          ("; arms: " + ", ".join(sorted("%s sha %s" % (k[1], k[2][:12]) for k in live))) if live else "") + ("" if sha or len(pick) < 2 else
                          " (a kit regenerated in place holds one row per placement: name the one with --sha)"))
        last = pick[0]
    elif len(live) > 1:
        raise Refused("STRIKE", "%s holds %d live bound arms of %s (%s): name the one to strike with --kit" % (path, len(live), unit, ", ".join(sorted("%s sha %s" % (k[1], k[2][:12]) for k in live))))
    else:
        last = next(iter(live.values())) if live else _last(rows, unit)
    if last is None or len(last) < 7:
        raise Refused("STRIKE", "%s has no row for unit %s" % (path, unit))
    cols = list(last)
    body, bind = cols[2], ""
    m = HOLD.BIND.search(body)
    if m:                                                 # the bind stays the LAST token of the reason (the readers take only that one)
        body, bind = body[:m.start()].rstrip(), " " + m.group(0)
    cols[2] = clean(body + " | STRUCK: " + why)
    if "[bind" in cols[2]:
        raise Refused("BIND", "--why carries '[bind': refused")
    cols[2] += bind
    cols[4] = STRUCK_COUNTED
    return append_row(path, cols, dry_run, mode="strike")


def _read(path):
    try:
        return Path(os.path.realpath(path)).read_bytes()
    except OSError as e:
        raise Refused("NO-FILE", "cannot read %s: %s" % (path, e))


STRICT_DEADLINE = "2026-12-26T23:59Z"     # COORD 12-19: every existing M11 pair row that fails the strict rule is re-measured by then (route-only M9 GRT on a copy of the M11 kit's own 4_cts.odb)
_PAIR_M11 = re.compile(r"GRT-0021 Max routing layer M1[01] (?:(\w[\w.-]*):)?(/\S+?)/run/logs/(\S+?\.log):")
_PAIR_M9 = re.compile(r"M9 kit (?:(\w[\w.-]*):)?(/\S+?) \(")
_PAIR_CITE = re.compile(r"\(M9 (?:failed: GRT-0096|stopped by the overflow stop:) (?:\w[\w.-]*:)?(/\S+?:\d+)")


def strict_status(file, run=subprocess.run):
    """READ-ONLY: -> [(unit, status, detail)] for every row of the exceptions file that names an M9 pair: PASS (the strict same-placed-database rule holds), FAIL (the
    two 4_cts.odb differ or the newer-than-log rule breaks), UNVERIFIABLE (a database or host cannot be read: the run dir is gone), PENDING (a provisional row: its M11 kit
    has no database yet, checked when the full row is written).  Rows without an M9 pair (M10 baseline rows) are not listed.  Nothing is written."""
    out = []
    lines = [ln.split("\t") for ln in Path(file).read_text(errors="replace").splitlines()]
    data = [(n, f) for n, f in enumerate(lines, 1) if len(f) >= 3 and f[0] != "unit" and not f[0].startswith("#")]
    last_line = {}
    for n, f in data:
        last_line[f[0]] = n                                   # the last row of a unit decides (append-only ledger)
    for n, f in data:
        unit, reason = f[0], f[2]
        if last_line[unit] != n:
            if _PAIR_M9.search(reason):
                out.append((unit, "SUPERSEDED", "by line %d: judged on the unit's last row" % last_line[unit]))
            continue
        b = _PAIR_M9.search(reason)
        a = _PAIR_M11.search(reason)
        if not b:
            continue
        if not a:
            out.append((unit, "PENDING", "no M11 GRT cite in the row (provisional): checked at confirm"))
            continue
        c = _PAIR_CITE.search(reason)
        try:
            note = check_m9_same_base(Fs(a.group(1) or "", run), a.group(2), Fs(b.group(1) or "", run), b.group(2), c.group(1) if c else "",
                                      log11=a.group(2) + "/run/logs/" + a.group(3))
            # Historical pairs lack this evidence bundle. For new rows compare the
            # writer's entire note, including both hashes, iterations and resume.
            evidence = reason[b.end():].partition("; coord-ref ")[0]
            if "M9 4_cts.odb" in evidence or "GRT reusing CTS" in evidence:
                if not evidence.partition("; supersedes row sha256 ")[0].endswith("; " + note + ")"):
                    raise Refused("M9-PAIR", "current evidence differs from the recorded M9 comparison")
            out.append((unit, "PASS", note))
        except Refused as e:
            msg = str(e)
            out.append((unit, "UNVERIFIABLE" if ("no placed database" in msg or e.code == "SSH") else "FAIL", msg))
    return out


def main(argv=None, fs=None, fs9=None, fs_launch=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="append one evidenced M10/M11 arm row")
    a.add_argument("--kit", required=True, help="the M10/M11 kit dir (holds config.mk)")
    a.add_argument("--host", default="", help="host the kit is on (default: local)")
    a.add_argument("--renew", action="store_true", help="with --owner-unrouted: re-bind the unit's EXISTING unrouted arm row to the same kit and macro_place sha for another 48 h, "
                   "after the same checks (the tally still says stage1 no, the OWNER-RULES entry, M11 stack13); never counted; a struck unit or another kit / placement is refused")
    a.add_argument("--m9-kit", default=None, help="the M9 comparison kit dir (required except with --owner-unrouted)")
    a.add_argument("--owner-unrouted", default=None, metavar="REF", help="OWNER 12-21 'go with M11 for all unrouted types': write an ARM row (counts nothing) for an M11 kit of a type with "
                   "no stage-1 record in the hub tally, with no M9 kit / pair / fail cite; needs the pinned REF 'OWNER MM-DD' (an OWNER-RULES entry that allows M11), --unit, --die; "
                   "bound to this kit for 48 h; dry run unless --write")
    a.add_argument("--m9-host", default=None, help="host of the M9 kit (default: --host)")
    a.add_argument("--m9-fail-cite", default="", help="PATH:LINE proving M9 failed: a GRT-0096 line of the M9 kit's GRT log, "
                   "or a lanes/CANCEL-DESIGN-FAIL.tsv row (overflow > %d)" % M9_FAIL_GATE)
    a.add_argument("--launch-host", default=None, help="with --owner-waiver: the host the M9 unit was launched from, whose ot-status holds its record (default: the hub only)")
    a.add_argument("--m9-fail-host", default="", help="host of a CANCEL-DESIGN-FAIL file (default: local)")
    a.add_argument("--owner-waiver", default=None, metavar="REF", help="OWNER WAIVER of check (e): the owner instruction reference "
                   "(only the pinned form 'OWNER MM-DD', checked in the hub's OWNER-RULES and lanes/M11-WAIVER-AUTH.tsv; the hub is pinned, --m9-fail-host is not used); needs --m9-stop-cite and --m9-stop-overflow; the row is labelled "
                   + WAIVER_BASIS)
    a.add_argument("--m9-stop-cite", default="", help="with --owner-waiver: PATH:LINE of the M9 kit's last 'OT congestion iteration' line")
    a.add_argument("--m9-stop-overflow", default="", help="with --owner-waiver: the 2D overflow that line shows")
    a.add_argument("--legacy-m12-sha256", help="provisional M11 arm only: pin the type's single historical M12 database in OLD-STACK.tsv")
    a.add_argument("--reviewed-row", help="for --legacy-m12-sha256 --write, exact stdout of the approved dry run, including its expiry")
    a.add_argument("--provisional", default=None, metavar="REF", help="P9: write a PROVISIONAL row before the M11 kit's own GRT exists "
                   "(checks (a) (d) (e) + the pinned owner ref 'OWNER MM-DD' against the hub's OWNER-RULES; needs --m9-fail-cite); a later "
                   "`add` without --provisional confirms it (appended; the provisional row stays), `strike` appends a struck row; needs --unit and --write")
    a.add_argument("--coord-ref", required=True, help="the COORD ruling / ticket id that approved the arm")
    a.add_argument("--unit", default="", help="admission token: the arm dir or the kit dir of --kit; REQUIRED with --provisional; the full-row default is the arm dir")
    a.add_argument("--owner", default=os.environ.get("OT_LANE", ""), help="owning lane (default: $OT_LANE)")
    a.add_argument("--die", default="", help="die (HEAD / KV / QC / S81 ...)")
    a.add_argument("--db", default="", help="db_sha12 of a routed DB, when one exists")
    a.add_argument("--file", default=HOLD.EXCEPTIONS, help="exceptions file (default: %(default)s)")
    a.add_argument("--dry-run", action="store_true", help="print the row, write nothing (the default for --provisional)")
    a.add_argument("--write", action="store_true", help="write a --provisional row (without it a provisional add is a dry run)")
    a.add_argument("--final-host", help="for --supersede --counted only, verify an identical kit at the same path on the final route host against hub Stage 1 evidence")
    a.add_argument("--counted", action="store_true", help="with --supersede and --db: append a COUNTED row (counted column `counted ...`, die, db_sha12 = the first 12 of the M11 kit's own "
                   "6_final.odb sha256) over the unit's arm row: the only row tally_marks.old_stack (rule #259) reads as an exception; a re-export on a NEW database needs a fresh --counted row")
    a.add_argument("--supersede", action="store_true", help="replace the M9 cite of the unit's last bound FULL row by appending a new full row (the old line is never edited; the strict check runs on "
                   "the new cite; refused unless only the M9 cite differs)")
    k = sub.add_parser("strike", help="strike a unit's PROVISIONAL row: it grants nothing afterwards")
    k.add_argument("--unit", required=True)
    k.add_argument("--kit", default=None, help="OWNER 12-21: the kit dir of the bound arm to strike (a unit can hold several; required when it holds more than one)")
    k.add_argument("--sha", default=None, help="hex prefix of the macro_place sha256 of the arm to strike (a kit regenerated in place holds one row per placement; with --kit)")
    k.add_argument("--why", required=True, help="why the provisional row is struck (the kit's GRT result, or the arm is abandoned)")
    k.add_argument("--file", default=HOLD.EXCEPTIONS, help="exceptions file (default: %(default)s)")
    k.add_argument("--dry-run", action="store_true", help="print the row, write nothing (the default)")
    k.add_argument("--write", action="store_true", help="write the struck row (without it a strike is a dry run)")
    st = sub.add_parser("status", help="READ-ONLY: every existing row's strict M9-pair status (same placed database); re-measure deadline " + STRICT_DEADLINE)
    st.add_argument("--file", default=HOLD.EXCEPTIONS, help="exceptions file (default: %(default)s)")
    args = ap.parse_args(argv)
    if args.cmd == "add" and not args.m9_kit and getattr(args, "owner_unrouted", None) is None:
        ap.error("--m9-kit is required (except with --owner-unrouted)")
    if args.cmd == "status":
        rows = strict_status(args.file, (fs9 or fs or Fs()).run)
        for unit, status, detail in rows:
            print("%s\t%s\t%s" % (unit, status, detail))
        bad = [u for u, s_, _d in rows if s_ in ("FAIL", "UNVERIFIABLE")]
        print("STRICT-PAIR: %d row(s) with an M9 pair, %d need the strict re-measure by %s%s" % (len(rows), len(bad), STRICT_DEADLINE, (": " + ", ".join(bad)) if bad else ""))
        return 0
    if args.cmd == "strike":
        try:
            line = strike_row(args.file, args.unit, args.why, args.dry_run or not args.write, kit=getattr(args, "kit", None), sha=getattr(args, "sha", None))
        except Refused as e:
            print(str(e), file=sys.stderr)
            return 2
        print(("DRY-RUN " if args.dry_run or not args.write else "STRUCK ") + line, end="")
        return 0
    if not args.coord_ref.strip():
        print("REFUSED (COORD-REF): --coord-ref is empty", file=sys.stderr)
        return 2
    try:
        if args.legacy_m12_sha256 is not None:
            if (args.provisional is None or args.db or args.write != bool(args.reviewed_row)
                    or (args.write and args.dry_run) or Path(args.kit).name != Path(args.m9_kit).name):
                raise Refused("LEGACY", "use --provisional on the same type without --db, then --write with --reviewed-row after COORD approval")
        elif args.reviewed_row is not None:
            raise Refused("LEGACY", "--reviewed-row requires --legacy-m12-sha256")
        row = build_row(args, fs, fs9, fs_launch)
        renew = bool(getattr(args, "renew", False))
        prov = args.provisional is not None or getattr(args, "owner_unrouted", None) is not None     # an unrouted arm row is written like a provisional one: dry unless --write; one row per (unit, kit, placement)
        dry = args.dry_run or (prov and not args.write)
        if getattr(args, "counted", False) and prov:           # a waiver row never gets here: build_row -> counted_args refuses it first
            raise Refused("COUNTED", "--counted with --owner-waiver / --provisional: a waiver or provisional row is not the strict pair and counts nothing")
        if args.supersede and prov:
            raise Refused("SUPERSEDE", "--supersede with --provisional: a provisional row supersedes nothing")
        line = append_row(args.file, row, dry, mode="renew" if renew else "unrouted" if getattr(args, "owner_unrouted", None) is not None else "provisional" if prov else "supersede" if args.supersede else "full",
                          legacy_m12=args.legacy_m12_sha256, reviewed=args.reviewed_row,
                          fs=fs or Fs(args.host), also=[t for t in unit_tokens(args.kit.rstrip("/")) if t != row[0]] if prov else ())
    except Refused as e:
        print(str(e), file=sys.stderr)
        return 2
    print(("DRY-RUN " if dry else "APPENDED ") + line, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
