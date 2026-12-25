"""APPROVED-LIST 12-25 (COORD): deletions of paths that are not the caller's own need a list COORD has approved.

Hub: ~/coord/evidence/APPROVED-DELETIONS.tsv, written by COORD's session only, tab separated:
  list_sha256  list_path  host  n_paths  bytes  approved_at(UTC)  valid_until(UTC)  approver  reason
The list file it names, tab separated: path  type(file|tree|link)  bytes  sha256 ("-" for a tree or link).

fleet_live_sync.py sends the table and the lists of its valid rows to every host (two hosts cannot open a connection to the hub), so refusal() reads the
host's copy; a copy older than MAX_AGE_S means the hub was not reached, and then nothing is approved."""
import hashlib
import os
import pwd
import re
import time
from datetime import datetime, timezone

HOME = pwd.getpwuid(os.getuid()).pw_dir              # not $HOME: a changed environment must not point the check at another list
HUB = HOME + "/coord/evidence/APPROVED-DELETIONS.tsv"
DIR = HOME + "/.local/state/ot-delete-guard/approved"
MAX_AGE_S = 3600
MAX_VALID_S = 24 * 3600
HEAD = "# approved-deletions v1 written %d rows %d"
SHA = re.compile(r"[0-9a-f]{64}")
SEND = "; send the list to COORD"


def _utc(s):
    return datetime.fromisoformat(s.strip().replace("Z", "+00:00").replace(" UTC", "+00:00")).replace(tzinfo=timezone.utc).timestamp()


def row(ln):
    """one line of the table -> dict; ValueError when it is not a complete row"""
    a = ln.rstrip("\n").split("\t")
    if len(a) != 9 or not SHA.fullmatch(a[0]) or not a[7].strip():
        raise ValueError("not a row: %s" % ln[:80])
    r = dict(sha=a[0], path=a[1], host=a[2], n=int(a[3]), bytes=int(a[4]), start=_utc(a[5]), end=_utc(a[6]), by=a[7], why=a[8])
    if not 0 < r["end"] - r["start"] <= MAX_VALID_S:
        raise ValueError("valid for more than 24 h: %s" % ln[:80])
    return r


def build(hub=None, now=None):
    """on the hub -> [(name below DIR, text)]: the lists of the rows that are valid now, the table last"""
    now = time.time() if now is None else now
    lines, files = [], []
    if os.path.exists(hub or HUB):
        with open(hub or HUB) as f:
            table = f.read().splitlines()
        for ln in table:
            if not ln.strip() or ln.startswith("#") or ln.startswith("list_sha256"):
                continue
            try:
                r = row(ln)
                with open(os.path.expanduser(r["path"]), "rb") as f:
                    b = f.read()
            except (ValueError, OSError):
                continue                                                  # not sent = not approved
            if r["start"] <= now + 600 and now <= r["end"] and hashlib.sha256(b).hexdigest() == r["sha"]:
                lines.append(ln); files.append((r["sha"] + ".tsv", b.decode()))
    return files + [("table.tsv", "\n".join([HEAD % (now, len(lines)), *lines, "# end", ""]))]


def _file_sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(8 << 20):
            h.update(b)
    return h.hexdigest()


def entries(text):
    """a list file -> {path: (type, bytes, sha)}; ValueError when a line is not an entry or a path is there twice"""
    out = {}
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("path\t"):
            continue
        a = ln.split("\t")
        if len(a) != 4 or a[1] not in ("file", "tree", "link") or not a[0].startswith("/") or os.path.normpath(a[0]) != a[0] or a[0] in out \
                or (a[1] == "file" and not SHA.fullmatch(a[3])):
            raise ValueError("not an entry: %s" % ln[:120])
        out[a[0]] = (a[1], int(a[2]), a[3])
    return out


def refusal(t, hosts, now=None):
    """-> (None, "approver, list sha") when a list that is valid now names exactly this path on this host, else (why, None).  hosts = the names of this host"""
    now = time.time() if now is None else now
    try:
        with open(DIR + "/table.tsv") as f:
            lines = f.read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        return "the approved lists can't be read here (%s)%s" % (type(e).__name__, SEND), None
    m = re.fullmatch(re.escape(HEAD).replace("%d", r"(\d+)"), lines[0])
    if not m or lines[-2:] != ["# end", ""] or len(lines) - 3 != int(m.group(2)):
        return "the table of approved lists is damaged%s" % SEND, None
    if not -600 <= now - int(m.group(1)) <= MAX_AGE_S:
        return "the table of approved lists is %.0f min old, the hub was not reached%s" % ((now - int(m.group(1))) / 60, SEND), None
    why = "no approved list names it on this host"
    for ln in lines[1:-2]:
        try:
            r = row(ln)
            if r["host"] not in hosts or not r["start"] <= now + 600 or now > r["end"]:
                continue
            with open("%s/%s.tsv" % (DIR, r["sha"]), "rb") as f:
                b = f.read()
            if hashlib.sha256(b).hexdigest() != r["sha"]:
                raise ValueError("list %s is damaged" % r["sha"][:12])
            e = entries(b.decode())
            if len(e) != r["n"]:
                raise ValueError("list %s has %d paths, approved are %d" % (r["sha"][:12], len(e), r["n"]))
            if t not in e:
                continue
            kind, size, sha = e[t]
            real = "link" if os.path.islink(t) else "tree" if os.path.isdir(t) else "file"
            if kind != real:
                why = "the list says %s, it is a %s now" % (kind, real)
            elif real == "file" and (os.path.getsize(t) != size or _file_sha(t) != sha):
                why = "the file is not the one that was approved (size or sha256)"
            else:
                return None, "%s, list %s" % (r["by"], r["sha"][:12])
        except (ValueError, OSError) as x:
            why = str(x)[:160]
    return why + SEND, None
