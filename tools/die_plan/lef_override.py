"""LEF-only correction of a child view at the point a type kit takes its macro LEF (COORD 11-09, class DRT-0073).

lef_overrides/map.json names, per LEF file name, the plan LEF it replaces (base_sha256) and the corrected LEF
(lef_overrides/<name>, md5 + sha256).  The plan is not touched, so no row key changes; netlist and timing views are not
touched.  A plan LEF other than base_sha256 is left alone (a different view of the module); a corrected file that does not
match its md5 stops the gen.  A kit that took a correction carries lef_override.json with both hashes."""
import hashlib
import json
import os
import re
from pathlib import Path

DIR = Path(__file__).resolve().with_name("lef_overrides")
# A row with "external": true keeps its corrected LEF OUT of git, in a content-addressed store <STORE>/<sha256>/<plan LEF name> shipped to
# every kit-gen host (ABSTRACT-EXPORT 12-18: exact M4-M6 views are ~10 MB each).  The pinned sha256 + md5 are checked on every
# use (a mismatch stops the gen); a view absent on this host stops the gen too (LEF-VIEW-STOP 12-25: until then it kept the plan view with
# an advisory nobody read, and the action-cache sandbox, which did not show the store, made every absent view look normal).
STORE_DEFAULT = "/srv/opentallas-scratch2/claude/lef_view_store"
_map = None
APPLIED = {}
FALLBACK = {}


def _hex(row, key, n, name):
    v = row.get(key)
    if not isinstance(v, str) or not re.fullmatch(r"[0-9a-f]{%d}" % n, v):
        raise ValueError(f"LEF override {name}: {key} is not {n} lowercase hex digits ({str(v)[:40]!r}); a store path is built from it")
    return v


def strict():
    """default on: an external view absent on this host stops the gen; OT_LEF_STRICT=0 keeps the plan view (receipt: NOT APPLIED), for a test or a study only"""
    return os.environ.get("OT_LEF_STRICT", "").strip() != "0"


# The store is populated by write <name>.partial, sha-check, rename, then chmod a-w (read-only); a use re-hashes the file against
# the pinned sha256 + md5 every time the kit takes it, so a truncated or edited file stops the gen at staging.
def store_dir():
    return Path(os.environ.get("OT_LEF_VIEW_STORE") or STORE_DEFAULT)


def _hash(path, name):
    return hashlib.new(name, Path(path).read_bytes()).hexdigest()


def rows():
    global _map
    if _map is None:
        f = DIR / "map.json"
        _map = json.loads(f.read_text()) if f.is_file() else {}
    return _map


def select(lef, resolve, log=print):
    """the LEF path a kit should use for this plan LEF path"""
    if not lef:
        return lef
    name = Path(str(lef)).name
    row = rows().get(name)
    if not row:
        return lef
    if row.get("external"):
        _hex(row, "sha256", 64, name); _hex(row, "md5", 32, name); _hex(row, "base_sha256", 64, name)
    plan = Path(resolve(lef))
    if not plan.is_file():
        return lef
    if _hash(plan, "sha256") == row["sha256"]:
        return lef                                       # the plan carries the corrected view itself
    if _hash(plan, "sha256") != row["base_sha256"]:
        log("OT_LEF_OVERRIDE " + json.dumps(dict(lef=name, action="not applied: plan LEF is not the base of this correction")))
        return lef
    if (plan.parent / "landing_evidence").exists():
        raise ValueError(f"LEF override {name}: the view carries hard landing evidence, which proves the signed LEF by hash")
    if row.get("external"):
        f = store_dir() / _hex(row, "sha256", 64, name) / name      # same file name as the plan LEF: the kit stages it under resolve(lef).name
        # gen_phys copies <stem>.gds / .gds.gz / .gds.json found BESIDE the resolved LEF (the store dir for an applied view): a plan view that
        # has such siblings would silently lose its GDS, so refuse (none of the 23 bound views has one, checked 12-18)
        for suf in (".gds", ".gds.gz", ".gds.json"):
            if plan.with_suffix(suf).exists():
                raise ValueError(f"LEF override {name}: the plan view has a sibling {plan.with_suffix(suf).name} that the store dir does not carry")
        if not f.is_file() and strict():
            raise ValueError(f"LEF override {name}: OT_LEF_STRICT: the corrected view {f} is absent on this host or not visible in this sandbox; the plan view is NOT used instead. "
                             f"Copy the store {store_dir()} to the host, or declare it as an input of the action")
        if not f.is_file():
            FALLBACK[str(lef)] = dict(lef=name, plan_lef=str(lef), base_sha256=row["base_sha256"], sha256=row["sha256"],
                                      store=str(store_dir()), action="NOT APPLIED: corrected view absent on this host, plan view kept")
            log("OT_LEF_OVERRIDE ADVISORY " + json.dumps(FALLBACK[str(lef)]))
            return lef
        if _hash(f, "sha256") != row["sha256"] or _hash(f, "md5") != row["md5"]:
            raise ValueError(f"LEF override {name}: stored view {f} does not match its pinned sha256 {row['sha256']} / md5 {row['md5']}")
    else:
        f = DIR / name
    if not f.is_file() or _hash(f, "md5") != row["md5"] or _hash(f, "sha256") != row["sha256"]:
        raise ValueError(f"LEF override {name}: {f} does not match its recorded md5 {row['md5']}")
    if str(f) not in APPLIED:
        APPLIED[str(f)] = dict(lef=name, plan_lef=str(lef), base_sha256=row["base_sha256"], sha256=row["sha256"], md5=row["md5"],
                               source=row.get("source", ""))
        log("OT_LEF_OVERRIDE " + json.dumps(dict(lef=name, action="applied", md5=row["md5"])))
    return str(f)


def write_receipt(kd, macros):
    """kd/lef_override.json for the corrected LEFs this kit staged; nothing written when none (byte-identical kits)"""
    used = {str(m[2]) for m in macros} & set(APPLIED)
    names = {Path(str(m[2])).name for m in macros}      # by plan LEF name too: a later step that rewrote the staged path must not hide a fallback
    fell = {u for u in FALLBACK if u in {str(m[2]) for m in macros} or Path(u).name in names}
    if used or fell:
        out = dict(schema="opentallas.lef_override.v1", rows=[APPLIED[u] for u in sorted(used)])
        if fell:
            out["fallbacks"] = [FALLBACK[u] for u in sorted(fell)]
        (Path(kd) / "lef_override.json").write_text(json.dumps(out, indent=2) + "\n")
