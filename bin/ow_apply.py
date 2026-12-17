#!/usr/bin/env python3 -I
"""ow_apply.py - guarded editor for hand-kept tab-separated ledgers that have no writer of their own
(first user: lanes/GAP-AUDIT/owner_override.tsv, 8 columns; also usable on die_rows.tsv, TABLE-AUTO/class_override.tsv).

WHY: those files are read by generators (gap_audit.py, table_auto.py); two lanes editing by hand at once lose rows.
This tool serialises on a flock, verifies every target row by CONTENT (never by line number), keeps a backup, replaces atomically.
Nothing is written unless EVERY check passes. Commit afterwards: bash ~/coord/bin/coord-commit.sh "msg" <file>.

USAGE
  ow_apply.py FILE --cols N [--lock LOCKFILE] [--dry] [--bak-tag TAG]
      [--delete   "c0=S81;c1=unit;c3=lane"]...           # exactly ONE row must match all conditions; it is removed
      [--replace  "c0=S81;c1=unit" --with ROWFILE]...    # exactly ONE match; replaced by the single row in ROWFILE
      [--set      "c0=S81;c1=unit" --field "c6=new text"]... # exactly ONE match; only the named columns change
      [--insert-after "# comment prefix" --rows ROWFILE] # all rows of ROWFILE inserted directly under that (unique) comment line
  Conditions: cK=value is an exact match on column K (0-based). cK~substr matches when the column contains substr.
  Rows in ROWFILE must have exactly N tab-separated fields (empty fields are fine). --set/--field pairs are given in order:
  each --set is followed by its --field (repeat --field for more columns). --replace is followed by its --with.
  Lock: default FILE's directory + /.lock (GAP-AUDIT/.lock is the one gap_run.sh holds; TABLE-AUTO/.lock is table_auto.py's).
  The lock is taken non-blocking: if a generator is running the tool exits without writing; retry later.
  Backup: FILE.bak-<TAG>-<YYYYMMDD-HHMMSS> (TAG default ow_apply). --dry prints a unified diff and writes nothing.
EXIT 0 ok; 1 aborted (message begins ABORT, nothing written).
"""
import argparse, difflib, fcntl, os, shutil, sys, tempfile, time
T = "\t"
def die(m): sys.exit("ABORT (nothing written): " + m)

def parse_cond(s):
    out = []
    for part in s.split(";"):
        part = part.strip()
        if not part: continue
        ie, it = part.find("="), part.find("~")
        pos = min(p for p in (ie, it) if p >= 0) if max(ie, it) >= 0 else die("bad condition %r" % part)
        op = "eq" if pos == ie else "in"; k, v = part[:pos], part[pos + 1:]
        if not k.startswith("c") or not k[1:].isdigit(): die("bad condition %r" % part)
        out.append((int(k[1:]), op, v))
    if not out: die("empty condition")
    return out

def matches(f, cond): return all((f[c] == v if op == "eq" else v in f[c]) for c, op, v in cond if c < len(f))

def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"): print(__doc__); return
    path = a[0]; ncols = None; lock = None; dry = False; tag = "ow_apply"; ops = []; i = 1
    while i < len(a):
        x = a[i]
        if x == "--cols": ncols = int(a[i + 1]); i += 2
        elif x == "--lock": lock = a[i + 1]; i += 2
        elif x == "--dry": dry = True; i += 1
        elif x == "--bak-tag": tag = a[i + 1]; i += 2
        elif x == "--delete": ops.append(["delete", parse_cond(a[i + 1])]); i += 2
        elif x == "--replace": ops.append(["replace", parse_cond(a[i + 1]), None]); i += 2
        elif x == "--with":
            if not ops or ops[-1][0] != "replace": die("--with must follow --replace")
            ops[-1][2] = a[i + 1]; i += 2
        elif x == "--set": ops.append(["set", parse_cond(a[i + 1]), []]); i += 2
        elif x == "--field":
            if not ops or ops[-1][0] != "set": die("--field must follow --set")
            k, v = a[i + 1].split("=", 1); ops[-1][2].append((int(k[1:]), v)); i += 2
        elif x == "--insert-after": ops.append(["insert", a[i + 1], None]); i += 2
        elif x == "--rows":
            if not ops or ops[-1][0] != "insert": die("--rows must follow --insert-after")
            ops[-1][2] = a[i + 1]; i += 2
        else: die("unknown argument " + x)
    if ncols is None: die("--cols N is required")
    path = os.path.abspath(path)
    lines = open(path, encoding="utf-8").read().split("\n"); nl = lines[-1] == ""
    if nl: lines.pop()
    orig = list(lines)
    def data(ls): return [j for j, l in enumerate(ls) if l and not l.startswith("#") and len(l.split(T)) == ncols]
    def one(cond, what):
        hit = [j for j in data(lines) if matches(lines[j].split(T), cond)]
        if len(hit) != 1: die("%s: expected exactly 1 matching row, found %d" % (what, len(hit)))
        return hit[0]
    for op in ops:
        if op[0] == "delete": del lines[one(op[1], "delete %s" % op[1])]
        elif op[0] == "replace":
            if not op[2]: die("--replace needs --with ROWFILE")
            new = [l for l in open(op[2], encoding="utf-8").read().split("\n") if l]
            if len(new) != 1 or len(new[0].split(T)) != ncols: die("--with file must hold exactly one row of %d fields" % ncols)
            lines[one(op[1], "replace")] = new[0]
        elif op[0] == "set":
            j = one(op[1], "set"); f = lines[j].split(T)
            for c, v in op[2]:
                if not (0 <= c < ncols): die("column out of range")
                f[c] = v
            lines[j] = T.join(f)
        elif op[0] == "insert":
            if not op[2]: die("--insert-after needs --rows ROWFILE")
            rows = [l for l in open(op[2], encoding="utf-8").read().split("\n") if l]
            for r in rows:
                if len(r.split(T)) != ncols: die("row with %d fields (need %d): %s" % (len(r.split(T)), ncols, r[:60]))
            hit = [j for j, l in enumerate(lines) if l.startswith(op[1])]
            if len(hit) != 1: die("comment line %r: found %d" % (op[1], len(hit)))
            lines[hit[0] + 1:hit[0] + 1] = rows
    if dry:
        sys.stdout.write("".join(difflib.unified_diff([x + "\n" for x in orig], [x + "\n" for x in lines], path + ".before", path + ".after", n=0))); return
    lock = lock or os.path.join(os.path.dirname(path), ".lock")
    lk = os.open(lock, os.O_CREAT | os.O_RDWR, 0o664)
    try: fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError: die("lock %s is held (a generator is running); retry later" % lock)
    if open(path, encoding="utf-8").read() != "\n".join(orig) + ("\n" if nl else ""):
        die("file changed while editing (another writer); retry")
    bak = "%s.bak-%s-%s" % (path, tag, time.strftime("%Y%m%d-%H%M%S")); shutil.copy2(path, bak)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=os.path.basename(path) + ".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as fh: fh.write("\n".join(lines) + ("\n" if nl else ""))
    os.chmod(tmp, 0o664); os.replace(tmp, path)
    print("WROTE %s (%d -> %d lines); backup %s; now commit with bin/coord-commit.sh" % (path, len(orig), len(lines), bak))
main()
