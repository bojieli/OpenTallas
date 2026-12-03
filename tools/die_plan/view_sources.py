#!/usr/bin/env python3
"""Which routed database was a bound hard-core view cut from?  (SIGNOFF-INTEG 12-03, hole B.)

The merged-layout DRC must fill a parent's hard core with the layout of exactly the database its bound view (LEF/lib) was cut
from.  Pin metal cannot tell builds apart (S81 LL* d85 vs n6; dsfd_node_NNfd 8b35d3fe vs 4bcf0ec3), so the selection key is
the source database sha256 recorded by the view directory:

  odb.sha | <master>.odb.sha                              the view producer's statement
  <master>.gds.json   db_sha256 with view_lef_sha256      the core GDS cut for exactly this LEF
  receipt*.json       source_db.sha256 with files[<master>.lef] or lef_sha256   a view receipt
  [<master>.]provenance.json export.odb_sha256            (when present)
  [<master>.]provenance.json export.signoff_sha256, or signoff.json   the child's sign-off record sha (resolved to the
                                                          database sha through the signed-export index: record -> sha256)
  gates.json          id "export-view:<record sha prefix>"   (same resolution)

A parent is tied to a view directory by what it consumed: the sha256 of the Liberty files its sign-off record names and the
geometry of the master as the router saw it (dumped from the parent database; a kit may splice exact OBS into the LEF, so the
geometry decides only when it equals a committed view; libraries alone must otherwise name one database).  Nothing here
selects by pin metal.  A view without a source digest is recorded as such; add <master>.odb.sha beside it (with evidence) to
make it checkable.

  view_sources.py scan (--root DIR | --git REPO --rev REV) --masters A,B,... [--out FILE]
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SCHEMA = "opentallas.view_sources.v1"
HEX = re.compile(r"^[0-9a-f]{64}$")
SCAN_DIRS = ("physical",)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def _canon(size, origin, pins, obs):
    def n(v):
        return int(round(float(v) * 10000))

    def rect(r):
        x, y = sorted((n(r[1]), n(r[3]))), sorted((n(r[2]), n(r[4])))
        return (r[0], x[0], y[0], x[1], y[1])
    doc = [[n(v) for v in size], [n(v) for v in origin],
           sorted((name, sorted({rect(r) for r in rs})) for name, rs in pins.items() if rs),
           sorted({rect(r) for r in obs})]
    return sha(json.dumps(doc).encode())[:16]


def geom_of_view(view):
    """geometry key of a master dumped by mdrc_extract.py (views.json entry)"""
    return _canon(view["size"], view["origin"], {k: p["rects"] for k, p in view["pins"].items()}, view["obs"])


def parse_lef(text, master):
    """-> (size, origin, {pin: [rect]}, [obs rect]) of MACRO master, or None when the LEF uses a construct this key cannot compare"""
    toks = re.sub(r"#[^\n]*", "", text).split()
    i, n = 0, len(toks)
    while i < n and not (toks[i] == "MACRO" and i + 1 < n and toks[i + 1] == master):
        i += 1
    if i >= n:
        return None
    i += 2
    size, origin, pins, obs = None, (0.0, 0.0), {}, []
    pin = cur = layer = None
    while i < n:
        t = toks[i]
        if cur is None and pin is None:
            if t == "SIZE":
                size = (float(toks[i + 1]), float(toks[i + 3])); i += 5; continue
            if t == "ORIGIN":
                origin = (float(toks[i + 1]), float(toks[i + 2])); i += 4; continue
            if t == "PIN":
                pin = toks[i + 1]; pins.setdefault(pin, []); i += 2; continue
            if t == "OBS":
                cur = obs; layer = None; i += 1; continue
            if t == "END" and i + 1 < n and toks[i + 1] == master:
                break
            if t == "FOREIGN" or t == "PROPERTY":
                while toks[i] != ";":
                    i += 1
            i += 1; continue
        if t == "PORT":
            cur = pins[pin]; layer = None; i += 1; continue
        if t == "END":
            if cur is not None:
                cur = None; i += 1; continue
            pin = None; i += 2; continue
        if cur is not None:
            if t == "LAYER":
                layer = toks[i + 1]
                while toks[i] != ";":
                    i += 1
                i += 1; continue
            if t == "RECT":
                j = i + 1
                if toks[j] == "MASK":
                    j += 2
                if toks[j] == "ITERATE":
                    return None
                cur.append((layer, *(float(x) for x in toks[j:j + 4]))); i = j + 5; continue
            if t in ("POLYGON", "PATH"):
                return None
        while i < n and toks[i] != ";":              # any other statement
            i += 1
        i += 1
    return None if size is None else (size, origin, pins, obs)


def geom_of_lef(text, master):
    p = parse_lef(text, master)
    return None if p is None else _canon(*p)


def load(path):
    doc = json.loads(Path(path).read_text())
    if doc.get("schema") != SCHEMA:
        raise ValueError("%s: not a %s file" % (path, SCHEMA))
    return doc["entries"]


def _json(read, name):
    try:
        v = json.loads(read(name))
    except (OSError, ValueError, KeyError, TypeError):
        return {}
    return v if isinstance(v, dict) else {}


def entry_of(path, names, read, master):
    """registry entry of the view of `master` in one directory (names: file names there; read(name) -> bytes)"""
    lef = read(master + ".lef")
    e = dict(master=master, dir=path, lef_sha256=sha(lef), geom=geom_of_lef(lef.decode("utf-8", "replace"), master), lib_sha256={},
             odb={}, signoff_sha256=None, problems=[])
    for c in ("tt", "ff", "ss"):
        if "%s_%s.lib" % (master, c) in names:
            e["lib_sha256"][c] = sha(read("%s_%s.lib" % (master, c)))
    masters_here = [x[:-4] for x in names if x.endswith(".lef")]

    def add(digest, basis):
        d = str(digest or "").strip().lower()
        if HEX.match(d):
            e["odb"].setdefault(d, []).append(basis)
    for f in ([master + ".odb.sha"] + (["odb.sha"] if len(masters_here) == 1 else [])):
        if f in names:
            add((read(f).decode().split() or [""])[0], f)
    if master + ".gds.json" in names:
        g = _json(read, master + ".gds.json")
        if g.get("view_lef_sha256") == e["lef_sha256"]:
            add(g.get("db_sha256"), master + ".gds.json")
    for f in sorted(x for x in names if x.startswith("receipt") and x.endswith(".json")):
        r = _json(read, f)
        if r.get("master") in (None, master) and e["lef_sha256"] in ((r.get("files") or {}).get(master + ".lef"), r.get("lef_sha256")):
            add((r.get("source_db") or {}).get("sha256"), f)
    for f in (master + ".provenance.json", "provenance.json"):
        if f not in names:
            continue
        p = _json(read, f)
        if (p.get("type") or (p.get("kit") or {}).get("module") or master) != master:
            continue
        ex = p.get("export") or {}
        listed = {os.path.basename(k): v for k, v in (ex.get("files_sha256") or p.get("files_sha256") or {}).items()}
        if listed.get(master + ".lef") not in (None, e["lef_sha256"]):
            e["problems"].append("%s lists another %s.lef (view edited after its export)" % (f, master))
            continue
        add(ex.get("odb_sha256"), f + " export.odb_sha256")
        if HEX.match(str(ex.get("signoff_sha256") or "")):
            e["signoff_sha256"] = ex["signoff_sha256"]
        break
    if not e["signoff_sha256"] and "signoff.json" in names and len(masters_here) == 1 and not e["problems"]:
        e["signoff_sha256"] = sha(read("signoff.json"))
    if not e["signoff_sha256"] and "gates.json" in names and len(masters_here) == 1 and not e["problems"]:
        g = re.match(r"export-view:([0-9a-f]{12,64})$", str(_json(read, "gates.json").get("id") or ""))
        if g:
            e["signoff_sha256"] = g.group(1)          # a prefix; resolve_index() requires it to name one record
    return e


def resolve_index(entries, record_odb):
    """add the database sha of each entry's child sign-off record; record_odb = {record sha256: odb sha256} (signed-export index)"""
    for e in entries:
        s = e.get("signoff_sha256")
        if not s:
            continue
        hit = {o for r, o in record_odb.items() if r.startswith(s)} if len(s) < 64 else {record_odb[s]} if s in record_odb else set()
        if len(hit) == 1:
            d = hit.pop()
            if "index record" not in e["odb"].setdefault(d, []):
                e["odb"][d].append("index record")
    return entries


def _libs_match(entry, libsha):
    have = entry.get("lib_sha256") or {}
    return bool(libsha.get("tt")) and have.get("tt") == libsha["tt"] and all(have.get(c, v) == v for c, v in libsha.items())


def resolve(master, entries, libsha=None, geom=None, lef_sha=None):
    """-> dict(odb=sha256 or None, why, views=[dirs], basis=[...], candidates=[sha...]) : the database the consumed view was cut
    from.  libsha = {corner: sha256} the parent consumed; geom = geometry key (or a callable returning it) of the consumed LEF;
    lef_sha = sha256 of its bytes when they are at hand.  odb is set only when the evidence names exactly one database."""
    mine = [e for e in entries if e["master"] == master]
    libsha = libsha or {}
    libs = [e for e in mine if _libs_match(e, libsha)] if libsha.get("tt") else mine
    same = [e for e in libs if lef_sha and e["lef_sha256"] == lef_sha]
    # a spliced kit LEF can be very large: its geometry is computed only when the libraries alone do not name one database
    settled = bool(libsha.get("tt")) and all(e["odb"] for e in libs) and len({d for e in libs for d in e["odb"]}) == 1
    if not same and geom is not None and libs and not settled:
        g = geom() if callable(geom) else geom
        same = [e for e in libs if g and e["geom"] == g]
    if same:
        use, how = same, "view bytes/geometry%s" % (" + Liberty" if libsha.get("tt") else "")
    elif libsha.get("tt"):
        use, how = libs, "Liberty sha256"
    else:
        use, how = [], ""
    digests = sorted({d for e in use for d in e["odb"]})
    if not libsha.get("tt") and any(not e["odb"] for e in use):
        digests, undigested = digests, True          # geometry alone: an equal view with no digest may be another build
    else:
        undigested = False
    out = dict(odb=None, why="", views=sorted(e["dir"] for e in use)[:8], basis=sorted({b for e in use for v in e["odb"].values() for b in v}),
               match=how, candidates=digests)
    if not use:
        out["why"] = "bound view of %s is not among the committed views (no source-DB digest)" % master
    elif not digests:
        out["why"] = "view carries no source-DB digest (%s)" % ", ".join(out["views"][:3])
    elif len(digests) > 1 or undigested:
        out["why"] = "view source database is ambiguous (%s%s)" % (", ".join(d[:16] for d in digests),
                                                               ", and equal views without a digest" if undigested else "")
    else:
        out["odb"] = digests[0]
    return out


def possible(master, entries, libsha=None):
    """every database sha the view consumed as `master` could have been cut from (what a runner must offer; no geometry yet)"""
    libsha = libsha or {}
    return sorted({d for e in entries if e["master"] == master and (not libsha.get("tt") or _libs_match(e, libsha)) for d in e["odb"]})


def parent_libs(signoff):
    """{master: {corner: Liberty sha256}} the sign-off record says it consumed"""
    out = {}
    for corner, c in ((signoff or {}).get("corners") or {}).items():
        if isinstance(c, dict):
            for m in (c.get("clock_endpoint_coverage") or {}).get("models") or []:
                if m.get("liberty_sha256"):
                    out.setdefault(m.get("master"), {})[corner] = m["liberty_sha256"]
    return out


def scan_root(root, masters):
    """a checkout (its physical/ tree) or any directory of view directories (a host's view store)"""
    out = []
    tops = [t for t in SCAN_DIRS if os.path.isdir(os.path.join(root, t))] or ["."]
    for top in tops:
        for d, _, names in os.walk(os.path.join(root, top)):
            for m in sorted(set(masters) & {x[:-4] for x in names if x.endswith(".lef")}):
                where = os.path.relpath(d, root) if tops != ["."] else os.path.abspath(d)
                out.append(entry_of(where, set(names), lambda f, d=d: Path(d, f).read_bytes(), m))
    return out


def scan_git(repo, rev, masters):
    """the same scan over a revision of a (bare) repository, without a checkout"""
    g = ["git", "-C", repo]
    commit = subprocess.check_output(g + ["rev-parse", rev], text=True).strip()
    tree = {}
    listing = subprocess.check_output(g + ["ls-tree", "-r", "-z", commit, "--", *SCAN_DIRS])
    for rec in listing.split(b"\0"):
        if rec:
            meta, path = rec.split(b"\t", 1)
            d, _, name = path.decode("utf-8", "replace").rpartition("/")
            tree.setdefault(d, {})[name] = meta.split()[2].decode()
    cat = subprocess.Popen(g + ["cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def blob(oid):
        cat.stdin.write((oid + "\n").encode()); cat.stdin.flush()
        head = cat.stdout.readline().split()
        data = cat.stdout.read(int(head[2]))
        cat.stdout.read(1)
        return data
    out = []
    try:
        for d, names in sorted(tree.items()):
            for m in sorted(set(masters) & {x[:-4] for x in names if x.endswith(".lef")}):
                out.append(entry_of(d, set(names), lambda f, names=names: blob(names[f]), m))
    finally:
        cat.stdin.close(); cat.wait()
    return out, commit


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("scan",))
    ap.add_argument("--root")
    ap.add_argument("--git")
    ap.add_argument("--rev", default="main")
    ap.add_argument("--masters", required=True)
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    masters = [x for x in a.masters.split(",") if x]
    if a.git:
        entries, commit = scan_git(a.git, a.rev, masters)
    else:
        entries, commit = scan_root(a.root, masters), None
    text = json.dumps(dict(schema=SCHEMA, commit=commit, masters=masters, entries=entries))
    if a.out:
        Path(a.out).write_text(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
