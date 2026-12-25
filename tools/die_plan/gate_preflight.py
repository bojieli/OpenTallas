#!/usr/bin/env python3
"""gate_preflight (FLOW-RESUME 12-06, COORD): the seconds-long check a row gate runs BEFORE its fork.

Leaf row gates failed 6 times on tool / path causes after the fork was paid for: a cached failure replay, a frozen tool copy from a sparse
clone without tools/autopilot (gen_phys imports goal_table), KEYCLASH rows without overrides (found only after fork + apply), a row-meta file
that the gate container (bwrap, declared inputs only) could not see.  Every one of them is decidable from the command line in seconds:

  rt-full     the rt snapshot holds every tool dir the gate and its rows import from (tools/die_plan, tools/autopilot, tools/fleet,
              physical/common_flow) and the scripts the gate starts (rt_launch_tree.sh, ot-tree-fork); a frozen / sparse copy fails here
  inputs      base, as-built, every row file, every path a row's args / --env / an option names exists; with the cached declared action
              on, each is also inside a declared root (source, rt, gate dir, declared inputs) = visible inside the container
  row-meta    --row-meta / --prior-writes parse, the meta has one entry per --row; row_gate.main() copies both into the gate dir first
  imports     every module a script row (and the gate) imports at module level resolves under python3 -I in the rt tool dirs, followed
              through the rt modules it reaches (ft_band -> gen_phys -> goal_table)
  keyclash    the rows applied to the base plan in a scratch dir (also the working dir: nothing can be written to the source):
              a plan key written by two rows without `overrides` fails here, not after the fork.  A row that cannot be applied
              without the fork (it reads the launch tree by relative path) is reported WARN (the gate itself decides), never FAIL.

  composedrop the same dry apply, then the gate's own COMPOSEDROP rule on it (COORD 12-06: leaf RA200 was refused after a 31 min fork because the
              band row's retap dropped four added clock taps clk_t16..clk_t19 that no row declared): every plan path a row's step drops
              (taps, instances, any key) must be named by a row op, the script's drop list, the row meta's intended_drops or a derived
              tap rule.  Undeclared drop = FAIL in seconds.  The gate repeats the check after NORMALIZE; a drop NORMALIZE itself makes is
              only seen there.  OT_ROW_GATE_PREFLIGHT_DROPS=warn reports without failing.
  With an applied fork already in the gate dir (a resumed gate) the dry apply runs on the fork's base plan in its launch tree, so rows that
  need the tree are checked too.

run(...) -> {verdict PASS|FAIL, checks: [{check, verdict PASS|WARN|FAIL, detail}], seconds}.  FAIL = the gate would fail on a tool / path
cause; nothing here judges the design.  Stdlib only; row_gate hands in its own apply / keyclash functions."""
import ast
import json
import os
import re
import shutil
import sys
import tempfile
import time
from pathlib import Path

RT_DIRS = ("tools/die_plan", "tools/autopilot", "tools/fleet", "physical/common_flow")
RT_FILES = ("tools/autopilot/rt_launch_tree.sh", "tools/fleet/ot-tree-fork", "tools/fleet/ot_action.py", "tools/autopilot/goal_table.py",
            "tools/die_plan/row_gate.py", "tools/die_plan/row_normalize.py", "tools/die_plan/bind.py")
IMPORT_DIRS = ("tools/die_plan", "tools/autopilot", "tools/fleet", "tools/flow_canary", "tools")
GATE_MODULES = ("row_normalize", "row_gate_cow", "kv_pair_regen", "row_keyclash", "compose_drop_guard", "gen_phys", "goal_table", "publish_gate")
SCRATCH_PREFIX = "/srv/opentallas-scratch"
PATH_RE = re.compile(r"(?<![\w.-])/[\w.@+=/-]+")
STDLIB = set(getattr(sys, "stdlib_module_names", ())) | {"__future__"}


def _c(check, verdict, detail=""):
    return {"check": check, "verdict": verdict, "detail": str(detail)[:600]}


def rt_full(rt):
    rt = Path(rt)
    miss = [d for d in RT_DIRS if not (rt / d).is_dir()] + [f for f in RT_FILES if not (rt / f).is_file()]
    if miss:
        return _c("rt-full", "FAIL", f"{rt} is not a full rt snapshot (a frozen or sparse tool copy?): missing {', '.join(miss)}; "
                                    "pass --rt /srv/opentallas-scratch2/claude/rt/<sha> (ot-run --rt) instead of a copied tool dir")
    return _c("rt-full", "PASS", str(rt))


def top_imports(text):
    """[module] a Python text imports at module level, outside try blocks (an optional import is not a requirement)"""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return []
    out = []
    for node in tree.body:
        if isinstance(node, ast.Import):
            out += [a.name.split(".")[0] for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            out.append(node.module.split(".")[0])
    return out


def inserted_dirs(text, script):
    """dirs a script puts on sys.path itself, as far as its text says: its own dir, parents[N] / "a" / "b" forms and literal absolute paths"""
    here = Path(script).resolve().parent
    out = [here]
    for m in re.finditer(r"parents\[(\d+)\]((?:\s*/\s*[\"'][\w./-]+[\"'])*)", text):
        try:
            d = Path(script).resolve().parents[int(m.group(1))]
        except IndexError:
            continue
        for part in re.findall(r"[\"']([\w./-]+)[\"']", m.group(2)):
            d = d / part
        out.append(d)
    for m in re.finditer(r"[\"'](/[\w./@+-]+)[\"']", text):
        if os.path.isdir(m.group(1)):
            out.append(Path(m.group(1)))
    return out


def _find(mod, dirs):
    for d in dirs:
        for cand in (Path(d) / (mod + ".py"), Path(d) / mod / "__init__.py"):
            if cand.is_file():
                return cand
    return None


def imports_resolve(scripts, rt, extra_modules=GATE_MODULES, depth=4):
    """every module-level import of the scripts (and of the rt modules they reach) is stdlib, installed, or a file in the rt tool dirs"""
    import importlib.util
    rtd = [Path(rt) / d for d in IMPORT_DIRS]
    missing, seen = [], set()
    todo = [(Path(s), 0, inserted_dirs(Path(s).read_text(errors="replace"), s)) for s in scripts if os.path.isfile(s) and str(s).endswith(".py")]
    for m in extra_modules:
        f = _find(m, rtd)
        if f is None:
            missing.append(f"row_gate -> {m}")
        else:
            todo.append((f, 1, []))
    while todo:
        f, lvl, own = todo.pop()
        if f in seen:
            continue
        seen.add(f)
        try:
            mods = top_imports(f.read_text(errors="replace"))
        except OSError:
            continue
        for m in mods:
            if m in STDLIB:
                continue
            hit = _find(m, list(own) + [f.parent] + rtd)
            if hit is None:
                try:
                    if importlib.util.find_spec(m) is not None:      # an installed package (python3 -I still sees site-packages)
                        continue
                except (ImportError, ValueError):
                    pass
                missing.append(f"{f.name} -> {m}")
            elif lvl < depth and any(str(hit).startswith(str(d)) for d in rtd):
                todo.append((hit, lvl + 1, []))
    if missing:
        return _c("imports", "FAIL", f"unresolved under python3 -I with rt {rt}: " + "; ".join(sorted(set(missing))[:12])
                  + " (ModuleNotFoundError inside the gate; the rt snapshot must hold the module's tool dir)")
    return _c("imports", "PASS", f"{len(seen)} files followed")


def spec_paths(specs):
    out = []
    for s in specs:
        out.append(("row", s.get("path")))
        if s.get("base"):
            out.append(("row base", s["base"]))
        for p in PATH_RE.findall(s.get("args") or ""):
            if "{" not in p:
                out.append(("row arg", p))
    return out


def extra_map(a):
    """--extra-ro REL=ABS[:SHA256] -> {REL: ABS}: files that the gate reads at REL inside the tree but that are not in the sealed source"""
    return {str(kv).partition("=")[0]: str(kv).partition("=")[2].partition(":")[0] for kv in getattr(a, "extra_ro", None) or []}


def inputs_visible(src, base, asbuilt, specs, named, env_kv, roots=None, out=None, scratch=None, extra=None):
    """named = [(what, path)] option paths; env_kv = ['K=V']; roots = declared roots of the gate container (None = no container: existence only)"""
    paths = [("base plan", str(Path(src) / base)), ("as-built", str((extra or {}).get(asbuilt) or Path(src) / asbuilt))] + spec_paths(specs) + [(w, p) for w, p in named if p]
    for kv in env_kv or []:
        k, _, v = str(kv).partition("=")
        if v.startswith("/") and "/" in v[1:]:
            paths.append((f"--env {k}", v))
    miss, hidden = [], []
    rr = [os.path.realpath(r).rstrip("/") + "/" for r in (roots or []) if r]
    for what, p in paths:
        if not p:
            continue
        if what.startswith(("row arg", "--env")) and not os.path.exists(p):
            continue                                   # an output the row writes, or a value that is not a file: only the row can tell
        if not os.path.exists(p):
            miss.append(f"{what}: {p}")
        elif roots is not None and os.path.realpath(p).startswith(SCRATCH_PREFIX) and not any((os.path.realpath(p) + "/").startswith(r) for r in rr):
            hidden.append(f"{what}: {p}")              # the system (/usr, /etc ...) is visible in the container; lane data only when declared
    if miss:
        return _c("inputs", "FAIL", "missing: " + "; ".join(miss[:8]))
    if hidden:
        return _c("inputs", "FAIL", "not visible inside the gate container (declared inputs only): " + "; ".join(hidden[:8])
                  + "; put the file in the gate dir (--out) or under a declared input")
    return _c("inputs", "PASS", f"{len(paths)} paths")


def row_meta_ok(row_meta, prior_writes, n_rows, out=None):
    try:
        meta = json.loads(Path(row_meta).read_text()) if row_meta else None
    except (OSError, ValueError) as e:
        return _c("row-meta", "FAIL", f"--row-meta {row_meta} unreadable: {type(e).__name__}: {e}"), None, {}
    if meta is not None and (not isinstance(meta, list) or len(meta) != n_rows or not all(isinstance(m, dict) for m in meta)):
        return _c("row-meta", "FAIL", f"--row-meta {row_meta} must be a JSON list with one object per --row "
                                     f"({len(meta) if isinstance(meta, list) else type(meta).__name__} for {n_rows} rows)"), None, {}
    if meta is not None and any("group" not in m for m in meta):
        return _c("row-meta", "FAIL", f"--row-meta {row_meta}: every entry needs group, ids, overrides (an entry without `group` stops the "
                                     "KEYCLASH check with KeyError after the fork)"), None, {}
    try:
        prior = json.loads(Path(prior_writes).read_text()) if prior_writes and Path(prior_writes).is_file() else {}
    except (OSError, ValueError) as e:
        return _c("row-meta", "FAIL", f"--prior-writes {prior_writes} unreadable: {type(e).__name__}: {e}"), None, {}
    where = ""
    if row_meta and out and not os.path.realpath(row_meta).startswith(os.path.realpath(out).rstrip("/") + "/"):
        where = " (outside the gate dir: row_gate.main copies it in)"
    return _c("row-meta", "PASS", ("none" if meta is None else f"{len(meta)} entries") + where), meta, prior


def _s1_adv(code, detail, environ=None):
    """STAGE1-PROFILE: True = stage 1 and `code` is bookkeeping (one STAGE1-ADVISORY line printed); ImportError = the old FAIL"""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import stage_profile as SP
    except ImportError:
        return False
    return SP.advisory(code, detail, environ=environ)


def keyclash_dry(specs, meta, prior, plan_in, cwd, env, apply_rows, KC, row_id, overrides, drop_failed=False, tmp_root=None, drop_check=None,
                 environ=None):
    """apply the rows to the base plan in a scratch dir and run the gate's own KEYCLASH check, then (drop_check) its COMPOSEDROP rule.
    -> one check record, or [keyclash record, composedrop record]"""
    work = tempfile.mkdtemp(prefix="gate_preflight.", dir=tmp_root)
    try:
        wr, declared = [], []
        intend = {i: list(m.get("intended_drops") or []) for i, m in enumerate(meta or []) if isinstance(m, dict)}
        try:
            rc, recs = apply_rows(specs, plan_in, os.path.join(work, "plan.json"), work, cwd or work, env, drop_failed=drop_failed, writes_out=wr,
                                  declared_out=declared, intend=intend)
        except Exception as e:                           # noqa: BLE001 - a row that needs the fork is the gate's business
            return _c("keyclash", "WARN", f"rows not applied without the fork ({type(e).__name__}: {e}); the gate checks KEYCLASH after APPLY")
        if rc or len(wr) != len(specs):
            log = ""
            try:
                log = Path(work, "apply.log").read_text(errors="replace")[-4000:]
            except OSError:
                pass
            m = re.search(r"ModuleNotFoundError[^\n]*|ImportError[^\n]*", log)
            if m:
                return _c("keyclash", "FAIL", f"row apply cannot import its tools: {m.group(0)} ({os.path.basename(recs[-1]['path']) if recs else '?'})")
            return _c("keyclash", "WARN", f"rows not applied without the fork (rc {rc}: {str((recs[-1].get('conflicts') if recs else '') or '')[:200]} "
                                         f"{log.strip().splitlines()[-1][:200] if log.strip() else ''}); the gate checks KEYCLASH after APPLY")
        krows = []
        for i, (s, w) in enumerate(zip(specs, wr)):
            m = meta[i] if meta and i < len(meta) else dict(group=i, ids=[row_id, os.path.basename(s["path"])], overrides=sorted(set(overrides or [])))
            krows.append(dict(m, writes=w))
        clashes = KC.check(krows, prior or {})
        if clashes:
            return _c("keyclash", "WARN" if _s1_adv("KEYCLASH", KC.describe(clashes), environ) else "FAIL",
                      KC.describe(clashes) + " (declare `overrides` on the later row / in the row meta)")
        kc = _c("keyclash", "PASS", f"{len(specs)} rows, {sum(len(w) for w in wr)} plan keys written, 0 clashes")
        if drop_check is None:
            return kc
        try:
            named, unnamed = drop_check(work, len(specs), plan_in, os.path.join(work, "plan.json"), declared, intend)
        except Exception as e:                           # noqa: BLE001 - the gate's own check after NORMALIZE decides
            return [kc, _c("composedrop", "WARN", f"drop check not run on the dry plan ({type(e).__name__}: {str(e)[:200]}); the gate checks COMPOSEDROP after NORMALIZE")]
        if unnamed:
            per_row = "; ".join(f"row {i} {os.path.basename(r.get('path') or '?')}: {(r.get('drops') or {}).get('undeclared', [])[:4]}"
                                for i, r in enumerate(recs) if (r.get("drops") or {}).get("undeclared"))
            warn = ((os.environ if environ is None else environ).get("OT_ROW_GATE_PREFLIGHT_DROPS") == "warn"
                    or _s1_adv("COMPOSEDROP", f"{len(unnamed)} undeclared drop(s) after APPLY: {unnamed[:8]}", environ))
            return [kc, _c("composedrop", "WARN" if warn else "FAIL",
                           f"COMPOSEDROP {len(unnamed)} undeclared drop(s) after APPLY (no row op, script drop list or intended_drops names them): {unnamed[:8]}"
                           + (f" [{per_row}]" if per_row else "") + "; declare them (row meta intended_drops, or the script's drop list) - the gate "
                           "would refuse the same after the fork")]
        return [kc, _c("composedrop", "PASS", f"{len(named)} declared drop(s), 0 undeclared after APPLY (NORMALIZE drops are checked by the gate)")]
    finally:
        shutil.rmtree(work, ignore_errors=True)


DRY_S = 900        # the dry apply is bounded (OT_ROW_GATE_PREFLIGHT_DRY_S).  M 12-06 leaf RA200: vpreg row 11 s, ft_band --grow row 170 s, whole pre-flight 330 s at host load 293


def bounded(fn, seconds, what):
    """run fn() in a child process group and return its result, or a WARN record when it is not done after `seconds` (the group is killed).
    Heavy row scripts exist (leaf ft_band --grow: about 3 minutes), so the bound is minutes, not seconds."""
    import pickle
    import signal
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        try:
            os.setsid()
            os.close(r)
            try:
                res = fn()
            except BaseException as e:               # noqa: BLE001
                res = _c(what, "WARN", f"not checked ({type(e).__name__}: {str(e)[:200]}); the gate checks it after APPLY")
            with os.fdopen(w, "wb") as f:
                pickle.dump(res, f)
        finally:
            os._exit(0)
    os.close(w)
    import select
    buf, t_end = b"", time.time() + seconds
    with os.fdopen(r, "rb") as f:
        while True:
            left = t_end - time.time()
            if left <= 0:
                break
            if select.select([f], [], [], min(left, 5))[0]:
                chunk = os.read(f.fileno(), 1 << 16)
                if not chunk:
                    break
                buf += chunk
    done_ = False
    try:
        done_ = os.waitpid(pid, os.WNOHANG)[0] == pid
    except ChildProcessError:
        done_ = True
    if not done_:
        try:
            os.killpg(pid, signal.SIGKILL)
        except OSError:
            pass
        try:
            os.waitpid(pid, 0)
        except ChildProcessError:
            pass
    if buf:
        try:
            return pickle.loads(buf)
        except Exception:                            # noqa: BLE001
            pass
    return _c(what, "WARN", f"rows not dry-applied within {int(seconds)} s (heavy row scripts): KEYCLASH / COMPOSEDROP are not pre-checked; the gate "
                            "checks them after APPLY, and its fork is kept on NOT-READY (resume with the same --out)")


def run(a, specs, src, rt, env, apply_rows, KC, roots=None, lane="row", tmp_root=None, drop_check=None, plan_in=None, cwd=None):
    """a = the parsed row_gate args.  -> the preflight record"""
    t0 = time.time()
    out = str(Path(a.out).resolve())
    checks = [rt_full(rt)]
    named = [("--row-meta", getattr(a, "row_meta", None)), ("--prior-writes", getattr(a, "prior_writes", None) if getattr(a, "prior_writes", None)
                                                              and os.path.exists(a.prior_writes) else None),
             ("--tap-manifest", str(a.tap_manifest) if getattr(a, "tap_manifest", None) else None),
             ("--native-reset-receipt", getattr(a, "native_reset_receipt", None)), ("--die-ctree", getattr(a, "die_ctree", None)),
             ("--g0-baseline", (getattr(a, "g0_baseline", None) or "").rpartition(":")[0] or None)]
    checks.append(inputs_visible(src, a.base, a.asbuilt, specs, named, getattr(a, "env", None), roots, out, extra=extra_map(a)))
    mc, meta, prior = row_meta_ok(getattr(a, "row_meta", None), getattr(a, "prior_writes", None), len(specs), out)
    checks.append(mc)
    if checks[0]["verdict"] == "PASS":
        checks.append(imports_resolve([s["path"] for s in specs if s.get("kind") == "script"], rt))
    if all(c["verdict"] != "FAIL" for c in checks):
        penv = dict(env, OT_DIE_PLAN_TOOLS=str(Path(rt) / "tools/die_plan"), PYTHONDONTWRITEBYTECODE="1")
        dry_s = float(env.get("OT_ROW_GATE_PREFLIGHT_DRY_S") or DRY_S)
        got = bounded(lambda: keyclash_dry(specs, meta, prior, plan_in or str(Path(src) / a.base), cwd,
                                           penv if not cwd else dict(env, PYTHONDONTWRITEBYTECODE="1"), apply_rows, KC,
                                           getattr(a, "row_id", None) or lane, getattr(a, "overrides", None), getattr(a, "drop_failed_rows", False),
                                           tmp_root, drop_check), dry_s, "keyclash")
        checks += got if isinstance(got, list) else [got]
    bad = [c for c in checks if c["verdict"] == "FAIL"]
    return {"schema": "row-gate-preflight.v1", "verdict": "FAIL" if bad else "PASS", "checks": checks, "seconds": round(time.time() - t0, 2),
            "rt": str(rt), "src": str(src)}
