#!/usr/bin/env python3
"""ROW-GATE (COMPOSE-FAST 11-25, OWNER via COORD): the ONE canonical row gate for every die and lane.

Each lane wrote its own job script (fork, row, reprice, tap fix, R8 refresh, PRE twice, hand diff, elab, bind); scripts skipped
elab, missed a repair step, ran PRE four times (base, row, inside elab, inside bind) or ran on a host without the tree.  This is
the one script; lanes and integrators call it with the row and get ROW-READY json.

  row_gate.py gate --die DIE --src TREE --base PLAN --asbuilt AB --row SPEC [--row SPEC ...] --out DIR
                   [--types auto|all|T1,T2] [--cow] [--rerun-from STEP] [--rt RT] [--lane NAME] [--ledger DIR] [--env K=V ...] [--mem GB] [--keep-tree] [--local]

  TREE      the die tree the base plan lives in (a published / sealed tree; never written: the gate forks it)
  PLAN, AB  base plan and as-built, repository-relative in TREE (e.g. physical/die_plan/qwen_kvsys/plan_of_record/plan_X.json)
  SPEC      script:ROW.py[::ARGS]   a row script, run as python3 -I ROW.py ARGS (default ARGS "{in} {out} {report}") in the launch tree
            ops:OPS.json             plan_ops.v1 replace ops ({ops: [{op, path, old, value}]}; a path whose value is neither old nor
                                     value is a conflict)
            merge:ROWBASE:ROWPLAN    3-way merge of a finished row plan: its delta vs ROWBASE onto the running plan (a path the row
                                     changes whose running value is neither the row's base nor its value is a conflict)
            Several --row apply in the order given; the rows carry intent only, NORMALIZE derives the rest.

Steps (each timed in ROW-READY.seconds):
  1 FORK     ot-tree-fork TREE DIR/tree (private, nlink 1) + rt_launch_tree.sh DIR/tree RT DIR/launch (rt tools, fork data)
  2 APPLY    the rows on the base, in order -> DIR/tree/<plan dir>/plan_row_<lane>.json
  3 NORMALIZE row_normalize.py plan phase (reprice, bank legaliser, density tap names, retap)
  4 beside each other:
      PRE-DIFF  plan_gate_pre.py check --tier block --base PLAN (base findings in a launch tree of TREE, cached): only the checks
                that make a result wrong (gate_policy.py)
      REPORT    the report-only PRE classes in their own process: the verdict never waits for them; ROW-READY.json is written
                first and gets "advisories" added when they finish (GATE-SPEEDUP, OWNER 11-29)
      ELAB -> R8 -> BIND -> LAT
                bind.py elab (always; its in-bind PRE off, PRE-DIFF is the PRE) -> bind.py r8-prepass (the bind head: bus_groups.json)
                -> row_normalize.py tables (r8_refresh from it, ALWAYS before the bind; drift reported as fixed) -> bind.py bind --strict --all-gaps
                --types T (auto = types the rows + normalize changed, plus their neighbours and types sharing a changed core or module,
                gate_scope.py) -> LAT against probe_top for scoped geometry
                or the full die top when a row changes planned lane prices
  5 ROW-READY DIR/ROW-READY.json (and DIR copy into --ledger): verdict READY only when apply, normalize, PRE-DIFF (0 new),
            elab, R8 refresh, strict bind (0 errors) and latency (0 FAIL) all pass; row / base / plan / as-built / changed tables
            sha256, rt sha, src tree manifest, types, findings, per-step seconds.
  The fork and launch tree are deleted with ot-delete afterwards (--keep-tree keeps them); DIR keeps the plan, the changed
  R8 tables, the bind output and the logs.

--cow runs a terminal gate against an immutable sealed source in a private
kernel overlay. Explicit --types all enables the complete whole-die chain in
that overlay under an admitted parallel CPU and memory lease. The normal plan,
changed tables, binding reports and ROW-READY receipt remain. Materialized
publication requires the ordinary fork. OT_BIND_YOSYS must name an approved
namespace-local executable on the host.

RESUME (GATE-RESUME 12-08): run the SAME command with the same --out after any stop or failure; both forms continue from the last good
step (apply, normalize, g0, pre, elab, bind; OUT/ckpt, row_gate_resume.py).  A changed row, base plan, source tree, tool tree, env or
option runs that step and every step after it again; --mem / --bind-mem are not inputs.  --rerun-from STEP forces it; OT_ROW_GATE_RESUME=0
turns checkpoints off.  A READY gate removes OUT/ckpt.  The previous attempt's outputs are moved to OUT/prev.

The bind env is the die's (coord autopilot/kit_wave.json dies[DIE] die_gen_env + bind_env, read on the hub), overridden by --env.
Outside an ot-run job the command re-runs itself under `ot-run --die --mem GB --dir TREE` (the die slice); --local runs here.
Exit 0 READY, 1 NOT READY, 2 usage / input error."""
import argparse
import contextlib
import concurrent.futures as CF
import copy
import hashlib
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import time
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import row_normalize as RN  # noqa: E402
import row_gate_cow as COW  # noqa: E402
import kv_pair_regen as PR  # noqa: E402
import latency_policy as LP  # noqa: E402
import row_keyclash as KC  # noqa: E402
import compose_drop_guard as CDG  # noqa: E402
try:
    import stage_profile as SP  # noqa: E402  STAGE1-PROFILE: stage 1 = exported detailed routing only; bookkeeping classes are one advisory line
except ImportError:             # a clone without it keeps the old refusals
    SP = None
import gate_preflight as GPF  # noqa: E402
import row_gate_resume as RZ  # noqa: E402

SCHEMA = "row-ready.v1"
MISSING = object()
SCRATCH = "/srv/opentallas-scratch2/claude"
OT_DELETE = [os.path.expanduser("~/.local/bin/ot-delete"), "/usr/local/bin/ot-delete"]
OT_RUN = [os.path.expanduser("~/.local/bin/ot-run"), "/usr/local/bin/ot-run"]
HUB = os.environ.get("OT_ROW_GATE_HUB", "intel2")


def sha(p, n=None):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()[:n] if n else h.hexdigest()


def utc():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


# ------------------------------------------------------------------ row specs and apply
def parse_spec(spec):
    kind, _, rest = spec.partition(":")
    if kind == "script":
        path, _, args = rest.partition("::")
        return dict(kind="script", path=os.path.abspath(path), args=args or "{in} {out} {report}")
    if kind == "ops":
        return dict(kind="ops", path=os.path.abspath(rest))
    if kind == "merge":
        b, _, r = rest.partition(":")
        if not b or not r:
            raise ValueError(f"merge row needs ROWBASE:ROWPLAN: {spec}")
        return dict(kind="merge", base=os.path.abspath(b), path=os.path.abspath(r))
    raise ValueError(f"unknown row kind {kind!r} in {spec!r} (script:, ops:, merge:)")


def spec_record(s):
    rec = dict(s)
    rec["sha256"] = sha(s["path"]) if os.path.isfile(s["path"]) else None
    if s["kind"] == "merge":
        rec["base_sha256"] = sha(s["base"]) if os.path.isfile(s["base"]) else None
    return rec


def _J(o):
    return "\0MISSING" if o is MISSING else json.dumps(o, sort_keys=True)


def _lkey(lst):
    if not isinstance(lst, list) or not lst or not all(isinstance(e, dict) for e in lst):
        return None
    for k in ("name", "id", "key", "inst", "conn"):
        vals = [e.get(k) for e in lst]
        if all(isinstance(v, (str, int)) for v in vals) and len(set(vals)) == len(vals):
            return k
    return None


def merge3(cur, base, row, path="", conf=None, applied=None):
    """the row's delta (row vs base) onto cur; lists of dicts with a unique name/id/key/inst/conn merge per element, other lists
    are atomic; a changed path whose cur value is neither base nor row is a conflict (cur kept).  -> new cur"""
    conf = [] if conf is None else conf
    applied = [] if applied is None else applied
    if _J(row) == _J(base) or _J(cur) == _J(row):
        return cur
    if isinstance(cur, dict) and isinstance(base, dict) and isinstance(row, dict):
        out = dict(cur)
        for k in list(base) + [k for k in row if k not in base]:
            v = merge3(cur.get(k, MISSING), base.get(k, MISSING), row.get(k, MISSING), f"{path}/{k}", conf, applied)
            if v is MISSING:
                out.pop(k, None)
            else:
                out[k] = v
        return out
    if isinstance(cur, list) and isinstance(base, list) and isinstance(row, list):
        k = _lkey(base) or _lkey(row)
        if k and _lkey(cur) == k and _lkey(base) == k and _lkey(row) == k:
            cm, bm, rm = ({e[k]: e for e in x} for x in (cur, base, row))
            res = {}
            for n in cm:
                v = merge3(cm[n], bm.get(n, MISSING), rm.get(n, MISSING), f"{path}[{k}={n}]", conf, applied)
                if v is not MISSING:
                    res[n] = v
            for n in rm:
                if n not in cm and n not in bm:
                    res[n] = rm[n]
                    applied.append(f"{path}[{k}={n}] +add")
            order = [e[k] for e in row if e[k] in res] + [n for n in res if n not in rm]
            return [res[n] for n in order]
    if _J(cur) == _J(base):
        applied.append(path)
        return row
    conf.append(path)
    return cur


def _ptr(path):
    return [p.replace("~1", "/").replace("~0", "~") for p in path.strip("/").split("/")]


def apply_ops(raw, ops):
    """plan_ops.v1 replace ops -> (applied, conflicts)"""
    ap, conf = 0, []
    for o in ops:
        if o.get("op", "replace") != "replace":
            conf.append(f"{o.get('path')}: op {o.get('op')} not supported")
            continue
        parts = _ptr(o["path"])
        cur = raw
        try:
            for p in parts[:-1]:
                cur = cur[int(p)] if isinstance(cur, list) else cur[p]
            k = int(parts[-1]) if isinstance(cur, list) else parts[-1]
            now = cur[k]
        except (KeyError, IndexError, ValueError, TypeError):
            conf.append(f"{o['path']}: missing")
            continue
        if _J(now) == _J(o.get("old")):
            cur[k] = o["value"]
            ap += 1
        elif _J(now) == _J(o.get("value")):
            ap += 1
        else:
            conf.append(o["path"])
    return ap, conf


def apply_row(s, plan_in, plan_out, report, cwd, env, log):
    """-> dict(rc, applied, conflicts)"""
    if s["kind"] == "script":
        args = [a.format(**{"in": plan_in, "out": plan_out, "report": report}) for a in shlex.split(s["args"])]
        with open(log, "a") as lf:
            lf.write(f"== {utc()} script {s['path']} {' '.join(args)}\n")
            lf.flush()
            rc = subprocess.run([sys.executable, "-I", s["path"], *args], cwd=cwd, env=env, stdout=lf, stderr=subprocess.STDOUT).returncode
        ok = os.path.isfile(plan_out) and os.path.getsize(plan_out) > 0
        why = ["no plan written"]
        if not ok:    # name the exception of the row (its traceback is only in the apply log): class + file:line of the last frame
            try:
                tail = Path(log).read_text(errors="replace").splitlines()[-40:]
                exc = next((x for x in reversed(tail) if re.match(r"^\w+(\.\w+)*(Error|Exception|Exit)\b", x)), None)
                frame = next((x.strip() for x in reversed(tail) if x.lstrip().startswith("File ")), "")
                if exc:
                    why.append(f"{exc[:200]} @ {frame[:200]}")
            except OSError:
                pass
        return dict(rc=rc if ok else (rc or 2), applied=None, conflicts=[] if ok else why)
    raw = json.loads(Path(plan_in).read_text())
    if s["kind"] == "ops":
        ops = json.loads(Path(s["path"]).read_text())
        n, conf = apply_ops(raw, ops.get("ops") if isinstance(ops, dict) else ops)
    else:
        conf, applied = [], []
        raw = merge3(raw, json.loads(Path(s["base"]).read_text()), json.loads(Path(s["path"]).read_text()), "", conf, applied)
        n = len(applied)
    Path(plan_out).write_text(json.dumps(raw, indent=1, ensure_ascii=False) + "\n")
    return dict(rc=3 if conf else 0, applied=n, conflicts=conf[:50], n_conflicts=len(conf))


def script_declared(plan_out, report):
    """drop-list lines a script row declares: <out>.drop_list, compose_drop_list.txt beside <out> (rows_compose_drop_list.py) and the
    report's intended_drops.  The beside-file is renamed after reading so the next row never inherits it."""
    lines = []
    for fp in (plan_out + ".drop_list", os.path.join(os.path.dirname(plan_out), "compose_drop_list.txt")):
        try:
            lines += Path(fp).read_text().splitlines()
            if fp.endswith("compose_drop_list.txt"):
                os.replace(fp, plan_out + ".compose_drop_list.txt")
        except OSError:
            pass
    try:
        lines += [str(x) for x in (json.loads(Path(report).read_text()) or {}).get("intended_drops") or []]
    except (OSError, ValueError, AttributeError):
        pass
    return lines


def row_declared(s, before, after, plan_out, report, intend=()):
    """P-COMPOSE-DROP-FORM -> (declared paths, step paths): the drops this row's step made that the row declares.  An ops row (explicit
    replace values) and a merge row (merge3 removes only what the row deleted against its own base) declare every drop by construction;
    a script row declares through script_declared() files; the ledger row's intended_drops (intend) name drops of any kind of row."""
    step = CDG.step_drops(before, after)
    if not step:
        return [], []
    if s["kind"] in ("ops", "merge"):
        return step, step
    pats = CDG.load_drop_list_lines(list(intend) + script_declared(plan_out, report))
    return [p for p in step if CDG.intended("DROP", p, pats)], step


def row_tap_types(work, n):
    """types whose tap table a script row changed: the "tap_types" list of each row report (tap_density_ports)."""
    out = set()
    for i in range(n):
        try:
            out |= {str(x) for x in json.loads((Path(work) / f"row_{i}_report.json").read_text()).get("tap_types") or []}
        except (OSError, ValueError, AttributeError):
            pass
    return sorted(out)


def row_normalize_drops(work, n):
    """drop-list lines a script row names for what NORMALIZE does to its own output afterwards (report "normalize_drops": e.g. the
    added taps of a widened density type renumber with the tap base, so the old names are gone from the final plan)"""
    out = []
    for i in range(n):
        try:
            out += [str(x) for x in json.loads((Path(work) / f"row_{i}_report.json").read_text()).get("normalize_drops") or []]
        except (OSError, ValueError, AttributeError):
            pass
    return out


def fork_sidecar(tree, asbuilt):
    """the as-built's clock_landing_table inside the fork TREE (the collector sources the strict bind reads), or None.  A table that
    resolves outside the fork is refused: it is the shared source tree."""
    ab = json.loads(Path(asbuilt).read_text())
    t = ab.get("clock_landing_table")
    if not isinstance(t, str) or not t:
        return None
    root = Path(tree).resolve()
    cands = [Path(t)] if os.path.isabs(t) else [root / t, Path(asbuilt).resolve().parent / t]
    for c in cands:
        if c.is_file():
            if not c.resolve().is_relative_to(root):
                raise ValueError(f"collector sidecar {c} is outside the fork {root}")
            return c.resolve()
    raise ValueError(f"collector sidecar {t} not found")


def resetchain_sidecar(launch, tree, asbuilt):
    """the landing sidecar the strict bind of this gate will read (as-built clock_landing_table, resolved in the LAUNCH tree where the
    bind runs and where a row edits it, else in the fork tree); None when the as-built names none.  C-RESETCHAIN reads its
    collector bus_geometry (ring band faces)."""
    abp = next((p for p in (Path(launch) / asbuilt, Path(tree) / asbuilt) if p.is_file()), None)
    if abp is None:
        raise ValueError(f"as-built {asbuilt} not found in the launch or fork tree")
    t = json.loads(abp.read_text()).get("clock_landing_table")
    if not isinstance(t, str) or not t:
        return None
    for c in ([Path(t)] if os.path.isabs(t) else [Path(launch) / t, Path(tree) / t, abp.resolve().parent / t]):
        if c.is_file():
            return c
    raise ValueError(f"landing sidecar {t} not found")


def reattach_collectors(base, plan, types, tree, asbuilt, report):
    """C-TAPDERIVE-COLLSRC: a tap_derive renumbers the reset nodes, so collector_local_sources / collector_children (plan and as-built
    sidecar) still name the old ones and the strict bind fails "reset tap <node> absent".  collector_reattach, scoped to the derived
    types whose tree changed -> its exit code."""
    import collector_reattach

    argv = [str(base), str(plan), str(plan), str(report), "--types", ",".join(sorted(types)), "--only-changed"]
    sc = fork_sidecar(tree, asbuilt)
    if sc:
        argv += ["--sidecar", str(sc), str(sc)]
    return collector_reattach.main(argv) or 0


def derived_drop_lines(tap_types, row_types=()):
    """C-TAP-LOAD: what a tap change drops on its own, which no row op can name.  A tap_derive re-solves the taps of its types (stale
    clock.added_taps and per-port tap_offset rows keyed on the old names); any tap change re-solves the type's reset tree, so entries
    of its published collector_tree snapshot go too (the strict bind checks the new tree)."""
    out = []
    for tn in tap_types:
        out += [f"clock.tap_offset.per_port_ps.{tn}.* # tap_derive re-solved the taps",
                f"partition_types.{tn}.clock.added_taps* # tap_derive replaces stale added_taps",
                f"partition_types.{tn}.clock # tap_derive replaces stale added_taps"]
    for tn in sorted(set(tap_types) | set(row_types)):
        out.append(f"partition_types.{tn}.clock.landing_contract.collector_tree* # the reset tree is re-solved for the new taps")
    for tn in sorted(set(row_types) - set(tap_types)):
        out.append(f"clock.tap_offset.per_port_ps.{tn}.* # the taps of this type changed")
    return out


def apply_rows(specs, plan_in, plan_out, work, cwd, env, drop_failed=False, writes_out=None, declared_out=None, intend=None):
    """apply every row in order -> (rc, [per-row record]); rc != 0 at the first row that fails or conflicts, or, with drop_failed
    (rolling compose), that row is recorded dropped=True, the running plan stays as before it, and rc != 0 only when no row applied.
    writes_out (a list) gets one {plan path tuple: add|del|set} per spec, {} for a dropped one (P-ROW-SILENT-OVERWRITE, row_keyclash).
    declared_out (a list) gets the dotted paths every applied row declares it drops (row_declared; intend[i] = ledger drop-list lines)"""
    cur, recs = plan_in, []
    for i, s in enumerate(specs):
        nxt = str(Path(work) / f"apply_{i}.json")
        rpt = str(Path(work) / f"row_{i}_report.json")
        r = apply_row(s, cur, nxt, rpt, cwd, env, str(Path(work) / "apply.log"))
        recs.append(dict(spec_record(s), **r))
        if r["rc"]:
            if not drop_failed:
                return r["rc"], recs
            recs[-1]["dropped"] = True
            if writes_out is not None:
                writes_out.append({})
            continue
        if writes_out is not None or declared_out is not None:
            before, after = json.loads(Path(cur).read_text()), json.loads(Path(nxt).read_text())
            if writes_out is not None:
                writes_out.append(KC.writes(before, after))
            if declared_out is not None:
                dec, step = row_declared(s, before, after, nxt, rpt, (intend or {}).get(i) or ())
                declared_out += dec
                recs[-1]["drops"] = dict(step=len(step), declared=len(dec), undeclared=[p for p in step if p not in set(dec)][:20])
        cur = nxt
    if cur == plan_in:
        return (recs[-1]["rc"] if recs else 2), recs
    shutil.copyfile(cur, plan_out)
    return 0, recs


# ------------------------------------------------------------------ env, launch, cleanup
def die_env(die, extra=()):
    """the die's bind env (hub kit_wave.json dies[die]: die_gen_env + bind_env, OT_* str values) + --env K=V -> (env, how)"""
    env, how = {}, "none"
    txt = None
    local = Path.home() / "coord" / "autopilot" / "kit_wave.json"
    pinned = os.environ.get("OT_ROW_GATE_KW_JSON")     # TOOL-CAS: a declared snapshot of the hub config (a file input, no ssh inside the gate)
    try:
        if pinned:
            txt, how = Path(pinned).read_text(), pinned
        else:
            txt, how = local.read_text(), str(local)
    except OSError:
        if pinned:
            raise ValueError(f"OT_ROW_GATE_KW_JSON {pinned} unreadable")
        try:
            r = subprocess.run(["timeout", "40", "ssh", "-o", "ConnectTimeout=20", "-n", "-o", "ControlPath=none", "-o", "BatchMode=yes", HUB,
                                "cat ~/coord/autopilot/kit_wave.json"], capture_output=True, text=True, timeout=60)
            if r.returncode == 0:
                txt, how = r.stdout, f"{HUB}:~/coord/autopilot/kit_wave.json"
        except (OSError, subprocess.SubprocessError):
            pass
    if txt:
        try:
            d = (json.loads(txt).get("dies") or {}).get(die) or {}
            for blk in ("die_gen_env", "bind_env"):
                for k, v in (d.get(blk) or {}).items():
                    if str(k).startswith("OT_") and isinstance(v, (str, int, float)) and not isinstance(v, bool):
                        env[str(k)] = str(v)
        except ValueError:
            how = "unreadable"
    for kv in extra:
        k, _, v = kv.partition("=")
        env[k] = v
    return env, how


def _tool(cands):
    for c in cands:
        if os.access(c, os.X_OK):
            return c
    return os.path.basename(cands[0])


def ot_delete(path, log):
    """through ot-delete.  OWN-FORK 12-25: a fork's own .fork.json holds it against every delete; for a fork this gate folder made, the run id beside it names the release"""
    if not os.path.lexists(path):
        return 0
    run = fork_run(Path(path).parent) if os.path.isfile(os.path.join(path, ".fork.json")) else ""
    with open(log, "a") as lf:
        return subprocess.run([_tool(OT_DELETE)] + (["--own-fork", str(path), run] if run else []) + [str(path)], stdout=lf, stderr=subprocess.STDOUT,
                              env=dict(os.environ, OT_DELETE_CALLER="row-gate")).returncode


FORK_STATE = "GATE-FORK.json"


def fork_run(out):
    """the run id of the fork in OUT/tree, written when this gate folder made it ('' = a fork of an earlier runtime: ot-delete keeps it)"""
    try:
        return str(json.loads((Path(out) / FORK_STATE).read_text()).get("run") or "")
    except (OSError, ValueError, AttributeError):
        return ""


def fork_key(src, manifest, base_sha, asbuilt_sha, row_shas):
    """identity of a fork WITH its rows applied: the same source tree content, base plan, as-built and rows -> (key, data key without the rows)"""
    data = hashlib.sha256(json.dumps([os.path.realpath(src), manifest, base_sha, asbuilt_sha]).encode()).hexdigest()[:16]
    return hashlib.sha256(json.dumps([data, list(row_shas)]).encode()).hexdigest()[:16], data


def fork_reuse(out, key, data_key, reuse_rows_changed=False):
    """FLOW-RESUME 12-06 (COORD: "a gate that fails after rows applied resumes at the failed step, re-using the applied fork, instead of re-forking"):
    may the fork left in OUT/tree by an earlier run of this gate be used again?  -> (use, why).  Same key = the same rows on the same data: every
    step re-derives its files from them.  Same data with other rows only on --reuse-fork.  No state file = a fork from before this rule (used, as
    before, and named unverified)."""
    try:
        st = json.loads((Path(out) / FORK_STATE).read_text())
    except (OSError, ValueError):
        return True, "unverified (no " + FORK_STATE + ": fork from an earlier runtime)"
    if st.get("key") == key:
        return True, f"same source, base, as-built and rows (key {key}); last run stopped at {st.get('failed_step') or st.get('step') or '?'}"
    if st.get("data_key") == data_key and reuse_rows_changed:
        return True, f"same source, base and as-built; rows changed and --reuse-fork given (data key {data_key})"
    return False, ("rows changed since the fork was used (pass --reuse-fork to keep it)" if st.get("data_key") == data_key
                   else "source tree, base plan or as-built changed")


def fork_state_write(out, key, data_key, step, failed_step=None, why=None, run=None):
    run = run or fork_run(out)                            # kept for the life of the fork; a new fork brings its own
    try:
        (Path(out) / FORK_STATE).write_text(json.dumps(dict(key=key, data_key=data_key, step=step, failed_step=failed_step, why=why, t=utc(), run=run), indent=1) + "\n")
    except OSError:
        pass


def adopt_fork(resume_dir, out, key, data_key, reuse_rows_changed, log=print):
    """--resume-fork DIR: move the kept fork of an earlier gate dir into this one (a rename on the same file system; nothing is copied)"""
    rd, out = Path(resume_dir).resolve(), Path(out)
    if (out / "tree").exists() or not (rd / "tree").is_dir():
        return False
    use, why = fork_reuse(rd, key, data_key, reuse_rows_changed)
    if not use or why.startswith("unverified"):
        log(f"row_gate: --resume-fork {rd}: fork not adopted: {why}")
        return False
    try:
        os.rename(rd / "tree", out / "tree")
        shutil.copyfile(rd / FORK_STATE, out / FORK_STATE)
        if (rd / RZ.CKPT / RZ.INDEX).is_file():
            (out / RZ.CKPT).mkdir(exist_ok=True)
            os.replace(rd / RZ.CKPT / RZ.INDEX, out / RZ.CKPT / RZ.INDEX)
    except OSError as e:
        log(f"row_gate: --resume-fork {rd}: fork not adopted: {e}")
        return False
    log(f"row_gate: RESUME fork adopted from {rd} ({why})")
    return True


def rt_dir(rt=None):
    for c in ([rt] if rt else []) + [os.environ.get("OT_RT_CURRENT"), f"{SCRATCH}/rt/current", str(HERE.parents[1])]:
        if c and (Path(c) / "tools" / "die_plan").is_dir():
            return os.path.realpath(c)
    raise SystemExit("row_gate: no rt snapshot (--rt)")


def launch_tree(src, rt, dst, log):
    with open(log, "a") as lf:
        return subprocess.run(["bash", str(Path(rt) / "tools/autopilot/rt_launch_tree.sh"), str(src), str(rt), str(dst)],
                              stdout=lf, stderr=subprocess.STDOUT).returncode


def base_launch(src, rt, log):
    """a shared launch tree of the (unchanged) source tree for the PRE-DIFF base run: one per (src, rt), reused by every gate"""
    key = hashlib.sha256(f"{os.path.realpath(src)}\0{os.path.realpath(rt)}".encode()).hexdigest()[:16]
    d = Path(os.environ.get("OT_PRE_BASE_CACHE") or f"{SCRATCH}/.cache/pre-base") / "launch" / key
    d.parent.mkdir(parents=True, exist_ok=True)
    return d if launch_tree(src, rt, d, log) == 0 else None


def run_logged(cmd, cwd, env, log):
    t0 = time.time()
    with open(log, "w") as lf:
        lf.write(f"# {utc()} cwd={cwd}\n# {' '.join(map(shlex.quote, cmd))}\n")
        lf.flush()
        rc = subprocess.run(cmd, cwd=cwd, env=env, stdout=lf, stderr=subprocess.STDOUT).returncode
    return rc, round(time.time() - t0, 1)


def bind_summary(bind_dir):
    try:
        r = json.loads((Path(bind_dir) / "bind_report.json").read_text())
    except (OSError, ValueError):
        return dict(report=False, errors=None, classes={})
    e = r.get("errors") or []
    cl = {}
    for x in e:
        k = str(x).split()[0] if str(x).split() else "?"
        cl[k] = cl.get(k, 0) + 1
    return dict(report=True, errors=len(e), classes=cl, first=[str(x)[:240] for x in e[:12]],
                advisories=[str(x)[:240] for x in (r.get("advisories") or [])[:12]], n_advisories=r.get("n_advisories", len(r.get("advisories") or [])),
                advisory_by_class=r.get("advisory_by_class") or {})


def r8_only(rep):
    """a strict bind that failed on R8 staleness only (R8_STALE / R8_STALE_TOTAL rows)"""
    cl = rep.get("classes") or {}
    return bool(cl) and all(k.startswith("R8_STALE") for k in cl)


def touched_bound_types(raw, braw):
    used = {p.get("type") for p in raw.get("partitions") or []}
    return [t for t in RN.touched_types(raw, braw) if t in used]


def whole_cow_r8_pin(src, asbuilt, pre, pre_sha, extra):
    """Resolve the deliberate R8 policy from the source before applying any row (every fork path, P-ROLL-R8-PIN-DROP 11-28:
    an ordinary-fork roll gated on a pinned table without the pin re-derived it unpinned; QC D r001, 673 su_l sinks late)."""
    from pin_r8_v2 import PIN_MARK

    table, _ = RN.r8_tables(src, asbuilt)
    reference = json.loads(table.read_text()) if table is not None else {}
    if not isinstance(reference, dict):
        raise ValueError(f"invalid sealed main R8 table: {table}")
    note = str(reference.get("note", ""))
    if PIN_MARK not in note:
        if pre is not None:
            raise ValueError("pinned R8 inputs require a deliberate pin in the sealed main R8 table")
        return {}
    if pre is None:
        raise ValueError(f"P-ROLL-R8-PIN-DROP: source main R8 table {table} has a deliberate pin ({PIN_MARK}); "
                         "--r8-pin-pre, --r8-pin-pre-sha256 and --r8-pin-extra are required (refused: a re-derive would drop the pin)")
    if f"{PIN_MARK} extra={extra}:" not in note:
        raise ValueError("--r8-pin-extra disagrees with the sealed main R8 table")
    pin = (src / pre).resolve()
    if pre.is_absolute() or not pin.is_relative_to(src) or not pin.is_file():
        raise ValueError(f"--r8-pin-pre must name a file inside the sealed source: {pre}")
    if sha(pin) != pre_sha:
        raise ValueError(f"--r8-pin-pre-sha256 disagrees with the sealed source file: {pre}")
    return dict(pin_pre=pin, pin_extra=extra)


# ------------------------------------------------------------------ in-process knobs
# TOOL-DEFAULTS 11-29 (KV integrator: OT_WIREPIPE=0 given as --env never reached the in-process normalize, which restaged 20 types):
# NORMALIZE and the other in-process steps read os.environ, while --env / the die bind env only went to the subprocess env.
SWITCH_KNOBS = ("OT_WIREPIPE", "OT_REGDUP", "OT_TAP_ASSIGN", "OT_GPL_TD")     # the die bind env's tool switches apply in-process too


@contextlib.contextmanager
def in_process_env(kvs):
    """os.environ with the --env K=V overrides for the duration of a gate; restored after"""
    saved = dict(os.environ)
    try:
        os.environ.update(light_env(kvs, environ={}))
        yield
    finally:
        os.environ.clear()
        os.environ.update(saved)


def apply_switch_knobs(env):
    """the tool switches of the resolved bind env (die env, then --env on top) -> os.environ, as the subprocesses see them"""
    os.environ.update({k: str(v) for k, v in env.items() if k.startswith(SWITCH_KNOBS)})


def auto_scope(braw, raw):
    """--types auto (GATE-SPEEDUP, OWNER 11-29): the changed types plus their neighbours and the types sharing a changed core / module
    (gate_scope.py, bound types only).  A change that cannot be bounded to types (a global key) does not grow this gate into a
    whole-die bind (its memory lease is for a scoped one): the changed types and their neighbours are bound, the record says
    `unbounded` with the reasons, and the composed form's whole-die strict bind / publish gate (which check every type for such a
    change) judge the rest.  -> (types, scope record)"""
    import gate_scope as GS

    used = {p.get("type") for p in raw.get("partitions") or []}
    c = GS.closure(braw, raw)
    rec = dict(unbounded=c["all"], why=c.get("why"), n_types=c.get("n_types"))
    if not c["all"]:
        rec.update(touched=c["touched"], shared=c["shared"], neighbours=c["neighbours"])
        return [t for t in c["types"] if t in used], rec
    seed = set(touched_bound_types(raw, braw)) | set(c.get("touched") or [])
    near = {t for a in (GS.adjacency(braw), GS.adjacency(raw)) for x in seed for t in a.get(x, ())}
    rec["note"] = "unbounded change: changed types + neighbours bound here; run --types all for a whole-die row gate"
    return [t for t in sorted(seed | near) if t in used], rec


def report_pre_cmd(L, prel, asbuilt, out_json):
    """the report-only PRE classes alone (every blocking class skipped)"""
    import gate_policy as GP
    import plan_gate_pre as G

    cmd = [sys.executable, "-I", "-B", "tools/die_plan/plan_gate_pre.py", "check", "--tree", str(L), "--plan", prel,
           "--tier", "report", "--asbuilt", asbuilt, "--json", str(out_json)]
    for c in G.CLASSES:
        if c not in GP.REPORT_ONLY:
            cmd += ["--skip", c]
    return cmd


def add_report(fa, out, ledger_file=None):
    """wait for the report-only run and add its result to ROW-READY.json (and the ledger copy); the verdict is not touched"""
    try:
        _rc, s = fa.result()
        rec = dict(n=len(json.loads((out / "pre_advisory.json").read_text()).get("advisories") or []), json=str(out / "pre_advisory.json"))
    except Exception as e:  # noqa: BLE001 - report only
        s, rec = None, dict(n=None, error=str(e)[:200], log=str(out / "logs/pre_advisory.log"))
    for q in [out / "ROW-READY.json"] + ([Path(ledger_file)] if ledger_file else []):
        try:
            j = json.loads(q.read_text())
            j["advisories"] = rec
            j.setdefault("seconds", {})["pre_advisory"] = s
            tmp = q.with_name(q.name + ".tmp")
            tmp.write_text(json.dumps(j, indent=1, default=str) + "\n")
            os.replace(tmp, q)
        except (OSError, ValueError):
            pass
    print(f"ROW-GATE REPORT-ONLY done: {rec.get('n')} advisory line(s) in {s} s")


def resume_inputs(a, specs, src, rt, out, bind_env, lane, R):
    """the inputs of every checkpointed step, as they are before the gate changes anything"""
    def one(v):
        return {"": v if isinstance(v, str) else json.dumps(v, default=str)}

    def files(v):
        return RZ.path_files(v, out) if v else one("-")

    rows, env_names = RZ.row_inputs(specs, src, rt, out)
    apply_in = dict(rows)
    apply_in.update(RZ.env_inputs(bind_env, a.env, env_names, os.environ, out))
    apply_in.update(RZ.tool_identity(rt, HERE))
    apply_in.update(
        gate=one([a.die, lane, bool(getattr(a, "cow", False)), a.plan_name, a.row_id, sorted(set(a.overrides)), a.drop_failed_rows]),
        source=one([str(src), RZ.tree_identity(src)]), base=one([a.base, R["base"]["sha256"]]), asbuilt=one([a.asbuilt, R["asbuilt"]["sha256"]]),
        row_meta=files(a.row_meta), prior_writes=files(a.prior_writes))
    ex = {e["rel"]: Path(e["path"]) for e in COW.parse_extra(getattr(a, "extra_ro", None), src)}
    apply_in["extra_ro"] = one([[e, str(p), sha(p)] for e, p in sorted(ex.items())])   # a changed extra file re-runs the steps
    for rel in (a.base, a.asbuilt):
        for q in RZ.json_paths(ex.get(rel, src / rel)):
            if not q.startswith((str(src) + os.sep, str(out) + os.sep, rt + os.sep)):
                apply_in[f"plan.names.{q}"] = RZ.path_files(q, out)
    receipt, ctree = getattr(a, "native_reset_receipt", None), getattr(a, "die_ctree", None)
    base_spec = getattr(a, "g0_baseline", None)
    man = getattr(a, "tap_manifest", None)
    return dict(
        apply=apply_in,
        normalize=dict(tap_manifest=files(man), tap_manifest_siblings=files(Path(man).resolve().parent if man else None),
                       skip=one(sorted(a.skip_normalize)), solved=one(getattr(a, "kv_solved_landings", None))),
        g0=dict(baseline=one(base_spec), baseline_file=files((base_spec or "").rpartition(":")[0]), receipt=files(receipt), ctree=files(ctree)),
        pre=dict(pre=one("block")),
        elab=dict(types=one(a.types), no_r8=one(a.no_r8), r8_pin=one([a.r8_pin_pre, a.r8_pin_pre_sha256, a.r8_pin_extra])),
        bind=dict(no_pair_regen=one(a.no_pair_regen), latency_last=one(bool(getattr(a, "latency_last", False))),
                  pair_root=files(a.pair_compiler_root), pair_t=one(a.pair_allow_t_change)))


# ------------------------------------------------------------------ the gate
def gate(a):
    t_all = time.time()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    if not getattr(a, "cow", False):
        RZ.rotate_outputs(out)                           # (--cow: row_gate_cow does it before the overlay)
    (out / "logs").mkdir(exist_ok=True)
    work = out / "work"
    work.mkdir(exist_ok=True)
    log = str(out / "logs" / "gate.log")
    rt = rt_dir(a.rt)
    src = Path(a.src).resolve()
    lane = a.lane or os.environ.get("OT_LANE") or "row"
    os.environ["OT_LANE"] = lane                          # the fork's .fork.json lane: in-process tree writers (R8 refresh) must match it
    specs = [parse_spec(s) for s in a.row]
    sec, R = {}, dict(schema=SCHEMA, lane=lane, die=a.die, host=socket.gethostname(), started=utc(), out=str(out),
                      cmd=" ".join(map(shlex.quote, sys.argv)), rt=dict(path=rt, sha=os.path.basename(rt)),
                      src_tree=dict(path=str(src)), base=dict(path=a.base), asbuilt=dict(path=a.asbuilt))
    verdict, why = "READY", []

    def done(v, reason=None):
        nonlocal verdict
        if reason:
            why.append(reason)
        if v != "READY":
            verdict = "NOT-READY"

    def finish():
        R.update(verdict=verdict, why=why, seconds=dict(sec, total=round(time.time() - t_all, 1)), finished=utc())
        p = out / "ROW-READY.json"
        p.write_text(json.dumps(R, indent=1, default=str) + "\n")
        if a.ledger:
            ledger = os.environ[COW.LEDGER] if getattr(a, "cow", False) and COW.mounted(out) else a.ledger
            Path(ledger).mkdir(parents=True, exist_ok=True)
            key = hashlib.sha256("".join(r.get("sha256") or "" for r in R.get("rows", [])).encode()).hexdigest()[:12]
            q = Path(ledger) / f"{lane}__{key}.json"
            q.write_text(p.read_text())
            R["ledger_file"] = str(q)
        print(f"ROW-GATE {verdict} lane={lane} die={a.die} plan={R.get('plan', {}).get('sha256', '-')[:12]} "
              f"seconds={R['seconds']['total']} why={'; '.join(why) or '-'}{tapreach_tail(R)} -> {p}")
        return 0 if verdict == "READY" else 1

    # inputs
    try:
        extras = COW.parse_extra(getattr(a, "extra_ro", None), src)
    except (OSError, ValueError) as e:
        done("NOT", str(e))
        return finish()
    xin = {e["rel"]: Path(e["path"]) for e in extras}
    if extras:
        R["extra_ro"] = extras                            # path + sha256 of every file mounted read-only into the tree
    for rel in (a.base, a.asbuilt):
        if not (xin.get(rel) or src / rel).is_file():
            done("NOT", f"input missing: {xin.get(rel) or src / rel}")
            return finish()
    R["base"]["sha256"] = sha(src / a.base)
    R["asbuilt"]["sha256"] = sha(xin.get(a.asbuilt) or src / a.asbuilt)
    try:
        fj = json.loads((src / ".fork.json").read_text())
        R["src_tree"].update(manifest=fj.get("src_manifest_hash"), fork_of=fj.get("src"))
    except (OSError, ValueError):
        pass
    for s in specs:
        if not os.path.isfile(s["path"]):
            done("NOT", f"row missing: {s['path']}")
            return finish()
    # FLOW-RESUME 12-06: an option file this process cannot see (inside the gate container: an undeclared input) stops the gate HERE, before the fork
    for k in ("row_meta", "tap_manifest", "native_reset_receipt", "die_ctree"):
        v = getattr(a, k, None)
        if v and not os.path.exists(str(v)):
            done("NOT", f"PREFLIGHT input not visible to the gate (--{k.replace('_', '-')} {v}): no fork made; inside the gate container only the "
                        "source, the rt snapshot, the gate dir and declared inputs exist")
            return finish()
    fkey, fdata = fork_key(src, R["src_tree"].get("manifest"), R["base"]["sha256"], R["asbuilt"]["sha256"], [sha(s["path"]) for s in specs])
    r8_pin = {}
    if not a.no_r8:                                       # P-ROLL-R8-PIN-DROP: every path that re-derives R8 (ordinary fork, scoped or whole --cow)
        try:
            r8_pin = whole_cow_r8_pin(src, str(xin.get(a.asbuilt) or a.asbuilt), a.r8_pin_pre, a.r8_pin_pre_sha256, a.r8_pin_extra)
        except (OSError, ValueError) as e:
            done("NOT", str(e))
            return finish()
        if r8_pin:
            R["r8_pin"] = dict(pre=str(a.r8_pin_pre), sha256=a.r8_pin_pre_sha256, extra=a.r8_pin_extra)
    env, how = die_env(a.die, a.env)
    apply_switch_knobs(env)
    R["bind_env"] = dict(env, _source=how)
    base_env = dict(os.environ, **env, PYTHONDONTWRITEBYTECODE="1", OT_LANE=lane, TMPDIR=str(work))

    # 1 FORK
    t0 = time.time()
    tree, L = out / "tree", out / "launch"
    ck = RZ.Store(out, tree, on=RZ.enabled(), log=lambda m: print(m, flush=True))
    if getattr(a, "rerun_from", None):
        ck.drop(a.rerun_from)
    inputs = {s: {} for s in RZ.STEPS}
    if ck.on:
        try:
            inputs = resume_inputs(a, specs, src, rt, out, R["bind_env"], lane, R)
        except (OSError, ValueError) as e:
            ck.disable(f"inputs could not be hashed: {e}")
    src_id = inputs["apply"].get("source", {}).get("")
    seen = {}

    def mark_R():
        seen.clear()
        seen.update({k: json.dumps(v, sort_keys=True, default=str) for k, v in R.items()})

    def new_R():
        return {k: v for k, v in R.items() if json.dumps(v, sort_keys=True, default=str) != seen.get(k)}

    _finish_plain = finish

    def finish():
        R["resume"] = dict(checkpoints=ck.on, restored=list(ck.restored), rerun=dict(ck.rerun))
        rc_ = _finish_plain()
        if rc_ and ck.on:
            print(f"row_gate: run the same command again to resume; good steps: {', '.join(s for s in RZ.STEPS if s in ck.ok) or 'none'}", flush=True)
        return rc_
    if getattr(a, "cow", False):
        yosys = base_env.get("OT_BIND_YOSYS")
        if not yosys or not shutil.which(yosys, path=base_env.get("PATH")):
            done("NOT", "copy-on-write needs an explicit executable OT_BIND_YOSYS pin; "
                        "the Docker daemon cannot see this private tree")
            return finish()
        try:
            if not COW.mounted(out):
                raise ValueError("copy-on-write requires the private overlay")
            R["fork"] = COW.prepare(src, tree, rt, a.base, a.asbuilt, lane, RN.r8_tables, extras)
            R["src_tree"].update(manifest=R["fork"]["src_manifest_hash"])
        except (OSError, ValueError) as e:
            done("NOT", str(e))
            return finish()
    cow_mode = getattr(a, "cow", False)
    if not cow_mode and getattr(a, "resume_fork", None):
        adopt_fork(a.resume_fork, out, fkey, fdata, getattr(a, "reuse_fork", False))
    if not cow_mode and tree.is_dir():
        if ck.on and ck.read_index() is not None:        # GATE-RESUME: back to its fresh state, whatever step stopped last time
            use = ck.revert(src, src_id)
            fwhy = "reverted to its state right after the fork" if use else "source changed or the fork cannot be reverted"
        elif ck.read_index() is not None:                # checkpoints off: a half-changed fork is not reused
            use, fwhy = False, "checkpoints are off"
        else:
            use, fwhy = fork_reuse(out, fkey, fdata, getattr(a, "reuse_fork", False))
            if use:
                ck.disable("the kept fork has no record of its fresh state")
        if use:
            R["fork_reused"] = fwhy
            print(f"row_gate: RESUME fork reused, no new fork: {fwhy}", flush=True)
        else:
            print(f"row_gate: kept fork not reusable ({fwhy}): deleting it, forking again", flush=True)
            ot_delete(tree, log)
            if tree.exists():
                done("NOT", f"stale fork {tree} could not be deleted ({fwhy})")
                return finish()
    new_run = None
    if not tree.is_dir():
        new_run = uuid.uuid4().hex                       # in the fork's .fork.json and beside it: what ot-delete --own-fork compares
        with open(log, "a") as lf:
            rc = subprocess.run([sys.executable, "-I", str(Path(rt) / "tools/fleet/ot-tree-fork"), str(src), str(tree), "--jobs", "32"],
                                stdout=lf, stderr=subprocess.STDOUT, env=dict(base_env, OT_FORK_RUN=new_run)).returncode
        if rc:
            done("NOT", f"ot-tree-fork rc {rc}")
            return finish()
        if not cow_mode:
            ck.write_index(src_id)
    if ck.on and not cow_mode and L.is_dir() and not L.is_symlink():
        RZ.remove_own(L)                                 # recomposed: a changed rt would refuse the old stamp
    if launch_tree(tree, rt, L, log):
        done("NOT", "rt_launch_tree failed")
        return finish()
    LB = base_launch(src, rt, log)
    sec["fork"] = round(time.time() - t0, 1)
    if not cow_mode:
        fork_state_write(out, fkey, fdata, "fork", run=new_run)
        _finish0 = finish

        def finish():                                    # every later stop records the step it stopped at beside the fork it leaves
            if verdict != "READY":
                fork_state_write(out, fkey, fdata, "fork", failed_step=next((k for k in ("lat", "bind", "pre", "g0", "normalize", "apply") if k in sec), "apply"),
                                 why="; ".join(why)[:400])
                R["fork_kept_for_resume"] = str(tree)
            return _finish0()

    # 2 APPLY
    pdir = (tree / a.base).parent
    plan = pdir / (a.plan_name or f"plan_row_{re.sub(r'[^A-Za-z0-9_.-]', '_', lane)}.json")
    wr, declared = [], []
    try:                                                  # P-COMPOSE-DROP-FORM: ledger rows' intended_drops ride in the row meta
        intend = {i: list(m.get("intended_drops") or []) for i, m in enumerate(json.loads(Path(a.row_meta).read_text()) if a.row_meta else [])}
    except (OSError, ValueError, AttributeError):
        intend = {}
    st = ck.restore("apply", inputs["apply"])
    if st:
        R.update(st["R"]); sec.update(st["sec"]); declared = st["declared"]
    else:
        mark_R()
        mark = ck.begin()
        t0 = time.time()
        rc, recs = apply_rows(specs, str(tree / a.base), str(plan), str(work), str(L), dict(base_env, OT_DIE_PLAN_TOOLS=str(L / "tools/die_plan")),
                              drop_failed=a.drop_failed_rows, writes_out=wr, declared_out=declared, intend=intend)
        R["rows"] = recs
        R["row_id"], R["overrides"] = a.row_id or lane, sorted(set(a.overrides))
        sec["apply"] = round(time.time() - t0, 1)
        if rc:
            done("NOT", f"row apply rc {rc} ({recs[-1].get('kind')} {os.path.basename(recs[-1]['path'])}: {recs[-1].get('conflicts')[:3]})")
            return finish()

        # P-ROW-SILENT-OVERWRITE: a plan key written by two rows fails unless the later row names the earlier (`overrides`)
        try:
            meta = json.loads(Path(a.row_meta).read_text()) if a.row_meta else []
            prior = json.loads(Path(a.prior_writes).read_text()) if a.prior_writes and Path(a.prior_writes).is_file() else {}
        except (OSError, ValueError) as e:
            done("NOT", f"KEYCLASH row meta unreadable: {e}")
            return finish()
        krows = []
        for i, (s, w) in enumerate(zip(specs, wr)):
            m = meta[i] if i < len(meta) else dict(group=i, ids=[a.row_id or lane, os.path.basename(s["path"])], overrides=sorted(set(a.overrides)))
            krows.append(dict(m, writes=w))
        clashes = KC.check(krows, prior)
        (out / "ROW-WRITES.json").write_text(json.dumps(dict(
            rows=[dict(ids=r.get("ids"), writes=[KC.SEP.join(p) for p in r["writes"]]) for r in krows], clashes=clashes), indent=1) + "\n")
        R["keyclash"] = clashes
        if clashes and not (SP and SP.advisory("KEYCLASH", KC.describe(clashes))):
            done("NOT", KC.describe(clashes))
            return finish()
        if verdict == "READY" and not any(r.get("dropped") for r in recs):
            after = RZ.row_inputs(specs, src, rt, out)[0] if ck.on else None
            ck.save("apply", mark, dict(R=new_R(), sec=dict(apply=sec["apply"]), declared=declared), utc(), inputs_after=after)

    # 3 NORMALIZE (plan phase)
    braw0 = json.loads((tree / a.base).read_text())
    st = ck.restore("normalize", inputs["normalize"])
    if st:
        R.update(st["R"]); sec.update(st["sec"]); tap_types, reach_types = st["tap_types"], st["reach_types"]
        raw = json.loads(plan.read_text())
    else:
        mark_R()
        mark = ck.begin()
        t0 = time.time()
        raw = json.loads(plan.read_text())
        braw = RN.frame_base(braw0, raw, (tree / a.base).resolve())        # FRAME-SHIFT: tap / relay / drop comparisons in the frame the rows declared
        tap_manifest = getattr(a, "tap_manifest", None)
        tap_types = []
        reach_types = []
        try:
            if tap_manifest:
                import tap_derive

                tap_types, report = tap_derive.derive(raw, plan, tree, tap_manifest)
                (out / "tap_derive.json").write_text(json.dumps(report, indent=1) + "\n")
                R["tap_derive"] = {"types": tap_types, "report": str(out / "tap_derive.json")}
            import tap_reach_fix                  # C-TAP-REACH: plan flag tap_reach.enable, default off (derive is then a no-op)

            reach_types, reach_report = tap_reach_fix.derive(raw, plan, tree)
            if tap_reach_fix.enabled(raw):
                (out / "tap_reach.json").write_text(json.dumps(reach_report, indent=1) + "\n")
                R["tap_reach"] = {"types": reach_types, "report": str(out / "tap_reach.json")}
                block = tapreach_reverts(R, tap_reach_fix.reverted(reach_report))
                if block:
                    done("NOT", block)
            nrep = RN.normalize_plan(braw0, raw, str(L), (tree / a.base).resolve(), plan.resolve(), a.skip_normalize)
            row_types = [tn for tn in row_tap_types(work, len(specs)) if tn not in tap_types]
            if row_types:                            # ports a script row added: the same follow-up as a derive, minus the density check
                with RN.in_tree(L):
                    repick = RN.step_raw_repick(braw, raw, str(L), plan.resolve(), row_types)
                bad = {tn: v for tn, v in repick.items() if isinstance(v, dict)}
                if bad and not (SP and SP.advisory("RAW_REPICK", f"{len(bad)} type(s) keep their old landing relays: {json.dumps(bad)[:1500]}")):
                    raise ValueError(f"raw-branch repick failed: {json.dumps(bad)[:20000]}")
                if bad:
                    R.setdefault("stage1_advisories", {})["RAW_REPICK"] = bad
                import tap_offset_cover

                row_pattern = "^(?:" + "|".join(re.escape(tn) for tn in row_types) + ")$"
                import frame_shift as FS

                # CUTS form: the value is the base-frame -> declared-frame point map (a number for a uniform shift)
                shifts = {tn: (FS.point_fn(v) if FS.decl_cuts(v) else float(v[0])) for tn, v in (raw.get(FS.KEY) or {}).items()
                          if (list(v) != list((braw0.get(FS.KEY) or {}).get(tn, [0.0]))
                              if FS.decl_cuts(v) else float(v[0]) != float((braw0.get(FS.KEY) or {}).get(tn, [0.0])[0])) and tn in row_types}
                extra = {}
                if shifts:                           # FRAME-SHIFT: rows follow the tap by site, not by the re-solved name
                    with RN.in_tree(L):
                        rk, extra = tap_offset_cover.rekey(braw0, raw, plan.resolve(), (tree / a.base).resolve(), row_types, shifts)
                    R.setdefault("row_taps", {})["rekey"] = rk
                rebind = {}                          # TAPOFF-REBIND: rows added / kept for a tap name the base had at another site (WARN)
                with RN.in_tree(L):
                    cover = tap_offset_cover.fill(raw, plan.resolve(), types=row_pattern, extra_known=extra,
                                                  base=(braw0, (tree / a.base).resolve()), rebind_out=rebind)
                R["row_taps"] = dict(R.get("row_taps") or {}, types=row_types, raw_repick=repick, tap_offset_cover=cover,
                                     **({"tap_rebind": rebind} if rebind else {}))
            if tap_types:
                with RN.in_tree(L):                  # C-TAPDERIVE-RAWBRANCH-REPICK: last normalize step, derive-touched types only
                    repick = RN.step_raw_repick(braw, raw, str(L), plan.resolve(), tap_types)
                R["tap_derive"]["raw_repick"] = repick
                bad_repick = any(isinstance(v, dict) for v in repick.values())
                if not bad_repick:
                    RN.dump(raw, plan)                # reattach reads and rewrites the plan FILE
                    with RN.in_tree(L):
                        rc_ = reattach_collectors((tree / a.base).resolve(), plan.resolve(), tap_types, tree, tree / a.asbuilt,
                                                  out / "collector_reattach.json")
                    if rc_:
                        raise ValueError(f"collector_reattach rc {rc_} (see {out / 'collector_reattach.json'})")
                    raw.clear()                      # or the later dump of the in-memory plan undoes the reattach
                    raw.update(json.loads(plan.read_text()))
                    R["tap_derive"]["collector_reattach"] = str(out / "collector_reattach.json")
                bad = {tn: v for tn, v in repick.items() if isinstance(v, dict)}
                if bad and not (SP and SP.advisory("RAW_REPICK", f"{len(bad)} type(s) keep their old landing relays: {json.dumps(bad)[:1500]}")):
                    raise ValueError(f"raw-branch repick failed: {json.dumps(bad)[:20000]}")
                if bad:
                    R.setdefault("stage1_advisories", {})["RAW_REPICK"] = bad
                import tap_offset_cover

                density = tap_derive.density_results(raw, plan, tree, tap_types)
                for tn, result in density.items():
                    report[tn].update(result)
                (out / "tap_derive.json").write_text(json.dumps(report, indent=1) + "\n")
                excess = [tn for tn, result in density.items() if not result["within_limits"]]
                if excess:
                    raise ValueError(f"density tap load/span still exceeds the limit: {', '.join(excess)}")
                tap_pattern = "^(?:" + "|".join(re.escape(tn) for tn in tap_types) + ")$"
                with RN.in_tree(L):
                    covered = tap_offset_cover.fill(raw, plan.resolve(), types=tap_pattern)
                R["tap_derive"]["tap_offset_cover"] = covered
            if reach_types:
                import tap_offset_cover

                reach_pattern = "^(?:" + "|".join(re.escape(tn) for tn in reach_types) + ")$"
                with RN.in_tree(L):
                    R["tap_reach"]["tap_offset_cover"] = tap_offset_cover.fill(raw, plan.resolve(), types=reach_pattern)
            landing_types = getattr(a, "kv_solved_landings", None)
            if landing_types:
                import rows_kv_solved_landing as solved

                with RN.in_tree(L):
                    asbuilt = json.loads((tree / a.asbuilt).read_bytes())
                    side = json.loads((tree / asbuilt["clock_landing_table"]).read_bytes())
                    nrep["solved_landings"] = solved.derive_selected(
                        raw, plan.resolve(), side, landing_types, base=braw0
                    )
            if "resetchain" not in a.skip_normalize:
                # C-RESETCHAIN (KV-INTEG 12-05): LAST plan-phase step.  retap / raw repick / reach re-solve the reset tree and select
                # relays by geometry; the landing origin node and the landing_raw_branches D-chains are then rebuilt from the final tree
                # by the bind's own rules (reset_refresh.construct), so the strict bind does not find them (KV m1: 9 EMIT on kv3_hgi*).
                import reset_refresh as RR

                t1 = time.time()
                rc_types = set(RN.touched_types(raw, braw)) | set(tap_types) | set(reach_types)
                with RN.in_tree(L):
                    rcr = RR.construct(raw, resetchain_sidecar(L, tree, a.asbuilt), plan.resolve().parent, rc_types) if rc_types else {}
                nrep["steps"]["resetchain"] = rcr
                nrep["seconds"]["resetchain"] = round(time.time() - t1, 1)
                nrep["changed"]["resetchain"] = sum(1 for v in rcr.values() if v.get("chains") or v.get("finals"))
        except Exception as e:  # noqa: BLE001 - a normalize crash is a named NOT-READY, never a silent pass
            nrep = dict(error=f"{type(e).__name__}: {str(e)[:20000]}")
        (out / "normalize_plan.json").write_text(json.dumps(nrep, indent=1, default=str) + "\n")
        sec["normalize"] = round(time.time() - t0, 1)
        if nrep.get("error"):
            done("NOT", f"normalize crashed: {nrep['error']}")
            return finish()
        # P-COMPOSE-DROP-FORM (COORD 11-29): the declared drops are sealed INTO the plan (compose_drop_list, part of its sha and of the form);
        # PRE COMPOSEDROP then fails only on undeclared ones, and an undeclared drop stops the gate here, before a multi-hour bind
        # C-TAP-LOAD: a tap_derive re-solves the taps of its types, so their stale clock.added_taps and per-port tap_offset rows (keyed on the
        # old tap names) are dropped by the derive itself: it declares them, no row op can.
        derived_drops = derived_drop_lines(tap_types, row_tap_types(work, len(specs)))
        derived_drops += row_normalize_drops(work, len(specs))
        named, unnamed = CDG.seal(braw, raw, CDG.declared_pats(declared) + CDG.load_drop_list_lines([x for v in intend.values() for x in v] + derived_drops))
        R["compose_drops"] = dict(declared=len(named), undeclared=len(unnamed), first_undeclared=unnamed[:20])
        RN.dump(raw, plan)
        try:
            Path(str(plan) + ".drop_list").write_text("".join(ln + "\n" for ln in raw.get(CDG.SEALED_KEY) or [])
                                                       + "".join(f"#UNNAMED DROP {p}\n" for p in unnamed))
        except OSError:
            pass
        if unnamed and os.environ.get("OT_COMPOSE_DROP") != "warn" and not (SP and SP.advisory("COMPOSEDROP", f"{len(unnamed)} undeclared drop(s): {unnamed[:5]}")):
            done("NOT", f"COMPOSEDROP {len(unnamed)} undeclared drop(s) (no row op, script drop list or intended_drops names them): {unnamed[:5]}"
                        + ("" if getattr(a, "cow", False) else f"; the fork is kept: declare them (row meta intended_drops) and run again with the same --out "
                           f"(or --resume-fork {out}; --reuse-fork when a row file changes): the gate restarts at APPLY on it, no new fork"))
            return finish()
        nfail = {k: [tn for tn, x in v.items() if isinstance(x, dict) and (x.get("failed") or x.get("bank_failed"))]
                 for k, v in nrep["steps"].items() if isinstance(v, dict)}
        nfail = {k: v for k, v in nfail.items() if v}
        R["normalize"] = dict(changed=nrep["changed"], failed=nfail, seconds=nrep["seconds"], report=str(out / "normalize_plan.json"))
        if nfail:
            # S81-DSDV-DEAD 12-22: a type normalize could not legalise can never be READY; stop here (the fork is kept for resume), not after 97 minutes of G0
            done("NOT", f"normalize could not legalise {nfail}")
            return finish()
        if verdict == "READY":
            ck.save("normalize", mark, dict(R=new_R(), sec=dict(normalize=sec["normalize"]), tap_types=tap_types, reach_types=reach_types), utc())

    R["plan"] = dict(path=str(plan), rel=os.path.relpath(plan, tree), sha256=sha(plan))
    if a.types == "auto":
        types, R["scope"] = auto_scope(braw0, raw)
    elif a.types == "all":
        types = []
    else:
        types = sorted({t for t in a.types.split(",") if t} | set(tap_types) | set(reach_types) | set(row_tap_types(work, len(specs))))
    R["types"] = types or "all"
    if a.types == "auto" and not types:
        done("NOT", "the rows changed no bound partition type (nothing to bind; use --types)")
        return finish()
    bind_types = row_bind_scope(types, braw0, raw)
    cow_whole = getattr(a, "cow", False) and a.types == "all"
    if getattr(a, "cow", False) and not bind_types and not cow_whole:
        done("NOT", "repriced lane transport requires explicit --types all for a whole-die gate")
        return finish()
    prel = os.path.relpath(plan, tree)
    benv = dict(base_env, OT_PLAN_GATE_PRE="off")              # PRE-DIFF below is this gate's PRE
    lat_last = bool(getattr(a, "latency_last", False))
    if lat_last:                                          # LATENCY-LAST: the bind turns the single 'pair image stale' class into an advisory
        benv["OT_BIND_LATENCY_LAST"] = "1"
        R["latency_last"] = dict(enabled=True, env="OT_BIND_LATENCY_LAST=1", pair_regen="skipped (--latency-last)",
                                 advisory_only=["die LAT receipt (lane_asbuilt_latency, incl. unobserved lanes, INTERNAL_PIPE_UNACKED)",
                                                "PARAM_REGEN pair image stale for this bind"],
                                 note="OWNER 12-06: the latency calendar is done last; compile derives from the bound netlist at the end")

    st = ck.restore("g0", inputs["g0"])
    if st:
        R.update(st["R"]); sec.update(st["sec"])
    else:
        mark_R()
        mark = ck.begin()
        # 3a WIDEN-CHECK: every stale derived row at once; the sidecar collector rows follow the plan
        R["widen_check"], wwhy = widen_stage(braw0, plan, tree, tree / a.asbuilt, out, base_path=(tree / a.base).resolve(), launch=L)
        if R["widen_check"].get("reattach") or (R["widen_check"].get("sidecar_synced") or {}).get("rows"):
            R["plan"]["sha256"] = sha(plan)              # the repair rewrote collector rows of the plan file
        sec["widen_check"] = R["widen_check"].get("seconds")
        if wwhy:
            done("NOT", wwhy)
            return finish()

        # 3b G0 on the composed plan, before the long bind / LAT
        t0 = time.time()
        base_spec = getattr(a, "g0_baseline", None)
        if base_spec:
            bp, _, bh = base_spec.rpartition(":")
            base_spec = dict(path=bp, sha256=bh)
        try:
            R["g0"] = g0_stage(L, tree, plan, tree / a.base, out, env=base_env, baseline=base_spec,
                               receipt=getattr(a, "native_reset_receipt", None), die_ctree=getattr(a, "die_ctree", None))
        except (OSError, ValueError) as e:
            R["g0"] = dict(verdict="FAIL", errors=None, findings=[], why=f"G0 did not run: {type(e).__name__}: {str(e)[:300]}")
        sec["g0"] = round(time.time() - t0, 1)
        if R["g0"]["verdict"] != "PASS":
            done("NOT", f"G0: {R['g0'].get('errors')} error(s): {'; '.join(R['g0']['findings'][:3]) or R['g0'].get('why')}"[:900])
            return finish()
        if verdict == "READY":
            ck.save("g0", mark, dict(R=new_R(), sec={k: sec.get(k) for k in ("widen_check", "g0")}), utc())

    # 4 PRE-DIFF beside ELAB -> R8 -> BIND -> LAT
    st_pre = ck.restore("pre", inputs["pre"])              # all restores before any step runs
    st_elab = ck.restore("elab", inputs["elab"])
    st_bind = ck.restore("bind", inputs["bind"])

    def pre():
        if st_pre:
            return st_pre["rc"], st_pre["s"]
        mark = ck.begin(tree=False, files=list(RZ.PRE_FILES))
        cmd = [sys.executable, "-I", "-B", "tools/die_plan/plan_gate_pre.py", "check", "--tree", str(L), "--plan", prel,
               "--tier", "block", "--base", a.base, "--asbuilt", a.asbuilt, "--skip", "R8STALE", "--skip", "ADVISORY",
               "--json", str(out / "pre.json")]
        for c in BOUND_PRE_CLASSES:                       # ROW-OWN-BIND (FABLE-FLOW-0247 1.11): run after the bind, on it (bound PRE below)
            cmd += ["--skip", c]
        if LB:
            cmd += ["--base-tree", str(LB)]
        rc, s = run_logged(cmd, str(L), dict(base_env), str(out / "logs/pre.log"))
        if not rc and (out / "pre.json").is_file():
            ck.save("pre", mark, dict(rc=rc, s=s), utc())
        return rc, s

    def adv():                                            # report-only classes (ADVISORY 44 min - 4 h on S81) run beside; the verdict never waits
        return run_logged(report_pre_cmd(L, prel, a.asbuilt, out / "pre_advisory.json"), str(L), dict(base_env),
                          str(out / "logs/pre_advisory.log"))

    def elab_part(B):
        r, s = {}, {}
        rc, s["elab"] = run_logged([sys.executable, "-I", "-B", "tools/die_plan/bind.py", "elab", prel, "--out", str(B), "--asbuilt", a.asbuilt,
                                    "--mem", str(a.bind_mem)], str(L), benv, str(out / "logs/elab.log"))
        r["elab"] = rc
        if rc:
            return r, s
        t0 = time.time()
        if not a.no_r8:                                   # the elab writes no bus_groups.json: the bind head does (r8-prepass, BIND-SPEED-1118)
            r["r8_prepass"], s["r8_prepass"] = run_logged([sys.executable, "-I", "-B", "tools/die_plan/bind.py", "r8-prepass", prel, "--out", str(B),
                                                           "--asbuilt", a.asbuilt, "--mem", str(a.bind_mem)], str(L), benv,
                                                          str(out / "logs/r8_prepass.log"))
            if not (B / "bus_groups.json").is_file():
                r["r8"] = dict(rc=2, r8=f"R8 refresh not run: r8-prepass rc {r['r8_prepass']} wrote no bus_groups.json", fixed={})
                return r, s
        try:
            tr = RN.normalize_tables(str(plan), str(tree), a.asbuilt, str(B / "bus_groups.json"), bind_mem=a.bind_mem, bind_ctx=dict(cwd=str(L), env=benv), **r8_pin) if not a.no_r8 else dict(rc=0, r8="skipped", fixed={})
        except Exception as e:  # noqa: BLE001
            tr = dict(rc=2, r8=f"R8 refresh crashed: {type(e).__name__}: {str(e)[:300]}", fixed={})
        s["r8"] = round(time.time() - t0, 1)
        r["r8"] = tr
        return r, s

    def chain():
        B = out / "bind"
        if st_elab:
            r, s = dict(st_elab["r"]), dict(st_elab["s"])
        else:
            mark = ck.begin()
            r, s = elab_part(B)
            if not r.get("elab") and (r.get("r8") or {}).get("rc") == 0:
                ck.save("elab", mark, dict(r=r, s=s), utc(), exclude=RZ.BESIDE_PRE)
        if r.get("elab") or (r.get("r8") or {}).get("rc") != 0:
            return r, s
        if st_bind:
            return dict(r, **st_bind["r"]), dict(s, **st_bind["s"])
        mark = ck.begin()
        r, s = bind_part(B, r, s)
        if bind_clean(r):
            ck.save("bind", mark, dict(r=r, s=s), utc(), exclude=RZ.BESIDE_PRE)
        return r, s

    def bind_clean(r):
        """the bind (with its R8 loop, pair image and LAT) ended as a gate that passes it would need"""
        br = r.get("bind_report") or {}
        if r.get("bind") != 0 or not br.get("report") or br.get("errors") or (r.get("pair_regen") or {}).get("why"):
            return False
        if lat_last or not LP.strict():
            return True
        try:
            nf = (json.loads((out / "latency.json").read_text()).get("summary") or {}).get("failed")
        except (OSError, ValueError):
            return False
        return r.get("lat") in (0, 5) and not nf

    def bind_part(B, r, s):
        cmd = [sys.executable, "-I", "-B", "tools/die_plan/bind.py", "bind", prel, "--out", str(B), "--asbuilt", a.asbuilt,
               "--mem", str(a.bind_mem), "--strict", "--all-gaps"] + (["--types", ",".join(bind_types)] if bind_types else [])
        r["bind"], s["bind"] = run_logged(cmd, str(L), benv, str(out / "logs/bind.log"))
        r["bind_report"] = bind_summary(B)
        if r["bind"] and r8_only(r["bind_report"]) and not a.no_r8 and (B / "bus_groups.json").is_file():
            # R8 LOOP (bind_r8_loop of the die bind scripts): the pre-pass bus groups can price a member one stage off the full bind
            # (KV g4 11-25: pv_v_pads_ffkpv 68 members bound 43 vs table 42 after the pre-pass refresh) -> refresh from THIS bind, bind again once
            t1 = time.time()
            tr2 = RN.normalize_tables(str(plan), str(tree), a.asbuilt, str(B / "bus_groups.json"), bind_mem=a.bind_mem, bind_ctx=dict(cwd=str(L), env=benv), **r8_pin)
            s["r8_loop"] = round(time.time() - t1, 1)
            r["r8_loop"] = tr2
            if not tr2["rc"]:
                r["bind"], s["bind2"] = run_logged(cmd, str(L), benv, str(out / "logs/bind2.log"))
                r["bind_report"] = bind_summary(B)
        if not a.no_pair_regen and not lat_last and (B / "bind_report.json").is_file() and (tree / PR.PAIR_REL).is_file():
            # KV-PAIR-REGEN 12-05: a row that moves the d2d lanes leaves pair_image_txdp.json (or the boot image it names) stale:
            # regenerate it here; stale seams are bound again once
            t1 = time.time()

            def rebind():
                r["bind"], s["bind_pair"] = run_logged(cmd, str(L), benv, str(out / "logs/bind_pair.log"))
                r["bind_report"] = bind_summary(B)
                return r["bind"]
            errs = json.loads((B / "bind_report.json").read_text()).get("errors")
            try:
                pr = PR.gate_step(B, tree, plan, out / "pair_regen", errs, tools=a.pair_compiler_root,
                                  allow_t_change=a.pair_allow_t_change, rebind=rebind)
            except Exception as e:  # noqa: BLE001 - a crash is a named NOT-READY
                pr = dict(receipt={}, rebind_rc=None, why=f"PAIR-REGEN crashed: {type(e).__name__}: {str(e)[:300]}")
            if pr is not None:
                r["pair_regen"] = pr
                s["pair_regen"] = round(time.time() - t1, 1)
        if r["bind"] == 0 and (B / "bind_report.json").is_file():
            lat_cmd = [sys.executable, "-I", "-B", "tools/die_plan/lane_asbuilt_latency.py", str(B), prel,
                       "--asbuilt", a.asbuilt, "--json", str(out / "latency.json")]
            if bind_types:
                lat_cmd.append("--probe-top")
            r["lat"], s["lat"] = run_logged(lat_cmd, str(L), dict(base_env), str(out / "logs/latency.log"))
        return r, s

    report_ex = CF.ThreadPoolExecutor(1)
    fa = report_ex.submit(adv)
    report_ex.shutdown(wait=False)
    with CF.ThreadPoolExecutor(2) as ex:
        fp, fc = ex.submit(pre), ex.submit(chain)
        (pre_rc, sec["pre"]), (cr, cs) = fp.result(), fc.result()
    sec.update(cs)
    R["advisories"] = dict(n=None, running=True, log=str(out / "logs/pre_advisory.log"))
    try:
        pj = json.loads((out / "pre.json").read_text())
    except (OSError, ValueError):
        pj = {}
    R["pre"] = dict(rc=pre_rc, new=pj.get("findings"), inherited=len(pj.get("inherited") or []), gone=len(pj.get("gone") or []),
                    changed=len(pj.get("changed") or []), json=str(out / "pre.json"))
    if pre_rc:
        done("NOT", f"PRE-DIFF: {len(pj.get('findings') or [])} new finding(s)" if pj else f"PRE rc {pre_rc}")
    R["elab"] = dict(rc=cr.get("elab"), log=str(out / "logs/elab.log"))
    if cr.get("elab"):
        done("NOT", f"elab rc {cr['elab']}")
    tr = cr.get("r8")
    if tr is not None and cr.get("r8_loop") and not cr["r8_loop"]["rc"]:
        tr = dict(tr, fixed=dict(tr.get("fixed") or {}, **(cr["r8_loop"].get("fixed") or {})))
        tr["r8"] = f"R8 drift fixed in {len(tr['fixed'])} table(s) (pre-pass + one bind loop)" if tr["fixed"] else tr["r8"]
    if tr is not None:
        R["r8"] = dict(rc=tr["rc"], status=tr["r8"], fixed=tr.get("fixed"), log=(tr.get("log") or "")[-800:] if tr["rc"] else "")
        if tr["rc"]:
            done("NOT", tr["r8"])
        keep = out / "tables"
        for rel in tr.get("fixed") or {}:                     # the refreshed tables travel with the ROW-READY (sha + copy)
            dst = keep / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(L / rel, dst)
            R["r8"].setdefault("tables", {})[rel] = sha(dst)
    if cr.get("pair_regen"):
        pr = cr["pair_regen"]
        R["pair_regen"] = dict({k: pr["receipt"].get(k) for k in ("verdict", "values", "pad", "period", "compute_cobind_required",
                                                                    "image_changed", "installed", "tools", "recipe")},
                               rebind_rc=pr["rebind_rc"], why=pr["why"], dir=str(out / "pair_regen"))
        if pr["why"]:
            done("NOT", pr["why"])
    if "bind" in cr:
        br = cr["bind_report"]
        R["bind"] = dict(rc=cr["bind"], **br, dir=str(out / "bind"), log=str(out / "logs/bind.log"))
        if cr["bind"] or not br["report"] or br["errors"]:
            done("NOT", f"strict bind rc {cr['bind']} errors {br['errors']} {br['classes']}")
        if br.get("advisories"):
            R.setdefault("latency_last", dict(enabled=lat_last, mode="advisory"))["bind_advisories"] = br["advisories"]
            R["latency_last"]["bind_n_advisories"] = br.get("n_advisories")
            print(f"row_gate: WARN latency-last advisory (not blocking): {len(br['advisories'])} bind advisory(ies): {br['advisories'][0][:200]}", flush=True)
    if "bind" in cr and not cr["bind"] and cr["bind_report"].get("report") and not cr["bind_report"].get("errors"):
        # GENDRY-AT-GATE: dry-generate every changed type, kit-RTL ones included, from THIS gate's finished bind
        gcmd = gendry_pre_cmd(L, prel, a.base, a.asbuilt, out / "bind", out / "pre_gendry.json", LB)
        gen_env = dict(base_env)
        if bind_types:
            # A probe bind emits only these types. The whole-die candidate can
            # contain different type rows produced by global normalization.
            scope = ",".join(bind_types)
            gcmd += ["--types", scope]
            gen_env["OT_PRE_GENDRY_TYPES"] = scope
        grc, sec["pre_gendry"] = run_logged(gcmd, str(L), gen_env, str(out / "logs/pre_gendry.log"))
        try:
            gj = json.loads((out / "pre_gendry.json").read_text())
        except (OSError, ValueError):
            gj = {}
        R["pre_gendry"] = dict(rc=grc, new=gj.get("findings"), json=str(out / "pre_gendry.json"), log=str(out / "logs/pre_gendry.log"))
        if grc:
            done("NOT", f"BOUND PRE (GENDRY + bind-reading checks on this gate's bind): {len(gj.get('findings') or [])} new finding(s)" if gj else f"BOUND PRE rc {grc}")
    elif "bind" in cr:
        R["pre_gendry"] = dict(rc=None, why="not run: the strict bind did not finish clean")
    if "lat" in cr:
        try:
            lj = json.loads((out / "latency.json").read_text())
        except (OSError, ValueError):
            lj = {}
        sm = lj.get("summary") or {}
        nf = sm.get("failed")
        R["latency"] = dict(rc=cr["lat"], fail=nf, passed=sm.get("passed"), unobserved=sm.get("unobserved"), verdict=sm.get("verdict"),
                            scope=sm.get("scope"), json=str(out / "latency.json"))
        block, adv = latency_decision(lat_last or not LP.strict(), cr["lat"], nf, R["latency"])
        if adv:
            R["latency"]["advisory"] = adv
            R.setdefault("latency_last", dict(enabled=lat_last, mode="advisory (default; OT_LATENCY_STRICT=1 blocks)"))["latency_advisory"] = adv
            print(f"row_gate: WARN latency-last advisory (not blocking): {adv}", flush=True)
        if block:
            done("NOT", block)
    if a.die == "s81":
        import svc_arrival_check as SAC
        # blocking for svc-touching events only (OWNER slim plan check); ROOT_GO_UNPROVEN is reported, never refuses adoption
        R["svc_arrival"], refuse = SAC.gate_decision(braw0, raw, [] if a.types in ("auto", "all") else a.types.split(","),
                                                     out / "bind" if "bind" in cr else None, sha(plan))
        if refuse:
            done("NOT", refuse)
    if (lat_last or not LP.strict()) and cow_whole and not whole_latency_complete(cr.get("lat"), R.get("latency", {})):
        R.setdefault("latency_last", dict(enabled=lat_last, mode="advisory"))["whole_cow_latency_incomplete"] = "advisory only: the whole copy-on-write gate does not need a complete die LAT receipt"
    elif cow_whole and not whole_latency_complete(cr.get("lat"), R.get("latency", {})):
        done("NOT", "whole copy-on-write gate requires a complete die LAT receipt with zero unobserved lanes")
    shutil.copy2(plan, out / "plan.json")
    R["plan"]["copy"] = str(out / "plan.json")
    copies = [out / "plan.json"]
    # FLOW-RESUME 12-06: a NOT-READY gate keeps its fork (rows applied): the next run with this --out, or --resume-fork OUT, starts at APPLY on it
    # instead of forking again.  OT_ROW_GATE_KEEP_FAILED=0 restores the delete.  A READY gate deletes it as before.
    keep_tree = a.keep_tree or (verdict != "READY" and not getattr(a, "cow", False) and os.environ.get("OT_ROW_GATE_KEEP_FAILED", "1") != "0")
    R["tree_deleted"] = not keep_tree
    if not keep_tree and not getattr(a, "cow", False) and (out / "bind").is_dir():
        # the fork / launch tree are deleted below: re-point the bind output's recorded paths so a bound PRE can still run (P-RUNTIME-MANIFEST)
        gone = [str(L)] + ([] if a.keep_fork else [str(tree)])
        R["bind_paths"] = relocate_bind_paths(out / "bind", gone, src, out / "bind_inputs")
        if (out / "bind_inputs" / prel).is_file():
            copies.append(out / "bind_inputs" / prel)
        print(f"row_gate: bind paths re-pointed off the deleted fork: {R['bind_paths']}", flush=True)
    R["plan"]["inputs_carried"] = carry_plan_inputs(plan, copies)
    rc = finish()                                         # ROW-READY first: the 50 GB fork delete is not on the reader's path
    if not rc:
        ck.discard()
    add_report(fa, out, R.get("ledger_file"))             # the report-only run still reads the launch tree: wait here, after the verdict
    if not keep_tree and not getattr(a, "cow", False):
        for p in (L, tree) if not a.keep_fork else (L,):
            ot_delete(p, log)
    elif keep_tree and not a.keep_tree:
        print(f"row_gate: NOT-READY: fork kept for resume ({tree}); run again with the same --out or --resume-fork {out}", flush=True)
    return rc


def tapreach_reverts(R, reverts):
    """TAPREACH-PINSITE 12-08: gate C3's tap reach put three types back and the verdict said nothing.  Record every revert with its
    exact error in R; return the blocking reason (stage >= 2 or OT_STAGE1_STRICT) or None (stage 1: one named advisory line)."""
    if not reverts:
        return None
    R.setdefault("tap_reach", {})["reverted"] = dict(reverts)
    R.setdefault("stage1_advisories", {})["TAPREACH_REVERT"] = dict(reverts)
    text = "%d type(s) keep their old clock taps: %s" % (len(reverts), "; ".join("%s: %s" % kv for kv in sorted(reverts.items())))
    for tn, status in sorted(reverts.items()):
        print(f"row_gate: TAPREACH_REVERT {tn}: {status}", flush=True)
    if SP and SP.advisory("TAPREACH_REVERT", text):
        return None
    return f"TAPREACH_REVERT {len(reverts)} type(s): {', '.join(sorted(reverts))}"


def tapreach_tail(R):
    """the TAPREACH_REVERT field of the ROW-GATE verdict line ('' when nothing was reverted)"""
    rv = (R.get("tap_reach") or {}).get("reverted") or {}
    return f" TAPREACH_REVERT {len(rv)} type(s): {','.join(sorted(rv))}" if rv else ""


def relocate_bind_paths(bind_dir, roots, src, keep_dir):
    """P-RUNTIME-MANIFEST: bind.f / bind_report.json / the other top-level bind lists record absolute paths into the gate's launch tree
    and fork, which the gate deletes after ROW-READY, so no bound PRE (--elab-dir) could run afterwards.  Every recorded file under
    one of ROOTS is re-pointed to the sealed source tree when it is byte-identical there, else copied under KEEP_DIR (a row that
    changed it) and pointed at the copy.  Returns {rewritten, copied, missing}."""
    roots = sorted({str(Path(r)) for r in roots}, key=len, reverse=True)
    pat = re.compile("(?:" + "|".join(re.escape(r) for r in roots) + r")/[^\s\"',\]\[]+")
    stat, memo = dict(rewritten=0, copied=0, missing=0), {}

    def target(m):
        q = m.group(0)
        if q in memo:
            return memo[q]
        root = next(r for r in roots if q.startswith(r + "/"))
        rel = q[len(root) + 1:]
        memo[q] = q
        if Path(q).is_file():
            cand = Path(src) / rel
            if cand.is_file() and sha(cand) == sha(Path(q)):
                memo[q] = str(cand)
            else:
                dst = Path(keep_dir) / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(q, dst)
                memo[q] = str(dst)
                stat["copied"] += 1
        else:
            stat["missing"] += 1
        return memo[q]

    for f in sorted(Path(bind_dir).iterdir()):
        if f.is_file() and f.suffix in (".f", ".json") and not f.is_symlink():
            try:
                t = f.read_text()
            except (OSError, UnicodeDecodeError):
                continue
            n = pat.sub(target, t)
            if n != t:
                tmp = f.with_name(f.name + ".reloc")
                tmp.write_text(n)
                os.replace(tmp, f)
    stat["rewritten"] = sum(1 for k, v in memo.items() if k != v)
    return stat


def carry_plan_inputs(plan, copies):
    """A plan copy outlives the fork it was composed in, so its plan-relative inputs (clock.spine.feed / region_map tables, any
    other relative table named in the JSON) travel beside every copy: a private generation on out/plan.json otherwise stops at
    "count frame files not found" (QC-R3-CBQ11 11-30).  Each file is looked up as the readers do (beside the plan, then one
    level up) and written at COPY.parent/REL.  Returns the relative paths carried."""
    plan = Path(plan)
    rels, todo = set(), [json.loads(plan.read_text())]
    while todo:
        v = todo.pop()
        if isinstance(v, dict):
            todo.extend(v.values())
        elif isinstance(v, list):
            todo.extend(v)
        elif (isinstance(v, str) and v.endswith((".json", ".json.gz", ".tsv", ".csv")) and len(v) < 512
              and not v.startswith("/") and "\n" not in v and ".." not in Path(v).parts):
            rels.add(v)
    carried = []
    for rel in sorted(rels):
        src = next((c for c in (plan.parent / rel, plan.parent.parent / rel) if c.is_file()), None)
        if src is None:
            continue
        for copy in copies:
            dst = Path(copy).parent / rel
            if not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        carried.append(rel)
    return carried


def row_bind_scope(types, base, candidate):
    """A partial top can omit the other endpoint of a repriced lane."""
    base_prices = (base.get("latency") or {}).get("lanes")
    candidate_prices = (candidate.get("latency") or {}).get("lanes")
    return types if candidate_prices == base_prices else []


def latency_decision(latency_last, rc, nfail, receipt):
    """-> (blocking reason or None, advisory text or None) of the die LAT receipt.  Default: rc not in (0, 5) or failed lanes block.
    --latency-last (OWNER 12-06, the latency calendar is done last): never blocks, the verdict (incl. unobserved lanes and
    INTERNAL_PIPE_UNACKED) is recorded as an advisory."""
    bad = rc not in (0, 5) or bool(nfail)
    msg = f"latency check rc {rc} (fail {nfail})"
    if not latency_last:
        return (msg if bad else None), None
    parts = [f"verdict={receipt.get('verdict')}", f"rc={rc}", f"fail={nfail}", f"unobserved={receipt.get('unobserved')}", f"scope={receipt.get('scope')}"]
    if not whole_latency_complete(rc, receipt):
        parts.append("receipt not a complete die PASS")
    return None, "LAT receipt " + " ".join(parts)


def whole_latency_complete(rc, receipt):
    return (rc == 0 and receipt.get("scope") == "die" and receipt.get("verdict") == "PASS"
            and receipt.get("fail") == 0 and receipt.get("unobserved") == 0)


def light_env(kvs, environ=None):
    """SHARED-CODE 11-28 (COORD 22:45, ot-tree-fork queue on epyc8): the light-fork decision read only the caller's exported environment, so a
    gate given its yosys pin the documented way (--env OT_BIND_YOSYS=...) was judged 'no OT_BIND_YOSYS executable pin' and took a full
    ~60-75 GB ot-tree-fork copy.  -> the exported environment with the --env K=V overrides applied (the same values the gate itself runs with)."""
    env = dict(os.environ if environ is None else environ)
    for kv in kvs or []:
        k, sep, v = str(kv).partition("=")
        if sep and k:
            env[k] = v
    return env


def whole_cow_lease(a, env=None):
    env = os.environ if env is None else env
    try:
        return int(env["OT_HEAVY_THREADS"]) > 1 and int(env["OT_HEAVY_MEM_GB"]) >= max(a.mem, a.bind_mem)
    except (KeyError, ValueError):
        return False


# TOOL-CAS default (COORD ruling 506f8ff, 11-29): a copy-on-write gate runs as a cached declared action (tools/fleet/ot_action.py): the stage
# sees only the system, the sealed source (keyed by its manifest digest), the rt snapshot (keyed by its name) and the declared inputs below
# (keyed by the files it opens); an identical gate is restored from the action cache instead of re-run.  A gate that reads anything
# undeclared fails inside the sandbox and re-runs plain, uncached.  OT_ROW_GATE_CACHE=0 turns it off.
GATE_CACHED_ENV = "OT_ROW_GATE_CACHED"


def _input_root(v):
    """a declared input for an absolute path the gate is handed: a file's directory (a manifest names its siblings), a tool under .../bin/
    its install root; a shallow path (fewer than 5 parts) is declared alone"""
    q = Path(v)
    if not q.is_absolute() or not q.exists():
        return None
    d = q.parent if q.is_file() else q
    if d.name == "bin":
        d = d.parent
    return str(d) if len(d.parts) >= 6 else str(q)


OPTION_PATHS = ("row_meta", "prior_writes", "tap_manifest", "native_reset_receipt", "die_ctree", "resume_fork")


def gate_inputs(a, environ=None):
    env = os.environ if environ is None else environ
    vals = []
    for spec in a.row:
        try:
            r = parse_spec(spec)
        except ValueError:
            continue
        if r["kind"] == "script" and (autopilot := RZ.script_autopilot_dir(r["path"])):
            vals.append(str(autopilot))
        vals += [r.get("path"), r.get("base")] + re.findall(r"(?<![\w.-])/[\w.@+=/-]+", r.get("args") or "")
    vals += [str(kv).partition("=")[2] for kv in a.env or []]
    vals += [str(kv).partition("=")[2].partition(":")[0] for kv in getattr(a, "extra_ro", None) or []]
    vals += [env.get(k) for k in ("OT_ROW_GATE_KW_JSON", "OT_BIND_YOSYS", "OT_TAPLOAD_MANIFEST")]
    # FLOW-RESUME 12-06 (leaf gates: the row-meta file was not visible inside the gate container): every path an OPTION names is declared too
    vals += [str(getattr(a, k)) for k in OPTION_PATHS if getattr(a, k, None)]
    vals.append((getattr(a, "g0_baseline", None) or "").rpartition(":")[0] or None)
    out = []
    for v in vals:
        d = _input_root(v) if v else None
        if d and d not in out:
            out.append(d)
    return out


def cached_gate_cmd(a, argv, src, rt, environ=None):
    """-> the ot_action argv that runs this gate (with --local) as a cached declared action, or None when off / unavailable"""
    env = os.environ if environ is None else environ
    if (getattr(a, "no_cache", False) or env.get("OT_ROW_GATE_CACHE", "1") == "0"
            or env.get(GATE_CACHED_ENV) or not shutil.which("bwrap")):
        return None
    ota = HERE.parents[0] / "fleet" / "ot_action.py"
    if not ota.is_file():
        return None
    out = str(Path(a.out).resolve())
    cmd = [sys.executable, "-I", str(ota), "run", "--stage", "row_gate", "--work", out, "--declared", "--inner-sandbox",
           "--cache-rc", "0", "--env-key", "OT_TOOLSTALE_RT", "--sealed", str(src), "--immutable", str(rt)]
    for d in gate_inputs(a, env):
        cmd += ["--input", d]
    for x in (RZ.CKPT, RZ.CKPT + "/*", "prev", "prev/*", RZ.LOCK):
        cmd += ["--exclude", x]
    cmd += ["--root", f"RT={rt}", "--token", f"RTSHA={os.path.basename(rt)}", "--",
            sys.executable, "-I", str(Path(__file__).resolve()), *argv, *([] if a.local else ["--local"])]
    return cmd


NATIVE_PENDING = "native release qualification PENDING"


def g0_stage(L, tree, plan, base, out, env=None, baseline=None, receipt=None, die_ctree=None, runner=None):
    """G0 on the composed plan, as publish_gate runs it (QC integrator 11-29: r002g / r002h were ROW-READY and publish_gate G0 then gave 8
    errors).  check.py of the launch tree with --band-base = the base plan; the same baseline rule (publish_gate.g0_baseline_check: rc 0, or only
    the errors of a pinned reviewed record).  -> dict(verdict PASS|FAIL, errors, findings, why).  One difference: with no native reset receipt the
    HEAD "native release qualification PENDING" error cannot be cleared before the cut has its receipt, so it alone is recorded, not refused."""
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
    import publish_gate as PG
    out = Path(out)
    g0_dir = out / "g0"
    cmd = [sys.executable, "-I", "-B", str(Path(L) / "tools/die_plan/check.py"), str(plan), "--quiet", "--out", str(g0_dir),
           "--repo-root", str(L)]
    if base and Path(base).is_file():
        cmd += ["--band-base", str(base)]
    if receipt:
        cmd += ["--native-reset-receipt", str(receipt)]
    if die_ctree:
        cmd += ["--die-ctree", str(die_ctree)]
    (out / "logs").mkdir(parents=True, exist_ok=True)
    rc, _s = (runner or run_logged)(cmd, str(L), dict(env if env is not None else os.environ), str(out / "logs/g0.log"))
    try:
        report = json.loads((g0_dir / "g0_report.json").read_text())
    except (OSError, ValueError):
        return dict(verdict="FAIL", rc=rc, errors=None, findings=[], why=f"G0 wrote no report (rc {rc}; {out / 'logs/g0.log'})")
    errs = [x for x in report.get("findings", []) if isinstance(x, dict) and x.get("level") == "ERROR"]
    rec = PG.load_g0_baseline(baseline)
    res = PG.g0_baseline_check(str(plan), report, rec, rc)
    pending = [x for x in errs if NATIVE_PENDING in str(x.get("msg"))]
    if res["verdict"] != "PASS" and rec is None and not receipt and pending and len(pending) == len(errs):
        res = dict(verdict="PASS", native_pending=True)
    # STAGE-1 G0_REACH (WIDEN-BIND 12-06): reach-only errors (hop / station spacing / clock landing leg over the reach) are a timing price,
    # one advisory line; the blocking errors are listed FIRST and counted by check, so one gate run names every class at once
    import gate_policy as GP
    blocking, reach = GP.g0_stage1_split(errs)
    by_check = {}
    for x in blocking:
        by_check[str(x.get("check"))] = by_check.get(str(x.get("check")), 0) + 1
    stage1 = None
    if reach:
        left = [x for x in blocking if not (rec is None and not receipt and NATIVE_PENDING in str(x.get("msg")))]
        adv = bool(SP) and SP.advisory("G0_REACH", f"{len(reach)} reach finding(s), first: {reach[0].get('check')}: {str(reach[0].get('msg'))[:200]}")
        stage1 = dict(reach=len(reach), advisory=adv,
                      by_check={k: sum(1 for x in reach if str(x.get("check")) == k) for k in sorted({str(x.get("check")) for x in reach})})
        if adv and res["verdict"] != "PASS" and rec is None and not left:
            res = dict(verdict="PASS", native_pending=bool(blocking))
        if adv:
            errs = blocking + reach
    return dict(verdict=res["verdict"], rc=rc, errors=len(errs), blocking=len(blocking), blocking_by_check=by_check, stage1_reach=stage1,
                report=str(g0_dir / "g0_report.json"),
                findings=[f"{x.get('check')}: {str(x.get('msg'))[:300]}" for x in errs[:40]], native_pending=res.get("native_pending", False),
                inherited=res.get("inherited", False), why=res.get("why", ""))


def widen_stage(base_raw, plan, tree, asbuilt, out, mode=None, solve_tree=None, base_path=None, launch=None, reattach=None):
    """WIDEN-CHECK after NORMALIZE (widen_bind.py): every stale derived row of the composed plan at once, before G0 and the hour-long
    bind.  SIDEREF (the as-built sidecar collector rows the strict bind and the kit generator read still name reset nodes of the old tree:
    bind EMIT 'reset tap rst_n_t249 absent', gen KeyError 'rst_cx_5') is repaired in the fork from the plan's own rows.  mode (env
    OT_WIDEN_CHECK): 'report' (default) only records, 'repair' also syncs SIDEREF rows, 'block' = repair + BLOCK lines are a NOT-READY, 'off' skips.
    -> (record, why-or-None); never raises."""
    mode = mode or os.environ.get("OT_WIDEN_CHECK") or "report"
    if mode == "off":
        return dict(mode=mode), None
    t0 = time.time()
    try:
        import widen_bind as WB
        raw = json.loads(Path(plan).read_text())
        solver = WB.Solver(raw, plan, solve_tree) if solve_tree else None
        synced, reatt = {}, None
        if mode in ("repair", "block") and base_raw is not None and base_path is not None:
            # the proven repair first (collector_reattach, by site and depth, reach-checked, plan AND sidecar): every type whose recorded
            # collector tree moved against the base, not only the tap_derive types of step 3 (SVC x4: 4 types, 16 rows, PASS in 36 s;
            # without it the strict bind stopped an hour later on 'reset tap rst_n_t249 absent')
            moved = WB.tree_moved_types(base_raw, raw)
            if moved:
                with (RN.in_tree(launch) if launch else contextlib.nullcontext()):
                    rc_ = (reattach or reattach_collectors)(base_path, Path(plan), moved, tree, asbuilt, Path(out) / "widen_reattach.json")
                reatt = dict(types=len(moved), rc=rc_, report=str(Path(out) / "widen_reattach.json"))
                raw = json.loads(Path(plan).read_text())
        path, side = WB.resolve_sidecar(tree, asbuilt)
        if mode in ("repair", "block") and side is not None and path.resolve().is_relative_to(Path(tree).resolve()):
            synced = WB.sync_sidecar(raw, side, solver=solver)
            if synced:
                tmp = path.with_name(path.name + ".widen.tmp")
                tmp.write_text(json.dumps(side, indent=1) + "\n")
                os.replace(tmp, path)
        fs = WB.check(raw, base_raw, asbuilt, tree, solver=solver, plan_path=str(plan), frame=False)
        sm = WB.summary(fs)
        (Path(out) / "widen_check.json").write_text(json.dumps(dict(schema="opentallas.widen_check.v1", plan=str(plan), summary=sm,
                                                                    sidecar_synced=synced, findings=fs), indent=1) + "\n")
        rec = dict(mode=mode, seconds=round(time.time() - t0, 1), report=str(Path(out) / "widen_check.json"), **sm,
                   sidecar_synced=dict(types=len(synced), rows=sum(len(v) for v in synced.values())), reattach=reatt)
        why = None
        if mode == "block" and reatt and reatt["rc"]:
            why = f"WIDEN-CHECK collector_reattach rc {reatt['rc']} on {reatt['types']} type(s) whose collector tree moved ({reatt['report']})"
        if why is None and mode == "block" and sm["block"]:
            first = [ln for ln, f in zip(WB.lines(fs), fs) if f["level"] == WB.BLOCK][:3]
            why = f"WIDEN-CHECK {sm['block']} stale derived row(s) {sm['by_class']} (all in {Path(out) / 'widen_check.json'}): {'; '.join(first)}"[:900]
        return rec, why
    except Exception as e:  # noqa: BLE001 - a census never stops a gate
        return dict(mode=mode, error=f"{type(e).__name__}: {str(e)[:300]}", seconds=round(time.time() - t0, 1)), None


def under_ot_run():
    return bool(os.environ.get("OT_HEAVY_PRIO") or os.environ.get("OT_HEAVY_THREADS") or os.environ.get("OT_ROW_GATE_LOCAL"))


# ROW-OWN-BIND (FABLE-FLOW-0247 1.11, KV tapreach2/3 passed PRE on the old core8n bind and were withdrawn): every PRE class that reads the
# BOUND RTL / elab (--elab-dir; without it they fall back to <plan dir>/bind_of_record, the tree's LAST bind) runs only in the bound PRE,
# after this gate's strict bind and with --elab-dir forced to that bind.  The parallel PRE skips them.
BOUND_PRE_CLASSES = ("GENDRY", "MACROGHOST", "SEATMATCH", "RELAYSINK", "LEAFPARAM", "ROWSINK", "MODULES", "RSTREACH", "DERIVEDNAME",
                     "ENTRYFOOT", "TREEPRE", "RESETID")


def gendry_pre_cmd(L, prel, base, asbuilt, bind_dir, out_json, base_tree=None):
    """GENDRY-AT-GATE (QC-INT-R3 11-27, P-FALSE-GREEN) + ROW-OWN-BIND: the bound PRE of a row gate (BOUND_PRE_CLASSES), run after its strict
    bind with --elab-dir = that bind, so kit-RTL types are generated from it and no bound check reads an older bind; PRE-DIFF against the base."""
    import plan_gate_pre as G
    cmd = [sys.executable, "-I", "-B", "tools/die_plan/plan_gate_pre.py", "check", "--tree", str(L), "--plan", prel,
           "--base", base, "--asbuilt", asbuilt, "--elab-dir", str(bind_dir), "--json", str(out_json)]
    for c in G.CLASSES:
        if c not in BOUND_PRE_CLASSES:
            cmd += ["--skip", c]
    cmd += ["--tier", "block"]
    if base_tree:
        cmd += ["--base-tree", str(base_tree)]
    return cmd


def static_drop_check(work, n_specs, base_path, plan_path, declared, intend):
    """the gate's COMPOSEDROP rule (P-COMPOSE-DROP-FORM) on a dry-applied plan, for the pre-flight: the same frame, declared patterns, ledger
    intended_drops and derived tap rules as gate() uses after NORMALIZE.  Works on copies.  -> (named, unnamed)"""
    braw0 = json.loads(Path(base_path).read_text())
    raw = json.loads(Path(plan_path).read_text())
    braw = RN.frame_base(braw0, raw, Path(base_path).resolve())
    derived = derived_drop_lines([], row_tap_types(work, n_specs)) + row_normalize_drops(work, n_specs)
    pats = CDG.declared_pats(declared) + CDG.load_drop_list_lines([x for v in (intend or {}).values() for x in v] + derived)
    return CDG.seal(copy.deepcopy(braw), copy.deepcopy(raw), pats)


def localise_option_files(a, argv):
    """the row-meta / prior-writes files are copied into the gate dir (OUT/inputs), which every gate container sees, and argv is re-pointed at the copies"""
    out = Path(a.out).resolve()
    for k in ("row_meta", "prior_writes"):
        v = getattr(a, k, None)
        if not v or not os.path.isfile(v) or os.path.realpath(v).startswith(str(out) + os.sep):
            continue
        dst = out / "inputs" / (k + ".json")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(v, dst)
        flag = "--" + k.replace("_", "-")
        argv = [str(dst) if (i and argv[i - 1] == flag) else (f"{flag}={dst}" if x.startswith(flag + "=") else x) for i, x in enumerate(argv)]
        setattr(a, k, str(dst))
    return argv


def preflight_stage(a, argv, environ=None):
    """FLOW-RESUME 12-06: the gate pre-flight, once per gate, in the first process (before ot-run admission, the overlay and the fork).
    -> (argv, rc): rc None = go on; 2 = pre-flight FAIL (OUT/PREFLIGHT.json, one line per failed check); 0 after --preflight-only PASS.
    OT_ROW_GATE_PREFLIGHT=0 turns it off; a process that already runs inside the gate (ot-run job, cached action, overlay) does not repeat it."""
    env = os.environ if environ is None else environ
    only = getattr(a, "preflight_only", False)
    if not only and (env.get("OT_ROW_GATE_PREFLIGHT", "1") == "0" or env.get(GATE_CACHED_ENV) or env.get("OT_ROW_GATE_PREFLIGHT_DONE")
                     or COW.mounted(Path(a.out).resolve())):
        return argv, None
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    argv = localise_option_files(a, argv)
    try:
        specs = [parse_spec(s) for s in a.row]
        rt = rt_dir(a.rt)
    except (ValueError, SystemExit) as e:
        print(f"ROW-GATE PREFLIGHT FAIL usage: {e}", flush=True)
        return argv, 2
    src = Path(a.src).resolve()
    roots = [str(src), rt, str(out)] + gate_inputs(a, env) if a.cow else None
    lane = a.lane or env.get("OT_LANE") or "row"
    kept = ((out / "tree" / a.base).is_file() and (out / "launch" / "tools" / "die_plan").is_dir() and not a.cow   # a resumed gate: its applied fork
            and not (out / RZ.CKPT).is_dir())                  # GATE-RESUME: with checkpoints the fork is reverted first, check the source
    rec = GPF.run(a, specs, src, rt, dict(env, OT_LANE=lane), apply_rows, KC, roots=roots, lane=lane, tmp_root=str(out), drop_check=static_drop_check,
                  plan_in=str(out / "tree" / a.base) if kept else None, cwd=str(out / "launch") if kept else None)
    rec["on_fork"] = bool(kept)
    (out / "PREFLIGHT.json").write_text(json.dumps(rec, indent=1) + "\n")
    for c in rec["checks"]:
        if c["verdict"] != "PASS":
            print(f"ROW-GATE PREFLIGHT {c['verdict']} {c['check']}: {c['detail']}", flush=True)
    print(f"ROW-GATE PREFLIGHT {rec['verdict']} lane={lane} die={a.die} checks={len(rec['checks'])} seconds={rec['seconds']} -> {out / 'PREFLIGHT.json'}", flush=True)
    if rec["verdict"] != "PASS":
        return argv, 2
    os.environ["OT_ROW_GATE_PREFLIGHT_DONE"] = "1"       # the re-exec under ot-run / the cached action inherit it
    return argv, (0 if only else None)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gate")
    g.add_argument("--die", required=True)
    g.add_argument("--src", required=True)
    g.add_argument("--base", required=True)
    g.add_argument("--asbuilt", required=True)
    g.add_argument("--row", action="append", required=True)
    g.add_argument("--out", required=True)
    g.add_argument("--types", default="auto")
    g.add_argument("--rt")
    g.add_argument("--lane")
    g.add_argument("--row-id", help="this row's id, the name a later row's --overrides uses (default: the lane)")
    g.add_argument("--overrides", action="append", default=[], help="id of an EARLIER row whose plan keys this row deliberately overwrites or pops "
                   "(P-ROW-SILENT-OVERWRITE: a key written by two rows fails KEYCLASH unless the later row names the earlier)")
    g.add_argument("--row-meta", help="row_compose: JSON list, one {group, ids, overrides} per --row")
    g.add_argument("--prior-writes", help="row_compose: JSON {plan path: [[ids], ...]} of keys earlier rounds' rows already wrote")
    g.add_argument("--ledger", help="directory ROW-READY json files are copied into (the die's ALLFIX ledger dir; row_compose reads it)")
    g.add_argument("--env", action="append", default=[], help="K=V over the die bind env")
    g.add_argument("--mem", type=int, default=96, help="ot-run --mem for the whole gate (GB)")
    g.add_argument("--bind-mem", type=int, default=48)
    g.add_argument("--tap-manifest", type=Path, help="native placed sink bins manifest for per-cut tap derivation")
    g.add_argument("--kv-solved-landings", metavar="TYPE_REGEX",
                   help="derive KV START and raw landing branches on the final taps for matching types")
    g.add_argument("--skip-normalize", action="append", default=[], choices=RN.STEPS + ("resetchain",))
    g.add_argument("--g0-baseline", help="PATH:SHA256 of a pinned reviewed G0 record (publish_gate g0_baseline); without it G0 must be clean")
    g.add_argument("--native-reset-receipt", help="HEAD native reset release receipt for G0")
    g.add_argument("--die-ctree", help="die clock Verilog of the cut for the G0 START tap port check")
    g.add_argument("--no-r8", action="store_true", help="do not refresh R8 tables (the strict bind still checks them)")
    g.add_argument("--no-pair-regen", action="store_true", help="do not regenerate a stale Qwen pair image (kv_pair_regen.py)")
    g.add_argument("--latency-last", action="store_true",
                   help="LATENCY-LAST (OWNER 12-06): the latency calendar is done last. The die LAT receipt (unobserved lanes, INTERNAL_PIPE_UNACKED) and the "
                        "PARAM_REGEN 'pair image stale' bind class become ADVISORY lines in ROW-READY.json, the pair hook is skipped (as --no-pair-regen); "
                        "every other bind / PRE / G0 / GENDRY check stays blocking")
    g.add_argument("--pair-compiler-root", help="checkout the pair image is compiled from (default OT_PAIR_COMPILER_ROOT, the recipe, this tree)")
    g.add_argument("--pair-allow-t-change", action="store_true", help="accept a regenerated pair image whose token period moved")
    g.add_argument("--r8-pin-pre", type=Path, help="source-relative pre-derive R8 table (required when the source R8 table is a deliberate pin)")
    g.add_argument("--r8-pin-pre-sha256", help="expected SHA-256 of the sealed pre-derive R8 table")
    g.add_argument("--r8-pin-extra", type=int, help="deliberate R8 pin extra cycles from the sealed main R8 table")
    g.add_argument("--resume-fork", metavar="GATE_DIR", help="FLOW-RESUME: adopt the fork an earlier NOT-READY gate left in GATE_DIR/tree (same source, base, "
                   "as-built and rows; a rename, nothing copied) instead of forking again")
    g.add_argument("--reuse-fork", action="store_true", help="FLOW-RESUME: reuse a kept fork although the ROWS changed (source, base and as-built must match)")
    g.add_argument("--preflight-only", action="store_true", help="FLOW-RESUME: run the seconds-long gate pre-flight (rt full, inputs visible, row meta, "
                   "imports, KEYCLASH dry run), print it, exit 0 PASS / 2 FAIL; nothing is forked")
    g.add_argument("--rerun-from", choices=RZ.STEPS, help="GATE-RESUME: run this step and the steps after it again although their checkpoints match")
    g.add_argument("--no-cache", action="store_true", help="skip the declared-action cache while keeping successful gate steps reusable")
    g.add_argument("--keep-tree", action="store_true", help="keep the fork and the launch tree")
    g.add_argument("--keep-fork", action="store_true", help="keep the fork (the rolling compose publishes it), delete the launch tree")
    g.add_argument("--drop-failed-rows", action="store_true", help="a row that fails to apply is dropped (recorded), the rest go on")
    g.add_argument("--plan-name", help="file name of the gated plan in the fork's plan dir (default plan_row_<lane>.json)")
    g.add_argument("--local", action="store_true", help="run here, not through ot-run --die")
    g.add_argument("--light", action="store_true", default=os.environ.get("OT_ROW_GATE_LIGHT") != "0",
                   help="P-POSTPUBLISH-DISK: use the sparse --cow overlay instead of a full 60 GB fork when the gate is eligible "
                        "(scoped types, sealed source, pinned OT_BIND_YOSYS, no --keep-*); otherwise the ordinary fork. DEFAULT ON (COORD 11-26); OT_ROW_GATE_LIGHT=0 turns it off")
    g.add_argument("--extra-ro", action="append", default=[], metavar="REL=ABS[:SHA256]",
                   help="with --cow: mount the regular file ABS read-only at REL inside the tree (an as-built or landing sidecar that is not in the "
                        "sealed source); nothing is copied, the lower tree is untouched, the path and sha256 go into ROW-READY.extra_ro; "
                        "refused when REL already exists in the source or the pinned SHA256 differs")
    g.add_argument("--cow", action="store_true",
                   help="isolate a terminal gate in a copy-on-write overlay of a sealed source")
    a = ap.parse_args(argv)
    if a.light and not a.cow and not a.resume_fork:
        use, why = COW.light_choice(Path(a.src).resolve(), rt_dir(a.rt), a.types, a.keep_tree or a.keep_fork, env=light_env(a.env))
        print(f"row_gate: light fork {'ON (' + why + ')' if use else 'off, ordinary fork: ' + why}", flush=True)
        if use:
            a.cow = True
            argv = [*argv, "--cow"]
    cow_whole = a.cow and a.types == "all"
    pin_flags = [v is not None for v in (a.r8_pin_pre, a.r8_pin_pre_sha256, a.r8_pin_extra)]
    if any(pin_flags):
        if not all(pin_flags) or a.no_r8:
            g.error("R8 pin inputs require all three --r8-pin-* options and an R8 refresh (no --no-r8)")
        if not re.fullmatch(r"[0-9a-f]{64}", a.r8_pin_pre_sha256):
            g.error("--r8-pin-pre-sha256 requires a full lowercase SHA-256")
    if a.extra_ro and not a.cow:
        g.error("--extra-ro requires --cow")
    if a.extra_ro:
        try:
            if str(a.base) in {e["rel"] for e in COW.parse_extra(a.extra_ro, Path(a.src).resolve())}:
                g.error("--extra-ro cannot supply --base: the base plan must be inside the sealed source")
        except (OSError, ValueError) as e:
            g.error(str(e))
    if a.cow and (a.keep_tree or a.keep_fork):
        g.error("--cow cannot retain a materialized tree or fork")
    if a.cow and a.resume_fork:
        g.error("--resume-fork requires an ordinary fork; for --cow, resume in the original --out")
    argv, pf_rc = preflight_stage(a, argv)
    if pf_rc is not None:
        return pf_rc
    if cow_whole and (a.ledger or a.no_r8 or a.skip_normalize or a.drop_failed_rows):
        g.error("whole --cow requires the complete source gate and cannot stage a publication ledger")
    if not a.local and not under_ot_run():
        cmd = [_tool(OT_RUN), "--die", "--mem", str(a.mem)]
        if a.types == "all":
            cmd += ["--threads", "48"]
        cmd += ["--dir", str(Path(a.src).resolve()), "--",
                sys.executable, "-I", str(Path(__file__).resolve()), *argv, "--local"]
        print("row_gate: under ot-run --die:", " ".join(map(shlex.quote, cmd)), flush=True)
        return subprocess.run(cmd).returncode
    with RZ.gate_lock(a.out) as held:
        if not held:
            print(f"ROW-GATE REFUSED: another gate is running in --out {a.out} ({RZ.LOCK} is held)", flush=True)
            return 2
        return run_here(a, argv, g, cow_whole)


def run_here(a, argv, g, cow_whole):
    if a.cow:
        if cow_whole and not whole_cow_lease(a):
            g.error("whole --cow requires an admitted parallel ot-run lease covering --mem and --bind-mem")
        out, src = Path(a.out).resolve(), Path(a.src).resolve()
        try:
            if not COW.mounted(out):
                resumable = RZ.enabled() and (out / RZ.CKPT).is_dir()      # an earlier attempt: resume it, no cache replay
                cc = None if resumable else cached_gate_cmd(a, argv, src, rt_dir(a.rt))
                if cc:
                    out.mkdir(parents=True, exist_ok=True)
                    print("row_gate: cached declared action (OT_ROW_GATE_CACHE=0 turns it off)", flush=True)
                    return subprocess.run(cc, cwd=str(out), env={**os.environ, GATE_CACHED_ENV: "1"}).returncode
                local = [] if a.local else ["--local"]
                kw = {"extras": COW.parse_extra(a.extra_ro, src)} if a.extra_ro else {}      # no --extra-ro: the call is unchanged
                return COW.run([str(Path(__file__).resolve()), *argv, *local], src, out, a.ledger, **kw)
        except (OSError, ValueError) as e:
            g.error(str(e))
    with in_process_env(a.env):
        return gate(a)


if __name__ == "__main__":
    sys.exit(main())
