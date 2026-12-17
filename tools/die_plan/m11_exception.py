#!/usr/bin/env python3
"""m11_exception: append one evidenced row to lanes/M10-M11-EXCEPTIONS.tsv (M11-EXC, COORD 12-17).

OWNER 12-08: a stack13 kit routes on M10 / M11 only when its unit is listed in lanes/M10-M11-EXCEPTIONS.tsv (the M9 fix was
tried and failed); tools/fleet/ot_m12_hold.py is the admission hold that reads it.  Nothing in the repo wrote that file:
lanes/OLD-STACK.tsv (tools/die_plan/layers_measured.py) lists counted archived databases, never a stack13 M11 ARM.  This tool
is the writer for arms, and it writes a row only from evidence it reads itself:

    m11_exception.py add --kit K --host H --m9-kit K9 [--m9-host H9] --coord-ref ID [--unit U] [--owner O] [--die D]
                         [--db SHA12] [--file PATH] [--dry-run]

It REFUSES (exit 2, one `REFUSED (<code>): ...` line) unless all of these hold:
  (a) STACK13      the kit config.mk's last MAX_ROUTING_LAYER is M10 or M11 (ot_m12_hold.LAYER), and it carries a
                   `# STACK13 BEGIN` .. `# STACK13 END` block whose TECH_LEF is stack13.lef, which is also the last
                   TECH_LEF of the file (ot_m12_hold.is_stack13)
  (b) GRT-LOG      run/logs/asap7/*/base/5_1_grt.log (else 5_1_grt.tmp.log) exists, newer than config.mk   [GRT-STALE]
      GRT-LAYER    and its last `[INFO GRT-0021] Max routing layer: Mn` names the config.mk layer
  (c) GRT-CONG     after that line, `[INFO GRT-0096] Final congestion report:` is followed by a table with a `Total` line
  (d) M9-PAIR      the M9 comparison kit has MAX_ROUTING_LAYER = M9 and a macro placement file with the SAME sha256; both
                   kits set MACRO_PLACEMENT_TCL to a fixed file, and the M10/M11 kit's file is not newer than its GRT log
                   (the M9 kit's own GRT result is recorded, not required: COORD decides what M9-tried needs)
  UNIT / DUP       the unit is the arm dir or the kit dir (see below), and no row of the file already has it in column 0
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
import fcntl
import glob as globmod
import hashlib
import importlib.util
import os
import re
import shlex
import subprocess
import sys
import tempfile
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
GRT_LAYER = re.compile(r"\[INFO GRT-0021\] Max routing layer: (M\d+)")
GRT_CONG = "[INFO GRT-0096] Final congestion report:"
TOTAL = re.compile(r"^Total\s+(\d+)\s+(\d+)\s+([\d.]+)%\s+(\d+)\s*/\s*(\d+)\s*/\s*(\d+)\s*$")
GRT_LOGS = ("run/logs/asap7/*/base/5_1_grt.log", "run/logs/asap7/*/base/5_1_grt.tmp.log")
GENERIC = frozenset({"gen", "run", "work", "srv", "home", "ubuntu", "claude", "tmp", "logs", "base", "asap7", "results"})
TABLE_SPAN = 40                     # lines after GRT-0096 in which the Total row must appear (the real table is ~15)


class Refused(Exception):
    def __init__(self, code, msg):
        super().__init__("REFUSED (%s): %s" % (code, msg))
        self.code = code


class Fs:
    """read-only access to one kit: local when host is '' / localhost, else over ssh"""

    def __init__(self, host="", run=subprocess.run):
        self.host = "" if host in (None, "", "localhost") else host
        self.run = run

    def where(self, path):
        return "%s:%s" % (self.host, path) if self.host else path

    def _ssh(self, cmd):
        try:
            r = self.run(["ssh", "-n", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10", self.host, cmd],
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

    def glob(self, pattern_rel, root):
        """files matching root/pattern_rel (only the pattern globs, not the root)"""
        if not self.host:
            return sorted(globmod.glob(os.path.join(globmod.escape(root), pattern_rel)))
        rc, out = self._ssh("for p in %s/%s; do [ -f \"$p\" ] && printf '%%s\\n' \"$p\"; done; true"
                            % (shlex.quote(root), pattern_rel))
        return sorted(ln for ln in out.decode(errors="replace").split("\n") if ln)


def kit_text(fs, kit):
    raw = fs.read(os.path.join(kit, "config.mk"))
    if raw is None:
        raise Refused("NO-CONFIG", "no config.mk at %s" % fs.where(os.path.join(kit, "config.mk")))
    return raw.decode(errors="replace")


def check_stack13(text, where):
    """(a) -> 'M10' / 'M11'"""
    n = HOLD.top_layer(text)
    if n not in (10, 11):
        raise Refused("STACK13", "%s MAX_ROUTING_LAYER is %s, not M10 or M11" % (where, "M%d" % n if n else "unset"))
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
        if GRT_CONG in lines[i]:
            for j in range(i + 1, min(len(lines), i + 1 + TABLE_SPAN)):
                m = TOTAL.match(lines[j].strip())
                if m:
                    return i + 1, j + 1, m.groups()
                if GRT_CONG in lines[j]:
                    break
            return None
    return None


def check_grt(fs, kit, layer):
    """(b) + (c) -> (log path, GRT-0021 line, GRT-0096 line, Total line, Total numbers)"""
    log = grt_log(fs, kit)
    cfg_t, log_t = fs.mtime(os.path.join(kit, "config.mk")), fs.mtime(log)
    if cfg_t is None or log_t is None or not log_t > cfg_t:
        raise Refused("GRT-STALE", "%s (mtime %s) is not newer than config.mk (mtime %s): it did not route this config"
                      % (fs.where(log), log_t, cfg_t))
    raw = fs.read(log)
    lines = (raw or b"").decode(errors="replace").split("\n")
    hits = [(i, m.group(1)) for i, ln in enumerate(lines) for m in [GRT_LAYER.search(ln)] if m]
    if not hits:
        raise Refused("GRT-LAYER", "%s has no '[INFO GRT-0021] Max routing layer:' line" % fs.where(log))
    i21, got = hits[-1]
    if got != layer:
        raise Refused("GRT-LAYER", "%s:%d GRT-0021 Max routing layer is %s, config.mk says %s" % (fs.where(log), i21 + 1, got, layer))
    tot = grt_total(lines, i21 + 1)
    if tot is None:
        raise Refused("GRT-CONG", "%s has no '%s' with a Total row after GRT-0021 (line %d)" % (fs.where(log), GRT_CONG, i21 + 1))
    return log, i21 + 1, tot[0], tot[1], tot[2]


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


def check_m9(fs9, kit9, sha, where):
    """(d) -> the M9 kit's GRT Total text ('' when it has no finished report)"""
    text9 = kit_text(fs9, kit9)
    n = HOLD.top_layer(text9)
    if n != 9:
        raise Refused("M9-PAIR", "M9 kit %s MAX_ROUTING_LAYER is %s, not M9" % (fs9.where(kit9), "M%d" % n if n else "unset"))
    sha9, where9, _ = macro_sha(fs9, kit9, text9)
    if sha9 is None:
        raise Refused("M9-PAIR", "M9 kit has no macro placement file at %s" % where9)
    if sha9 != sha:
        raise Refused("M9-PAIR", "macro placement differs: %s sha256 %s, M9 %s sha256 %s" % (where, sha, where9, sha9))
    try:
        log9 = grt_log(fs9, kit9)
    except Refused:
        return "no GRT log"
    lines = (fs9.read(log9) or b"").decode(errors="replace").split("\n")
    tot = grt_total(lines, 0)
    if tot is None:
        return "no GRT-0096 Total in %s" % fs9.where(log9)
    return "GRT-0096 Total %s/%s %s%% H/V/total %s/%s/%s %s:%d" % (tot[2] + (fs9.where(log9), tot[1]))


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
    out = []
    if len(parts) >= 3 and parts[-2] == "gen":
        out.append(parts[-3])
    out.append(parts[-1] if parts else "")
    return [t for t in dict.fromkeys(out) if t and not re.search(r"\s", t) and t not in GENERIC]


def build_row(args, fs=None, fs9=None):
    """every check, in order (a) (b) (c) (d) -> the row's values in COLUMNS order"""
    kit, kit9 = args.kit.rstrip("/"), args.m9_kit.rstrip("/")
    fs = fs or Fs(args.host)
    fs9 = fs9 or Fs(args.m9_host if args.m9_host is not None else args.host)
    tokens = unit_tokens(kit)
    unit = args.unit or tokens[0]
    if unit not in tokens:
        raise Refused("UNIT", "unit %r is not the arm dir or the kit dir of %s (allowed: %s): judge() admits every kit whose "
                      "path has the token as a component, so a generic component (gen, run, a home dir) would admit "
                      "every M10/M11 kit" % (unit, kit, ", ".join(tokens)))
    text = kit_text(fs, kit)
    layer = check_stack13(text, fs.where(os.path.join(kit, "config.mk")))
    log, l21, l96, ltot, tot = check_grt(fs, kit, layer)
    sha, where, mp = macro_sha(fs, kit, text)
    if sha is None:
        raise Refused("M9-PAIR", "kit has no macro placement file at %s" % where)
    mp_t, log_t = fs.mtime(mp), fs.mtime(log)
    if mp_t is None or log_t is None or mp_t > log_t:
        raise Refused("GRT-STALE", "%s (mtime %s) is newer than %s (mtime %s): the GRT run did not route this placement"
                      % (where, mp_t, fs.where(log), log_t))
    m9 = check_m9(fs9, kit9, sha, where)
    reason = ("stack13 %s arm vs M9 comparison kit; GRT-0021 Max routing layer %s %s:%d; GRT-0096 %s:%d Total "
              "resource %s demand %s usage %s%% H/V/total %s/%s/%s %s:%d; macro_place sha256 %s; M9 kit %s (%s); coord-ref %s"
              % (layer, layer, fs.where(log), l21, fs.where(log), l96, tot[0], tot[1], tot[2], tot[3], tot[4], tot[5],
                 fs.where(log), ltot, sha, fs9.where(kit9), m9, args.coord_ref))
    vals = {"unit": unit, "layer": layer, "reason": reason, "owner": args.owner or "-", "counted": "arm (not counted)",
            "die": args.die or "-", "db_sha12": args.db or "-"}
    return [clean(vals[c]) for c in COLUMNS]


def append_row(path, row, dry_run=False):
    """append one row atomically; refuse a duplicate unit; the bytes of the existing file are kept as its prefix"""
    path = os.path.realpath(path)                 # a symlinked lanes file keeps its link; the target is replaced
    d = os.path.dirname(path)
    dfd = os.open(d, os.O_RDONLY)
    try:
        fcntl.flock(dfd, fcntl.LOCK_EX)
        try:
            old = Path(path).read_bytes()
        except OSError as e:
            raise Refused("NO-FILE", "cannot read %s: %s" % (path, e))
        text = old.decode(errors="replace")
        header_columns(text)
        if row[0] in existing_units(text):
            raise Refused("DUP", "%s already has a row for unit %s" % (path, row[0]))
        line = ("\t".join(row) + "\n").encode()
        new = old + (b"" if not old or old.endswith(b"\n") else b"\n") + line
        if dry_run:
            return line.decode()
        st = os.stat(path)
        fd, tmp = tempfile.mkstemp(dir=d, prefix=".m11exc.", suffix=".tmp")
        try:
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


def main(argv=None, fs=None, fs9=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="append one evidenced M10/M11 arm row")
    a.add_argument("--kit", required=True, help="the M10/M11 kit dir (holds config.mk)")
    a.add_argument("--host", default="", help="host the kit is on (default: local)")
    a.add_argument("--m9-kit", required=True, help="the M9 comparison kit dir")
    a.add_argument("--m9-host", default=None, help="host of the M9 kit (default: --host)")
    a.add_argument("--coord-ref", required=True, help="the COORD ruling / ticket id that approved the arm")
    a.add_argument("--unit", default="", help="admission token (default: the kit dir name); must be a component of --kit")
    a.add_argument("--owner", default=os.environ.get("OT_LANE", ""), help="owning lane (default: $OT_LANE)")
    a.add_argument("--die", default="", help="die (HEAD / KV / QC / S81 ...)")
    a.add_argument("--db", default="", help="db_sha12 of a routed DB, when one exists")
    a.add_argument("--file", default=HOLD.EXCEPTIONS, help="exceptions file (default: %(default)s)")
    a.add_argument("--dry-run", action="store_true", help="print the row, write nothing")
    args = ap.parse_args(argv)
    if not args.coord_ref.strip():
        print("REFUSED (COORD-REF): --coord-ref is empty", file=sys.stderr)
        return 2
    try:
        row = build_row(args, fs, fs9)
        line = append_row(args.file, row, args.dry_run)
    except Refused as e:
        print(str(e), file=sys.stderr)
        return 2
    print(("DRY-RUN " if args.dry_run else "APPENDED ") + line, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
