#!/usr/bin/env python3
"""plan_bundle.py: make a plan a self-contained bundle (P-SNAPSHOT-SIDECAR-GAP, SHARED-LAUNCH 11-29, FABLE-FLOW-0447 / COORD).

A plan of record is not one file.  It is read together with the prep dir it was made in: wave_prepare.json (receipt: prepared_plan_sha256,
sidecar_sha256, published_wrappers[*].sha256, native sink census paths), source_sidecar.json, published/ RTL wrappers, and every relative
input the plan names (pins_file core_pins/*.json, sink-bin assets, ...), resolved beside the plan.  A lane that copies only the plan
JSON into its own directory (PROP-GPLTD HEAD, plan_head_gpltd.json) loses all of it, and the private kit died 4 times at kit_rtl or
bootstrap gen: wave_prepare.json missing, then stale ('prepared plan changed'), then 253 relative paths unresolved, then
published/ot_s81hd_spn_strip.sv missing.

bundle(plan, prep_dir) builds ONE directory in which the plan is read exactly like in its prep dir:
  - every file of prep_dir (hard links where the filesystem allows, else copies; never a symlink);
  - the plan itself, as its own bytes under its own name (and as source_plan.json when prep_dir is a prepared tree);
  - wave_prepare.json re-issued for THIS plan: prepared_plan_sha256, sidecar_sha256, published_wrappers[*].sha256, and the native sink census
    entries pointing at bundle-local copies (the census sha256 still decides);
  - every relative path of the plan that still does not resolve beside it is searched in the tool tree / the tree that holds prep_dir
    (tree-relative, e.g. physical/...) and copied to the same relative place; what is still missing is reported (never invented).
Nothing in prep_dir is ever written: files are replaced by unlink + create, so a hard link never carries a write back.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

SCHEMA = "opentallas.plan_bundle.v1"
BUNDLE_RECORD = "plan_bundle.json"
REL_EXT = (".json", ".txt", ".bin", ".sv", ".v", ".vh", ".tcl", ".lef", ".lib", ".f", ".csv", ".guide", ".def", ".gds", ".mk", ".sdc", ".lst", ".tsv", ".yaml", ".yml")
SKIP_DIRS = {"__pycache__", ".git"}
MAX_BYTES = 8 << 30                       # a prep dir bigger than this is a tree, not a prep: refuse (name --prep-dir narrower)
ROOT = Path(__file__).resolve().parents[2]


class BundleError(ValueError):
    pass


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def relative_refs(doc):
    """every string value of a plan json that names a relative file (extension list REL_EXT, no spaces, no URL / glob / '..')"""
    out = set()

    def walk(x):
        if isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, str):
            if (x and not x.startswith(("/", "~", "$", "#")) and x.lower().endswith(REL_EXT) and not re.search(r"[\s*?{}\[\]]|://|\.\./", x)
                    and len(x) < 400):
                out.add(x)
    walk(doc)
    return sorted(out)


def unresolved(plan, base=None):
    """relative refs of the plan json that do not exist under base (default: the plan's own dir)"""
    plan = Path(plan)
    base = Path(base) if base else plan.parent
    doc = json.loads(plan.read_text())
    return [r for r in relative_refs(doc) if not (base / r).is_file()]


def _link_or_copy(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.lexists(dst):
        os.unlink(dst)
    try:
        os.link(src, dst)
        return "linked"
    except OSError:
        shutil.copy2(src, dst)
        return "copied"


def _mirror(prep, dest):
    n = {"linked": 0, "copied": 0}
    total = 0
    for root, dirs, files in os.walk(prep):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        rel = os.path.relpath(root, prep)
        for f in files:
            s = os.path.realpath(os.path.join(root, f))              # a symlink in the prep is followed: the bundle holds the bytes
            if not os.path.isfile(s):
                continue
            total += os.path.getsize(s)
            if total > MAX_BYTES:
                raise BundleError(f"plan_bundle: {prep} holds more than {MAX_BYTES >> 30} GB: it is a tree, not a prep dir; pass the prep dir itself")
            n[_link_or_copy(s, os.path.normpath(os.path.join(dest, rel, f)))] += 1
    return n


def _put(path, data):
    """write bytes under a name that may be a hard link into the prep dir: unlink first, then create (never write through)"""
    if os.path.lexists(path):
        os.unlink(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)


def _search_roots(prep, extra):
    roots = []
    pp = Path(prep).resolve().parts
    if "physical" in pp:
        roots.append(Path(*pp[:pp.index("physical")]))        # the tree that holds the prep (tree-relative physical/...)
    roots.append(ROOT)
    roots += [Path(x) for x in extra or ()]
    return roots


def _find_tree_relative(rel, roots):
    parts = Path(rel).parts
    for r in roots:
        for cand in (r / rel, *((r / Path(*parts[parts.index("physical"):]),) if "physical" in parts else ())):
            if cand.is_file():
                return cand
    return None


def reissue_wave_prepare(dest, plan_name, roots, final=None):
    """wave_prepare.json of the bundle re-issued for the bundled plan; -> {key: why} of what changed (empty: no receipt in the bundle)"""
    rp = Path(dest) / "wave_prepare.json"
    if not rp.is_file():
        return {}
    w = json.loads(rp.read_text())
    changed = {}
    plan_sha = sha256_file(Path(dest) / plan_name)
    if w.get("prepared_plan_sha256") != plan_sha:
        changed["prepared_plan_sha256"] = f"{str(w.get('prepared_plan_sha256'))[:12]} -> {plan_sha[:12]}"
        w["prepared_plan_sha256"] = plan_sha
    side = Path(dest) / "source_sidecar.json"
    if side.is_file() and w.get("sidecar_sha256") != sha256_file(side):
        changed["sidecar_sha256"] = "re-digested"
        w["sidecar_sha256"] = sha256_file(side)
    for typ, e in sorted((w.get("published_wrappers") or {}).items()):
        q = Path(dest) / "published" / (str(e.get("module")) + ".sv") if isinstance(e, dict) else None
        if q and q.is_file() and e.get("sha256") != sha256_file(q):
            e["sha256"] = sha256_file(q)
            changed["published_wrappers." + typ] = "re-digested"
    for i, (ref, a) in enumerate(sorted((w.get("native_sink_censuses") or {}).items())):
        if not isinstance(a, dict):
            continue
        cur = Path(str(a.get("path") or ""))
        src = cur if cur.is_file() else _find_tree_relative(str(a.get("path") or ""), roots)
        if src is None and a.get("sha256"):                       # the same file inside the prep (assets/...): by name, accepted only on its sha256
            for c in Path(dest).rglob(cur.name):
                if c.is_file() and sha256_file(c) == a["sha256"]:
                    src = c
                    break
        if src is None:
            changed["native_sink_censuses." + ref] = "UNRESOLVED"
            continue
        if a.get("sha256") and sha256_file(src) != a["sha256"]:
            changed["native_sink_censuses." + ref] = "UNRESOLVED (sha256 differs)"
            continue
        local = Path(dest) / "assets" / f"sink_bins_bundle_{i}.json"
        _link_or_copy(str(src), str(local))
        a["path"] = str(Path(final) / "assets" / local.name) if final else str(local)    # the receipt names the bundle's FINAL place
        changed["native_sink_censuses." + ref] = "bundle-local copy"
    w["republished_by"] = f"plan_bundle (plan {plan_sha[:12]} bundled with its prep dir; receipt re-issued)"
    _put(rp, (json.dumps(w, indent=1, sort_keys=False) + "\n").encode())
    return changed


def bundle(plan, prep_dir, dest=None, extra_roots=()):
    """-> record dict (also written to <dest>/plan_bundle.json); dest default <plan dir>/plan_bundle_<plan sha12>; idempotent for the same plan sha"""
    plan = Path(plan).resolve()
    prep = Path(prep_dir).resolve()
    if not plan.is_file():
        raise BundleError(f"plan_bundle: plan {plan} does not exist")
    if not prep.is_dir():
        raise BundleError(f"plan_bundle: prep dir {prep} does not exist")
    data = plan.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    dest = (Path(dest) if dest else plan.parent / f"plan_bundle_{sha[:12]}").absolute()
    if dest.resolve() == prep or str(dest.resolve()).startswith(str(prep) + "/") or str(prep).startswith(str(dest.resolve()) + "/"):
        raise BundleError(f"plan_bundle: dest {dest} and prep dir {prep} must be separate trees")
    rec_path = dest / BUNDLE_RECORD
    if rec_path.is_file():
        old = json.loads(rec_path.read_text())
        if old.get("plan_sha256") == sha and old.get("prep_dir") == str(prep) and (dest / plan.name).is_file() and sha256_file(dest / plan.name) == sha:
            old["reused"] = True
            old["plan_path"] = str(dest / plan.name)
            return old
    tmp = dest.parent / (dest.name + ".part")
    if tmp.exists():
        raise BundleError(f"plan_bundle: {tmp} exists (an interrupted bundle: remove it with ot-delete, then run again)")
    try:
        counts = _mirror(prep, tmp)
        _put(tmp / plan.name, data)
        if (tmp / "wave_prepare.json").is_file() and plan.name != "source_plan.json":
            _put(tmp / "source_plan.json", data)                    # a prepared tree keeps its plan under this name (wave_prepare_refresh.status)
        roots = _search_roots(prep, extra_roots)
        wp = reissue_wave_prepare(tmp, plan.name, roots, final=dest)
        doc = json.loads(data)
        missing_before = [r for r in relative_refs(doc) if not (plan.parent / r).is_file()]
        for r in relative_refs(doc):
            if not (tmp / r).is_file():
                src = _find_tree_relative(r, roots)
                if src is not None:
                    _link_or_copy(str(src), str(tmp / r))
        missing = [r for r in relative_refs(doc) if not (tmp / r).is_file()]
        rec = {"schema": SCHEMA, "plan": plan.name, "plan_sha256": sha, "plan_source": str(plan), "prep_dir": str(prep), "dest": str(dest),
               "files": counts, "wave_prepare": wp, "unresolved_beside_plan": len(missing_before), "unresolved": missing}
        _put(tmp / BUNDLE_RECORD, (json.dumps(rec, indent=1) + "\n").encode())
        if dest.exists():
            raise BundleError(f"plan_bundle: {dest} exists with another plan or prep (remove it with ot-delete, or pass --dest)")
        os.replace(tmp, dest)
    except BaseException:
        if tmp.exists():
            shutil.rmtree(tmp, ignore_errors=True)               # own half-built temp only
        raise
    rec["plan_path"] = str(dest / plan.name)
    return rec


def needs_bundle(plan, prep_dir):
    """True when the plan read beside itself is not self-contained: a relative ref does not resolve, or a prepared prep dir's receipt
    (wave_prepare.json / source_sidecar.json / published/) is not beside the plan or does not match it"""
    plan, prep = Path(plan).resolve(), Path(prep_dir).resolve()
    if plan.parent == prep:
        return False
    if unresolved(plan):
        return True
    if (prep / "wave_prepare.json").is_file():
        here = plan.parent / "wave_prepare.json"
        if not here.is_file() or not (plan.parent / "source_sidecar.json").is_file() or not (plan.parent / "published").is_dir():
            return True
        try:
            return json.loads(here.read_text()).get("prepared_plan_sha256") != sha256_file(plan)
        except (OSError, ValueError):
            return True
    return False


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("plan")
    ap.add_argument("--prep-dir", required=True, help="the prep dir the plan was made in (its wave_prepare.json, source_sidecar.json, published/, relative inputs)")
    ap.add_argument("--dest", help="default <plan dir>/plan_bundle_<plan sha12>")
    ap.add_argument("--root", action="append", default=[], help="extra tree root to search for tree-relative inputs")
    ap.add_argument("--check", action="store_true", help="only report whether the plan needs a bundle (exit 1 = needs)")
    a = ap.parse_args(argv)
    try:
        if a.check:
            n = needs_bundle(a.plan, a.prep_dir)
            print("PLAN_BUNDLE NEEDED" if n else "PLAN_BUNDLE NOT-NEEDED")
            return 1 if n else 0
        rec = bundle(a.plan, a.prep_dir, a.dest, a.root)
    except (BundleError, OSError, ValueError) as e:
        print(f"plan_bundle: {e}", file=sys.stderr)
        return 2
    print(f"PLAN_BUNDLE {'REUSED' if rec.get('reused') else 'OK'} {rec.get('plan_path') or rec['dest'] + '/' + rec['plan']} "
          f"unresolved {len(rec['unresolved'])} files {rec['files']}")
    for r in rec["unresolved"][:20]:
        print("  unresolved:", r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
