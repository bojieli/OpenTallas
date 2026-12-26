"""APPROVED-LIST 12-25 (COORD): deletions of paths that are not the caller's own need a list COORD has approved.

Hub: ~/coord/evidence/APPROVED-DELETIONS.tsv, written by COORD's session only, tab separated:
  list_sha256  list_path  host  n_paths  bytes  approved_at(UTC)  valid_until(UTC)  approver  reason
The list file it names, tab separated: path  type(file|tree|link)  bytes  sha256.  `python3 approved_list.py PATH...` prints it.  For a file the sha256
is that of its content; for a tree, bytes is the sum of its files and the sha256 is that of the sorted list of everything in it with size and content, so a
tree that got, lost or changed a single file since is refused; for a link, bytes is 0 and the sha256 is that of its target text.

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


def state(p):
    """what lies at p now -> (type, bytes, sha256); ValueError for anything that is not a file, folder or link (also inside a folder)"""
    if os.path.islink(p):
        return "link", 0, hashlib.sha256(os.fsencode(os.readlink(p))).hexdigest()
    if os.path.isfile(p):
        return "file", os.path.getsize(p), _file_sha(p)
    if not os.path.isdir(p):
        raise ValueError("%s is not a file, folder or link" % p)
    total, h = 0, hashlib.sha256()
    for e in sorted(os.scandir(p), key=lambda e: os.fsencode(e.name)):
        kind, size, sha = state(e.path)
        total += size
        h.update(b"%s\0%s\0%d\0%s\n" % (os.fsencode(e.name), kind.encode(), size, sha.encode()))
    return "tree", total, h.hexdigest()


def entries(text):
    """a list file -> {path: (type, bytes, sha)}; ValueError when a line is not an entry or a path is there twice"""
    out = {}
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith("#") or ln.startswith("path\t"):
            continue
        a = ln.split("\t")
        if len(a) != 4 or a[1] not in ("file", "tree", "link") or not a[0].startswith("/") or os.path.normpath(a[0]) != a[0] or a[0] in out \
                or not SHA.fullmatch(a[3]):
            raise ValueError("not an entry: %s" % ln[:120])
        out[a[0]] = (a[1], int(a[2]), a[3])
    return out


def named(t, hosts, now=None):
    """yields (why, None, None) for every reason a list does not count, and (None, row, entry) for each list that is valid now and names exactly this path on
    this host.  hosts = the names of this host"""
    now = time.time() if now is None else now
    try:
        with open(DIR + "/table.tsv") as f:
            lines = f.read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        yield "the approved lists can't be read here (%s)" % type(e).__name__, None, None; return
    m = re.fullmatch(re.escape(HEAD).replace("%d", r"(\d+)"), lines[0])
    if not m or lines[-2:] != ["# end", ""] or len(lines) - 3 != int(m.group(2)):
        yield "the table of approved lists is damaged", None, None; return
    if not -600 <= now - int(m.group(1)) <= MAX_AGE_S:
        yield "the table of approved lists is %.0f min old, the hub was not reached" % ((now - int(m.group(1))) / 60), None, None; return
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
            if t in e:
                yield None, r, e[t]
        except (ValueError, OSError) as x:
            yield str(x)[:160], None, None


def refusal(t, hosts, now=None):
    """-> (None, "approver, list sha") when an approved list names exactly this path and what lies there is still what was approved, else (why, None)"""
    why = "no approved list names it on this host"
    for bad, r, e in named(t, hosts, now):
        if bad:
            why = bad; continue
        try:
            real = state(t)                                                       # read now, right before the deletion
        except (ValueError, OSError) as x:
            why = str(x)[:160]; continue
        if e == real:
            return None, "%s, list %s" % (r["by"], r["sha"][:12])
        why = ("the list says %s, it is a %s now" % (e[0], real[0]) if e[0] != real[0] else
               "the %s is not the one that was approved: %d bytes %s, now %d bytes %s" % (real[0], e[1], e[2][:12], real[1], real[2][:12]))
    return why + SEND, None


def user_row(t, hosts, manifest_sha, size, now=None):
    """USER-APPROVED: a sealed tree goes only on the user's own yes -> (None, "USER, list sha: words") or (why, None).  The row's approver starts with USER and its reason holds the
    user's words with the date; the list's entry is the tree with the sha256 of its manifest (tree_manifest.py)"""
    why = "no approved list names it on this host"
    for bad, r, e in named(t, hosts, now):
        if bad:
            why = bad
        elif not re.match(r"USER\b", r["by"]):
            why = "it is a sealed tree and the approver is %s, not USER" % r["by"]
        elif not re.search(r"20\d\d-\d\d-\d\d", r["why"]) or len(r["why"].strip()) < 15:
            why = "the approval does not hold the user's words and their date"
        elif e != ("tree", size, manifest_sha):
            why = "the approval is for %s, %d bytes, manifest %s; this is a tree, %d bytes, manifest %s" % (*e[:2], e[2][:12], size, manifest_sha[:12])
        else:
            return None, "%s, list %s: %s" % (r["by"], r["sha"][:12], r["why"])
    return why + SEND, None


if __name__ == "__main__":                                                    # the list for COORD
    import sys
    for q in sys.argv[1:]:
        q = os.path.abspath(q)
        print("\t".join((q, *map(str, state(q)))))
