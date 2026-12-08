#!/usr/bin/env python3
"""widen_bind.py -- ONE command from an outline / spacing change to a bound plan, and the seconds-long list of every stale
derived row (WIDEN-BIND 12-06, REVIEW-R13 problem 1: 14+ gate / bind / generation failures in 3 h, 0 widened plans bound).

Why every widening arm died on a different tool error: a die plan holds INTENT (outlines, origins, hard cores, sinks) next to
SOLVER OUTPUTS that are keyed by name or site of the old frame, and each output has its own repair tool that a lane had to
remember, in the right order, before an hour-long step that stops at the FIRST error:

  derived row (solver output)                                   re-derived by                              failure when stale
  clock.taps / added_taps names (clk_t<k>)                      die_frame_stretch tap map, normalize TAPNAME  G0 'duplicate clock tap', normalize 'added tap names/order must be'
  landing references, reset anchors, reset.die_relays           die_frame_stretch --reset-post                ResetError 'declared parent not the solved parent', landremap refusals
  landing_contract.collector_local_sources / children (plan)    collector_reattach                            bind EMIT 'collector source X: reset tap rst_n_t<k> absent'
  the same rows in the as-built clock_landing_table (sidecar)   collector_reattach --sidecar / sync here      the same EMIT error (the bind reads the SIDECAR rows), gen KeyError 'rst_cx_5'
  as-built file references (collector event, startup sidecar)   the fork must hold them                       FileNotFoundError .../collector_reset_event_1206.json, 'stale startup sidecar'
  ft slot bit_sites_um stages                                   the row that changes width / stations         bind ValueError 'each bit_sites_um stage must contain width+1'
  START boot numbers of the landing sidecar (root_settle_cycles)  rows_start_settle.py (run appends it as the last row)      PRE 'START-SETTLE root_settle_cycles 1245 < ready bound 1355'
  captured native reset contract of a KIT (START entry site)    this gate's own bind                          gen ResetError 'native START output siting disagrees' (type-only widening, no bind)
  hop / station spacing / clock landing leg vs reach            a register stage, later (stage 2)             G0 'stations', 'hops', 'clock_landings ... exceeds 405' (now STAGE1-ADVISORY G0_REACH)

  widen_bind.py check PLAN [--base BASE] [--asbuilt AB] [--tree TREE] [--types REGEX] [--sidecar S] [--solve] [--json OUT] [--strict]
      seconds (--solve: plus one reset-tree solve per flagged type): every stale derived row at once, one line each `WIDEN-CHECK <CLASS> <BLOCK|ADVISORY> <type>: <what> -> <repair>`.
      Exit 0 = no BLOCK line, 1 = BLOCK lines (ADVISORY too with --strict), 2 = usage.  Classes: COLLREF SIDEREF RESETSOLVE SIDEFILE
      BITSITES TREESNAP OFFGRID here, plus every class of STRETCH's stale_derived.py (TAPNAME TAPDUP TAPREF TAPKEY TAPROW ANCHORREF
      ANCHORINPUT DIERELAY OUTSIDE PORTGEOM; --no-frame leaves them out).  COLLREF / SIDEREF are judged on the plan's RECORDED collector
      tree (ADVISORY: the bind solves its own tree, a stale snapshot gives false lines; measured on SVC x4: the 3 bind errors are the
      first SIDEREF line of their types, a 4th flagged type bound) unless --solve.
  widen_bind.py sync PLAN --asbuilt AB --tree TREE [--types REGEX]
      copy node / tap of every collector source (by name) and child (by index) from the plan into the as-built sidecar, where the
      plan row is valid on the plan's collector tree and the sidecar row is not (the repair of SIDEREF).
  widen_bind.py run --die DIE --src TREE --base PLAN --asbuilt AB --out DIR (--gap-um G --types REGEX [--stretch-arg A ...] | --row SPEC ...)
                    [--bind-types auto|all|T1,T2] [--rt RT] [--lane L] [--resume DIR] [--hosts H] [--gate-arg A ...] [--dry]
      the one command: the outline / spacing change (die_frame_stretch as the first row, or any row script) -> row_gate.py gate
      (fork, apply, NORMALIZE, this check with its repairs, G0 with reach advisory, elab, R8, strict bind) -> ROW-READY.json.
      A NOT-READY gate keeps its fork: --resume DIR continues it (OWNER rule 14, resume never restart).
The row gate runs `check` itself after NORMALIZE (row_gate.widen_stage): SIDEREF is repaired, the rest is recorded in
ROW-READY.json widen_check.  OT_WIDEN_CHECK: report (default; nothing written, nothing stopped), repair (SIDEREF rows synced in the
fork), block (repair + BLOCK lines stop the gate, all listed at once), off."""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # -I drops the script dir

ROOT_NODE = "rst_root_n"
BLOCK, ADVISORY = "BLOCK", "ADVISORY"
REPAIR = {
    "COLLREF": "collector_reattach.py BASE PLAN PLAN REPORT --types T --only-changed",
    "SIDEREF": "widen_bind.py sync PLAN --asbuilt AB --tree TREE (the row gate does it)",
    "SIDEFILE": "copy the file into the fork at the path the as-built names (or repoint the as-built)",
    "BITSITES": "the row that changed width / stations must rewrite bit_sites_um (width+1 sites per stage)",
    "TREESNAP": "die_frame_stretch --reset-post (re-records the collector tree on the new frame)",
    "OFFGRID": "move by multiples of die.grid_um (die_frame_stretch --grid-um)",
}
FILE_RE = re.compile(r"\.(json|json\.gz|v|sv|ys|tcl|lef|gz)$")


def F(cls, level, tn, msg, **kw):
    return dict(cls=cls, level=level, type=tn, msg=msg, repair=REPAIR[cls], **kw)


def types_of(raw):
    return raw.get("partition_types") or raw.get("types") or {}


def tap_names(t):
    ck = t.get("clock") or {}
    return [p.get("name") for k in ("taps", "added_taps") for p in (ck.get(k) or []) if isinstance(p, dict)]


def tree_nodes(tree):
    """the reset nodes a collector source may name (landing_collector.build_local: the root and every relay output)"""
    if not isinstance(tree, dict):
        return None
    return {ROOT_NODE} | {r.get("q") for r in tree.get("relays") or [] if isinstance(r, dict)}


def source_node(src):
    return src.get("node", "rst_n_t%s" % src.get("tap", 0))


def collector_rows(lc):
    """[(group, key, row)] of a landing contract or sidecar entry: local sources by name, children by index"""
    out = []
    for grp in ("collector_local_sources", "local_sources"):
        for s in lc.get(grp) or []:
            if isinstance(s, dict):
                out.append(("source", s.get("name"), s))
    for grp in ("collector_children", "children"):
        for i, s in enumerate(lc.get(grp) or []):
            if isinstance(s, dict):
                out.append(("child", i, s))
    return out


def resolve_sidecar(tree, asbuilt, override=None):
    """(path, raw) of the as-built clock_landing_table (or the override file a lane mounts over it), or (None, None)"""
    if override:
        return Path(override), (json.loads(Path(override).read_text()) if Path(override).is_file() else None)
    if not asbuilt:
        return None, None
    abp = Path(asbuilt)
    try:
        t = json.loads(abp.read_text()).get("clock_landing_table")
    except (OSError, ValueError):
        return None, None
    if not isinstance(t, str) or not t:
        return None, None
    cands = [Path(t)] if os.path.isabs(t) else ([Path(tree) / t] if tree else []) + [abp.resolve().parent / t]
    for c in cands:
        if c.is_file():
            return c, json.loads(c.read_text())
    return Path(t), None


def sidecar_types(side):
    return ((side or {}).get("collector") or {}).get("types") or {}


class Solver:
    """the reset tree the bind emits on (reset_tree.for_type in the tree), per type, solved once; .nodes(tn) -> set or None"""

    def __init__(self, raw, plan_path, tree):
        self.raw, self.path, self.tree, self.P, self.cache, self.errors = raw, plan_path, tree, None, {}, {}

    def nodes(self, tn):
        if tn not in self.cache:
            try:
                import plan_gate_pre as G
                import reset_tree as RT
                import schema as S
                if self.P is None:
                    self.P = S.Plan(self.raw, str(self.path))
                self.cache[tn] = tree_nodes(G._in_tree(self.tree, lambda: RT.for_type(self.P, tn)))
            except Exception as e:  # noqa: BLE001 - the solve error is itself the finding
                self.cache[tn], self.errors[tn] = None, "%s: %s" % (type(e).__name__, str(e)[:300])
        return self.cache[tn]


def check_collectors(tn, t, side_entry, solver=None):
    """COLLREF: a plan collector row names a node the collector tree does not have.  SIDEREF: the sidecar row (the one the strict bind and
    the kit generator read) does.  The tree is the SOLVED tree of this plan when a solver is given (BLOCK: exactly the bind's 'reset tap
    absent'); without one it is the plan's recorded collector_tree snapshot, which may itself be stale (ADVISORY, basis snapshot)."""
    out = []
    lc = ((t.get("clock") or {}).get("landing_contract")) or {}
    ptree = lc.get("collector_tree")
    nodes = tree_nodes(ptree)
    level, basis = ADVISORY, "snapshot"
    cand = nodes is not None and any((source_node(s) if g == "source" else s.get("node")) not in nodes
                                     for g, k, s in collector_rows(lc) + (collector_rows(side_entry) if isinstance(side_entry, dict) else []))
    if solver is not None and (cand or nodes is None) and (collector_rows(lc) or isinstance(side_entry, dict)):
        solved = solver.nodes(tn)
        if solved is not None:
            nodes, level, basis = solved, BLOCK, "solved"
        elif tn in solver.errors:
            out.append(dict(cls="RESETSOLVE", level=BLOCK, type=tn, msg="reset tree does not solve: " + solver.errors[tn],
                            repair="die_frame_stretch --reset-post / the reset rows of the type"))
    if nodes is not None:
        bad = [(g, k, source_node(s) if g == "source" else s.get("node")) for g, k, s in collector_rows(lc)]
        bad = [(g, k, n) for g, k, n in bad if n not in nodes]
        for g, k, n in bad:
            out.append(F("COLLREF", level, tn, "plan collector %s %s: reset node %s absent from the %s collector tree" % (g, k, n, basis),
                         key=[g, k], node=n, basis=basis))
    if isinstance(side_entry, dict):
        stree = nodes if nodes is not None else tree_nodes(side_entry.get("tree"))
        if stree is not None:
            for g, k, s in collector_rows(side_entry):
                n = source_node(s) if g == "source" else s.get("node")
                if n not in stree:
                    out.append(F("SIDEREF", level, tn, "sidecar collector %s %s: reset node %s absent from the %s collector tree"
                                 % (g, k, n, basis if nodes is not None else "sidecar"), key=[g, k], node=n, basis=basis))
    return out


def check_bitsites(tn, t):
    import ft_bit_sites
    out = []
    for i, slot in enumerate(t.get("ft_slots") or []):
        if not isinstance(slot, dict) or slot.get("bit_sites_um") is None:
            continue
        try:
            ft_bit_sites.validate_slot(slot)
        except (ValueError, KeyError, TypeError) as e:
            out.append(F("BITSITES", BLOCK, tn, "ft slot %s: %s" % (slot.get("name", i), e)))
    return out


def geom_sig(t):
    return json.dumps([t.get("outline_um"), [(c.get("origin_um"), c.get("outline_um")) for c in t.get("hard_cores") or [] if isinstance(c, dict)]],
                      sort_keys=True)


def check_treesnap(tn, t, bt):
    """the type's geometry moved against BASE but its recorded collector tree is the BASE tree, site for site"""
    if not isinstance(bt, dict) or geom_sig(t) == geom_sig(bt):
        return []
    tr = (((t.get("clock") or {}).get("landing_contract")) or {}).get("collector_tree")
    btr = (((bt.get("clock") or {}).get("landing_contract")) or {}).get("collector_tree")
    if isinstance(tr, dict) and tr.get("relays") and tr == btr:
        return [F("TREESNAP", ADVISORY, tn, "outline / hard cores changed against the base, the recorded collector tree (%d relays) did not" % len(tr["relays"]))]
    return []


def on_grid(v, g):
    return abs(v / g - round(v / g)) < 1e-6


def check_geometry(raw, sel):
    out = []
    g = (raw.get("die") or {}).get("grid_um")
    parts = raw.get("partitions") or []
    parts = parts if isinstance(parts, list) else [dict(v, name=k) for k, v in parts.items()]
    for p in parts if g else []:
        o = p.get("origin_um")
        if sel(p.get("type")) and isinstance(o, list) and len(o) == 2 and not all(on_grid(float(v), g) for v in o):
            out.append(F("OFFGRID", ADVISORY, p.get("type"), "partition %s origin_um %s is not on the %g um die grid" % (p.get("name"), o, g)))
    return out


def stale_derived_findings(raw, plan_path, types_re, tree):
    """STRETCH's stale_derived.py classes (TAPNAME TAPDUP TAPREF TAPKEY TAPROW ANCHORREF ANCHORINPUT DIERELAY OUTSIDE PORTGEOM), as
    findings of this list; they are that tool's, not re-implemented here"""
    try:
        import stale_derived as SD
    except ImportError:
        return [dict(cls="UNCHECKED", level=ADVISORY, type="$die", msg="stale_derived.py is not in this tool tree (tap / anchor / port classes not checked)", repair="-")]
    block = {"TAPNAME", "TAPDUP", "ANCHORREF", "DIERELAY", "PORTGEOM"}
    return [dict(cls=f.get("class"), level=BLOCK if f.get("class") in block else ADVISORY, type=f.get("type") or "$die", msg=f.get("msg"),
                 repair="stale_derived.py lists the repair per class (die_frame_stretch --reset-post, row_normalize)")
            for f in SD.findings(raw, plan_path, types_re, tree)]


def check_files(asbuilt, tree):
    """every file the as-built names by a string value must be in the fork (FileNotFoundError an hour into the bind otherwise)"""
    out = []
    if not asbuilt:
        return out
    abp = Path(asbuilt)
    try:
        ab = json.loads(abp.read_text())
    except (OSError, ValueError) as e:
        return [F("SIDEFILE", BLOCK, "$die", "as-built %s unreadable: %s" % (asbuilt, e))]
    roots = ([Path(tree)] if tree else []) + [abp.resolve().parent]

    def walk(v, path):
        if isinstance(v, dict):
            for k, x in v.items():
                if k not in ("note", "notes", "comment", "provenance", "source_note"):
                    walk(x, path + [str(k)])
        elif isinstance(v, list):
            for i, x in enumerate(v[:2000]):
                walk(x, path + [str(i)])
        elif isinstance(v, str) and FILE_RE.search(v) and " " not in v and len(v) < 400 and "/" in v:
            if not any((Path(v) if os.path.isabs(v) else r / v).exists() for r in ([Path("/")] if os.path.isabs(v) else roots)):
                out.append(F("SIDEFILE", BLOCK if len(path) == 1 else ADVISORY, "$die",
                             "as-built %s names %s: not found %s" % (".".join(path), v, "on this host" if os.path.isabs(v) else "in the tree"), path=v))
    walk(ab, [])
    return out


def check(raw, base=None, asbuilt=None, tree=None, types_re=None, solver=None, sidecar=None, plan_path=None, frame=True):
    """-> findings (every class, every type; nothing stops at the first)"""
    rx = re.compile(types_re) if types_re else None
    sel = lambda tn: bool(tn) and (rx is None or bool(rx.search(tn)))  # noqa: E731
    out = []
    side_path, side = resolve_sidecar(tree, asbuilt, sidecar)
    if side_path is not None and side is None:
        out.append(F("SIDEFILE", BLOCK, "$die", "as-built clock_landing_table %s not found in the tree" % side_path, path=str(side_path)))
    st = sidecar_types(side)
    btypes = types_of(base) if base else {}
    for tn, t in types_of(raw).items():
        if not sel(tn) or not isinstance(t, dict):
            continue
        for fn, args in ((check_collectors, (tn, t, st.get(tn), solver)), (check_bitsites, (tn, t)),
                         (check_treesnap, (tn, t, btypes.get(tn)))):
            try:
                out += fn(*args)
            except Exception as e:  # noqa: BLE001 - a census never stops on one type
                out.append(dict(cls="CHECK-CRASH", level=ADVISORY, type=tn, msg="%s: %s: %s" % (fn.__name__, type(e).__name__, e), repair="-"))
    out += check_geometry(raw, sel)
    out += check_files(asbuilt, tree)
    if frame:
        out += stale_derived_findings(raw, plan_path, types_re, tree)
    return out


def sync_sidecar(raw, side, types=None, solver=None):
    """SIDEREF repair: where the plan's own collector row is valid on the plan tree and the sidecar row of the same name / index is
    not, the sidecar row takes the plan row's node and tap.  -> {type: [[group, key, old, new]]}; rows it could not repair stay."""
    done = {}
    st = sidecar_types(side)
    for tn, t in types_of(raw).items():
        if (types is not None and tn not in types) or tn not in st:
            continue
        lc = ((t.get("clock") or {}).get("landing_contract")) or {}
        nodes = tree_nodes(lc.get("collector_tree"))
        if nodes is None:
            continue
        if solver is not None and any((source_node(s) if g == "source" else s.get("node")) not in nodes for g, k, s in collector_rows(st[tn])):
            nodes = solver.nodes(tn) or nodes     # judge on the tree the bind emits on
        prow = {(g, k): s for g, k, s in collector_rows(lc)}
        for g, k, s in collector_rows(st[tn]):
            old = source_node(s) if g == "source" else s.get("node")
            p = prow.get((g, k))
            if old in nodes or p is None:
                continue
            new = source_node(p) if g == "source" else p.get("node")
            if new not in nodes:
                continue
            for f in ("node", "tap"):
                if f in p:
                    s[f] = p[f]
                elif f in s and f == "node":
                    s[f] = new
            done.setdefault(tn, []).append([g, k, old, new])
    return done


def tree_moved_types(base, raw):
    """types with collector rows whose recorded collector tree differs from the base's (the collector_reattach scope)"""
    out = []
    bt = types_of(base)
    for tn, t in types_of(raw).items():
        lc = ((t.get("clock") or {}).get("landing_contract")) or {}
        blc = (((bt.get(tn) or {}).get("clock") or {}).get("landing_contract")) or {}
        if collector_rows(lc) and isinstance(lc.get("collector_tree"), dict) and isinstance(blc.get("collector_tree"), dict) \
                and lc["collector_tree"] != blc["collector_tree"]:
            out.append(tn)
    return sorted(out)


def lines(findings):
    return ["WIDEN-CHECK %s %s %s: %s -> %s" % (f["cls"], f["level"], f["type"], f["msg"], f["repair"]) for f in findings]


def summary(findings):
    c = Counter((f["cls"], f["level"]) for f in findings)
    return dict(n=len(findings), block=sum(1 for f in findings if f["level"] == BLOCK),
                by_class={"%s/%s" % k: v for k, v in sorted(c.items())}, types=len({f["type"] for f in findings}))


def stretch_row(rt_tools, types, gap, extra=()):
    """the die_frame_stretch row of a gate (runs in the launch tree: --repo-root .)"""
    args = ["{in}", "{out}", "--types", types, "--gap-um", "%g" % gap, "--reset-post", "--repo-root", ".", "--report", "{report}", *extra]
    # STRETCH 12-06: always --reset-post and an explicit --repo-root (as a gate row the plan sits in work/, the tree cannot be guessed);
    # a nonzero exit = stale rows, nothing written; S81 leaf arms add --stretch-arg=--split-multi
    return "script:%s::%s" % (Path(rt_tools) / "die_frame_stretch.py", " ".join(shlex.quote(a) for a in args))


def run_cmd(a):
    rows = list(a.row)
    tools = Path(a.rt) / "tools/die_plan" if a.rt else HERE
    if a.gap_um is not None:
        if not a.types:
            raise SystemExit("widen_bind run: --gap-um needs --types REGEX (the partitions that get the room)")
        rows.insert(0, stretch_row(tools, a.types, a.gap_um, a.stretch_arg))
    if not rows:
        raise SystemExit("widen_bind run: give --gap-um G --types REGEX and / or --row SPEC")
    last_settle = max((i for i, r in enumerate(rows) if "rows_start_settle.py" in r), default=-1)
    stale = last_settle >= 0 and any(re.search(r"rows_kv_hgxy|die_frame_stretch", r) for r in rows[last_settle + 1:])
    if stale:
        print("widen_bind: rows_start_settle is followed by a stretch row (KV-AREA 12-08: PRE START-SETTLE); %s"
              % ("--no-start-settle given, nothing appended" if getattr(a, "no_start_settle", False) else "appending it again as the last row"),
              flush=True)
    if not getattr(a, "no_start_settle", False) and (last_settle < 0 or stale):
        # a grown type releases its reset later: the START boot numbers of the landing sidecar (count_aligned.root_settle_cycles, boot
        # budget) are derived rows too (svc_x4r 23:48: strict bind 0 errors, PRE 'START-SETTLE root_settle_cycles 1245 < ready bound 1355',
        # 'raw_reset_release_max_cycles 319 != plan max release 464'); rows_start_settle.py re-derives them, always the last row
        rows.append("script:%s::{in} {out} {report} --asbuilt %s" % (tools / "rows_start_settle.py", shlex.quote(a.asbuilt)))
    cmd = [sys.executable, "-I", "-B", str(HERE / "row_gate.py"), "gate", "--die", a.die, "--src", a.src, "--base", a.base, "--asbuilt", a.asbuilt,
           "--out", a.out, "--types", a.bind_types, "--latency-last", "--env", "OT_WIDEN_CHECK=" + a.widen_check]
    for r in rows:
        cmd += ["--row", r]
    if a.rt:
        cmd += ["--rt", a.rt]
    if a.lane:
        cmd += ["--lane", a.lane]
    if a.resume:
        cmd += ["--resume-fork", a.resume]
    cmd += list(a.gate_arg)
    if getattr(a, "hosts", None):
        # the row gate re-runs itself under `ot-run --die` with NO host: a row that names a file of this lane (merge:BASE:PLAN, a private
        # row script) then lands on a host without it (kv_z4k3 23:28: launched on epyc8, ran on epyc13, 'PREFLIGHT FAIL inputs: missing:
        # row').  --hosts pins the whole gate: one ot-run client here, the gate inside it with --local.
        mem = a.gate_arg[a.gate_arg.index("--mem") + 1] if "--mem" in a.gate_arg else "96"
        cmd = [sys.executable, "-I", str(HERE.parent / "fleet" / "ot-run"), "--die", "--mem", mem, *(["--threads", "48"] if a.bind_types == "all" else []),
               "--hosts", a.hosts, "--dir", str(Path(a.out).resolve().parent), "--", *cmd, "--local"]
    return cmd


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("plan")
    c.add_argument("--base")
    c.add_argument("--asbuilt")
    c.add_argument("--tree")
    c.add_argument("--types")
    c.add_argument("--json")
    c.add_argument("--sidecar", help="the landing sidecar the bind will read, when a lane mounts one over the as-built's clock_landing_table")
    c.add_argument("--solve", action="store_true", help="solve the reset tree of the flagged types in --tree (the bind's own tree): COLLREF / SIDEREF "
                   "become exact (BLOCK); without it they are judged on the recorded snapshot (ADVISORY)")
    c.add_argument("--no-frame", action="store_true", help="leave out the stale_derived.py classes")
    c.add_argument("--strict", action="store_true")
    s = sub.add_parser("sync")
    s.add_argument("plan")
    s.add_argument("--asbuilt", required=True)
    s.add_argument("--tree", required=True)
    s.add_argument("--types")
    r = sub.add_parser("run")
    for k in ("die", "src", "base", "asbuilt", "out"):
        r.add_argument("--" + k, required=True)
    r.add_argument("--gap-um", type=float)
    r.add_argument("--types")
    r.add_argument("--stretch-arg", action="append", default=[])
    r.add_argument("--row", action="append", default=[])
    r.add_argument("--bind-types", default="auto")
    r.add_argument("--rt")
    r.add_argument("--lane")
    r.add_argument("--resume")
    r.add_argument("--hosts", help="pin the whole gate to this host (needed when a row names a file that exists only here)")
    r.add_argument("--gate-arg", action="append", default=[])
    r.add_argument("--widen-check", default="repair", choices=("report", "repair", "block", "off"))
    r.add_argument("--no-start-settle", action="store_true", help="do not append the rows_start_settle.py row")
    r.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "run":
        cmd = run_cmd(a)
        print("widen_bind:", " ".join(shlex.quote(x) for x in cmd), flush=True)
        return 0 if a.dry else subprocess.run(cmd).returncode
    raw = json.loads(Path(a.plan).read_text())
    if a.cmd == "sync":
        path, side = resolve_sidecar(a.tree, a.asbuilt)
        if side is None:
            print("widen_bind sync: no clock_landing_table sidecar (%s)" % path)
            return 0 if path is None else 1
        rx = re.compile(a.types) if a.types else None
        done = sync_sidecar(raw, side, None if rx is None else {t for t in types_of(raw) if rx.search(t)})
        if done:
            tmp = path.with_name(path.name + ".widen.tmp")
            tmp.write_text(json.dumps(side, indent=1) + "\n")
            os.replace(tmp, path)
        print("widen_bind sync: %d row(s) on %d type(s) -> %s" % (sum(len(v) for v in done.values()), len(done), path))
        return 0
    base = json.loads(Path(a.base).read_text()) if a.base else None
    solver = Solver(raw, a.plan, a.tree) if a.solve and a.tree else None
    fs = check(raw, base, a.asbuilt, a.tree, a.types, solver=solver, sidecar=a.sidecar, plan_path=a.plan, frame=not a.no_frame)
    for ln in lines(fs):
        print(ln)
    sm = summary(fs)
    print("WIDEN-CHECK SUMMARY %s" % json.dumps(sm, sort_keys=True))
    if a.json:
        Path(a.json).write_text(json.dumps(dict(schema="opentallas.widen_check.v1", plan=str(a.plan), summary=sm, findings=fs), indent=1) + "\n")
    return 1 if (sm["block"] or (a.strict and sm["n"])) else 0


if __name__ == "__main__":
    sys.exit(main())
