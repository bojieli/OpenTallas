#!/usr/bin/env python3
"""Shadow compile: find UNLISTED consumers of lane latency / clock period (DIECOMP v1 item 7).  REPORT ONLY.

    shadow_compile.py --die HEAD --out DIR [--config FILE] [--set name=value ...] [-j N] [--variants base,all,...]
    shadow_compile.py --die HEAD --out DIR --analyse-only        (re-classify the variant trees already in DIR)

For each variant (base; +1 cycle on every lane; +1 on one lane class at a time; period + delta) it builds a scratch
overlay of the die's tree, edits the plan there, and re-runs the configured generation passes.  Then every committed or
generated artifact in the scan set is searched for latency / period derived constants:

  MOVED   the constant changed under a perturbation: derived and regenerated (derived_from = the classes that moved it)
  LANE    did NOT change although it is tied to one lane (names the lane / its LAT_ param / its port) and holds that
          lane's baseline cycle count under a latency name           -> unlisted consumer (strong evidence)
  SUM     did NOT change; latency name and value equals a configured lane-sum (path / round trip)  -> evidence by value
  PERIOD  did NOT change under the period perturbation; period name, baseline period value
  STALE   a lane-keyed latency table entry that already differs from the baseline plan (an old copy)
  REGEN   a lane / period / sum constant in a file whose generator DID run and left it unchanged (check, not unlisted)
  TABLE   every number of a configured latency table, with changed yes / no
  WATCH   a hand-listed constant name in a hand-listed file (seed list), with changed yes / no
  NAMED   did NOT change; only the NAME looks latency derived (source UNKNOWN; needs a look, may be a design constant)

A constant whose owning pass failed in the run that should move it is changed = NOT-MEASURED, never "no".
Nothing is written outside --out.  Stdlib only.
"""
import argparse
import concurrent.futures as cf
import fnmatch
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = "autoloop.shadow.v1"

STRONG = (r"lat(?!ch|tice|eral)|latency|cycles?\b|_cyc|cyc_|rtt\b|_rtt|round_?trip|sched_lat|calend|arrival|"
          r"start_(cyc|offset|date)|_date\b|issue_at|emit_|token_period|deadline|frame_(len|period|offset)")
STRONG_NAME = re.compile("(?i)(" + STRONG + ")")        # a name that states a number of cycles
LAT_NAME = re.compile("(?i)(" + STRONG +                 # ... or one that is usually sized from cycles
                      r"|_delay|delay_|(^|_)rank_|(^|_)skew(_|$)|(^|_)sk$|_depth\b|depth_|stages?\b|n_stations|(^|_)hop(_|s$)|"
                      r"settle|_wait\b|(^|_)kcred|(^|_)ktr?x?$|(^|_)krx)")
PERIOD_NAME = re.compile(r"(?i)(period|(^|_)tck(_|$)|clk_ps|clock_ps|cycle_ps|_ghz|f_hz|freq)")
LAT_TABLE = re.compile(r"(?i)(latency|latencies|lat_rows|(\w+_)?cycles(_by_\w+)?|\w+_lat)")
NOT_LAT = re.compile(r"(?i)(_um\b|um$|_ps\b|_ns\b|_mm|area|width|bits?$|_bits|bytes|words|pitch|_x$|_y$|rect|xy|origin|outline|"
                     r"count_?of|sha|digest|seed|version|_gb\b|threads|jobs|_pct|_deg|util|density|slack|wns|tns)")
IMAGE_EXT = (".hex", ".mem", ".viamap", ".bin", ".rom", ".img")
TEXT_EXT = (".sv", ".svh", ".v", ".vh", ".py", ".sh", ".tcl", ".sdc", ".env", ".mk", ".f", ".cfg", ".toml", ".yaml", ".yml", ".inc", ".h")
JSON_EXT = (".json", ".json.gz")
# NAME <sep> INT (sv localparam / parameter / .P(v), shell/env X=v, python X = v, tcl set X v, sdc -period v)
ASSIGN = [re.compile(r"(?<![\w.])([A-Za-z_]\w*)\s*(?::=|=(?!=)|:)\s*(-?\d+(?:\.\d+)?)(?![\w.'])"),
          re.compile(r"\.([A-Za-z_]\w*)\s*\(\s*(-?\d+(?:\.\d+)?)\s*\)"),
          re.compile(r"\bset\s+([A-Za-z_]\w*)\s+(-?\d+(?:\.\d+)?)\b"),
          re.compile(r"\s-(period)\s+(-?\d+(?:\.\d+)?)\b"),
          re.compile(r"[\"']([A-Za-z_]\w*)[\"']\s*[:,=]\s*(-?\d+(?:\.\d+)?)(?![\w.])")]
GENBY = re.compile(r"(?i)(?:generated[ _](?:by|from)|written by)[\"']?\s*[:=]?\s*[\"']?((?:python3?\s+)?(?:tools/)?[\w./-]+\.(?:py|sh)(?:\s+[a-z_]+)?)")


class ShadowError(RuntimeError):
    pass


def subst(x, env):
    if isinstance(x, str):
        for _ in range(4):
            new = re.sub(r"\{(\w+)\}", lambda m: str(env.get(m.group(1), m.group(0))), x)
            if new == x:
                break
            x = new
        return x
    if isinstance(x, list):
        return [subst(v, env) for v in x]
    if isinstance(x, dict):
        return {k: subst(v, env) for k, v in x.items()}
    return x


def read_bytes(p):
    data = Path(p).read_bytes()
    return gzip.decompress(data) if str(p).endswith(".gz") else data


def load_json(p):
    return json.loads(read_bytes(p))


# ---------------------------------------------------------------------------------------------- plan model / perturbation
def lanes_of(plan):
    ln = plan.get("lanes") or {}
    if isinstance(ln, list):
        return {l["id"]: l for l in ln}
    return ln


def lane_class(lid, subs):
    c = lid
    for pat, rep in subs:
        c = re.sub(pat, rep, c)
    return re.sub(r"\d+", "#", c)


def perturb_plan(plan, cfg, lanes, delta):
    """+delta cycles on the named lanes through the plan's one latency knob (config lane_field)"""
    field = cfg.get("lane_field", "fixed_cycles")
    table = lanes_of(plan)
    for lid in lanes:
        table[lid][field] = int(table[lid].get(field, 0)) + delta
    # a stored copy of the latency table is an output, not an input: keep it consistent so only real consumers lag
    for lid in lanes:
        row = ((plan.get("latency") or {}).get("lanes") or {}).get(lid)
        if cfg.get("update_stored_latency", True) and row:
            for k in ("cycles", "natural", "fixed"):
                if k in row:
                    row[k] += delta
    return plan


def bump(obj, dotted, delta):
    """add delta to every number at a dotted path ('*' = every key / list entry); -> how many"""
    head, _, rest = dotted.partition(".")
    if isinstance(obj, list):
        items = list(enumerate(obj)) if head == "*" else []
    elif isinstance(obj, dict):
        items = list(obj.items()) if head == "*" else ([(head, obj[head])] if head in obj else [])
    else:
        return 0
    n = 0
    for k, v in items:
        if rest:
            n += bump(v, rest, delta)
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            obj[k] = v + delta
            n += 1
    return n


def replace_key(obj, rx, old, new):
    n = 0
    if isinstance(obj, dict):
        for k, v in obj.items():
            if rx.fullmatch(str(k)) and isinstance(v, (int, float)) and float(v) == float(old):
                obj[k] = type(v)(new)
                n += 1
            else:
                n += replace_key(v, rx, old, new)
    elif isinstance(obj, list):
        for v in obj:
            n += replace_key(v, rx, old, new)
    return n


def set_path(obj, dotted, value):
    cur = obj
    parts = dotted.split(".")
    for k in parts[:-1]:
        cur = cur.get(k) if isinstance(cur, dict) else None
        if cur is None:
            return False
    if not isinstance(cur, dict) or parts[-1] not in cur:
        return False
    cur[parts[-1]] = value
    return True


# ---------------------------------------------------------------------------------------------- workspace
def overlay(src, dst, writable):
    """mirror src into dst: directories are real, files are symlinks, files matching `writable` (relative globs) are real
    copies a pass may overwrite.  Nothing under src is ever modified through dst for writable files; a pass that opens a
    linked file for writing hits the source, so every file a pass writes must be listed (checked by source_guard)."""
    src, dst = Path(src), Path(dst)
    for root, dirs, files in os.walk(src):
        rel = Path(root).relative_to(src)
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        (dst / rel).mkdir(parents=True, exist_ok=True)
        for f in files:
            r = (rel / f).as_posix()
            s, d = src / r, dst / r
            if d.exists() or d.is_symlink():
                d.unlink()
            if any(fnmatch.fnmatch(r, g) for g in writable):
                shutil.copyfile(s, d)
            else:
                os.symlink(s.resolve(), d)


def git_extract(repo, dst, globs, max_bytes):
    """committed files (HEAD) matching globs, without widening a sparse checkout; -> number of files"""
    dst = Path(dst)
    roots = sorted({g.split("*")[0].rsplit("/", 1)[0] for g in globs})
    ls = subprocess.run(["git", "-C", str(repo), "ls-tree", "-r", "-l", "HEAD", "--", *roots], capture_output=True, text=True, check=True).stdout
    n = 0
    for line in ls.splitlines():
        meta, name = line.split("\t", 1)
        _, kind, sha, size = meta.split()
        if kind != "blob" or int(size) > max_bytes or not any(fnmatch.fnmatch(name, g) for g in globs):
            continue
        q = dst / name
        q.parent.mkdir(parents=True, exist_ok=True)
        q.write_bytes(subprocess.run(["git", "-C", str(repo), "cat-file", "blob", sha], capture_output=True, check=True).stdout)
        n += 1
    return n


def prepare_trees(cfg, env, outdir):
    """trees with "git": globs are extracted once to outdir/consumers/<name>; -> cfg with a concrete src"""
    cfg = json.loads(json.dumps(cfg))
    for t in cfg["trees"]:
        if "git" in t:
            dst = Path(outdir) / "consumers" / t["name"]
            if not dst.exists():
                if not git_extract(env["repo"], dst, t["git"], t.get("max_bytes", 6_000_000)):
                    raise ShadowError(f"tree {t['name']}: no committed file matches")
            t["src"] = str(dst)
    return cfg


def fingerprint(root, globs):
    out = {}
    for g in globs:
        for p in Path(root).glob(g):
            if p.is_file():
                st = p.stat()
                out[str(p)] = (st.st_size, st.st_mtime_ns)
    return out


def build_variant(cfg, env, name, spec, outdir):
    """-> dict(env=, passes=[...], dir=)  : workspace + perturbed inputs + pass runs"""
    vdir = outdir / "var" / re.sub(r"[^\w.+-]", "_", name)
    if vdir.exists():
        shutil.rmtree(vdir)
    vdir.mkdir(parents=True)
    venv = dict(env, work=str(vdir), gen=str(vdir / "gen"))
    (vdir / "gen").mkdir()
    for tree in cfg["trees"]:
        dst = vdir / tree["name"]
        if "files" in tree:                                  # only the named files of a very large directory
            dst.mkdir(parents=True)
            for f in tree["files"]:
                os.symlink(Path(subst(tree["src"], env), f).resolve(), dst / f)
        else:
            overlay(subst(tree["src"], env), dst, tree.get("writable", []))
        venv[tree["name"]] = str(dst)
    plan_path = Path(subst(cfg["plan"], venv))
    plan = load_json(plan_path)
    edits = {str(plan_path): plan}
    if spec.get("lanes"):
        perturb_plan(plan, cfg, spec["lanes"], spec["delta"])
    for dotted in spec.get("bump", []):
        if not bump(plan, dotted, spec["delta"]):
            raise ShadowError(f"perturbation path {dotted} matched nothing")
    if spec.get("period"):
        for e in cfg["period"]["edits"]:
            p = str(Path(subst(e["file"], venv)))
            if p not in edits:
                edits[p] = load_json(p)
            if "path" in e:
                ok = set_path(edits[p], e["path"], spec["period"])
            else:                                       # every value under a matching key that holds the base period
                ok = replace_key(edits[p], re.compile(e["every_key"]), cfg["period"]["base"], spec["period"])
            if not ok:
                raise ShadowError(f"period edit {e.get('path') or e.get('every_key')} not found in {p}")
    if spec:
        for p, obj in edits.items():
            q = Path(p)
            if q.is_symlink():
                q.unlink()
            data = (json.dumps(obj) + "\n").encode()
            q.write_bytes(gzip.compress(data, mtime=0) if p.endswith(".gz") else data)
    results = []
    for ps in cfg["passes"]:
        argv = subst(ps["argv"], venv)
        penv = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", **subst(ps.get("env", {}), venv))
        log = vdir / f"pass_{ps['name']}.log"
        if ps.get("variants") and not any(fnmatch.fnmatch(name, g) for g in ps["variants"]):
            continue
        with open(log, "wb") as fh:
            try:
                rc = subprocess.run(argv, cwd=subst(ps.get("cwd", "{work}"), venv), env=penv, stdout=fh,
                                    stderr=subprocess.STDOUT, timeout=ps.get("timeout", 3600)).returncode
            except (OSError, subprocess.TimeoutExpired) as exc:
                fh.write(str(exc).encode())
                rc = 99
        tail = log.read_bytes()[-600:].decode(errors="replace")
        results.append(dict(name=ps["name"], rc=rc, tool=ps.get("tool", ps["name"]),
                            outputs=subst(ps.get("outputs", []), venv), log=str(log), tail=tail if rc else ""))
    if spec and not cfg.get("keep_inputs"):             # perturbed inputs are large and reproducible
        for p in edits:
            if Path(p).is_file() and str(vdir) in p:
                Path(p).unlink()
    return dict(name=name, env=venv, passes=results, dir=str(vdir))


# ---------------------------------------------------------------------------------------------- artifacts and constants
def artifacts(cfg, var):
    """logical name -> path, for one variant: pass outputs + the scan set of the trees"""
    venv, out = var["env"], {}
    vdir = Path(var["dir"])
    for s in cfg["scan"]:
        root = Path(subst(s["root"], venv))
        for g in s["globs"]:
            for p in root.glob(g):
                if not p.is_file():
                    continue
                logical = f"{s['name']}/{p.relative_to(root).as_posix()}" if s.get("name") else p.relative_to(root).as_posix()
                if any(fnmatch.fnmatch(logical, x) for x in cfg.get("exclude", [])):
                    continue
                out[logical] = p
    for p in sorted((vdir / "gen").rglob("*")):
        if p.is_file():
            logical = "gen/" + p.relative_to(vdir / "gen").as_posix()
            if not any(fnmatch.fnmatch(logical, x) for x in cfg.get("exclude", [])):
                out[logical] = p
    return out


ID_KEYS = ("id", "lane", "port", "param", "name", "type", "part", "inst")


def json_constants(obj, path="", ids=()):
    """yield (key, name, value, context-tokens)"""
    if isinstance(obj, dict):
        here = tuple(str(obj[k]) for k in ID_KEYS if isinstance(obj.get(k), str))
        for k, v in obj.items():
            yield from json_constants(v, f"{path}.{k}" if path else str(k), ids + here)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            tag = str(i)
            if isinstance(v, dict):
                tag = next((str(v[k]) for k in ("id", "name", "lane", "port") if isinstance(v.get(k), str)), tag)
            yield from json_constants(v, f"{path}[{tag}]", ids)
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        keys = re.split(r"[.\[\]]+", path.strip(".[]"))
        name = keys[-1]
        if name.isdigit() and len(keys) > 1:
            name = keys[-2]
        yield path, name, obj, tuple(k for k in keys if k) + ids
    elif isinstance(obj, str) and re.fullmatch(r"-?\d+", obj):
        keys = re.split(r"[.\[\]]+", path.strip(".[]"))
        yield path, keys[-1], int(obj), tuple(k for k in keys if k) + ids


def text_constants(text):
    seen = defaultdict(int)
    for lineno, line in enumerate(text.splitlines(), 1):
        if len(line) > 4000:
            continue
        found = {}
        for rx in ASSIGN:
            for m in rx.finditer(line):
                found.setdefault(m.start(2), (m.group(1), m.group(2)))
        for pos in sorted(found):
            name, raw = found[pos]
            value = float(raw) if "." in raw else int(raw)
            n = seen[name]
            seen[name] += 1
            code = line.split("//")[0] if "//" in line else line
            tokens = tuple(re.findall(r"[A-Za-z_]\w*", line))
            yield f"{name}#{n}", name, value, tokens, lineno, code.strip()[:160]


def constants(path, logical, max_bytes):
    """-> {key: (name, value, tokens, where)} or None when the file is not parsed (image / binary / too big)"""
    low = logical.lower()
    if low.endswith(IMAGE_EXT) or low.endswith(tuple(e + ".gz" for e in IMAGE_EXT)):
        return None
    isj, ist = low.endswith(JSON_EXT), low.endswith(TEXT_EXT) or low.endswith(tuple(e + ".gz" for e in TEXT_EXT))
    if not (isj or ist):
        return None
    try:
        data = read_bytes(path)
        if len(data) > max_bytes:
            return None
        out = {}
        if isj:
            for key, name, value, tokens in json_constants(json.loads(data)):
                out[key] = (name, value, tokens, key)
        else:
            for key, name, value, tokens, lineno, code in text_constants(data.decode(errors="replace")):
                out[key] = (name, value, tokens, f"line {lineno}: {code}")
        return out
    except (OSError, ValueError, RecursionError):
        return None


class Model:
    """baseline lane facts the unchanged constants are tied to"""

    def __init__(self, cfg, env):
        plan = load_json(subst(cfg["plan"], env))
        self.lanes = lanes_of(plan)
        self.period = cfg.get("period", {}).get("base") or plan.get("die", {}).get("period_ps")
        stored = (plan.get("latency") or {}).get("lanes") or {}
        table = cfg.get("latency_table")
        if table:
            stored = load_json(subst(table, env))["lanes"]
        self.cycles = {l: (v["cycles"] if isinstance(v, dict) else v) for l, v in stored.items()}
        if cfg.get("class_from") == "src_type":                # lane ids carry no meaning (L0..Ln)
            ports = {p["id"]: p for p in plan["ports"]}
            types = {p["name"]: p["type"] for p in plan["partitions"]}
            label = {l: types.get(ports[v["ports"][0]]["src"]["part"], "io") for l, v in self.lanes.items()}
        else:
            label = {l: l for l in self.lanes}
        self.klass = {l: lane_class(label[l], cfg.get("class_subs", [])) for l in self.lanes}
        self.alias = {}
        for lid, ln in self.lanes.items():
            row = stored.get(lid) if isinstance(stored.get(lid), dict) else {}
            self.alias[lid] = lid
            self.alias[row.get("param") or ln.get("param") or "LAT_" + re.sub(r"[^A-Z0-9_]", "_", lid.upper())] = lid
            for pid in ln.get("ports", []):
                if isinstance(pid, str) and len(pid) > 3:
                    self.alias[pid] = lid
        self.sums = {}
        for s in cfg.get("sums", []):
            groups = defaultdict(int)
            for lid, c in self.cycles.items():
                m = re.fullmatch(s["lanes"], lid)
                if m:
                    groups[s["name"] + "".join(f":{g}" for g in m.groups() if g)] += c
            for k, v in groups.items():
                if v >= s.get("min", 16):
                    self.sums.setdefault(v, []).append(k)
        total = sum(self.cycles.values())
        if total:
            self.sums.setdefault(total, []).append("all_lanes_total")
        self.period_values = set()
        if self.period:
            T = float(self.period)
            self.period_values = {T, T / 1000.0, T / 2, T / 2000.0}
        self.extra_period = {float(v) for v in cfg.get("period_derived_values", [])}

    def lane_of(self, tokens, name):
        hits = []
        for t in (name,) + tuple(tokens):
            if len(t) < 3:
                continue                       # a two-letter lane id (L4) also names other things; LAT_L4 still matches
            lid = self.alias.get(t)
            if lid and lid not in hits:
                hits.append(lid)
        return hits


def classify(model, name, value, tokens, logical):
    """for a constant that did not change -> (tier, derived_from) or None"""
    is_int = float(value).is_integer()
    if PERIOD_NAME.search(name):
        if float(value) in model.period_values or float(value) in model.extra_period:
            return "PERIOD", f"period {model.period} ps"
        return None
    if not is_int or NOT_LAT.search(name):
        return None
    value = int(value)
    lanes = model.lane_of(tokens, name)
    latname = bool(LAT_NAME.search(name))
    if not latname and logical.endswith(JSON_EXT):
        # JSON: a number inside a latency / cycle table keeps that meaning ({"latency": {"rows": {"rank_merge": 361}}})
        latname = any(LAT_TABLE.fullmatch(t) for t in tokens[:-1]) and name not in ("stations", "faces", "boundary", "width", "period_ps")
    if len(lanes) == 1:
        lid = lanes[0]
        base = model.cycles.get(lid)
        keyed_table = name == lid or model.alias.get(name) == lid      # {"lanes": {"chE0_h": 8}} / LAT_CHE0_H = 8
        if name == "natural":
            return None                       # the pre-pad depth: a component of the lane's cycles, not a copy of them
        if name == "cycles" and len(tokens) > 1 and any(model.alias.get(t) == lid for t in tokens[:-1]) and "lanes" in tokens:
            keyed_table = True                                      # {"lanes": {lid: {"cycles": N}}}
        in_lat_table = keyed_table and (name != lid or any(LAT_NAME.search(t) or t == "lanes" for t in tokens if t != lid))
        strong = bool(STRONG_NAME.search(name)) or name == lid or model.alias.get(name) == lid
        if base is not None and (strong or in_lat_table):
            if value == base:
                return "LANE", f"lane {lid} ({model.klass.get(lid)})"
            if in_lat_table:
                return "STALE", f"lane {lid}: holds {value}, plan {base}"
    elif STRONG_NAME.search(name) and lanes:
        for lid in lanes:
            if model.cycles.get(lid) == value:
                return "LANE", f"lane {lid} (one of {len(lanes)} named)"
    if latname and value in model.sums:
        return "SUM", "sum " + ",".join(model.sums[value][:3])
    if latname and 0 < value < 10_000_000:
        return "NAMED", "UNKNOWN"
    return None


def owner_of(cfg, logical, path, var):
    for rule in cfg.get("owners", []):
        if fnmatch.fnmatch(logical, rule["glob"]):
            return rule["tool"]
    for ps in var["passes"]:
        if any(str(path) == o or str(path).startswith(o.rstrip("/") + "/") for o in ps["outputs"]):
            return ps["tool"]
    try:
        head = read_bytes(path)[:1500].decode(errors="replace")
    except OSError:
        return "UNKNOWN"
    m = GENBY.search(head)
    if m:
        return m.group(1).strip()
    return "UNKNOWN"


def not_run_rule(cfg, logical):
    return next((r for r in cfg.get("owners", []) if fnmatch.fnmatch(logical, r["glob"]) and r.get("not_run")), None)


def pass_of(var, path):
    for ps in var["passes"]:
        if any(str(path) == o or str(path).startswith(o.rstrip("/") + "/") for o in ps["outputs"]):
            return ps
    return None


def digest_of(path, var):
    """content hash with the variant's own scratch directory removed (generated file lists carry absolute paths)"""
    return hashlib.sha256(read_bytes(path).replace(var["dir"].encode(), b"<var>")).hexdigest()


def analyse(cfg, env, variants, specs):
    by = {v["name"]: v for v in variants}
    base = by["base"]
    model = Model(cfg, base["env"])
    barts = artifacts(cfg, base)
    max_bytes = cfg.get("max_file_bytes", 60_000_000)
    others = {n: artifacts(cfg, v) for n, v in by.items() if n != "base"}
    failed = {n: sorted(p["name"] for p in v["passes"] if p["rc"]) for n, v in by.items()}
    cache = {}

    def const(logical, p):
        key = str(Path(p).resolve())
        if key not in cache:
            cache[key] = constants(p, logical, max_bytes)
        return cache[key]

    rows, files, unparsed, seeds = [], {}, [], []
    # committed files a pass rewrote: compare the committed copy with the regeneration from the baseline plan
    src = source_env(cfg, base["env"])
    for logical, path in sorted(barts.items()):
        if pass_of(base, path) is None:
            continue
        committed = None
        for t in cfg["trees"]:
            d = base["env"][t["name"]].rstrip("/") + "/"
            if str(path).startswith(d):
                committed = Path(src[t["name"]]) / str(path)[len(d):]
        if committed is None or not committed.is_file():
            continue
        old, new = const(logical, committed) or {}, const(logical, path) or {}
        own = owner_of(cfg, logical, path, base)
        for key, (name, value, tokens, where) in old.items():
            if key in new and new[key][1] != value and (LAT_NAME.search(name) or PERIOD_NAME.search(name) or model.lane_of(tokens, name)
                                                        or any(LAT_TABLE.fullmatch(t) for t in tokens)):
                rows.append(dict(artifact=logical, constant=key, name=name, value=value, tier="STALE",
                                 derived_from=f"committed copy; baseline regeneration gives {new[key][1]}", changed="yes", owner=own,
                                 where=where[:200]))
    for logical, path in sorted(barts.items()):
        bc = const(logical, path)
        ps = pass_of(base, path)
        # which variants really produced this artifact
        have, diff_files = {}, []
        bh = digest_of(path, base)
        for n, arts in others.items():
            q = arts.get(logical)
            if ps is not None:
                vps = next((x for x in by[n]["passes"] if x["name"] == ps["name"]), None)
                if vps is None or vps["rc"] or q is None:
                    continue                                    # not produced: not measured by this variant
            if q is None:
                continue
            have[n] = q
            if digest_of(q, by[n]) != bh:
                diff_files.append(n)
        files[logical] = dict(changed_in=diff_files, produced_by=ps["name"] if ps else None, measured_in=sorted(have))
        seed = next((x for x in cfg.get("seeds", []) if fnmatch.fnmatch(logical, x["glob"])), None)
        if seed:                                                 # calendar / ROM image / env: reported as a whole file
            seeds.append(dict(artifact=logical, kind=seed["kind"], changed="yes" if diff_files else
                              ("NOT-RUN" if not_run_rule(cfg, logical) else "no"), owner=owner_of(cfg, logical, path, base)))
        if bc is None:
            if logical.lower().endswith(IMAGE_EXT + (".gz",)):
                unparsed.append(dict(artifact=logical, changed=bool(diff_files), owner=owner_of(cfg, logical, path, base)))
            continue
        for rule in cfg.get("tables", []) + cfg.get("watch", []):
            if not fnmatch.fnmatch(logical, rule["artifact"]):
                continue
            tier = "TABLE" if "prefix" in rule else "WATCH"
            for key, (name, value, tokens, where) in bc.items():
                if not (key.startswith(rule["prefix"]) if tier == "TABLE" else re.fullmatch(rule["names"], name)):
                    continue
                moved = any(key in c and c[key][1] != value for c in (const(logical, have[n]) or {} for n in diff_files))
                rows.append(dict(artifact=logical, constant=key, name=name, value=value, tier=tier,
                                 derived_from=rule.get("derived_from", "?"), changed="yes" if moved else
                                 ("NOT-RUN" if not_run_rule(cfg, logical) else "no"),
                                 owner=owner_of(cfg, logical, path, base), where=where[:200]))
        vc = {n: const(logical, have[n]) or {} for n in diff_files}   # identical copies cannot move a constant
        own = None
        for key, (name, value, tokens, where) in bc.items():
            moved = [n for n, c in vc.items() if n in diff_files and key in c and c[key][1] != value]
            if moved:
                if own is None:
                    own = owner_of(cfg, logical, path, base)
                if not (LAT_NAME.search(name) or PERIOD_NAME.search(name) or model.lane_of(tokens, name)):
                    continue                                    # geometry etc. that follows a plan edit: not a latency constant
                src = sorted(m[len("class:"):] for m in moved if m.startswith("class:")) or sorted(moved)
                rows.append(dict(artifact=logical, constant=key, name=name, value=value, tier="MOVED",
                                 derived_from=",".join(src[:6]), changed="yes", owner=own, where=where[:200]))
                continue
            got = classify(model, name, value, tokens, logical)
            if not got:
                continue
            tier, src = got
            if ps is not None:                       # the generator of this file ran: unchanged is its answer, to be checked
                if tier not in ("LANE", "SUM", "PERIOD"):
                    continue
                src = f"{tier}: {src}"
                tier = "REGEN"
            if tier == "PERIOD" or src.startswith("PERIOD:"):
                need = ["period"] if "period" in by else []
            elif tier == "LANE" or src.startswith("LANE:"):
                lid = src.split("lane ", 1)[1].split()[0].rstrip(":")
                need = [n for n in ("all", "class:" + model.klass.get(lid, "?")) if n in by]
            else:
                need = [n for n in by if n == "all" or n.startswith("class:")]
            measured = [n for n in need if ps is None or n in have]
            changed = "no" if need and measured else "NOT-MEASURED"
            if own is None:
                own = owner_of(cfg, logical, path, base)
            if changed == "no" and not_run_rule(cfg, logical):
                changed = "NOT-RUN"                              # its generator exists but this run did not execute it
            rows.append(dict(artifact=logical, constant=key, name=name, value=value, tier=tier, derived_from=src,
                             changed=changed, owner=own, where=where[:200]))
        # constants that only exist after the perturbation (new stations) are derived by construction; not consumers
    return dict(
        schema=SCHEMA, die=cfg["die"], period_ps=model.period, lanes=len(model.lanes),
        classes=sorted(set(model.klass.values())),
        variants=[dict(name=v["name"], passes=[{k: p[k] for k in ("name", "rc", "tool", "tail", "log")} for p in v["passes"]],
                       failed=failed[v["name"]]) for v in variants],
        artifacts_scanned=len(barts), artifacts_changed=sum(1 for f in files.values() if f["changed_in"]),
        images=unparsed, seeds=seeds, files=files, rows=rows, not_run=cfg.get("not_run", []))


ORDER = {"TABLE": 0, "WATCH": 1, "LANE": 2, "SUM": 3, "PERIOD": 4, "STALE": 5, "REGEN": 6, "NAMED": 7, "MOVED": 8}


def table(rep):
    """one line per (artifact, tier): artifact, constant(s), derived from, changed, owner"""
    groups = defaultdict(list)
    for r in rep["rows"]:
        groups[(ORDER[r["tier"]], r["tier"], r["artifact"], r["changed"], r["owner"])].append(r)
    out = ["tier\tartifact\tn\tconstants (first 4 name=value)\tderived_from\tchanged\towner"]
    for (_, tier, art, changed, owner), rs in sorted(groups.items()):
        names, seen, srcs = [], set(), []
        for r in rs:
            if r["name"] not in seen or tier in ("TABLE", "WATCH"):
                seen.add(r["name"])
                names.append(f"{r['name']}={r['value']}")
            if r["derived_from"] not in srcs:
                srcs.append(r["derived_from"])
        out.append("\t".join([tier, art, str(len(rs)), " ".join(names[:40 if tier in ("TABLE", "WATCH") else 4]), "; ".join(srcs[:3]) + (f" (+{len(srcs) - 3})" if len(srcs) > 3 else ""),
                              changed, owner]))
    for x in rep.get("seeds", []):
        out.append("\t".join(["FILE", x["artifact"], "-", x["kind"], "-", x["changed"], x["owner"]]))
    return "\n".join(out) + "\n"


def source_env(cfg, env):
    return dict(env, **{t["name"]: subst(t["src"], env) for t in cfg["trees"]})


def make_specs(cfg, env, only=None, delta=1):
    model = Model(cfg, source_env(cfg, env))
    classes = defaultdict(list)
    for lid, c in model.klass.items():
        classes[c].append(lid)
    specs = {"base": {}, "all": dict(lanes=sorted(model.lanes), delta=delta)}
    for c, ls in sorted(classes.items()):
        specs["class:" + c] = dict(lanes=sorted(ls), delta=delta)
    for e in cfg.get("extra_perturbations", []):
        specs[e["name"]] = dict(bump=e["paths"], delta=e.get("delta", delta))
    if cfg.get("period"):
        specs["period"] = dict(period=cfg["period"]["to"])
    if only:
        keep = {"base"} | set(only)
        specs = {k: v for k, v in specs.items() if k in keep}
    return specs


def check_source_pins(cfg, env):
    """Check the unperturbed inputs, including a bind directory supplied via --set."""
    if "plan_sha256" not in cfg and "bind_latency_sha256" not in cfg:
        return
    plan = Path(subst(cfg["plan"], source_env(cfg, env)))
    try:
        digest = hashlib.sha256(read_bytes(plan)).hexdigest()
        if digest != cfg.get("plan_sha256"):
            raise ShadowError(f"plan SHA256 mismatch: {plan}")
        if "bind_latency_sha256" in cfg:
            bound = Path(env["bind_dir"])
            source = load_json(bound / "provenance_bind.json")["provenance"]["plan_sha256"]
            if source != digest:
                raise ShadowError(f"bind plan SHA256 mismatch: {bound}")
            latency = hashlib.sha256((bound / "bind_latency.json").read_bytes()).hexdigest()
            if latency != cfg["bind_latency_sha256"]:
                raise ShadowError(f"bind latency SHA256 mismatch: {bound}")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise ShadowError(f"cannot verify shadow inputs: {exc}") from exc


def run(cfg, env, outdir, jobs=4, only=None, analyse_only=False, rerun=None):
    outdir = Path(outdir).resolve()
    outdir.mkdir(parents=True, exist_ok=True)
    cfg = prepare_trees(cfg, env, outdir)
    check_source_pins(cfg, env)
    specs = make_specs(cfg, env, only)
    state = outdir / "variants.json"
    pins = {k: cfg[k] for k in ("plan_sha256", "bind_latency_sha256") if k in cfg}
    prior = json.loads(state.read_text()) if analyse_only or (rerun and state.exists()) else []
    if pins and any(v.get("source_pins") != pins or v["env"].get("bind_dir") != env.get("bind_dir")
                    for v in prior):
        raise ShadowError("cached variants use different shadow inputs, rebuild in a fresh output directory")
    if analyse_only:
        variants = prior
        specs = {v["name"]: specs.get(v["name"], {}) for v in variants}
    else:
        kept = {v["name"]: v for v in prior}
        todo = {n: s for n, s in specs.items() if not rerun or n in rerun or n not in kept}
        before = {}
        for g in cfg.get("source_guard", []):
            before.update(fingerprint(subst(g["root"], env), g["globs"]))
        with cf.ThreadPoolExecutor(max_workers=max(1, jobs)) as ex:
            futs = {ex.submit(build_variant, cfg, env, n, s, outdir): n for n, s in todo.items()}
            done = dict(kept)
            for f in cf.as_completed(futs):
                v = f.result()
                if pins:
                    v["source_pins"] = pins
                done[v["name"]] = v
                print(f"variant {v['name']}: " + " ".join(f"{p['name']}={p['rc']}" for p in v["passes"]), flush=True)
        variants = [done[n] for n in specs if n in done]
        state.write_text(json.dumps(variants, indent=1))
        after = {}
        for g in cfg.get("source_guard", []):
            after.update(fingerprint(subst(g["root"], env), g["globs"]))
        if before != after:
            raise ShadowError("a pass modified the source tree: " + ", ".join(sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))[:8]))
    rep = analyse(cfg, env, variants, specs)
    (outdir / "shadow.json").write_text(json.dumps(rep, indent=1) + "\n")
    (outdir / "shadow.tsv").write_text(table(rep))
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--die", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--config", help="default: tools/autoloop/shadow/<die>.json")
    ap.add_argument("--set", action="append", default=[], metavar="name=value", help="override a config variable (paths)")
    ap.add_argument("--variants", help="comma list besides base (all, period, class:<c>)")
    ap.add_argument("-j", "--jobs", type=int, default=4)
    ap.add_argument("--analyse-only", action="store_true")
    ap.add_argument("--rerun", help="comma list: rebuild only these variants, keep the other variant trees in DIR")
    a = ap.parse_args(argv)
    path = Path(a.config) if a.config else HERE / "shadow" / f"{a.die.lower()}.json"
    cfg = json.loads(path.read_text())
    env = dict(repo=str(HERE.parents[1]), python=sys.executable)
    env.update(cfg.get("vars", {}))
    env.update(dict(s.split("=", 1) for s in a.set))
    env = {k: subst(v, env) for k, v in env.items()}
    try:
        rep = run(cfg, env, a.out, a.jobs, a.variants.split(",") if a.variants else None, a.analyse_only,
                  a.rerun.split(",") if a.rerun else None)
    except ShadowError as exc:
        print(f"shadow_compile ERROR: {exc}")
        return 2
    n = defaultdict(int)
    for r in rep["rows"]:
        n[(r["tier"], r["changed"])] += 1
    bad = sum(1 for v in rep["variants"] if v["failed"])
    print(f"shadow_compile {rep['die']}: {rep['artifacts_scanned']} artifacts, {rep['artifacts_changed']} changed; "
          + " ".join(f"{t}/{c}={k}" for (t, c), k in sorted(n.items())) + f"; variants with a failed pass {bad} -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
