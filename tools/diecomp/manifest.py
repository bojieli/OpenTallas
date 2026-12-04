#!/usr/bin/env python3
"""manifest.py -- DIECOMP/HASHBIND: bind every view, constraint, image and core by CONTENT hash (input format v0.2).

REPORT ONLY.  Nothing here gates, refuses, edits a plan or touches a record; every file is opened for reading.

  index   record index snapshot: hub signed store + AGIdock auto-export manifests / INDEX / re-cut lib table (read only)
  build   walk one die's plan (live bound tree; optional git ref of the repo) -> diecomp/manifest.json: every hard core /
          macro master with its bound view files + sha256, the signed record(s) they should come from, and every pin edge
          (a file that records another file's sha256)
  check   re-hash every file the manifest names and report each edge: MATCH / STALE / UNKNOWN / MISSING / AMBIGUOUS.
          A file replaced at the same path since `build` makes every edge on it STALE (re-arm by content).

Edge classes
  bind          plan -> view file (a plan sha pin when present, else UNKNOWN = bound by path only)
  record-named  view file -> the record its own directory names (provenance / signoff.json)
  record-latest view file -> the newest SIGNED record of the same master (STALE splits: -superseded = the bytes are an
                older record's; -unlinked = the bytes are in no record, e.g. a re-abstracted or hand-made view)
  pin           any file that records another file's sha256 (provenance, clock contract, landing manifest, receipts,
                odb sidecar, bind source lists, frame schedules, image/profile checks, plan path+sha pairs)
  generator     view -> the export script its record was cut with, against today's script (forwarded-clock libs separately)
  gds           bound LEF -> core-GDS entry of exactly those bytes, its GDS and its source DB
  name          one master / basename carrying two different contents
  image         die-to-die calendar images and profiles bound by the dies: one period must carry one set of constants
  image-vintage every image / profile on file for a bound period, grouped by constants
"""
import argparse
import base64
import collections
import datetime
import gzip
import hashlib
import io
import json
import os
import re
import shlex
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

SCHEMA = "diecomp.manifest.v0"
HEX64 = re.compile(r"^[0-9a-f]{64}$")
AGI_ROOT = "/archive/opentallas-signed-1114"
SSH = ["ssh", "-n", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20"]
PACK_GLOB = "/srv/opentallas-scratch*/claude/COREGDS-PACK"
VIEW_KINDS = ("lef", "lib_tt", "lib_ff")
_SHA = {}


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    p = str(p)
    try:
        st = os.stat(p)
    except OSError:
        return None
    k = (p, st.st_size, st.st_mtime_ns)
    if k not in _SHA:
        h = hashlib.sha256()
        try:
            with open(p, "rb") as f:
                for b in iter(lambda: f.read(1 << 20), b""):
                    h.update(b)
        except OSError:
            return None
        _SHA[k] = h.hexdigest()
    return _SHA[k]


def load_json(p):
    try:
        op = gzip.open if str(p).endswith(".gz") else open
        with op(p, "rt") as f:
            return json.load(f)
    except (OSError, ValueError, UnicodeDecodeError):
        return None


def kind_of(name):
    """view kind of a record / export file name, or None"""
    b = name.rsplit("/", 1)[-1]
    if b.endswith(".lef"):
        return "lef"
    if re.search(r"(_tt|_tc|_typ)\.lib(\.gz)?$", b):
        return "lib_tt"
    if re.search(r"(_ff|_BC|_bc)\.lib(\.gz)?$", b):
        return "lib_ff"
    if b.endswith(".odb"):
        return "odb"
    if b == "6_final.v":
        return "netlist"
    if b.endswith(".gds"):
        return "gds"
    return None


# --------------------------------------------------------------------------------------------------------------- index
def rec_add(R, rid, top, kind, sha, name):
    r = R.setdefault(rid, dict(top=top, src=[], when="", verdict="", h={}, gen={}))
    if kind:
        r["h"].setdefault(kind, {})[sha] = name
    return r


def index_signed_store(R, d):
    n = 0
    for f in sorted(Path(d).glob("records/*/*.json.gz")):
        j = load_json(f)
        if not j or "id" not in j:
            continue
        n += 1
        r = rec_add(R, j["id"], j.get("top"), None, None, None)
        r["src"].append("signed-store")
        r["verdict"] = j.get("verdict") or r["verdict"]
        r["top"] = r["top"] or j.get("top")
        try:
            so = json.loads(gzip.decompress(base64.b64decode(j["signoff_json"])))
            r["when"] = so.get("generated") or r["when"]
        except Exception:  # noqa: BLE001 - a record without a readable signoff keeps its ingest time
            r["when"] = r["when"] or j.get("generated", "")
        for e in j.get("files") or []:
            if len(e) < 3:
                continue
            base = e[0].rsplit("/", 1)[-1]
            k = kind_of(base)
            if k in ("lef", "lib_tt", "lib_ff"):
                top = r["top"] or ""
                # only the block's own abstract files, not the macro copies a parent kit carries
                if not base.startswith(top) or "/macros/" in e[0] or re.match(re.escape(top) + r"[A-Za-z0-9]", base):
                    continue
            if k:
                r["h"].setdefault(k, {})[e[2]] = base
            if "cal_image" in base and base.endswith(".svh"):
                r.setdefault("images", {})[base] = e[2]
            if base in ("corners.tcl", "vclk_corner.tcl"):
                r["gen"][base] = e[2]
    return n


def index_agidock(R, key, host, root):
    cmd = ("cd %s && tar -cf - --ignore-failed-read INDEX.tsv VIEW-LIBS-*.tsv */*/MANIFEST.json */*/signoff.json 2>/dev/null"
           % shlex.quote(root))
    raw = subprocess.run(["ssh", "-n", "-i", os.path.expanduser(key), "-o", "IdentitiesOnly=yes", "-o", "ControlPath=none",
                          "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, cmd], capture_output=True, timeout=900).stdout
    files = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r|*") as tf:
        for m in tf:
            if m.isfile():
                files[m.name] = tf.extractfile(m).read()
    rows = [ln.split("\t") for ln in files.get("INDEX.tsv", b"").decode(errors="replace").splitlines()[1:]]
    unit_rec, order = {}, {}
    for i, c in enumerate(rows):
        if len(c) < 10:
            continue
        die, element, kind, rid = c[:4]
        r = rec_add(R, rid, None, "odb", c[7], "6_final.odb")
        r["src"].append("agidock:%s/%s" % (die, element))
        r.setdefault("elements", []).append([die, element, kind])
        r["verdict"] = r["verdict"] or "SIGNED"
        order[rid] = i
        unit_rec[os.path.dirname(c[9])[len(root) + 1:]] = rid
    nman = 0
    for name, b in files.items():
        if not name.endswith("/MANIFEST.json"):
            continue
        try:
            j = json.loads(b)
        except ValueError:
            continue
        rid = j.get("record")
        if not rid:
            continue
        nman += 1
        el = j.get("element") or ""
        r = rec_add(R, rid, None, None, None, None)
        for sect in ("files", "display"):
            for fn, sha in (j.get(sect) or {}).items():
                if "/" in fn and not fn.startswith(("tt/", "ff/")):
                    continue
                base = fn.rsplit("/", 1)[-1]
                k = kind_of(base)
                if k:
                    r["h"].setdefault(k, {})[sha] = base
        unit_rec[os.path.dirname(name)] = rid
        r.setdefault("units", []).append(os.path.dirname(name))
    for name, b in files.items():
        if name.endswith("/signoff.json") and os.path.dirname(name) in unit_rec:
            try:
                so = json.loads(b)
            except ValueError:
                continue
            r = R.get(unit_rec[os.path.dirname(name)])
            if r is not None:
                r["when"] = r["when"] or so.get("generated", "")
                r["top"] = r["top"] or so.get("design") or so.get("top")
    nre = 0
    for name, b in files.items():
        if not name.startswith("VIEW-LIBS-"):
            continue
        for ln in b.decode(errors="replace").splitlines():
            c = ln.split("\t")
            if len(c) >= 5 and HEX64.match(c[4]):
                nre += 1
                r = rec_add(R, c[2], None, kind_of(c[3]), c[4], c[3])
                r.setdefault("recut", {})[c[4]] = name
    return dict(index_rows=len(rows), manifests=nman, recut_rows=nre)


def cmd_index(a):
    R = {}
    n = index_signed_store(R, os.path.expanduser(a.signed_store))
    agi = index_agidock(R, a.agi_key, a.agi_host, a.agi_root) if a.agi_host else {}
    out = dict(schema="diecomp.record_index.v0", built=time.strftime("%Y-%m-%d %H:%M:%S %Z"), signed_store=n, agidock=agi, records=R)
    with gzip.open(a.out, "wt") as f:
        json.dump(out, f)
    print("INDEX records=%d signed_store=%d agidock=%s -> %s" % (len(R), n, agi, a.out))


# --------------------------------------------------------------------------------------------------------------- trees
class Tree:
    """a file source: a directory, or a git ref of a repository (blobs read through cat-file)"""

    def __init__(self, label, root=None, repo=None, ref=None, commit=None):
        self.label, self.root, self.repo, self.ref = label, root, repo, ref
        self.blobs, self.commit = None, commit
        if ref:
            out = subprocess.run(["git", "-C", repo, "ls-tree", "-r", ref], capture_output=True, text=True, check=True).stdout
            self.blobs = {}
            for ln in out.splitlines():
                meta, path = ln.split("\t", 1)
                self.blobs[path] = meta.split()[2]
            self.commit = subprocess.run(["git", "-C", repo, "rev-parse", ref], capture_output=True, text=True).stdout.strip()
        self.cache = {}

    def path(self, rel):
        return rel if os.path.isabs(rel) else os.path.join(self.root or (self.ref + ":"), rel)

    def read(self, rel):
        if self.ref:
            if rel not in self.blobs:
                return None
            return subprocess.run(["git", "-C", self.repo, "cat-file", "blob", self.blobs[rel]], capture_output=True).stdout
        try:
            return Path(self.path(rel)).read_bytes()
        except OSError:
            return None

    def names(self):
        """every file of the tree (relative); die_plan, results and rtl only for a directory"""
        if self.ref:
            return list(self.blobs)
        out = []
        for top in ("physical/die_plan", "tools/die_plan/lef_overrides", "results", "rtl"):
            for dp, _, fn in os.walk(os.path.join(self.root, top)):
                out += [os.path.relpath(os.path.join(dp, f), self.root) for f in fn]
        return out

    def sha(self, rel):
        if not self.ref:
            return sha_file(self.path(rel))
        if rel not in self.cache:
            b = self.read(rel)
            self.cache[rel] = None if b is None else sha_bytes(b)
        return self.cache[rel]


def ff_of(lib):
    return re.sub(r"_tt\.lib$", "_ff.lib", lib) if lib and lib.endswith("_tt.lib") else None


def plan_bindings(P):
    """{(module, lef, lib, pins_file): dict(types, insts, lef_sha256, lib_sha256)} over hard cores, macro contents and parts"""
    out = {}

    def add(tn, c, mod, inst):
        if not c.get("lef") and not c.get("lib"):
            return
        k = (mod, c.get("lef"), c.get("lib"), c.get("pins_file"))
        v = out.setdefault(k, dict(types=set(), insts=0, lef_sha256=c.get("lef_sha256"), lib_sha256=c.get("lib_sha256")))
        v["types"].add(tn)
        v["insts"] += 1

    for tn, t in P["partition_types"].items():
        seen = set()
        for c in t.get("hard_cores", []) or []:
            add(tn, c, c.get("module", c.get("inst")), c.get("inst"))
            seen.add(c.get("inst"))
        for c in t.get("contents", []) or []:
            for q in c.get("physical_parts", []) or []:
                add(tn, q, q.get("physical_master"), q.get("physical_inst"))
            if c.get("lef") and c.get("inst") not in seen:
                add(tn, c, c.get("module", c.get("inst")), c.get("inst"))
    return out


def effective_lef(tree, tools_dir, lef, lib):
    """the LEF a kit stages for a plan (lef, lib): the die tree's own view_lef / lef_override resolution (porous views are
    opt-in by env and are not applied).  -> (path, how)"""
    if tree.ref or not lef or not tools_dir:
        return lef, ""
    try:
        if tools_dir not in sys.path:
            sys.path.insert(0, tools_dir)
        import lef_override as LO
        import view_lef as VL
        res = lambda q: Path(tree.path(str(q)))  # noqa: E731
        v = VL.view_lef_for(lef, lib, res, log=lambda *_: None)
        w = LO.select(v, res, log=lambda *_: None)
    except Exception as e:  # noqa: BLE001 - report only: say what could not be reproduced
        return lef, "resolve-error %s: %s" % (type(e).__name__, str(e)[:120])
    how = []
    if str(v) != str(lef):
        how.append("view_lef receipt")
    if str(w) != str(v):
        how.append("lef_override")
    return str(w), ",".join(how)


# --------------------------------------------------------------------------------------------------------------- edges
class Man:
    def __init__(self):
        self.edges, self.files, self.seen = [], {}, set()

    def file(self, path, sha):
        if path and sha:
            self.files[path] = sha
        return sha

    def edge(self, cls, status, module, src, dst, expect=None, got=None, detail="", types=(), tree="live"):
        k = (cls, status, module, src, dst, expect, got, tree)
        if k in self.seen:
            return
        self.seen.add(k)
        self.edges.append(dict(cls=cls, status=status, module=module, src=src, dst=dst, expect=expect, got=got, detail=detail,
                               n_types=len(types), types=sorted(types)[:6], tree=tree))

    def cmp(self, cls, module, src, dst, expect, got, detail="", **kw):
        st = "MISSING" if got is None else ("MATCH" if got == expect or got.startswith(expect) else "STALE")
        self.edge(cls, st, module, src, dst, expect, got, detail, **kw)


def name_map(obj):
    return isinstance(obj, dict) and obj and all(isinstance(v, str) and HEX64.match(v) for v in obj.values())


def view_dir_pins(M, module, vdir, types):
    """every sha256 recorded by a json / sidecar in a view directory (and its landing_evidence) against the file beside it"""
    vdir = Path(vdir)
    docs = list(vdir.glob("*.json")) + list(vdir.glob("landing_evidence/*.json")) + list(vdir.glob("*.sha")) + list(vdir.glob("*.sha256"))
    for d in docs:
        M.file(str(d), sha_file(d))

        def target(name):
            for base in (d.parent, vdir):
                p = base / name
                if p.is_file():
                    return p
            return None

        if d.suffix in (".sha", ".sha256"):
            for ln in d.read_text(errors="replace").splitlines():
                t = ln.split()
                if len(t) >= 2 and HEX64.match(t[0]):
                    p = target(t[1].lstrip("*"))
                    if p is None and os.path.isfile(t[1]):
                        p = Path(t[1])
                    if p:
                        M.cmp("pin", module, str(d), str(p), t[0], sha_file(p), types=types)
                    else:
                        M.edge("pin", "UNKNOWN", module, str(d), t[1], t[0], None, "sidecar target not beside it (record DB)", types)
            continue
        j = load_json(d)
        if not isinstance(j, dict):
            continue
        maps = []
        for key in ("files_sha256", "sha256", "files"):
            if name_map(j.get(key)):
                maps.append((key, j[key]))
            if isinstance(j.get("export"), dict) and name_map(j["export"].get(key)):
                maps.append(("export." + key, j["export"][key]))
        for key, mp in maps:
            for name, sha in mp.items():
                p = target(name)
                if p and p != d:
                    M.cmp("pin", module, "%s#%s" % (d, key), str(p), sha, M.file(str(p), sha_file(p)), types=types)
        if HEX64.match(str(j.get("view_lib_sha256", ""))):
            libs = sorted(vdir.glob("*_tt.lib"))
            hit = [p for p in libs if sha_file(p) == j["view_lib_sha256"]]
            p = hit[0] if hit else (vdir / (module + "_tt.lib"))
            M.cmp("pin", module, "%s#view_lib_sha256" % d, str(p), j["view_lib_sha256"], sha_file(p), "clock contract -> TT lib",
                  types=types)
        for key, suffix in (("lib_sha256", "_tt.lib"), ("lef_sha256", ".lef")):
            if d.name.endswith(".view.json") and HEX64.match(str(j.get(key, ""))):
                p = vdir / (d.name[:-len(".view.json")] + (".lef" if suffix == ".lef" else ".lib"))
                if p.is_file():
                    M.cmp("pin", module, "%s#%s" % (d, key), str(p), j[key], sha_file(p), types=types)
        m = re.search(r"signoff\.json sha256 ([0-9a-f]{12,64})", str(j.get("signoff_source", "")))
        ex = j.get("export") if isinstance(j.get("export"), dict) else {}
        so = vdir / "signoff.json"
        for want, key in ((m.group(1) if m else None, "signoff_source"), (ex.get("signoff_sha256"), "export.signoff_sha256")):
            if want and so.is_file():
                M.cmp("pin", module, "%s#%s" % (d, key), str(so), want, sha_file(so), types=types)


def named_record(vdir):
    """(record id, how) the view directory names for itself"""
    vdir = Path(vdir)
    j = load_json(vdir / "provenance.json") or load_json(vdir / "PROVENANCE.json")
    if isinstance(j, dict):
        ex = j.get("export") if isinstance(j.get("export"), dict) else {}
        for v in (ex.get("signoff_sha256"), j.get("signoff_sha256"), j.get("record_sha256")):
            if isinstance(v, str) and HEX64.match(v):
                return v, "provenance.json"
    if (vdir / "signoff.json").is_file():
        return sha_file(vdir / "signoff.json"), "signoff.json beside the view"
    return None, ""


class Records:
    def __init__(self, path):
        j = load_json(path) if path else None
        self.R = (j or {}).get("records", {})
        self.built = (j or {}).get("built")
        self.by_top = collections.defaultdict(list)
        self.by_sha = collections.defaultdict(set)
        for rid, r in self.R.items():
            names = {r.get("top")} | {e[1] for e in r.get("elements", []) if e[2] == "c"}
            for n in names:
                if n and str(r.get("verdict", "")).startswith("SIGNED"):
                    self.by_top[n].append(rid)
            for k, v in r["h"].items():
                for s in v:
                    self.by_sha[s].add(rid)

    def latest(self, module, kind):
        c = [(self.R[i].get("when", ""), i) for i in self.by_top.get(module, []) if self.R[i]["h"].get(kind)]
        return max(c)[1] if c else None


def record_edges(M, X, module, kind, path, sha, named, how, types, tree):
    rid = named
    if rid and rid in X.R and X.R[rid]["h"].get(kind):
        h = X.R[rid]["h"][kind]
        if sha in h:
            re_ = [s for s in X.R[rid].get("recut", {}) if s != sha and kind_of(X.R[rid]["h"][kind].get(s, "")) == kind]
            if sha not in X.R[rid].get("recut", {}) and re_:
                M.edge("record-named", "STALE", module, path, rid, re_[-1], sha, "record's lib was re-cut later (%s)" % how, types, tree)
            else:
                M.edge("record-named", "MATCH", module, path, rid, sha, sha, how, types, tree)
        else:
            M.edge("record-named", "STALE", module, path, rid, sorted(h)[0], sha, "bytes are not any %s of the named record (%s)" % (kind, how), types, tree)
    else:
        other = sorted(X.by_sha.get(sha, ()))
        if other:
            M.edge("record-named", "MATCH", module, path, other[0], sha, sha, "found by content in the index", types, tree)
            rid = rid or other[0]
        else:
            M.edge("record-named", "UNKNOWN", module, path, rid or "-", None, sha,
                   "named record has no %s hash in the index" % kind if rid else "view names no record and no record holds these bytes", types, tree)
    new = X.latest(module, kind)
    if not new:
        M.edge("record-latest", "UNKNOWN", module, path, "-", None, sha, "no signed record under this master name", types, tree)
        return
    h = X.R[new]["h"][kind]
    if sha in h or new in X.by_sha.get(sha, ()):
        M.edge("record-latest", "MATCH", module, path, new, sha, sha, X.R[new].get("when", ""), types, tree)
    else:
        own = sorted(X.by_sha.get(sha, ()))
        why = ("bytes belong to older record %s (%s)" % (own[0][:12], X.R[own[0]].get("when", "")[:19]) if own
               else "bytes belong to no record in the index")
        M.edge("record-latest-superseded" if own else "record-latest-unlinked", "STALE", module, path, new, sorted(h)[0], sha,
               "newest signed record %s (%s) has another %s; %s" % (new[:12], X.R[new].get("when", "")[:19], kind, why), types, tree)


def current_generators(main):
    out = {}
    b = main.read("physical/die_plan/qwen_kvsys/cores/harden/corners.tcl")
    if b:
        out[sha_bytes(b)] = "qwen_kvsys/cores/harden/corners.tcl"
    src = main.read("physical/die_plan/qwen_compute/cores/legacy/gen_core_kit_qc.py")
    if src:
        try:
            import ast
            for n in ast.parse(src.decode()).body:
                if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CORNERS_TCL":
                    out[sha_bytes(ast.literal_eval(n.value).encode())] = "gen_core_kit_qc.CORNERS_TCL"
        except (SyntaxError, ValueError):
            pass
    return out


def has_fwd_arcs(path):
    try:
        with open(path, "r", errors="replace") as f:
            for ln in f:
                if "related_pin" in ln and re.search(r'related_pin\s*:\s*"[^"]*fclk', ln):
                    return True
    except OSError:
        return False
    return False


FWD_FIX = "2026-12-03T15:05:15-08:00"   # main 4c25d3ab970: forwarded clocks propagated before write_timing_model


def export_time(path):
    j = load_json(os.path.join(os.path.dirname(path), "provenance.json"))
    ex = j.get("export") if isinstance(j, dict) and isinstance(j.get("export"), dict) else {}
    try:
        return datetime.datetime.fromisoformat(ex["exported"])
    except (KeyError, TypeError, ValueError):
        return None


def generator_edges(M, X, gens, module, path, named, types):
    """the export script (corners.tcl) of the record the view came from, against today's.  A named record that lists none
    falls back to the module's other records: same layout DB first, else any (said in the detail)"""
    fwd = has_fwd_arcs(path)
    cls = "generator-fwdclk" if fwd else "generator"
    cand = [named] if named else []
    cand += sorted(X.by_sha.get(sha_file(path) or "", ()))
    how = "export script of the view's record vs today's"
    olds = {X.R[i]["gen"]["corners.tcl"] for i in cand if i in X.R and X.R[i].get("gen", {}).get("corners.tcl")}
    if not olds:
        odb = set((X.R.get(named or "") or {}).get("h", {}).get("odb", {}))
        sib = [i for i in X.by_top.get(module, []) if X.R[i].get("gen", {}).get("corners.tcl")]
        same = [i for i in sib if odb & set(X.R[i]["h"].get("odb", {}))]
        olds = {X.R[i]["gen"]["corners.tcl"] for i in (same or sib)}
        how = "export script of %s of this master (the view's own record lists none)" % ("a record of the same DB" if same else "OTHER records")
    if not olds and fwd:
        t = export_time(path)
        if t and t.tzinfo and t < datetime.datetime.fromisoformat(FWD_FIX):
            M.edge(cls, "STALE", module, path, "corners.tcl", FWD_FIX, str(t),
                   "no export script on record; exported before the forwarded-clock fix (by date, not by hash)", types)
            return
    if not olds:
        M.edge(cls, "UNKNOWN", module, path, "corners.tcl", None, None, "no record of this master lists an export script", types)
        return
    M.edge(cls, "MATCH" if olds & set(gens) else "STALE", module, path, "corners.tcl", "/".join(sorted(g[:12] for g in gens)),
           "/".join(sorted(o[:12] for o in olds)), how, types)


# --------------------------------------------------------------------------------------------------------------- gds
def remote_packs(hosts):
    """{key: [(host, meta, gds_sha_ok)]} of the core-GDS pack entries on each host (entry json only, no GDS re-hash)"""
    script = ('import glob,json,os\no={}\nfor d in glob.glob("%s"):\n for f in glob.glob(d+"/*.gds.json"):\n  try: j=json.load(open(f))\n'
              '  except Exception: continue\n  k=os.path.basename(f)[:-9]\n  db=j.get("db")\n  j["_db_exists"]=bool(db and os.path.isfile(str(db)))\n'
              '  j["_gds_exists"]=os.path.isfile(f[:-5])\n  o[k]=j\nprint(json.dumps(o))' % PACK_GLOB)
    out = collections.defaultdict(list)
    for h in hosts:
        cmd = "python3 -c %s" % shlex.quote(script)
        try:
            r = subprocess.run(SSH + [h, cmd], capture_output=True, text=True, timeout=60) if h != "local" else \
                subprocess.run(["sh", "-c", cmd], capture_output=True, text=True, timeout=60)
            for k, j in json.loads(r.stdout).items():
                out[k].append((h, j))
        except (subprocess.TimeoutExpired, ValueError, OSError):
            print("WARN pack scan failed on", h, file=sys.stderr)
    return out


def macro_name(path):
    try:
        with open(path) as fh:
            for ln in fh:
                m = re.match(r"MACRO\s+(\S+)", ln)
                if m:
                    return m.group(1)
    except OSError:
        pass
    return Path(path).stem


def gds_edges(M, packs, tree, module, lef_abs, lef_sha, types):
    master = macro_name(lef_abs)
    key = "%s__%s" % (master, lef_sha[:12])
    found = []
    beside = Path(lef_abs).with_suffix(".gds")
    for meta in [Path(str(beside) + ".json")] + [Path(tree.path("physical/die_plan")) / x for x in ()]:
        if meta.is_file():
            found.append((str(meta), load_json(meta) or {}, beside.is_file() or Path(str(beside) + ".gz").is_file()))
    for meta in Path(lef_abs).parent.glob("%s/*.gds.json" % lef_sha[:12]):
        found.append((str(meta), load_json(meta) or {}, True))
    for meta in Path(tree.path("physical/die_plan")).glob("*/coregds_views_*/%s/%s/*.gds.json" % (master, lef_sha[:12])):
        found.append((str(meta), load_json(meta) or {}, True))
    for h, j in packs.get(key, []):
        found.append(("%s:pack/%s.gds.json" % (h, key), j, j.get("_gds_exists", False)))
    if beside.is_file() and not Path(str(beside) + ".json").is_file():
        found.append((str(beside), {}, True))
    if not found:
        others = sorted(k for k in packs if k.startswith(master + "__"))
        M.edge("gds", "STALE" if others else "MISSING", module, lef_abs, key, lef_sha[:12], ",".join(k.split("__")[1] for k in others) or None,
               "no core GDS of these LEF bytes" + ("; pack holds other views of the master" if others else ""), types)
        return
    shas = set()
    for where, j, ok in found:
        if j.get("gds_sha256"):
            shas.add(j["gds_sha256"])
        v = j.get("view_lef_sha256")
        if v and v != lef_sha:
            M.edge("gds", "STALE", module, where, lef_abs, v, lef_sha, "entry was cut for other LEF bytes", types)
        elif not ok:
            M.edge("gds", "MISSING", module, where, lef_abs, None, None, "entry json without its GDS", types)
        else:
            M.edge("gds", "MATCH", module, where, lef_abs, lef_sha, lef_sha, "layout entry for the bound LEF", types)
        db = str(j.get("db") or "")
        if not db:
            M.edge("gds-db", "UNKNOWN", module, where, "-", None, None, "entry names no source DB", types)
        elif not (db.startswith("/") and db.split()[0].endswith(".odb")):
            M.edge("gds-db", "MISSING", module, where, db[:90], None, None, "source DB is not a path: same-pin witness is silently skipped", types)
        elif j.get("_db_exists") or os.path.isfile(db):
            if j.get("db_sha256") and os.path.isfile(db):
                M.cmp("gds-db", module, where, db, j["db_sha256"], sha_file(db), types=types)
            else:
                M.edge("gds-db", "MATCH" if not j.get("db_sha256") else "UNKNOWN", module, where, db, j.get("db_sha256"), None, "DB exists", types)
        else:
            M.edge("gds-db", "MISSING", module, where, db, j.get("db_sha256"), None, "source DB path does not exist on the entry's host", types)
    if len(shas) > 1:
        M.edge("name", "AMBIGUOUS", module, key, "gds", None, ",".join(sorted(s[:12] for s in shas)), "two layouts filed for one LEF", types)


# --------------------------------------------------------------------------------------------------------- type views
def type_view_edges(M, X, die, P, closed):
    """partition types: the newest SIGNED record of each type against the view files kept under autopilot/closed on this host"""
    recs = collections.defaultdict(list)
    for rid, r in X.R.items():
        for d, el, kind in r.get("elements", []):
            if d == die and kind == "t" and str(r.get("verdict", "")).startswith("SIGNED"):
                recs[el].append((r.get("when", ""), rid))
    have = collections.defaultdict(list)
    base = Path(closed) / die if closed else None
    if base and base.is_dir():
        for d in base.iterdir():
            have[d.name.split("__")[0] if d.name.split("__")[0] in P["partition_types"] else d.name.rsplit("__", 1)[0]].append(d)
    rows = {}
    for t, v in sorted(P["partition_types"].items()):
        files = {}
        for d in have.get(t, []):
            for sub in ("view", "views", "base", ""):
                for f in (d / sub).glob("*") if (d / sub).is_dir() else []:
                    k = kind_of(f.name)
                    if k in VIEW_KINDS and f.is_file():
                        files[str(f)] = (k, sha_file(f))
        newest = max(recs[t])[1] if recs.get(t) else None
        rows[t] = dict(record=newest, n_records=len(recs.get(t, [])), files={p: s for p, (_, s) in files.items()})
        for kind in VIEW_KINDS:
            got = {p: s for p, (k, s) in files.items() if k == kind}
            for p, s in got.items():
                M.file(p, s)
            if not newest:
                M.edge("type-view", "UNKNOWN", t, "-", kind, None, None, "no signed record of this type in the archive index", [t])
                continue
            h = X.R[newest]["h"].get(kind, {})
            if not got:
                M.edge("type-view", "MISSING", t, newest, kind, sorted(h)[0] if h else None, None,
                       "signed record, no %s under autopilot/closed" % kind, [t])
            elif not h:
                M.edge("type-view", "UNKNOWN", t, newest, sorted(got)[0], None, sorted(got.values())[0], "record lists no %s hash" % kind, [t])
            elif set(got.values()) & set(h):
                st = "AMBIGUOUS" if len(set(got.values())) > 1 else "MATCH"
                M.edge("type-view", st, t, newest, sorted(got)[0], sorted(h)[0], ",".join(sorted({x[:12] for x in got.values()})),
                       "newest record's bytes present" + (" beside other bytes of the same type" if st == "AMBIGUOUS" else ""), [t])
            else:
                M.edge("type-view", "STALE", t, newest, sorted(got)[0], sorted(h)[0], ",".join(sorted({x[:12] for x in got.values()})),
                       "kept view is not the newest signed record's", [t])
    return rows


# --------------------------------------------------------------------------------------------------------- parents
PARENT_KEYS = ("signoff_sha256", "record_sha256", "base_sha256", "db_sha256", "odb_sha256", "view_lib_sha256", "view_lef_sha256",
               "source_sha256", "lef_sha256", "lib_sha256")
SCRIPT_KEYS = ("tool_sha256", "script_sha256", "exporter_sha256", "generator_sha256", "corners_sha256")


def deep_keys(o, out):
    """{key: [hex64 values]} of every dict in o"""
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str) and re.match(r"^[0-9a-f]{12,64}$", v):
                out[k].append(v)
            else:
                deep_keys(v, out)
    elif isinstance(o, list):
        for v in o:
            deep_keys(v, out)


def parent_of(path, sha, X):
    """(parent evidence, script evidence) of one derived file.
    parent: receipt = a receipt beside it lists these bytes AND a parent hash; named = a parent hash is recorded beside it but
    not tied to these bytes; index = only the record index holds these bytes; none.
    script: view = a receipt beside it records the derivation script's sha; record = only the signed record lists an export script"""
    vdir = os.path.dirname(path)
    docs = [x for x in Path(vdir).glob("*.json") if x.stat().st_size < 5000000] + list(Path(vdir).glob("landing_evidence/*.json"))
    if path.endswith(".gds"):
        docs = [Path(path + ".json")]
    tied = parent = script = False
    stem = os.path.basename(path).split(".")[0]
    for d in docs:
        if str(d) == path:
            continue
        j = load_json(d)
        if j is None:
            continue
        keys = collections.defaultdict(list)
        deep_keys(j, keys)
        has_parent = any(k in keys for k in PARENT_KEYS)
        lists_me = sha in {v for vs in keys.values() for v in vs}
        mine = d.name.startswith(stem) or d.name in ("provenance.json", "view_export.json", "manifest.json", "map.json", "abstract.json",
                                                     "clock_contract.json", "verify.json", "receipt.json")
        if has_parent and mine:
            parent = True
            tied = tied or lists_me
        script = script or any(k in keys for k in SCRIPT_KEYS)
    if os.path.basename(vdir) == "lef_overrides":
        row = (load_json(os.path.join(vdir, "map.json")) or {}).get(os.path.basename(path))
        if row:
            parent = True
            tied = row.get("sha256") == sha
    rec = X.by_sha.get(sha, ())
    p = "receipt" if tied else "index" if rec else "named" if parent else "none"
    q = "view" if script else "record" if any(X.R[i].get("gen") for i in rec) else "none"
    return p, q


def parent_rows(M, X, masters, types, images, vint, live, die, plan_path, plan_sha):
    rows, seen = [], set()

    def add(klass, path, sha, pq=None):
        if (klass, path) in seen or not path or not sha:
            return
        seen.add((klass, path))
        p, q = pq or parent_of(path, sha, X)
        rows.append(dict(cls=klass, path=path, sha=sha, parent=p, script=q))

    for mod, bs in masters.items():
        mem = mod.startswith(("ot_sram_", "ot_rom_"))
        for b in bs:
            for k, f in b["files"].items():
                add(("memory-macro " if mem else "core ") + k, f["path"], f["sha256"])
            for f in b.get("netlists", []) or []:
                add("core netlist", f["path"], f["sha256"])
            if b.get("odb_sidecar"):
                add("core odb-sidecar", b["odb_sidecar"], sha_file(b["odb_sidecar"]))
    for t, v in types.items():
        for path, sha in v["files"].items():
            add("type " + (kind_of(path) or "view"), path, sha)
    for e in M.edges:
        if e["cls"] == "gds" and e["status"] == "MATCH" and str(e["src"]).endswith(".gds.json") and ":pack/" not in e["src"]:
            j = load_json(e["src"]) or {}
            add("core gds entry", e["src"], sha_file(e["src"]),
                ("receipt" if j.get("db_sha256") else "named" if j.get("db") or j.get("view_lef_sha256") else "none", "none"))
    for v in vint:
        if not v["file"].startswith("live:"):
            continue
        path = live.path(v["file"][5:])
        t = Path(path).read_text(errors="replace")
        if path.endswith(".json"):
            keys = collections.defaultdict(list)
            deep_keys(load_json(path), keys)
            add("calendar profile", path, v["sha"], ("receipt" if any(k in keys for k in PARENT_KEYS) else "none",
                                                     "view" if any(k in keys for k in SCRIPT_KEYS) else "none"))
        else:
            head = "\n".join(x for x in t.splitlines()[:12] if x.startswith("//"))
            add("calendar image", path, v["sha"], ("named" if re.search(r"[0-9a-f]{40}|[0-9a-f]{64}", head) else "none",
                                                   "none"))
    for dp, dn, fn in os.walk(live.path("physical/die_plan/%s" % die)):
        dn[:] = [d for d in dn if d not in ("views", "census", "__pycache__", "inputs")]
        for f in fn:
            if "schedule" in f and f.endswith(".json"):
                path = os.path.join(dp, f)
                j = load_json(path)
                if isinstance(j, dict):
                    src = j.get("source_sha256")
                    ok = name_map(src)
                    add("frame schedule", path, sha_file(path), ("receipt" if ok else "none",
                                                                 "view" if ok and any(x.endswith(".py") for x in src) else "none"))
    add("die plan json", plan_path, plan_sha, ("none", "none"))
    return rows


# --------------------------------------------------------------------------------------------------------- other pins
def plan_pins(M, tree, plan, plan_path, die):
    """dicts in the plan carrying {path|file, sha256} or {X: path, X_sha256: hex}"""
    n = 0

    def look(rel):
        for base in (None, os.path.dirname(plan_path), tree.path("physical/die_plan/%s" % die), tree.path("physical/die_plan/%s/plan_of_record" % die)):
            p = tree.path(rel) if base is None else os.path.normpath(os.path.join(base, rel))
            if os.path.isfile(p):
                return p
        return None

    def walk(o, where):
        nonlocal n
        if isinstance(o, dict):
            pairs = []
            p = o.get("path") or o.get("file")
            if isinstance(p, str) and HEX64.match(str(o.get("sha256", ""))):
                pairs.append((p, o["sha256"]))
            for k, v in o.items():
                if k.endswith("_sha256") and isinstance(v, str) and HEX64.match(v):
                    for cand in (k[:-7], k[:-7] + "_file", k[:-7] + "_path"):
                        if isinstance(o.get(cand), str) and ("/" in o[cand] or "." in o[cand]):
                            pairs.append((o[cand], v))
                            break
            for rel, sha in pairs:
                f = look(rel)
                n += 1
                if f:
                    M.cmp("pin", "plan", "%s#%s" % (plan_path, where), f, sha, M.file(f, sha_file(f)))
                else:
                    M.edge("pin", "MISSING", "plan", "%s#%s" % (plan_path, where), rel, sha, None, "pinned file not found")
            for k, v in o.items():
                walk(v, where + "." + k if len(where) < 80 else where)
        elif isinstance(o, list):
            for v in o:
                walk(v, where)

    walk(plan, "")
    return n


def rehome(path, base, tree):
    """a bind-list path whose scratch base tree is gone -> the same relative path under the sealed live tree"""
    if os.path.isfile(path):
        return path, ""
    if base and path.startswith(base.rstrip("/") + "/"):
        q = tree.path(path[len(base.rstrip("/")) + 1:])
        return q, "bind base tree pruned; same relative path in the live tree"
    m = re.search(r"/((?:rtl|physical|tools|results)/.*)$", path)
    if m and os.path.isfile(tree.path(m.group(1))):
        return tree.path(m.group(1)), "bind base tree pruned; same relative path in the live tree"
    return path, ""


def source_list_pins(M, tree, bind_out):
    for name in ("bind_sources.json", "asbuilt_sources.json"):
        f = os.path.join(bind_out, name)
        j = load_json(f)
        if not isinstance(j, dict):
            continue
        M.file(f, sha_file(f))
        mp = j.get("sha256") if name_map(j.get("sha256")) else (j.get("files") if name_map(j.get("files")) else None)
        for p, s in (mp or {}).items():
            q = p if os.path.isabs(p) else os.path.join(j.get("base", bind_out), p)
            q, how = rehome(q, j.get("base"), tree)
            M.cmp("pin", "bind", f, q, s, M.file(q, sha_file(q)), how)


def schedule_pins(M, tree, die, main):
    """frame schedules and other records with source_sha256 maps / source_file + source_sha256 under the die's tree"""
    roots = ["physical/die_plan/%s" % die] + (["results/arch"] if die == "s81" else [])
    snaps = dict(load_json(tree.path("tools/s81_dv/frame_schedule_snapshots.json")) or {})
    if main:
        snaps.update(json.loads(main.read("tools/s81_dv/frame_schedule_snapshots.json") or b"{}"))
    snaps = dict(snaps, **(snaps.get("snapshots") or {}), **{x: 1 for x in (snaps.get("files") or {})})
    for r in roots:
        for dp, dn, fn in os.walk(tree.path(r)):
            dn[:] = [d for d in dn if d not in ("views", "census", "__pycache__", "inputs")]
            for f in fn:
                if not (f.endswith(".json") and ("schedule" in f or f in ("verify.json",))):
                    continue
                p = os.path.join(dp, f)
                j = load_json(p)
                if not isinstance(j, dict):
                    continue
                rel = os.path.relpath(p, tree.root)
                if rel in snaps:
                    continue
                if name_map(j.get("source_sha256")):
                    for s, h in j["source_sha256"].items():
                        M.cmp("pin", "schedule", p, tree.path(s), h, M.file(tree.path(s), sha_file(tree.path(s))))
                elif HEX64.match(str(j.get("source_sha256", ""))) and j.get("source_file"):
                    base = os.path.basename(j["source_file"])
                    hits = [str(x) for x in Path(tree.path("physical/die_plan/%s" % die)).rglob(base)] + \
                           [str(x) for x in Path(tree.path("rtl")).rglob(base)]
                    shas = {sha_file(x) for x in hits}
                    if j["source_sha256"] in shas:
                        st = "AMBIGUOUS" if len(shas) > 1 else "MATCH"
                    else:
                        st = "STALE" if hits else "MISSING"
                    M.edge("pin", st, "image-check", p, base, j["source_sha256"], ",".join(sorted(s[:12] for s in shas if s)) or None,
                           "%d files of that name" % len(hits))


IMG_KEYS = {"PERIOD": r"(?:D2D_)?(?:TOKEN_)?PERIOD", "FIRST": r"(?:D2D_)?FIRST_(?:TOKEN|OFS)", "ADM_LEN": r"(?:D2D_)?ADM_LEN",
            "CAL_OFS": r"(?:D2D_)?CAL_OFS"}


def image_consts(path):
    j = None
    if path.endswith(".json"):
        j = load_json(path)
        if not isinstance(j, dict) or "PERIOD" not in j:
            return None
        return {k: j[s] for k, s in (("PERIOD", "PERIOD"), ("FIRST", "FIRST_OFS"), ("ADM_LEN", "ADM_LEN"), ("CAL_OFS", "CAL_OFS")) if s in j}
    try:
        t = Path(path).read_text(errors="replace")
    except OSError:
        return None
    out = {}
    for k, rx in IMG_KEYS.items():
        m = re.search(r"localparam[^;=]*\b%s\s*=\s*(?:\d+'d)?(-?\d+)" % rx, t)
        if m:
            out[k] = int(m.group(1))
    return out if "PERIOD" in out and len(out) > 1 else None


def module_index(tree):
    idx = collections.defaultdict(set)
    for top in ("rtl", "physical"):
        for dp, _, fn in os.walk(tree.path(top)):
            for f in fn:
                if f.endswith((".sv", ".v")) and not f.endswith(("_bb.v", "_stub.sv")):
                    p = os.path.join(dp, f)
                    try:
                        if os.path.getsize(p) < 3000000:
                            for m in re.findall(r"^\s*module\s+([A-Za-z_]\w*)", Path(p).read_text(errors="replace"), re.M):
                                idx[m].add(p)
                    except OSError:
                        pass
    return idx


def bound_images(M, tree, die, bind_out):
    """images / profiles the die's bind reaches: the bound sources, plus the RTL of the blocks they instantiate when the module
    has exactly one definition in the tree (hard cores are black boxes in bind.f); their `include'd calendar images and the
    profiles behind any via map they name.  -> list of dict(die, how, path, sha, consts)"""
    srcs, base = [], None
    bf = os.path.join(bind_out or "", "bind.f")
    if os.path.isfile(bf):
        for ln in open(bf):
            ln = ln.strip()
            if ln and not ln.startswith(("-", "+", "//", "#")):
                srcs.append(ln)
    for name in ("bind_sources.json", "asbuilt_sources.json"):
        j = load_json(os.path.join(bind_out or "", name)) or {}
        base = base or j.get("base")
        if name_map(j.get("sha256")):
            srcs += list(j["sha256"])
    files = {}
    for s in dict.fromkeys(srcs):
        p = s if os.path.isabs(s) else (os.path.join(bind_out, s) if os.path.isfile(os.path.join(bind_out, s)) else tree.path(s))
        p = rehome(p, base, tree)[0]
        if os.path.isfile(p) and os.path.getsize(p) < 30000000:
            files[p] = "bound source"
    midx = module_index(tree) if files else {}
    todo = list(files)
    while todo:
        p = todo.pop()
        t = re.sub(r"//[^\n]*", "", Path(p).read_text(errors="replace"))
        for m in set(re.findall(r"^\s*([A-Za-z_]\w*)\s*(?:#\s*\(|\s[A-Za-z_]\w*\s*\()", t, re.M)):
            d = midx.get(m)
            if d and len(d) == 1:
                q = next(iter(d))
                if q not in files:
                    files[q] = "instantiated as %s" % m
                    todo.append(q)
    out, seen = [], set()

    def add(path, how):
        c = image_consts(path)
        if c and (path, how) not in seen:
            seen.add((path, how))
            out.append(dict(die=die, how=how, path=path, sha=M.file(path, sha_file(path)), consts=c))

    incidx = collections.defaultdict(list)
    for x in Path(tree.path("rtl")).rglob("*.svh"):
        incidx[x.name].append(str(x))
    for p, via in files.items():
        t = re.sub(r"//[^\n]*", "", Path(p).read_text(errors="replace"))
        for inc in re.findall(r'`include\s+"([^"]*cal[^"]*image[^"]*)"', t):
            h = os.path.normpath(os.path.join(os.path.dirname(p), inc))
            hits = [h] if os.path.isfile(h) else incidx.get(os.path.basename(inc), [])
            for h in hits:
                add(h, "`include in %s (%s)" % (os.path.basename(p), via))
            if len({sha_file(h) for h in hits}) > 1:
                M.edge("name", "AMBIGUOUS", "image", p, inc, None, ",".join(sorted(sha_file(h)[:12] for h in hits)), "include name resolves to different files")
        for vm in re.findall(r'"([^"\n]+\.viamap\.hex)"', t):
            v = tree.path(vm) if os.path.isfile(tree.path(vm)) else os.path.join(os.path.dirname(p), vm)
            s = sha_file(v)
            if not s:
                M.edge("image", "MISSING", "rom", p, vm, None, None, "bound via map not found")
                continue
            M.file(v, s)
            hit = False
            for q in Path(tree.path("physical/die_plan/%s/dcal_rom/profiles" % die)).glob("*/*.viamap.hex"):
                if sha_file(q) == s:
                    for pj in q.parent.glob("*.profile.json"):
                        hit = True
                        add(str(pj), "via map named by bound %s" % os.path.basename(p))
            if "dcal" in vm:
                M.edge("image", "MATCH" if hit else "UNKNOWN", "rom", p, v, None, s[:12], "bound calendar via map -> committed profile of the same bytes")
    return out


def image_files(trees, extra):
    """every calendar image / profile the trees (and --image-extra files) hold, with its constants"""
    out = []
    with tempfile.TemporaryDirectory() as td:
        for tr in trees:
            for n in tr.names():
                b = os.path.basename(n)
                if not (("cal_image" in b and b.endswith(".svh")) or b.endswith("dcal.profile.json")):
                    continue
                raw = tr.read(n)
                if raw is None:
                    continue
                tmp = os.path.join(td, "x.json" if n.endswith(".json") else "x.svh")
                Path(tmp).write_bytes(raw)
                c = image_consts(tmp)
                if c:
                    out.append(dict(file="%s:%s" % (tr.label, n), sha=sha_bytes(raw), consts=c))
    for p in extra or []:
        c = image_consts(p)
        if c:
            out.append(dict(file="extra:" + p, sha=sha_file(p), consts=c))
    return out


def vintage_edges(M, images, vint, die="cross"):
    """for every token period some die BINDS: all images on file for it (both dies' trees pooled), grouped by constants"""
    for per in sorted({i["consts"]["PERIOD"] for i in images}):
        found = collections.defaultdict(set)
        for v in vint:
            c = v["consts"]
            if c["PERIOD"] == per:
                found[(c.get("FIRST"), c.get("ADM_LEN"))].add(v["file"])
        if found:
            M.edge("image-vintage", "AMBIGUOUS" if len(found) > 1 else "MATCH", "period %d" % per, "all trees", "all images", None,
                   " | ".join("FIRST=%s ADM_LEN=%s (%d files, e.g. %s)" % (k[0], k[1], len(x), sorted(x)[0]) for k, x in sorted(found.items(), key=str)),
                   "%d distinct (FIRST, ADM_LEN) sets filed for one token period" % len(found))


def main_gds(M, main, die_masters):
    """committed core-GDS entry jsons of the reference tree whose source DB is not a path (the witness skips them silently)"""
    for n in main.names():
        if n.endswith(".gds.json"):
            try:
                j = json.loads(main.read(n))
            except (ValueError, TypeError):
                continue
            m, db = j.get("master"), str(j.get("db") or "")
            if m in die_masters and db and not (db.startswith("/") and db.split()[0].endswith(".odb")):
                M.edge("gds-db", "MISSING", m, n, db[:90], None, None, "source DB is not a path: same-pin witness is silently skipped", tree="main")


def image_edges(M, images):
    by_p = collections.defaultdict(list)
    for i in images:
        by_p[i["consts"]["PERIOD"]].append(i)
    for per, v in sorted(by_p.items()):
        for key in ("FIRST", "ADM_LEN"):
            vals = collections.defaultdict(list)
            for i in v:
                if key in i["consts"]:
                    vals[i["consts"][key]].append("%s:%s" % (i["die"], os.path.basename(i["path"])))
            if not vals:
                continue
            M.edge("image", "AMBIGUOUS" if len(vals) > 1 else "MATCH", "period %d" % per, key, "bound images", None,
                   " | ".join("%s=%s (%s)" % (key, k, ", ".join(sorted(set(x)))) for k, x in sorted(vals.items())),
                   "%d bound images of this period" % len(v))
    if len(by_p) > 1:
        M.edge("image", "AMBIGUOUS", "periods", "PERIOD", "bound images", None,
               " | ".join("%d (%s)" % (p, ", ".join(sorted({os.path.basename(i["path"]) for i in v}))) for p, v in sorted(by_p.items())),
               "bound images carry different token periods")


# --------------------------------------------------------------------------------------------------------------- build
def prov_sources(M, kw, die, masters, local_host):
    """kit_wave prov_view_sources copies of a master against the plan-bound bytes"""
    d = (kw.get("dies") or {}).get(die) or {}
    want = collections.defaultdict(list)
    for m, lst in (d.get("prov_view_sources") or {}).items():
        if m in masters:
            for c in lst[:3]:
                want[c["host"]].append((m, c["dir"]))
    script = ('import hashlib,json,os,sys\no={}\nfor m,d in json.load(sys.stdin):\n for s in (".lef","_tt.lib","_ff.lib"):\n  p=os.path.join(d,m+s)\n'
              '  if os.path.isfile(p): o[p]=hashlib.sha256(open(p,"rb").read()).hexdigest()\nprint(json.dumps(o))')
    for host, lst in want.items():
        cmd = "python3 -c %s" % shlex.quote(script)
        argv = ["sh", "-c", cmd] if host == local_host else ["ssh", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=20", host, cmd]
        try:
            got = json.loads(subprocess.run(argv, input=json.dumps(lst), capture_output=True, text=True, timeout=300).stdout)
        except (subprocess.TimeoutExpired, ValueError, OSError):
            got = None
        for m, dd in lst:
            for s, kind in ((".lef", "lef"), ("_tt.lib", "lib_tt"), ("_ff.lib", "lib_ff")):
                p = os.path.join(dd, m + s)
                bound = masters[m].get(kind, set())
                if got is None:
                    M.edge("prov-source", "UNKNOWN", m, "kit_wave.prov_view_sources", "%s:%s" % (host, p), None, None, "host not read")
                elif p not in got:
                    if kind == "lef":
                        M.edge("prov-source", "MISSING", m, "kit_wave.prov_view_sources", "%s:%s" % (host, p), None, None, "listed source dir has no view")
                elif bound:
                    M.edge("prov-source", "MATCH" if got[p] in bound else "AMBIGUOUS", m, "kit_wave.prov_view_sources", "%s:%s" % (host, p),
                           ",".join(sorted(b[:12] for b in bound)), got[p][:12], "wave view source vs plan-bound %s" % kind)


def cmd_build(a):
    t0 = time.time()
    X = Records(a.index)
    M = Man()
    live = Tree("live", root=os.path.abspath(a.root))
    main = Tree("main", repo=a.repo, ref=a.main_ref) if a.repo else (Tree("main", root=a.main_dir, commit=a.main_commit) if a.main_dir else None)
    plan_path = live.path(a.plan)
    P = json.loads(live.read(a.plan))
    plan_sha = M.file(plan_path, sha_file(plan_path))
    die = a.die
    tools_dir = a.tools or live.path("tools/die_plan")
    if not os.path.isfile(os.path.join(tools_dir, "view_lef.py")):
        tools_dir = None
    packs = remote_packs(a.pack_hosts.split(",")) if a.pack_hosts else remote_packs(["local"])
    gens = current_generators(main) if main else current_generators(live)
    masters = {}
    per_master = collections.defaultdict(lambda: collections.defaultdict(set))
    per_type = collections.defaultdict(lambda: collections.defaultdict(set))
    done_dirs = set()
    # a view directory's own export receipt attests that these bytes came out of the named record (the store holds the kit's
    # raw abstracts, an export re-cuts them): link them, the receipt itself is checked as a pin edge
    binds = plan_bindings(P)
    for (mod, lef, lib, pins) in binds:
        for rel in (lib, lef):
            if not rel:
                continue
            j = load_json(os.path.join(os.path.dirname(live.path(rel)), "provenance.json"))
            ex = j.get("export") if isinstance(j, dict) and isinstance(j.get("export"), dict) else {}
            rid = ex.get("signoff_sha256")
            if rid and name_map(ex.get("files_sha256")):
                for fn, sh in ex["files_sha256"].items():
                    k = kind_of(fn)
                    if k in VIEW_KINDS and fn.startswith(mod):
                        r = rec_add(X.R, rid, mod, k, None, None) if rid not in X.R else X.R[rid]
                        r["h"].setdefault(k, {})[sh] = fn
                        X.by_sha[sh].add(rid)
    for (mod, lef, lib, pins), v in sorted(binds.items(), key=lambda kv: tuple(map(str, kv[0]))):
        types = v["types"]
        eff, how = effective_lef(live, tools_dir, lef, lib)
        rels = dict(lef=eff, lib_tt=lib, lib_ff=ff_of(lib))
        b = dict(plan_lef=lef, lef_resolution=how, n_types=len(types), n_insts=v["insts"], types=sorted(types)[:12], files={})
        if how.startswith("resolve-error"):
            M.edge("bind", "STALE", mod, plan_path, lef, None, None, "kit LEF resolution raises: " + how, types)
        for kind, rel in rels.items():
            if not rel:
                continue
            ab = live.path(rel)
            s = sha_file(ab)
            b["files"][kind] = dict(path=ab, sha256=s)
            if s is None:
                M.edge("bind", "MISSING", mod, plan_path, ab, None, None, "bound %s does not exist" % kind, types)
                continue
            M.file(ab, s)
            per_master[mod][kind].add((s, ab))
            for t in types:
                per_type[t][os.path.basename(ab)].add(s)
            pin = v.get("lef_sha256") if kind == "lef" else (v.get("lib_sha256") if kind == "lib_tt" else None)
            if pin:
                M.cmp("bind", mod, plan_path, ab, pin, s, types=types)
            else:
                M.edge("bind", "UNKNOWN", mod, plan_path, ab, None, s, "plan binds %s by path only" % kind, types)
        if pins:
            ab = live.path(pins) if os.path.isfile(live.path(pins)) else os.path.join(os.path.dirname(plan_path), pins)
            if not os.path.isfile(ab):
                ab = live.path("physical/die_plan/%s/%s" % (die, pins))
            s = sha_file(ab)
            b["files"]["pins"] = dict(path=ab, sha256=s)
            M.file(ab, s)
            M.edge("bind", "UNKNOWN" if s else "MISSING", mod, plan_path, ab, None, s, "plan binds pins by path only", types)
        # records, generator, view-dir pins
        lib_ab = b["files"].get("lib_tt", {})
        vdir = os.path.dirname(lib_ab.get("path") or b["files"].get("lef", {}).get("path") or "")
        named, nhow = named_record(vdir) if vdir else (None, "")
        b["view_dir"] = vdir
        b["record_named"] = named
        b["record_latest"] = X.latest(mod, "lib_tt")
        if vdir:
            others = [f for f in Path(vdir).glob("*.lef") if f.stem != mod]
            shared = len(others) > 2
            if vdir not in done_dirs:
                done_dirs.add(vdir)
                view_dir_pins(M, mod, vdir, types)
            if shared:
                named, nhow = None, ""
            b["netlists"] = [dict(path=str(f), sha256=M.file(str(f), sha_file(f))) for f in
                             list(Path(vdir).glob("*.v")) + list(Path(vdir).glob("landing_evidence/*.v"))] if not shared else []
            odbs = list(Path(vdir).glob(mod + "*.odb.sha"))
            b["odb_sidecar"] = str(odbs[0]) if odbs else None
            if not mod.startswith(("ot_sram_", "ot_rom_")):
                rid = named
                if odbs:
                    t = odbs[0].read_text().split()
                    rh = X.R.get(rid or "", {}).get("h", {}).get("odb", {})
                    if t and HEX64.match(t[0]) and rh:
                        M.edge("record-named", "MATCH" if t[0] in rh else "STALE", mod, str(odbs[0]), rid, sorted(rh)[0], t[0], "odb sidecar vs record DB", types)
        if not mod.startswith(("ot_sram_", "ot_rom_")):
            for kind in VIEW_KINDS:
                f = b["files"].get(kind)
                if f and f["sha256"]:
                    record_edges(M, X, mod, kind, f["path"], f["sha256"], named, nhow, types, "live")
            if lib_ab.get("sha256"):
                generator_edges(M, X, gens, mod, lib_ab["path"], named, types)
            f = b["files"].get("lef")
            if f and f["sha256"]:
                gds_edges(M, packs, live, mod, f["path"], f["sha256"], types)
        masters.setdefault(mod, []).append(b)
    # ambiguity: one master, two contents
    for mod, kinds in sorted(per_master.items()):
        for kind, s in sorted(kinds.items()):
            shas = sorted({x for x, _ in s})
            if len(shas) > 1:
                rows = []
                for h in shas:
                    t = set()
                    for bb in masters[mod]:
                        if bb["files"].get(kind, {}).get("sha256") == h:
                            t |= set(range(len(t), len(t) + bb["n_types"]))
                    rows.append("%s(%d types, %s)" % (h[:12], len(t), os.path.basename(os.path.dirname(next(p for x, p in s if x == h)))))
                M.edge("name", "AMBIGUOUS", mod, plan_path, kind, None, "; ".join(rows), "one master bound with %d different %s contents" % (len(shas), kind))
    coll = collections.defaultdict(set)
    for t, names in per_type.items():
        for n, s in names.items():
            if len(s) > 1:
                coll[(n, tuple(sorted(s)))].add(t)
    for (n, s), ts in coll.items():
        M.edge("name", "AMBIGUOUS", "kit-basename", plan_path, n, None, ",".join(x[:12] for x in s),
               "inside one type two files of this basename: the kit stages by basename, first wins", ts)
    # main plan of record vs live
    main_info = None
    if main:
        mp = "physical/die_plan/%s/die_plan.json" % die
        raw = main.read(mp)
        main_info = dict(ref=main.ref or main.root, commit=main.commit, plan=mp, plan_sha256=sha_bytes(raw) if raw else None)
        if raw:
            MP = json.loads(raw)
            if main_info["plan_sha256"] != plan_sha:
                M.edge("main-vs-live", "STALE", "plan", mp, plan_path, plan_sha[:12], main_info["plan_sha256"][:12],
                       "main die_plan.json is not the live bound plan", tree="main")
            mm = collections.defaultdict(lambda: collections.defaultdict(set))
            for (mod, lef, lib, pins), v in plan_bindings(MP).items():
                for kind, rel in (("lef", lef), ("lib_tt", lib), ("lib_ff", ff_of(lib))):
                    if rel:
                        s = main.sha(rel)
                        if s:
                            mm[mod][kind].add(s)
                        else:
                            M.edge("main-vs-live", "MISSING", mod, mp, rel, None, None, "main plan binds a file main does not hold", tree="main")
            for mod, kinds in mm.items():
                for kind, s in kinds.items():
                    lv = {x for x, _ in per_master.get(mod, {}).get(kind, ())}
                    if lv:
                        M.edge("main-vs-live", "MATCH" if s <= lv else "AMBIGUOUS", mod, mp, kind, ",".join(sorted(x[:12] for x in lv)),
                               ",".join(sorted(x[:12] for x in s)), "same master, main plan vs live plan", tree="main")
    plan_pins(M, live, {k: v for k, v in P.items() if k != "partition_types"}, plan_path, die)
    plan_pins(M, live, {k: {x: y for x, y in v.items() if x in ("clock", "contents", "simulation_substitutions")}
                        for k, v in P["partition_types"].items()}, plan_path, die)
    schedule_pins(M, live, die, main)
    images = []
    if a.bind_out:
        source_list_pins(M, live, a.bind_out)
        images = bound_images(M, live, die, a.bind_out)
    # images baked into hard cores: the calendar images a core's own signed record carries
    bysha = {}
    for mod in masters:
        for kind in ("lib_tt",):
            rid = next((b["record_named"] for b in masters[mod] if b.get("record_named")), None) or X.latest(mod, kind)
            for name, sh in (X.R.get(rid or "", {}).get("images") or {}).items():
                bysha.setdefault((name, sh), set()).add(mod)
    for (name, sh), mods in bysha.items():
        hit = [str(x) for x in Path(live.path("rtl")).rglob(name) if sha_file(x) == sh]
        c = image_consts(hit[0]) if hit else None
        if c:
            images.append(dict(die=die, how="in signed record of " + ",".join(sorted(mods)), path=hit[0], sha=sh, consts=c))
        M.edge("image", "MATCH" if hit else "STALE", ",".join(sorted(mods))[:80], "signed record", name, sh[:12], sh[:12] if hit else None,
               "calendar image baked into the core; " + ("present in the live tree" if hit else "no file of the live tree has these bytes"))
    vint = image_files([live] + ([main] if main else []), a.image_extra)
    if main:
        main_gds(M, main, set(masters))
    if a.kit_wave:
        flat = {m: {k: {x for x, _ in s} for k, s in v.items()} for m, v in per_master.items()}
        prov_sources(M, load_json(a.kit_wave) or {}, die, flat, a.local_host)
    types = type_view_edges(M, X, die, P, a.closed) if a.closed else {}
    parents = parent_rows(M, X, masters, types, images, vint, live, die, plan_path, plan_sha)
    out = dict(schema=SCHEMA, die=die, type_views=types, parents=parents, built=time.strftime("%Y-%m-%d %H:%M:%S %Z"), record_index=dict(path=a.index, built=X.built),
               live=dict(root=live.root, plan=plan_path, plan_sha256=plan_sha, bind_out=a.bind_out), main=main_info,
               current_generators=gens, masters=masters, images=images, vintages=vint,
               records={r: X.R[r] for r in {e["dst"] for e in M.edges if e["cls"].startswith("record") and e["dst"] in X.R}},
               files=M.files, edges=M.edges)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w") as f:
        json.dump(out, f, indent=0, sort_keys=True)
    print("BUILD %s masters=%d edges=%d files=%d images=%d %.0fs -> %s" % (die, len(masters), len(M.edges), len(M.files), len(images), time.time() - t0, a.out))


# --------------------------------------------------------------------------------------------------------------- check
def cmd_check(a):
    mans = [load_json(p) for p in a.manifest]
    edges = []
    for J in mans:
        moved = {}
        if not a.no_rehash:
            for p, s in J["files"].items():
                if os.path.isdir(J["live"]["root"]):
                    now = sha_file(p)
                    if now != s:
                        moved[p] = (s, now)
        for p, rep in (x.split("=", 1) for x in a.what_if or []):
            if p in J["files"]:
                moved[p] = (J["files"][p], sha_file(rep))
        for e in J["edges"]:
            e = dict(e, die=J["die"])
            for side in ("src", "dst"):
                p = str(e[side]).split("#")[0]
                if p in moved:
                    e.update(status="MISSING" if moved[p][1] is None else "STALE",
                             detail="RE-ARMED: %s replaced %s -> %s; %s" % (os.path.basename(p), moved[p][0][:12], str(moved[p][1])[:12], e["detail"]))
            edges.append(e)
    # shared masters across dies
    cross = collections.defaultdict(lambda: collections.defaultdict(set))
    for J in mans:
        for m, bs in J["masters"].items():
            for b in bs:
                for k, f in b["files"].items():
                    if k in VIEW_KINDS and f["sha256"]:
                        cross[(m, k)][f["sha256"]].add(J["die"])
    for (m, k), v in sorted(cross.items()):
        if len(v) > 1 and len(set().union(*v.values())) > 1:
            edges.append(dict(die="cross", cls="name", status="AMBIGUOUS", module=m, src="dies", dst=k, expect=None,
                              got="; ".join("%s=%s" % (h[:12], "+".join(sorted(d))) for h, d in v.items()),
                              detail="one master name, different bytes across dies", n_types=0, types=[], tree="live"))
    imgs = [i for J in mans for i in J.get("images", [])]
    pooled = [dict(v, file="%s/%s" % (J["die"], v["file"])) for J in mans for v in J.get("vintages", [])]
    linked = {i["die"] for i in imgs} | {J["die"] for J in mans if any(e["cls"] == "image" and e["status"] == "MISSING" for e in J["edges"])}
    same = collections.defaultdict(lambda: collections.defaultdict(set))
    for J in mans:
        if J["die"] in linked:
            for v in J.get("vintages", []):
                if v["file"].startswith("live:"):
                    same[v["file"][5:]][v["sha"]].add(J["die"])
    for f, h in sorted(same.items()):
        if len(h) > 1:
            edges.append(dict(die="cross", cls="image-file", status="AMBIGUOUS", module=os.path.basename(f), src="die trees", dst=f, expect=None,
                              got="; ".join("%s=%s" % (k[:12], "+".join(sorted(d))) for k, d in h.items()),
                              detail="one image path, different bytes in the live trees of two dies", n_types=0, types=[], tree="live"))
    M = Man()
    image_edges(M, imgs)
    vintage_edges(M, imgs, pooled)
    who = "+".join(sorted({i["die"] for i in imgs})) or "-"
    edges += [dict(e, die="cross", detail=e["detail"] + "; bound by " + who) for e in M.edges]
    pc = collections.Counter((J["die"], r["cls"], r["parent"], r["script"]) for J in mans for r in J.get("parents", []))
    pl = ["die\tview class\tfiles\tparent:receipt\tparent:index-only\tparent:named-untied\tparent:none\tscript-sha:in-view\tin-record-only\tnone"]
    for die, cls in sorted({k[:2] for k in pc}):
        c = {k[2:]: v for k, v in pc.items() if k[:2] == (die, cls)}
        pl.append("\t".join([die, cls, str(sum(c.values()))] + [str(sum(v for k, v in c.items() if k[0] == x)) for x in ("receipt", "index", "named", "none")]
                           + [str(sum(v for k, v in c.items() if k[1] == x)) for x in ("view", "record", "none")]))
    if a.parents:
        Path(a.parents).write_text("\n".join(pl) + "\n")
    cols = ("die", "cls", "status", "module", "n_types", "src", "dst", "expect", "got", "detail", "types", "tree")
    if a.out:
        with open(a.out, "w") as f:
            f.write("\t".join(cols) + "\n")
            for e in sorted(edges, key=lambda e: (e["die"], e["cls"], e["status"], str(e["module"]))):
                f.write("\t".join(",".join(e[c]) if c == "types" else str(e[c] if e[c] is not None else "-").replace("\t", " ").replace("\n", " ") for c in cols) + "\n")
    st = ("MATCH", "STALE", "UNKNOWN", "MISSING", "AMBIGUOUS")
    n = collections.Counter((e["die"], e["cls"], e["status"]) for e in edges)
    mods = collections.defaultdict(set)
    for e in edges:
        mods[(e["die"], e["cls"], e["status"])].add(e["module"])
    lines = ["die\tclass\t" + "\t".join("%s edges(masters)" % s for s in st)]
    for die, cls in sorted({(d, c) for d, c, _ in n}):
        lines.append("%s\t%s\t%s" % (die, cls, "\t".join("%d(%d)" % (n[(die, cls, s)], len(mods[(die, cls, s)])) if n[(die, cls, s)] else "0" for s in st)))
    print("\n".join(lines))
    if a.census:
        Path(a.census).write_text("\n".join(lines) + "\n")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("index")
    p.add_argument("--out", required=True)
    p.add_argument("--signed-store", default="~/coord/signed-store")
    p.add_argument("--agi-host", default="ubuntu@155.103.253.53", help="'' = skip the archive (read only otherwise)")
    p.add_argument("--agi-key", default="~/.ssh/agidock_ot")
    p.add_argument("--agi-root", default=AGI_ROOT)
    p = sp.add_parser("build")
    p.add_argument("--die", required=True)
    p.add_argument("--root", required=True, help="live bound tree")
    p.add_argument("--plan", default=None, help="plan json (relative to --root or absolute); default the die's die_plan.json")
    p.add_argument("--repo")
    p.add_argument("--main-ref", default="origin/main")
    p.add_argument("--index")
    p.add_argument("--closed", help="autopilot/closed root holding signed partition-type views")
    p.add_argument("--main-dir", help="a plain export of the reference tree, where no repository is at hand")
    p.add_argument("--main-commit")
    p.add_argument("--image-extra", action="append", help="further calendar image files (records, lane results)")
    p.add_argument("--bind-out")
    p.add_argument("--kit-wave")
    p.add_argument("--local-host", default="intel2")
    p.add_argument("--pack-hosts", help="comma list of hosts whose core-GDS packs are read ('local' = this one)")
    p.add_argument("--tools", help="tools/die_plan used for the kit LEF resolution (default the live tree's)")
    p.add_argument("--out", help="default <root>-independent ./diecomp/manifest.json")
    p = sp.add_parser("check")
    p.add_argument("manifest", nargs="+")
    p.add_argument("--out", help="edge TSV")
    p.add_argument("--census", help="per die x class count TSV")
    p.add_argument("--parents", help="per die x view class: recorded parent hash / derivation script sha")
    p.add_argument("--no-rehash", action="store_true")
    p.add_argument("--what-if", action="append", metavar="BOUND=NEWFILE", help="report what a replacement of BOUND would re-arm")
    a = ap.parse_args(argv)
    if a.cmd == "build":
        a.plan = a.plan or "physical/die_plan/%s/die_plan.json" % a.die
        a.out = a.out or "diecomp/manifest.json"
    return {"index": cmd_index, "build": cmd_build, "check": cmd_check}[a.cmd](a) or 0


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    sys.exit(main())
