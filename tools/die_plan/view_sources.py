#!/usr/bin/env python3
"""Which routed database was a bound hard-core view cut from?  (SIGNOFF-INTEG 12-03, hole B.)

The merged-layout DRC must fill a parent's hard core with the layout of exactly the database its bound view (LEF/lib) was cut
from.  Pin metal cannot tell builds apart (S81 LL* d85 vs n6; dsfd_node_NNfd 8b35d3fe vs 4bcf0ec3), so the selection key is
the source database sha256 recorded by the view directory:

  odb.sha | <master>.odb.sha                              the view producer's statement
  <master>.gds.json   db_sha256 with view_lef_sha256      the core GDS cut for exactly this LEF
  receipt*.json       source_db.sha256 or source_odb_sha256, with files[<master>.lef] or lef_sha256   a view receipt
                      (when it also binds the <master>.gds bytes it proves that core GDS)
  [<master>.]provenance.json export.odb_sha256            (when present)
  [<master>.]provenance.json export.signoff_sha256, or signoff.json   the child's sign-off record sha (resolved to the
                                                          database sha through the signed-export index: record -> sha256)
  gates.json          id "export-view:<record sha prefix>"   (same resolution)
  PROVENANCE.json     sha256["6_final.odb"] beside sha256[<master>.lef] = this LEF (a release capsule of the build)
and, with --store, the signed-record store: a core record's own exported views (LEF/Liberty outside any repository or macros
copy) with its one 6_final.odb, and the record a view directory's sign-off names.

A core is identified only by content.  odb is set when, over every view that could be the consumed one, exactly one database
is named and none of them is silent (committed views and the signed-record store are judged together):
  "LEF bytes"                the consumed LEF's bytes are those of views naming one database (and the Liberty bytes, when
                             given, do not name other databases);
  "view geometry + Liberty"  the geometry of the consumed LEF equals that of views with the consumed Liberty bytes (views
                             whose geometry is unknown stay candidates);
  "lib-digest TT+FF"         no view with the consumed Liberty bytes has a known geometry (or no consumed geometry is at
                             hand), and every view carrying both the TT and FF bytes names that one database.
A consumed geometry or LEF that matches none of the views with known geometry identifies nothing.  A silent view is never
named by an equal one (byte-identical views come from different builds: dsfd_node_NNfd 8b35d3fe / 673d5d49 / 4bcf0ec3); the
only thing shared is the geometry of identical LEF bytes.  A sign-off record that names no Liberty identifies nothing without
the LEF bytes.  Nothing here selects by pin metal.  Add <master>.odb.sha beside a view (with evidence) to make it checkable.
<name>.lefgeom.json files (view_sources.py lefgeom) give the geometry of exported LEF files that are not committed views.

  view_sources.py scan (--root DIR | --git REPO --rev REV) --masters A,B,... [--store DIR] [--out FILE]
  view_sources.py lefgeom --masters M --out F.lefgeom.json --evidence TEXT LEF...
  view_sources.py backfill KIT... (--registry FILE | --root DIR [--store DIR]) [--dry-run]
                       generated kits: <master>.odb.sha (and a proven core .gds.json) in macros/, from the kit LEF BYTES only
"""
import argparse
import glob
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SCHEMA = "opentallas.view_sources.v1"
# SIGNOFF-INTEG 12-03, stage 1 (COORD): what a bound view whose source database is NOT identified (no digest, unknown view,
# ambiguous; or a core GDS naming no database) does in the kit merged-GDS gate, the record job and the counting rule.
#   "legacy"  as before these rules (old candidate pick / GDS acceptance, a PASS counts), recorded as exact: false with the reason
#   "block"   nothing passes without the exact build (stage 2: flip the default once the digest backfill is done)
# A database that IS identified is binding in both modes.  Every reader asks unidentified_mode(); nothing else reads the variable.
# STAGE 2 TODO (not done here):
#   - flip the default in code (UNIDENTIFIED_DEFAULT): sealed kit jobs do not get the environment variable;
#   - the core GDS pack key needs the database digest, not only the view LEF bytes (dsfd_qbank_S LEF 31134d92 belongs to two
#     builds, 9449f1c8 and 21dc0752).
UNIDENTIFIED_ENV = "OT_MDRC_UNIDENTIFIED"
UNIDENTIFIED_DEFAULT = "legacy"


def unidentified_mode():
    mode = (os.environ.get(UNIDENTIFIED_ENV) or UNIDENTIFIED_DEFAULT).strip().lower()
    if mode not in ("legacy", "block"):             # a typo must not turn sign-offs into NOT RUN
        sys.stderr.write("WARNING: %s must be legacy or block, not %r: using legacy\n" % (UNIDENTIFIED_ENV, mode))
        return "legacy"
    return mode


def legacy():
    return unidentified_mode() == "legacy"
GEOM_SCHEMA = "opentallas.lef_geometry.v1"
HEX = re.compile(r"^[0-9a-f]{64}$")
SCAN_DIRS = ("physical", "results")
LIB_NAMES = dict(tt=("%s_tt.lib", "%s_tc.lib"), ff=("%s_ff.lib", "%s_BC.lib"), ss=("%s_ss.lib",))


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


def entry_of(path, names, read, master, geometry=True):
    """registry entry of the view of `master` in one directory (names: file names there; read(name) -> bytes); geometry=False
    leaves the geometry out (a kit generator identifies by LEF bytes only, and an exact LEF can be hundreds of MB)"""
    lef = read(master + ".lef")
    e = dict(master=master, dir=path, lef_sha256=sha(lef),
             geom=geom_of_lef(lef.decode("utf-8", "replace"), master) if geometry else None, lib_sha256={},
             odb={}, signoff_sha256=None, problems=[])
    for c, forms in LIB_NAMES.items():
        for f in (x % master for x in forms):
            if f in names:
                e["lib_sha256"][c] = sha(read(f))
                break
    masters_here = [x[:-4] for x in names if x.endswith(".lef")]

    def add(digest, basis):
        d = str(digest or "").strip().lower()
        if HEX.match(d):
            e["odb"].setdefault(d, []).append(basis)
    for f in ([master + ".odb.sha"] + (["odb.sha"] if len(masters_here) == 1 else [])):
        if f in names:
            words = read(f).decode("utf-8", "replace").lower().split() or [""]
            # <master>.odb.sha is a per-LEF statement, read as the kit gate reads it: it must name these LEF bytes
            if f == master + ".odb.sha" and words[1:2] != [e["lef_sha256"]]:
                e["problems"].append("%s does not name these LEF bytes" % f)
                continue
            add(words[0], f)
    if master + ".gds.json" in names:
        g = _json(read, master + ".gds.json")
        if g.get("view_lef_sha256") == e["lef_sha256"]:
            add(g.get("db_sha256"), master + ".gds.json")
            if g.get("gds_sha256") and HEX.match(str(g.get("db_sha256") or "")):
                e["gds"] = dict(sha256=g["gds_sha256"], meta=g)
    for f in sorted(x for x in names if x.startswith("receipt") and x.endswith(".json")):
        r = _json(read, f)
        files = r.get("files") if isinstance(r.get("files"), dict) else {}
        if r.get("master") in (None, master) and e["lef_sha256"] in (files.get(master + ".lef"), r.get("lef_sha256")):
            db = str((r.get("source_db") or {}).get("sha256") or r.get("source_odb_sha256") or "").lower()
            add(db, f)
            gds = files.get(master + ".gds") or r.get("gds_sha256")
            if r.get("master") == master and gds and HEX.match(db):
                e.setdefault("gds", dict(sha256=gds, meta=dict(master=master, empty_cells=[], db_sha256=db, view_lef_sha256=e["lef_sha256"],
                                                              gds_sha256=gds, proof="%s: the producer's receipt binds these GDS, LEF and database" % f)))
    if "PROVENANCE.json" in names:
        table = _json(read, "PROVENANCE.json").get("sha256")
        if isinstance(table, dict) and table.get(master + ".lef") == e["lef_sha256"]:
            add(table.get("6_final.odb"), "PROVENANCE.json sha256[6_final.odb]")
            for c, forms in LIB_NAMES.items():
                for f in (x % master for x in forms):
                    if table.get(f):
                        e["lib_sha256"].setdefault(c, table[f])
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


def _record_odb(record):
    """the one routed database of a signed-store record, or None"""
    got = {f[2] for f in record.get("files") or [] if len(f) > 2 and os.path.basename(f[0]) == "6_final.odb"}
    return got.pop() if len(got) == 1 else None


def scan_store(store, masters):
    """entries of the views each core record of the signed-record store exported beside its own database"""
    out = []
    for path in sorted(glob.glob(os.path.join(os.path.expanduser(store), "records", "*", "*.json.gz"))):
        try:
            with gzip.open(path, "rt") as fh:
                text = fh.read()
            if not any('"%s"' % m in text for m in masters):
                continue
            r = json.loads(text)
        except (OSError, EOFError, ValueError):
            continue
        m, odb = r.get("top"), _record_odb(r)
        if m not in masters:
            continue
        dirs = {}
        for f in r.get("files") or []:
            d, _, name = str(f[0]).rpartition("/")
            if len(f) > 2 and not re.search(r"(^|/)(macros|repo|physical|results/die_[^/]*)(/|$)", d):   # copies of other builds' views
                dirs.setdefault(d, {})[name] = f[2]
        # the LEF the run itself wrote (results base): it is the view of the libraries the record holds without a LEF beside
        own = {f[2] for f in r.get("files") or [] if len(f) > 2 and str(f[0]).endswith("/base/%s.lef" % m)}
        own = own.pop() if len(own) == 1 else None
        for d, files in sorted(dirs.items()):
            libs = {c: files[x % m] for c, forms in LIB_NAMES.items() for x in forms if x % m in files}
            if libs:
                rid = str(r.get("id") or os.path.basename(path))
                out.append(dict(master=m, dir="signed-store:%s/%s" % (rid[:12], d[-80:]), lef_sha256=files.get(m + ".lef") or own, geom=None,
                                lib_sha256=libs, odb={odb: ["signed-store export %s" % rid[:12]]} if odb else {},
                                # a record is its sign-off's sha256: the index names the database of one that holds none
                                signoff_sha256=rid if len(rid) == 64 else None, problems=[], store=True))
    return out


def resolve_store(entries, store):
    """the database of each view directory's child sign-off record, looked up in the signed-record store"""
    for e in entries:
        s = e.get("signoff_sha256")
        if e["odb"] or not s:
            continue
        hit = set()
        for path in glob.glob(os.path.join(os.path.expanduser(store), "records", s[:2], s + "*.json.gz")):
            try:
                with gzip.open(path, "rt") as fh:
                    hit.add(_record_odb(json.load(fh)))
            except (OSError, EOFError, ValueError):
                continue
        if len(hit) == 1 and None not in hit:
            e["odb"][hit.pop()] = ["signed-store record"]
    return entries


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


def _compatible(entry, libsha):
    """no corner of the consumed Liberty contradicts this view (a view may carry no Liberty at all)"""
    have = entry.get("lib_sha256") or {}
    return all(have.get(c, v) == v for c, v in libsha.items())


def _both(entry, libsha):
    have = entry.get("lib_sha256") or {}
    return all(libsha.get(c) and have.get(c) == libsha[c] for c in ("tt", "ff"))


def _digests(entries):
    return sorted({d for e in entries for d in e["odb"]})


def _joined(mine):
    """copies of the entries: geometry taken from a view (or a lefgeom file) with the same LEF bytes, and the database of the
    sign-off record a release capsule holds (the capsule names the 6_final.odb of exactly that record) for a view naming the
    same record and no database.  Equal view bytes never share a database."""
    geoms = {e["lef_sha256"]: e["geom"] for e in mine if e.get("lef_sha256") and e.get("geom")}
    records = {}
    for e in mine:
        capsule = [d for d, why in e["odb"].items() if any(w.startswith("PROVENANCE.json sha256") for w in why)]
        if capsule and len(e["odb"]) == 1 and len(str(e.get("signoff_sha256") or "")) == 64:
            records.setdefault(e["signoff_sha256"], set()).add(capsule[0])
    records = {k: v.pop() for k, v in records.items() if len(v) == 1}        # capsules that disagree join nothing
    out = []
    for e in mine:
        if e.get("geom_only"):
            continue
        e = dict(e)
        e["geom"] = e.get("geom") or geoms.get(e.get("lef_sha256"))
        if not e["odb"] and e.get("signoff_sha256") in records:
            e["odb"] = {records[e["signoff_sha256"]]: ["the release capsule of the same sign-off record"]}
        out.append(e)
    return out


def _result(use, how, why=""):
    return dict(odb=None, why=why, match=how, views=sorted(e["dir"] for e in use)[:8],
                basis=sorted({b for e in use for v in e["odb"].values() for b in v}), candidates=_digests(use))


def _decide(master, use, how):
    """the one database every view of `use` names -> set; else why not"""
    out = _result(use, how)
    digests = out["candidates"]
    silent = [e for e in use if not e["odb"]]
    if not use:
        out["why"] = "bound view of %s is not among the known views (no source-DB digest)" % master
    elif not digests:
        out["why"] = "view carries no source-DB digest (%s)" % ", ".join(out["views"][:3])
    elif len(digests) > 1 or silent:
        out["why"] = "view source database is ambiguous (%s%s)" % (
            ", ".join(d[:16] for d in digests),
            ", and %d equal view(s) without a digest: %s" % (len(silent), ", ".join(sorted(e["dir"] for e in silent)[:3])) if silent else "")
    else:
        out["odb"] = digests[0]
    if not out["odb"]:
        out["match"] = ""
    return out


def resolve(master, entries, libsha=None, geom=None, lef_sha=None):
    """-> dict(odb=sha256 or None, why, match, views=[dirs], basis=[...], candidates=[sha...]) : the database the consumed view
    was cut from (module docstring).  libsha = {corner: sha256} the parent consumed; geom = geometry key (or a callable
    returning it) of the consumed LEF; lef_sha = sha256 of its bytes when they are at hand."""
    mine = _joined([e for e in entries if e["master"] == master])
    libsha = libsha or {}
    if lef_sha:
        exact = [e for e in mine if e.get("lef_sha256") == lef_sha and _compatible(e, libsha)]
        if exact:
            out = _decide(master, exact, "LEF bytes")
            other = _digests([e for e in mine if _both(e, libsha)])
            if out["odb"] and other and out["odb"] not in other:
                out = dict(out, odb=None, match="", candidates=sorted(set(other) | {out["odb"]}),
                           why="view source database is ambiguous: these LEF bytes name %s, the Liberty bytes name %s"
                           % (out["odb"][:16], ", ".join(d[:16] for d in other)))
            return out
    if not libsha.get("tt"):
        return _result([], "", "the sign-off record names no Liberty of %s and no view has the consumed LEF bytes (no source-DB "
                               "digest): geometry alone does not identify a build" % master)
    libs = [e for e in mine if (e.get("lib_sha256") or {}).get("tt") == libsha["tt"] and _compatible(e, libsha)]
    anchored = any(_both(e, libsha) for e in libs)
    # a consumed LEF is at hand (its geometry, or its bytes, which are no known view's): it must be one of the views whose
    # geometry is known, whatever the libraries say.  (A spliced kit LEF can be very large: parsed only when a view can match.)
    if (geom is not None or lef_sha) and any(e["geom"] for e in libs):
        key = geom() if callable(geom) else geom
        same = [e for e in libs if key and e["geom"] == key]
        unknown = [e for e in libs if not e["geom"]]
        if not same:
            return _result(libs, "", "view of %s not identified: the consumed geometry is that of no view with these Liberty bytes%s"
                           % (master, " (%d view(s) of unknown geometry)" % len(unknown) if unknown else ""))
        if not any(_both(e, libsha) for e in same + unknown):
            return _result(libs, "", "view of %s not identified: no view carries both the consumed TT and FF Liberty bytes" % master)
        return _decide(master, same + unknown, "view geometry + Liberty")
    if libs and not anchored:
        return _result(libs, "", "view of %s not identified: no view carries both the consumed TT and FF Liberty bytes" % master)
    return _decide(master, libs, "lib-digest TT+FF")


def possible(master, entries, libsha=None):
    """every database sha the view consumed as `master` could have been cut from (what a runner must offer; no geometry yet)"""
    libsha = libsha or {}
    if not libsha.get("tt"):
        return []
    return _digests([e for e in _joined([e for e in entries if e["master"] == master])
                     if (e.get("lib_sha256") or {}).get("tt") == libsha["tt"] and _compatible(e, libsha)])


def kit_libs(lef, master):
    """{corner: sha256} of the Liberty files beside a LEF"""
    out = {}
    for c, forms in LIB_NAMES.items():
        for f in (Path(lef).parent / (x % master) for x in forms):
            if c in ("tt", "ff") and f.is_file():
                out[c] = sha(f.read_bytes())
                break
    return out


def write_sidecar(lef, master, entries, libsha=None):
    """<lef dir>/<master>.odb.sha = "<database sha256> <LEF sha256>" when the LEF BYTES (and the Liberty beside them) name exactly
    one database.  -> resolve() result"""
    lef = Path(lef)
    got = sha(lef.read_bytes())
    res = resolve(master, entries, kit_libs(lef, master) if libsha is None else libsha, None, got)
    if res["odb"] and res["match"] != "LEF bytes":
        res = dict(res, odb=None, why="these LEF bytes are no known view's (only the Liberty would name %s)" % res["odb"][:16])
    if res["odb"]:
        (lef.parent / (master + ".odb.sha")).write_text("%s %s\n" % (res["odb"], got))
    return res


def macro_of(lef):
    with open(lef) as fh:
        for ln in fh:
            m = re.match(r"MACRO\s+(\S+)", ln)
            if m:
                return m.group(1)
    return Path(lef).stem


def backfill(kit, entries, dry=False):
    """-> [(master, state, detail)] for the macros/ of a kit generated without them; nothing existing is replaced"""
    mac = Path(kit) / "macros"
    out = []
    for lef in sorted(mac.glob("*.lef")):
        m = macro_of(lef)
        gds = lef.with_suffix(".gds")
        if not gds.is_file() and not any(e["master"] == m for e in entries):
            continue                                     # a generated macro: no core, nothing to name
        side = lef.parent / (m + ".odb.sha")
        lef_sha = sha(lef.read_bytes())
        if side.is_file():
            out.append((m, "present", side.read_text().split()[0][:16]))
        else:
            res = resolve(m, entries, kit_libs(lef, m), None, lef_sha)
            if res["odb"] and res["match"] == "LEF bytes":
                if not dry:
                    side.write_text("%s %s\n" % (res["odb"], lef_sha))
                out.append((m, "written", res["odb"][:16]))
            else:
                out.append((m, "UNIDENTIFIED", res["why"] or "these LEF bytes are no known view's"))
        meta = lef.with_suffix(".gds.json")
        if gds.is_file() and not meta.is_file():
            have = sha(gds.read_bytes())
            proof = [e["gds"] for e in entries if e["master"] == m and e.get("lef_sha256") == lef_sha
                     and (e.get("gds") or {}).get("sha256") == have]
            if proof and len({p["meta"]["db_sha256"] for p in proof}) == 1:
                if not dry:
                    meta.write_text(json.dumps(proof[0]["meta"], indent=1))
                out.append((m, "gds.json written", proof[0]["meta"]["db_sha256"][:16]))
            else:
                out.append((m, "UNIDENTIFIED", "core GDS without .gds.json and no committed record of these GDS bytes"))
    return out


def parent_libs(signoff):
    """{master: {corner: Liberty sha256}} the sign-off record says it consumed"""
    out = {}
    for corner, c in ((signoff or {}).get("corners") or {}).items():
        if isinstance(c, dict):
            for m in (c.get("clock_endpoint_coverage") or {}).get("models") or []:
                if m.get("liberty_sha256"):
                    out.setdefault(m.get("master"), {})[corner] = m["liberty_sha256"]
    return out


def geometry_entries(path, data, masters):
    """pseudo-entries (geometry of LEF bytes only; no view, no database) of one <name>.lefgeom.json"""
    try:
        doc = json.loads(data)
    except ValueError:
        return []
    if (not isinstance(doc, dict) or doc.get("schema") != GEOM_SCHEMA or doc.get("master") not in masters
            or not isinstance(doc.get("lefs") or {}, dict)):
        return []
    return [dict(master=doc["master"], dir=path, lef_sha256=k, geom=v, lib_sha256={}, odb={}, signoff_sha256=None, problems=[],
                 geom_only=True) for k, v in sorted((doc.get("lefs") or {}).items()) if HEX.match(k) and v]


def scan_root(root, masters):
    """a checkout (its physical/ tree) or any directory of view directories (a host's view store)"""
    out = []
    tops = [t for t in SCAN_DIRS if os.path.isdir(os.path.join(root, t))] or ["."]
    for top in tops:
        for d, _, names in os.walk(os.path.join(root, top)):
            for x in sorted(n for n in names if n.endswith(".lefgeom.json")):
                out += geometry_entries(os.path.relpath(os.path.join(d, x), root), Path(d, x).read_bytes(), set(masters))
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
            for x in sorted(n for n in names if n.endswith(".lefgeom.json")):
                out += geometry_entries("%s/%s" % (d, x), blob(names[x]), set(masters))
            for m in sorted(set(masters) & {x[:-4] for x in names if x.endswith(".lef")}):
                out.append(entry_of(d, set(names), lambda f, names=names: blob(names[f]), m))
    finally:
        cat.stdin.close(); cat.wait()
    return out, commit


def entries_for(masters, root=None, store=None, registry=None):
    """the registry a kit generator or a backfill may use: an explicit file, else the checkout `root` (and a signed-record
    store when one is given and exists)"""
    if registry:
        return [e for e in load(registry) if e["master"] in masters]
    entries = scan_root(str(root), masters) if root else []
    return with_store(entries, masters, store)


_STORE_SCANS = {}


def scan_store_once(store, masters):
    """scan_store, once per master per process (a kit generator writes many kits from one store of thousands of records)"""
    root = os.path.realpath(os.path.expanduser(store))
    todo = sorted(m for m in set(masters) if (root, m) not in _STORE_SCANS)
    if todo:
        found = scan_store(root, set(todo))
        for m in todo:
            _STORE_SCANS[(root, m)] = [e for e in found if e["master"] == m]
    return [dict(e, odb={d: list(why) for d, why in e["odb"].items()}) for m in sorted(set(masters)) for e in _STORE_SCANS[(root, m)]]


def with_store(entries, masters, store):
    if store and os.path.isdir(os.path.expanduser(store)):
        resolve_store(entries, store)
        entries += scan_store_once(store, masters)
    return entries


def view_dir_entries(views):
    """entries read from the directories of the very files a kit binds: views = [(master, path)].  The directory is what
    carries the view's own statement of its database, wherever cores.resolve served it from (checkout, git view cache)."""
    out, seen = [], set()
    for master, path in views:
        d = os.path.dirname(os.path.realpath(str(path)))
        if (master, d) not in seen and os.path.isdir(d):
            seen.add((master, d))
            names = set(os.listdir(d))
            if master + ".lef" in names:
                out.append(entry_of(d, names, lambda f, d=d: Path(d, f).read_bytes(), master, geometry=False))
    return out


def lef_geometry(master, lefs, evidence):
    """the content of a <name>.lefgeom.json for exported LEF files of `master`"""
    got = {}
    for f in lefs:
        data = Path(f).read_bytes()
        g = geom_of_lef(data.decode("utf-8", "replace"), master)
        if g:
            got[sha(data)] = g
    return dict(schema=GEOM_SCHEMA, master=master, lefs=got, evidence=evidence)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("scan", "backfill", "lefgeom"))
    ap.add_argument("kits", nargs="*", help="backfill: kit directories; lefgeom: LEF files")
    ap.add_argument("--evidence", default="")
    ap.add_argument("--registry", help="backfill: a scan output file")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--root")
    ap.add_argument("--git")
    ap.add_argument("--rev", default="main")
    ap.add_argument("--masters", help="scan: comma list")
    ap.add_argument("--store", help="the signed-record store (its core records and child sign-off records)")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    if a.cmd == "backfill":
        bad = 0
        for kit in a.kits:
            masters = sorted({macro_of(x) for x in (Path(kit) / "macros").glob("*.lef")})
            for m, state, detail in backfill(kit, entries_for(masters, a.root, a.store, a.registry), a.dry_run):
                bad += state == "UNIDENTIFIED"
                print("%s\t%s\t%s\t%s" % (kit, m, state, detail))
        return 1 if bad else 0
    if not a.masters:
        ap.error("scan needs --masters")
    if a.cmd == "lefgeom":
        Path(a.out).write_text(json.dumps(lef_geometry(a.masters, a.kits, a.evidence), indent=1))
        return 0
    masters = [x for x in a.masters.split(",") if x]
    if a.git:
        entries, commit = scan_git(a.git, a.rev, masters)
    else:
        entries, commit = scan_root(a.root, masters), None
    if a.store:
        resolve_store(entries, a.store)
        entries += scan_store(a.store, set(masters))
    text = json.dumps(dict(schema=SCHEMA, commit=commit, masters=masters, entries=entries))
    if a.out:
        Path(a.out).write_text(text)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
