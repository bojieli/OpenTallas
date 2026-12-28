#!/usr/bin/env python3
"""TREE-MANIFEST 12-25: the full content of a folder, written before a deletion is asked for, and compared right before it is carried out.

  tree_manifest.py write TREE OUT    reads every file once (hard-linked files once) -> OUT; prints the line for the approved list: TREE  tree  bytes  sha256-of-OUT
  tree_manifest.py check TREE OUT    0 = the folder is still the one in OUT, 1 = it is not

OUT, tab separated, sorted by path:  type(f|l|d|u)  bytes  mtime_ns  ctime_ns  sha256  path      ("-" for a folder; a link: sha256 of its target text)
u = a folder that can't be listed (the leftover work folder of an overlay mount, mode 200) but is our own and has no subfolder (2 links); its times are recorded.
Nothing here changes its mode.  What lies in it is unknown, so a deletion leaves it and the folders above it standing.
check compares the set of paths and types, sizes, mtimes, and the content: a file whose size, mtime AND ctime are the recorded ones was not written since
(no program can set a ctime), every other file is read again and must have the recorded sha256.  ctime also moves when a hard link to the file is removed
elsewhere, so a second tree that shares files stays deletable without trusting dates."""
import concurrent.futures as cf
import hashlib
import os
import stat
import sys

HEAD = "# tree-manifest v1\t"


def file_sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while b := f.read(4 << 20):
            h.update(b)
    return h.hexdigest()


def scan(tree):
    """-> {rel: (type, bytes, mtime_ns, ctime_ns, inode)}; never follows a link; ValueError for a mount, a special file or a name with tab or newline"""
    out, dev, stack = {}, os.lstat(tree).st_dev, [""]
    while stack:
        rel = stack.pop()
        try:
            it = os.scandir(os.path.join(tree, rel) if rel else tree)
        except PermissionError:
            st = os.lstat(os.path.join(tree, rel))
            if not rel or st.st_uid != os.getuid() or st.st_nlink != 2:
                raise ValueError("%s cannot be listed" % (rel or tree)) from None
            out[rel] = ("u", 0, st.st_mtime_ns, st.st_ctime_ns, st.st_ino); continue
        with it:
            for e in it:
                r = rel + "/" + e.name if rel else e.name
                st = e.stat(follow_symlinks=False)
                m = st.st_mode
                kind = "l" if stat.S_ISLNK(m) else "d" if stat.S_ISDIR(m) else "f" if stat.S_ISREG(m) else ""
                if not kind or st.st_dev != dev or "\t" in r or "\n" in r:
                    raise ValueError("%s: mounted, a special file, or a name with tab or newline" % r[:200])
                out[r] = (kind, st.st_size if kind == "f" else 0, 0 if kind == "d" else st.st_mtime_ns, 0 if kind == "d" else st.st_ctime_ns, st.st_ino)
                if kind == "d":
                    stack.append(r)
    return out


def hashes(tree, rels, ents, jobs=4):
    """-> {rel: sha256}; one read per inode"""
    first = {}
    for r in rels:
        first.setdefault(ents[r][4], r)
    with cf.ThreadPoolExecutor(jobs) as ex:
        got = dict(zip(first, ex.map(lambda r: file_sha(os.path.join(tree, r)), first.values())))
    return {r: got[ents[r][4]] for r in rels}


def link_sha(tree, r):
    return hashlib.sha256(os.fsencode(os.readlink(os.path.join(tree, r)))).hexdigest()


def key(r):
    return os.fsencode(r)


def write(tree, out):
    """-> (bytes, sha256 of the manifest); ValueError when the tree changed while it was read"""
    ents = scan(tree)
    sha = hashes(tree, [r for r in ents if ents[r][0] == "f"], ents)
    lines = [HEAD + tree]
    for r in sorted(ents, key=key):
        k, n, m, c, _ = ents[r]
        lines.append("\t".join((k, str(n), str(m), str(c), "-" if k in "du" else sha[r] if k == "f" else link_sha(tree, r), r)))
    if scan(tree) != ents:
        raise ValueError("%s changed while it was read" % tree)
    b = os.fsencode("\n".join(lines + ["# end %d" % len(ents), ""]))
    with open(out, "xb") as f:
        f.write(b)
    return sum(v[1] for v in ents.values()), hashlib.sha256(b).hexdigest()


def load(path):
    """-> (tree, sha256 of the file, {rel: (type, bytes, mtime_ns, ctime_ns, sha)}); ValueError when it is not complete"""
    with open(path, "rb") as f:
        b = f.read()
    ln = os.fsdecode(b).split("\n")
    if not ln[0].startswith(HEAD) or ln[-1] or ln[-2] != "# end %d" % (len(ln) - 3):
        raise ValueError("%s is not a complete tree manifest" % path)
    out = {}
    for x in ln[1:-2]:
        k, n, m, c, sha, r = x.split("\t")
        if k not in ("f", "l", "d", "u") or r in out or (k in "fl" and len(sha) != 64):
            raise ValueError("bad line in %s: %s" % (path, x[:120]))
        out[r] = (k, int(n), int(m), int(c), sha)
    return ln[0][len(HEAD):], hashlib.sha256(b).hexdigest(), out


def difference(tree, want, ents=None):
    """-> reason the folder is not the recorded one, or None.  ents = scan(tree), when the caller has it"""
    now = scan(tree) if ents is None else ents
    if set(now) != set(want):
        new, gone = sorted(set(now) - set(want)), sorted(set(want) - set(now))
        return "%d path(s) came in (%s), %d are gone (%s) since the approval" % (len(new), ", ".join(new[:3]), len(gone), ", ".join(gone[:3]))
    again = []
    for r, w in want.items():
        n = now[r]
        if n[0] != w[0] or n[1] != w[1] or n[2] != w[2]:
            return "%s changed since the approval (type, size or date)" % r
        if n[0] == "u" and n[3] != w[3]:
            return "%s, a folder that can't be listed, was touched since the approval" % r
        if n[0] == "l" and link_sha(tree, r) != w[4]:
            return "%s points somewhere else since the approval" % r
        if n[0] == "f" and n[3] != w[3]:
            again.append(r)
    for r, s in hashes(tree, again, now).items():
        if s != want[r][4]:
            return "%s has other content than at the approval" % r
    return None


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("write", "check") or not os.path.isdir(sys.argv[2]) or os.path.islink(sys.argv[2]):
        print(__doc__, file=sys.stderr); sys.exit(2)
    t = os.path.realpath(sys.argv[2])
    if sys.argv[1] == "write":
        size, digest = write(t, sys.argv[3])
        print("\t".join((t, "tree", str(size), digest)))
        u = sum(v[0] == "u" for v in load(sys.argv[3])[2].values())
        if u:
            print("%d folder(s) that can't be listed, type u" % u, file=sys.stderr)
        sys.exit(0)
    name, _sha, w = load(sys.argv[3])
    why = "the manifest is for %s" % name if name != t else difference(t, w)
    print(why or "unchanged")
    sys.exit(1 if why else 0)
