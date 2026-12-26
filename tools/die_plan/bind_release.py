"""BIND-RELEASE 12-25 (DIE-S81 / COORD): a bind of a released plan runs on exactly the released files and only after a complete pre-check.

C3X-LEPE's T28 bind ended with 0 errors on a tree with an old schema.py: the pre-check had stopped early (PRE-INPUT-STOP, the slow classes not run) and
OT_PLAN_GATE_PRE=warn let the bind go on.

The release file lies beside the plan: <plan stem>.release.json (t29.json -> t29.release.json).  Full sha256 values, every key but schema_py optional:
  schema_py  tools/die_plan/schema.py of the bind tree         landing  the as-built file's clock_landing_table
  asbuilt    the as-built file                                 plan     the plan file itself
  tree       <plan stem>.tree.sha256, the `sha256sum` list of the tree (find rtl tools physical -type f, without __pycache__ and native_bind).  Every file in
             it is checked; a file under rtl/ or tools/ that it does not name stops too (a stale module could be picked up), one under physical/ is only named
  not_run_ok {"CLASS": "reason"}: pre-check classes the release accepts as not run

The as-built file's split_lane_reference must have been made for the as-built file's own source lists (same source_rules_sha256).  The strict bind asks that
too, but only after the elab; KV's t10 was released with a reference of an older `prefer` list (12-25).  Compared here for every plan with a release file.

release_holds.json beside this file: {"plans": {"<plan sha256>": {"plan": name, "types": {TYPE: reason}}}}.  A counting bind that contains such a type stops.
Its "asbuilts": {"<as-built sha256>": {"file": name, "env": {VAR: value}}} names settings a bind with that file needs; another value stops every bind.

The sha256 of the release file itself comes with the bind: --release-sha or OT_BIND_RELEASE_SHA, as COORD names it at the release.  A counting bind without it
stops; every bind with a release file writes OUT/bind_release.json (release file, its sha, what was compared) for the count.

With a release file the bind stops, on OT_PLAN_GATE_PRE=warn too, when a sha differs, a plan key is unknown to a schema.py, or a class of the pre-check did not
run.  Findings of classes that ran keep their rule.  Without a release file a counting s81 bind stops; a trial and the other dies go on as before."""
import concurrent.futures as CF
import fnmatch
import hashlib
import json
import os
import re
from pathlib import Path

SHA_KEYS = ("schema_py", "landing", "asbuilt", "plan", "tree")
SHOWN = 8
RECORD = "bind_release.json"
HOLDS = "release_holds.json"
VARIANTS = 1000          # more than any type has instances
SNAPSHOT_RUN = False        # set only by split_reference_carry.py snapshot: it measures the set a new reference is made for and ends before any lane is bound
# a class that by its nature has no input yet when the pre-check runs beside the bind
NEVER_BESIDE_A_BIND = {"RESETID": "compares with a finished bind; there is none yet"}
NOT_RUN = re.compile(r"\b(?:not run|NOT run|not checked|UNCHECKED|cannot run|could not (?:run|read)|crashed)\b")
_CLASS = re.compile(r"^(?:bind: )?(?:plan_gate_pre |TREE-PRECHECK )?(?:FAIL|WARN|LIST|ADVISORY)\s+(?:REPORT-ONLY:?\s+)?(\S+)")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def release_path(plan):
    return Path(plan).with_suffix(".release.json")


def load(plan):
    """-> (release dict or None, [error])"""
    p = release_path(plan)
    if not p.exists():
        return None, []
    try:
        r = json.loads(p.read_text())
    except (OSError, ValueError) as e:
        return {}, [f"RELEASE-FILE {p} can't be read: {e}"]
    if not isinstance(r, dict):
        return {}, [f"RELEASE-FILE {p} is no object"]
    bad = [f"RELEASE-FILE {p}: {k} is no full sha256" for k in SHA_KEYS if k in r and not re.fullmatch(r"[0-9a-f]{64}", str(r[k]))]
    if "schema_py" not in r:
        bad.append(f"RELEASE-FILE {p}: schema_py is missing")
    ok = r.get("not_run_ok", {})
    if not isinstance(ok, dict) or not all(isinstance(v, str) and v.strip() for v in ok.values()):
        bad.append(f"RELEASE-FILE {p}: not_run_ok must give a reason for every class")
    return r, bad


def is_trial(env=None):
    return (os.environ if env is None else env).get("OT_BIND_TRIAL", "") not in ("", "0")


def strict(plan):
    """a released plan: the complete-pre-check rules hold on warn as well"""
    return release_path(plan).exists()


def _tree_errors(repo, plan, want):
    lst = Path(plan).with_suffix(".tree.sha256")
    try:
        have = sha256(lst)
    except OSError as e:
        return [f"RELEASE-TREE {lst} can't be read: {e}"], []
    if have != want:
        return [f"RELEASE-TREE {lst} has sha {have[:12]}, the release names {want[:12]}"], []
    names, bad = {}, []
    for ln in lst.read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64}) [ *](?:\./)?(.+)", ln)
        if not m:
            bad.append(ln[:80])
            continue
        names[m.group(2)] = m.group(1)
    if bad or not names:
        return [f"RELEASE-TREE {lst}: {len(bad)} line(s) are not `sha256sum` output, {len(names)} are (first {bad[:1]})"], []
    repo = Path(repo)

    def judge(item):
        try:
            return None if sha256(repo / item[0]) == item[1] else f"{item[0]} differs"
        except OSError:
            return f"{item[0]} is missing"
    with CF.ThreadPoolExecutor(8) as ex:
        diff = [x for x in ex.map(judge, names.items()) if x]
    extra, loose = [], []
    for top in ("rtl", "tools", "physical"):
        for d, ds, fs in os.walk(repo / top):
            ds[:] = [x for x in ds if x not in ("__pycache__", "native_bind")]
            for f in fs:
                rel = os.path.relpath(os.path.join(d, f), repo)
                if rel not in names:
                    (loose if top == "physical" else extra).append(rel)
    err = []
    if diff:
        err.append(f"RELEASE-TREE {len(diff)} of {len(names)} files of {repo} are not the released ones: {'; '.join(sorted(diff)[:SHOWN])}")
    if extra:
        err.append(f"RELEASE-TREE {len(extra)} file(s) under rtl/ or tools/ of {repo} are not in the released list: {', '.join(sorted(extra)[:SHOWN])}")
    note = [f"RELEASE-TREE {len(names)} files checked"]
    if loose:
        note.append(f"RELEASE-TREE {len(loose)} file(s) under physical/ are not in the released list: {', '.join(sorted(loose)[:SHOWN])}")
    return err, note


def landing_path(repo, asbuilt):
    """the clock landing table the as-built file names; None when it names none"""
    ab = json.loads(Path(asbuilt).read_text())
    b, t = ab.get("base"), ab.get("clock_landing_table")
    base = Path(repo) if b is None else Path(b) if Path(b).is_absolute() else Path(asbuilt).resolve().parent / b
    return base / t if t else None


def reference_findings(repo, asbuilt):
    """-> [stop lines]: the split-lane reference is bound to these source lists (split_source_guard.source_rules_fingerprint); [] when none is named"""
    import split_source_guard as SSG
    from types import SimpleNamespace
    try:
        ab = json.loads(Path(asbuilt).read_text())
        ref = ab.get("split_lane_reference")
        if ref is None or ref is False:
            return []
        b = ab.get("base")
        base = Path(repo) if b is None else Path(b) if Path(b).is_absolute() else Path(asbuilt).resolve().parent / b
        name = "in the as-built file" if isinstance(ref, dict) else ref
        want = (ref if isinstance(ref, dict) else json.loads((base / ref).read_text())).get("source_rules_sha256")
        have = SSG.source_rules_fingerprint(SimpleNamespace(ab=ab, base=base.resolve()))
    except (OSError, ValueError, TypeError, AttributeError) as e:
        return [f"RELEASE-REFERENCE can't be compared with the as-built file: {type(e).__name__}: {str(e)[:200]}"]
    return [] if want == have else [f"RELEASE-REFERENCE {name} was made for the source lists {str(want)[:12]}, the as-built file has {have[:12]}: "
                                    "carry it (split_reference_carry.py) or export a new one"]


def collector_findings(repo, plan, asbuilt, die, requested, trial=False):
    """-> ([stop lines], [notes]): the plan's collector rows against the landing table's (collector_row.py).  A counting s81 bind of some types stops on a
    difference of those types.  A full bind also holds blocks routed long ago, a trial never counts, the other dies are not measured yet: notes there."""
    import collector_row as CR
    try:
        land = landing_path(repo, asbuilt)
        if land is None:
            return [], []
        raw = json.loads(Path(plan).read_text())
        found, n = CR.check(raw, json.loads(land.read_text()), CR.select(raw, requested) if requested else None)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        x = f"COLLECTOR-ROW not checked: {type(e).__name__}: {str(e)[:200]}"
        return ([x], []) if die == "s81" and not trial else ([], [x])
    note = [f"COLLECTOR-ROW {'bound types' if requested else 'all types'}: {n}"]
    if die == "s81" and requested and not trial:
        return CR.lines(found), note
    return [], note + CR.lines(found)[:SHOWN]


def to_kit(kit_rtl_json, kit):
    """bind_release.json of the bind goes into the kit itself (COORD 12-25: a kit is copied without its bind folder) -> the copied file or None"""
    import bound_r8_straps as BRS
    j = Path(kit_rtl_json)
    f = BRS.bind_file(j, json.loads(j.read_text()), RECORD) if j.is_file() else None
    dst = Path(kit) / RECORD
    if f is None:
        dst.unlink(missing_ok=True)                      # a kit folder used again keeps no record of another bind
        return None
    data = Path(f).read_bytes()
    Path(kit).mkdir(parents=True, exist_ok=True)
    dst.write_bytes(data)
    return dst


def record(out, plan, named, stop, note, trial):
    """OUT/bind_release.json, for the count; without a release file there is none"""
    p = release_path(plan)
    if not p.exists():
        (Path(out) / RECORD).unlink(missing_ok=True)
        return
    Path(out).mkdir(parents=True, exist_ok=True)
    (Path(out) / RECORD).write_text(json.dumps(dict(
        schema="opentallas.die_plan.bind_release.v1", release=str(p), release_sha256=sha256(p), named_sha256=named or None, trial=bool(trial),
        verdict="STOP" if stop else "RELEASED", stop=stop, notes=note, content=load(plan)[0]), indent=1) + "\n")


def file_findings(repo, plan, asbuilt, die, trial=False, named=None):
    """-> ([stop lines], [notes]) before the elab: are these the released files?"""
    rel, err = load(plan)
    if rel is None:
        p = release_path(plan)
        if die != "s81":
            return [], []
        if trial:
            return [], [f"RELEASE-FILE {p} does not exist: this trial bind is not tied to released files, and a pre-check class that did not run does not stop it"]
        return [f"RELEASE-FILE {p} does not exist: a counting s81 bind needs the release file of its plan beside it (a trial: --trial or OT_BIND_TRIAL=1)"], []
    if err:
        return err, []
    note = []
    have = sha256(release_path(plan))
    if named:
        if named.strip().lower() != have:
            err.append(f"RELEASE-FILE {release_path(plan)} has sha {have[:12]}, the bind command names {named[:12]}")
    elif trial:
        note.append(f"RELEASE-FILE sha {have}: not compared, no --release-sha given (trial)")
    else:
        err.append(f"RELEASE-FILE {release_path(plan)}: a counting bind names its sha256 as COORD gave it at the release (--release-sha or OT_BIND_RELEASE_SHA)")

    def cmp(key, path):
        if key not in rel:
            note.append(f"RELEASE-SHA {key} is not named in the release file: not compared")
            return
        try:
            have = sha256(path)
        except (OSError, TypeError) as e:
            err.append(f"RELEASE-SHA {key} {path} can't be read: {e}")
            return
        if have != rel[key]:
            err.append(f"RELEASE-SHA {key} {path} has sha {have[:12]}, the release names {rel[key][:12]}")
    repo = Path(repo)
    cmp("schema_py", repo / "tools" / "die_plan" / "schema.py")
    cmp("plan", plan)
    cmp("asbuilt", asbuilt)
    land = None
    if "landing" in rel:
        try:
            land = landing_path(repo, asbuilt)
        except (OSError, ValueError, TypeError, AttributeError):
            pass
    cmp("landing", land)
    (note if SNAPSHOT_RUN else err).extend(reference_findings(repo, asbuilt))
    if "tree" in rel:
        e, n = _tree_errors(repo, plan, rel["tree"])
        err += e
        note += n
    else:
        note.append("RELEASE-SHA tree is not named in the release file: not compared")
    return err, note


def bound_types(types, requested):
    """plan types a bind of the requested names / patterns contains (all without a request), with the name rules of bind.only_types_select; a request that
    matches no plan type is left to that function, which knows the types made at the bind too"""
    if requested is None:
        return set(types)
    return {t for t, row in types.items() if any(fnmatch.fnmatchcase(k, r) for k in _names(t, row) for r in requested)}


def _names(t, row):
    """every name under which a request reaches plan type t: itself, its split base, its variant base, and the variants T__v1 .. the bind makes of it when
    its instances differ (Binder TYPE_SPLIT).  Without those a held type could be bound as T__v1 (12-25)"""
    yield from (t, (row or {}).get("split_of") or t, t.split("__v")[0])
    yield from (f"{t}__v{k}" for k in range(1, VARIANTS))


def held(plan, bound, trial=False, table=None):
    """-> ([stop lines], [notes]): types this plan's release holds back (release_holds.json: plan sha -> type -> reason).  A counting bind that contains
    one stops; a trial is only told.  The table is looked up by the plan's sha, so the released plan and its release file stay as they are."""
    p = Path(table) if table else Path(__file__).resolve().parent / HOLDS
    try:
        plans = json.loads(p.read_text())["plans"] if p.exists() else {}
        rows = (plans.get(sha256(plan)) or {}).get("types") or {}
        hit = sorted(set(rows) & set(bound))
        lines = [f"RELEASE-HOLD {t}: {rows[t]}" for t in hit]
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return [f"RELEASE-HOLD {p} can't be read: {type(e).__name__}: {str(e)[:200]}"], []
    return ([], lines) if trial else (lines, [])


def form(asbuilt, table=None):
    """-> [stop lines]: settings the bind of this as-built file needs otherwise (release_holds.json "asbuilts": sha -> env).  12-25: OT_KV_BOOT_WIDE=1 was
    asked for a bind whose netlist holds the narrow modules; the binder sees that only after the elab.  "0" is the same as unset; a trial stops too."""
    if not asbuilt:
        return []                       # the as-built section stands in the plan itself: no file, no row
    p = Path(table) if table else Path(__file__).resolve().parent / HOLDS
    try:
        rows = json.loads(p.read_text()).get("asbuilts") or {} if p.exists() else {}
        want = (rows.get(sha256(asbuilt)) or {}).get("env") or {} if rows else {}
        return [f"BIND-SETTING {k} is {os.environ.get(k)!r}, this as-built file needs {v!r}" for k, v in sorted(want.items()) if (os.environ.get(k) or "0") != v]
    except (OSError, ValueError, TypeError, AttributeError) as e:
        return [f"BIND-SETTING {p} or {asbuilt} can't be read: {type(e).__name__}: {str(e)[:200]}"]


def incomplete(plan, lines, skip_env=""):
    """-> [stop lines]: classes of the pre-check that did not run, and plan keys nobody knows"""
    ok = dict(NEVER_BESIDE_A_BIND)
    ok.update((load(plan)[0] or {}).get("not_run_ok") or {})
    out = []
    for c in filter(None, re.split(r"[,\s]+", (skip_env or "").upper())):
        if c not in ok:
            out.append(f"PRECHECK-NOT-RUN {c}: skipped by OT_PLAN_GATE_SKIP")
    for x in lines:
        m = _CLASS.match(x)
        if not m:
            continue
        cls = m.group(1).rstrip(":")
        if cls == "SCHEMA-KEYS" and " unknown to " in x or cls == "SCHEMA-UNKNOWN-KEY":
            out.append(f"PLAN-KEY {x[m.end():].strip()[:200]}")
        elif cls == "PRE-INPUT-STOP" or NOT_RUN.search(x[m.start(1):]):
            base = re.sub(r"-UNCHECKED$", "", cls)
            if base not in ok and cls not in ok:
                out.append(f"PRECHECK-NOT-RUN {cls}: {x[m.end():].strip()[:200]}")
    return out
