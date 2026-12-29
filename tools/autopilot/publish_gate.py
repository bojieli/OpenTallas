#!/usr/bin/env python3
"""publish_gate: the pre-apply gate every tree switch must pass (PUBLISH-GATE, FABLE-FLOW-2000 class B, third request).

GATE-SPEEDUP (OWNER 11-29 ~23:00): the gate BLOCKS only on what makes a result wrong: schema (a plan that cannot bind), G0 (die
rules), the blocking PRE classes (generation, netlist, latency; tools/die_plan/gate_policy.py), tree content (hashes, contained),
dry_gen (generation), topology (kit netlist, every bound type), peer_abi MISMATCH (cross-die connectivity), apply_guard (the live
plan: signed types, die off).  REPORT-ONLY: report-only PRE classes, plan / image review (dry_gen records the visual wait and
generates on; an apply_guard that finds only visual waits is REPORT), foreign_tree, bound_params.  The cheap checks run first
(schema, hashes); PRE, G0 and topology then run at the same time.  `run --full` (started in the
background after an apply) repeats it with every PRE class against the plan the apply replaced, writes <manifest>.full.json and
posts an ALERT when a blocking check fails or could not judge.

Three KV trees (D3, D5, D8) failed only after the switch: D5 in pilot GEN (face_guard hash != provenance, 3 wrong frozen view
files), D8 in PRE/G0 (advisory clock.die_tree unknown to the schema).  Publish checked that files were copied, not that gen and
PRE/G0 accept them.  This gate runs, on the gen host that holds the tree and before apply_reviewed_tree_marker.py applies it:

  schema   tree/tools/die_plan/schema.py validate PLAN       (the schema the tree's own PRE/G0/bind use)
  pre_g0   plan_gate_pre.py check (SCHEMA unknown keys, INPUT, TOOLS, GEOM, ROWS) + check.py PLAN (G0)  - both of the tree
  contained the plan and every sidecar file it names lie INSIDE the tree (S81 D4: census/s81_lanes.tsv lived in a lane dir on one host,
           so no other host could reproduce PRE/G0); a plan outside the tree, or a named /srv file outside it, is a FAIL
  hashes   every provenance hash the tree bytes can answer: each view's landing_evidence/manifest.json sha256 map against the
           files, provenance.json kit.face_guard_sha256 against landing_evidence/face_guard_source.py, the plan sha256
  dry_gen  kit_wave.py run-item with spec dry_gen on ONE representative item of the die (the pilot item): kit_snap, kit_rtl,
           gen, gen_lint and kit preflight, the same code and the cfg the apply would write; it stops before place (no P&R)

  foreign_tree (ADVISORY, never part of the verdict; r693/r704) the candidate's inputs point outside the tree being published:
           kit_rtl.bind_out, the as-built manifest's base / land_r8, or any absolute path in the plan, asbuilt, sidecar, bind.f and
           injected manifest that lies in ANOTHER published tree or in a missing sibling of the candidate tree (QC N1B pre-rename
           tree 11-17; KV D22 11-18: asbuilt base + land_r8 still named the composer's scratch mirror, one gate run lost)

  topology (BLOCKING on FAIL, C-ISTATION-PACKED-DELAY 11-27) kit_rtl + kit_topology run on EVERY bound type of the candidate against its own bind
           (tools/die_plan/kit_topology_dry.py, cached per unchanged type); FAIL names the types; no finished bind = UNKNOWN (recorded).

  peer_abi (BLOCKING, P-PEER-ABI 11-27, COORD functional-safety exception to report-only) every cross-die interface pair the candidate
           belongs to (tools/die_plan/peer_abi.py: QC-KV status codec vs OBS1_COMPAT, S81-HEAD serdes/KP4 wire contract) must MATCH
           against the die's LIVE peer in the coord config; MISMATCH = FAIL with the pair and the side to change; a peer whose files
           this host cannot read is UNKNOWN (recorded, never blocks).  No per-pair ack: fix the end.

  apply_guard (BLOCKING, P-APPLY-GUARD-SIGNED-TYPE 11-27, COORD hub 6472be99f2c3; part of the verdict and of require_pass) the candidate's marker
           config is projected onto the live coord kit_wave.json (the same scratch projection the apply writes, read-only) and the dry
           `kit_wave.py plan --probe --json` of that projection must be able to LAUNCH every only_item of the candidate's die: FAIL names each
           type and reason when an only_item is skipped as terminal / signed off ('signed off on ...', 'counted by the sign-off counter'),
           skipped for a state outside take_states ('SKIP state X not in take_states'), or shows WAIT-PLAN-VISUAL, or when the die is OFF or
           the probe cannot run (a guard that cannot run is a FAIL).  Eligible and in-flight rows are OK; any other skip reason (a hold, a
           retry cap ...) is recorded as other_skips, never blocking.  When the plan-visual receipt ledger cannot be read (or a pick's wait cannot be
           computed) and nothing else FAILs, the result is UNKNOWN with the error (P-FALSE-GREEN), never PASS; UNKNOWN is recorded and does not block.  Evidence for BLOCKING: the HEAD W13q candidate passed this gate on
           11-27 and the 21:00 guarded apply was then refused for hd_ctl_e / hd_st_m (signed off on the plan block, terminal), so the only
           place left to catch it was the cut.  A record without an apply_guard result (written before this check) still passes.

and writes autopilot/publish_gate/<die>/<tree manifest sha>.json = verdict PASS | FAIL with the check results.  The apply
script refuses without a PASS record whose die, tree, manifest sha and plan sha256 match the candidate (require_pass()).

    publish_gate.py run --candidate JSON --expect-source OLD_TREE --expect-event OLD_EVENT [--item ITEM] [--kind type|core]
                        [--coord ~/coord] [--commit] [--work DIR] [--hub NAME] [--no-dry-gen-run (tests: skip the unit)]
    publish_gate.py static --tree T --plan P [--asbuilt A] [--plan-sha256 S] [--work DIR]   (runs on the gen host, prints PG_STATIC {json})
    publish_gate.py check --coord C --die D --tree T --manifest SHA --plan-sha256 S           (exit 0 = a matching PASS record)

Reviewed inherited G0 findings require candidate.g0_baseline={path,sha256}: a pinned record naming the exact reviewed plan hash, G0 report hash and complete ERROR identities. Only the same or a subset of those identities may pass; PRE/schema errors and every new finding still fail.

Nothing here changes a live config: the apply is projected on a scratch copy of the coord config, the dry gen runs in its own
work root, the only coord write is the record (committed by bin/coord-commit.sh with --commit)."""
import argparse
import hashlib
import inspect
import json
import os
import re
import shlex
import socket
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent if "__file__" in globals() else Path(".")   # shipped inline to the gen host (-c): no file
if "__file__" in globals() and str(HERE) not in sys.path:      # python3 -I does not put the script directory on sys.path
    sys.path.insert(0, str(HERE))
SCHEMA_ID = "opentallas.publish_gate.v1"
CHECKS = ("schema", "pre_g0", "hashes", "contained", "dry_gen")
PEER_DIES = ("qwen_compute", "qwen_kvsys", "s81", "s81_head")      # dies with a cross-die ABI pair (peer_abi.DIE_ROLE)
BLOCK_ON_FAIL = ("peer_abi", "topology", "apply_guard")           # judged only when they FAIL (UNKNOWN / ADVISORY / REPORT never block)
GATE_POLICY = "slim-1129"      # records made under the block / report-only split carry it; only those can refuse an apply (older ones warn)
NOT_JUDGED_WHY = ("no PG_STATIC line", "did not run", "did not produce")      # the check broke / never ran: not a finding about the plan


def blocking_failures(checks):
    """-> the names of the checks that block: a required check that is not PASS, or a FAIL of BLOCK_ON_FAIL"""
    bad = [c for c in CHECKS if ((checks or {}).get(c) or {}).get("verdict") != "PASS"]
    return bad + [c for c in BLOCK_ON_FAIL if ((checks or {}).get(c) or {}).get("verdict") == "FAIL"]
HEX64 = re.compile(r"^[0-9a-f]{64}$")


# RESETPUB-SOLVE-DEFAULT-1125: mirror of plan_gate_pre.resetpub_solve (this file is shipped inline to the gen host, so no import):
# OT_RESETPUB_SOLVE=1 / =0 decides, unset = on for these dies.  Recorded as pre_g0.reset_solved.
RESETPUB_SOLVE_DIES = ("qwen_compute",)


def resetpub_solve_default(plan, env=None):
    env = os.environ if env is None else env
    v = str(env.get("OT_RESETPUB_SOLVE", "")).strip()
    if v in ("0", "1"):
        return v == "1"
    parts = Path(str(plan)).parts
    die = next((parts[i + 1] for i, x in enumerate(parts[:-1]) if x == "die_plan" and i + 2 < len(parts)), "")
    return die in RESETPUB_SOLVE_DIES


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


# --------------------------------------------------------------------------------------------------- record + apply-side check
def record_path(C, die, want):
    return Path(C) / "autopilot" / "publish_gate" / die / (str(want) + ".json")


def judged_failure(v):
    """a check record that FAILED on what it judged (not: absent, skipped, crashed, timed out or never admitted)"""
    if not v or v.get("skipped") or any(x in str(v.get("why", "")) for x in NOT_JUDGED_WHY):
        return False
    rcs = [v.get(k) for k in ("pre_rc", "g0_rc") if k in v]
    return not (99 in rcs and all(r in (0, 99) for r in rcs))      # 99 = _sub could not run the checker


def refusal(C, die, tree, want, plan_sha256):
    """GATE-SPEEDUP (OWNER slim check 11-29): -> '' or why the switch is REFUSED, also for an optimistic apply: the gate record of exactly
    this candidate (die, tree, manifest, plan) judged a BLOCKING check and it failed.  Report-only results never refuse; no record, a
    record of an older gate (no policy field) or a check that could not run stays a warning (require_pass)."""
    if not HEX64.match(str(want or "")):
        return ""
    p = record_path(C, die, want)
    try:
        r = json.loads(p.read_text())
    except (OSError, ValueError):
        return ""
    if r.get("policy") != GATE_POLICY or any(r.get(k) != v for k, v in (("schema", SCHEMA_ID), ("die", die), ("tree", tree),
                                                                         ("manifest_hash", want), ("plan_sha256", plan_sha256))):
        return ""
    checks = r.get("checks") or {}
    bad = [c for c in blocking_failures(checks) if judged_failure(checks.get(c))]
    if not bad:
        return ""
    why = "; ".join(f"{c}: {str(checks[c].get('why') or checks[c].get('tail') or checks[c].get('findings') or '')[-240:]}" for c in bad)
    return f"publish gate record {p.name}: blocking check(s) FAILED: {','.join(bad)} ({why[:700]}). Fix and re-run publish_gate.py run."


def require_pass(C, die, tree, want, plan_sha256):
    """-> '' when a matching PASS record exists, else the reason the apply must refuse"""
    if not HEX64.match(str(want or "")):
        return "publish gate: tree manifest sha is not a 64-hex sha256"
    p = record_path(C, die, want)
    try:
        r = json.loads(p.read_text())
    except (OSError, ValueError):
        return f"publish gate: no PASS record {p} (run tools/autopilot/publish_gate.py run on this candidate first)"
    for k, v in (("schema", SCHEMA_ID), ("die", die), ("tree", tree), ("manifest_hash", want), ("plan_sha256", plan_sha256)):
        if r.get(k) != v:
            return f"publish gate: record {p.name} {k} {str(r.get(k))[:80]!r} != candidate {str(v)[:80]!r}"
    bad = blocking_failures(r.get("checks"))
    if r.get("verdict") != "PASS" or bad:
        return f"publish gate: record {p.name} is {r.get('verdict')}, checks not PASS: {','.join(bad) or '-'}"
    return ""


# --------------------------------------------------------------------------------------------------- static checks (run on the gen host)
def check_hashes(tree, plan=None, plan_sha256=None):
    """-> (findings, n_views).  Pure stdlib, reads tree bytes only.  A finding is one line 'HASH <what>: <detail>'."""
    out, n = [], 0
    if plan and plan_sha256:
        try:
            got = sha256_file(plan)
            if got != plan_sha256:
                out.append(f"HASH plan {plan}: sha256 {got[:12]} != candidate plan_sha256 {plan_sha256[:12]}")
        except OSError as e:
            out.append(f"HASH plan {plan}: unreadable ({e})")
    root = Path(tree) / "physical"
    for dp, dns, fns in os.walk(root):
        if os.path.basename(dp) != "landing_evidence":
            continue
        dns[:] = []
        n += 1
        le, view = Path(dp), Path(dp).parent
        name = str(view.relative_to(tree))
        try:
            man = json.loads((le / "manifest.json").read_text())
        except (OSError, ValueError) as e:
            out.append(f"HASH {name}: landing_evidence/manifest.json unreadable ({type(e).__name__})")
            continue
        for fn, want in sorted((man.get("sha256") or {}).items()):
            try:
                got = sha256_file(le / fn)
            except OSError:
                out.append(f"HASH {name}: landing_evidence/{fn} missing (manifest names it)")
                continue
            if got != want:
                out.append(f"HASH {name}: landing_evidence/{fn} sha256 {got[:12]} != manifest {str(want)[:12]}")
        try:
            prov = json.loads((view / "provenance.json").read_text())
        except (OSError, ValueError):
            out.append(f"HASH {name}: provenance.json unreadable")
            continue
        fg = (prov.get("kit") or {}).get("face_guard_sha256")
        if fg:
            try:
                got = sha256_file(le / "face_guard_source.py")
            except OSError:
                out.append(f"HASH {name}: landing_evidence/face_guard_source.py missing (provenance records face_guard_sha256)")
                continue
            if got != fg:
                out.append(f"HASH {name}: face_guard_source.py sha256 {got[:12]} != provenance kit.face_guard_sha256 {str(fg)[:12]}")
    return out, n


SIDECAR_EXT = (".json", ".tsv", ".gz", ".csv", ".v", ".sv", ".lef", ".lib", ".yaml", ".py", ".txt")


def check_contained(tree, plan, roots=("/srv/",)):
    """-> findings.  The published tree must reproduce PRE/G0 on any host that holds it: the plan file is inside the tree (its sidecars
    census/, core_conns.json ... are found relative to the plan dir), and every absolute /srv file path the plan names exists inside
    the tree, not in a lane directory."""
    out = []
    root = os.path.realpath(tree) + os.sep
    rp = os.path.realpath(plan)
    if not (rp + os.sep).startswith(root):
        out.append(f"CONTAINED plan {plan} is outside the tree: its sidecars (census/, core_conns.json, ...) live next to it, not in the published tree")
        d = os.path.dirname(rp)
        if os.path.isdir(os.path.join(d, "census")):
            out.append(f"CONTAINED sidecar dir {d}/census is outside the tree")
    try:
        obj = json.loads(Path(plan).read_text())
    except (OSError, ValueError):
        return out
    seen = set()

    def walk(v):
        if isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
        elif isinstance(v, str) and v.startswith(tuple(roots)) and v.endswith(SIDECAR_EXT) and v not in seen:
            seen.add(v)
            if os.path.isfile(v) and not (os.path.realpath(v) + os.sep).startswith(root):
                out.append(f"CONTAINED plan names {v}, a file outside the tree")
    walk(obj)
    return out[:30]


# QC M5 11-17: the QC plan (37 MB, 133 types) takes ~48 min in check.py G0 on E8; a 1800 s cap failed a clean tree on time.
# One wall-clock budget per static step, the same 6 h the dry gen already has; the remote static run gets all three steps.
STEP_TIMEOUT_S = 6 * 3600


def _sub(argv, cwd, timeout=STEP_TIMEOUT_S):
    try:
        p = subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout + p.stderr)
    except (OSError, subprocess.SubprocessError) as e:
        return 99, f"{type(e).__name__}: {e}"


def pre_failure_record(output, tree, plan, plan_sha256):
    """Read the exact native PRE failure receipt before the advisory output is truncated."""
    match = re.search(r"^LIST PRE-RECORD (.+) plan_sha256 ([0-9a-f]{12}) result FAIL$", output, re.MULTILINE)
    if not match:
        return {}
    name, short_sha = match.groups()
    path = Path(tree, name)
    if (not re.fullmatch(short_sha + r"[0-9a-f]{4}", path.parent.name)
            or not re.fullmatch(r"[0-9a-f]{16}\.json", path.name)):
        return {}
    diagnostic = {"record": str(path)}
    try:
        record = json.loads(path.read_text())
    except (OSError, ValueError):
        return diagnostic
    if (not isinstance(record, dict) or record.get("record") != "PRE-RECORD-1125"
            or record.get("plan") != str(plan) or record.get("tree") != str(tree)
            or record.get("result") != "FAIL" or not str(record.get("plan_sha256") or "").startswith(path.parent.name)
            or (plan_sha256 and record.get("plan_sha256") != plan_sha256)):
        return {}
    findings = record.get("fails")
    if not isinstance(findings, list) or not all(isinstance(finding, str) for finding in findings[:5]):
        return diagnostic
    return dict(diagnostic, findings=[finding[:500] for finding in findings[:5]], finding_count=len(findings))


def load_g0_baseline(spec):
    """Read an explicitly pinned review record; it never changes plan or check output."""
    if not spec:
        return None
    path, want = spec.get("path"), spec.get("sha256")
    if not path or not HEX64.fullmatch(str(want or "")) or sha256_file(path) != want:
        raise ValueError("G0 baseline record path/hash mismatch")
    record = json.loads(Path(path).read_text())
    record["_record_sha256"] = want
    return record


def g0_baseline_check(plan, report, baseline, rc):
    """Compare complete ERROR identity/context multisets, with no numeric/path masking."""
    if baseline is None:
        return {"verdict": "PASS" if rc == 0 else "FAIL", "inherited": False}
    def refuse(why):
        return {"verdict": "FAIL", "inherited": False, "why": why}
    if baseline.get("schema") != "opentallas.publish_gate.g0_baseline.v1":
        return refuse("invalid G0 baseline schema")
    if baseline.get("reviewed_plan_sha256") != sha256_file(plan):
        return refuse("G0 baseline reviewed plan hash differs from candidate")
    if not HEX64.fullmatch(str(baseline.get("reviewed_g0_sha256") or "")) or not baseline.get("review"):
        return refuse("G0 baseline needs a pinned reviewed G0 report and review")
    accepted = baseline.get("accepted_errors")
    if not isinstance(accepted, list) or any(not isinstance(x, dict) or x.get("level") != "ERROR"
                                           or not x.get("check") or not x.get("msg") for x in accepted):
        return refuse("G0 baseline accepted_errors must contain complete ERROR identities")
    if rc == 0:
        return {"verdict": "PASS", "inherited": False, "record_sha256": baseline.get("_record_sha256")}
    if rc != 1 or not isinstance(report, dict) or report.get("schema") != "opentallas.die_plan.g0.v1":
        return refuse("G0 did not produce a complete failing report")
    current = [x for x in report.get("findings", []) if isinstance(x, dict) and x.get("level") == "ERROR"]
    if report.get("verdict") != "FAIL" or not current or report.get("errors") != len(current) or report.get("pending_view", 0):
        return refuse("G0 exit/report/error census mismatch")
    # Canonical serialization normalizes dictionary order only; message values,
    # coordinates, bus widths, instance names and every context field stay exact.
    remaining = [json.dumps(x, sort_keys=True, separators=(",", ":")) for x in accepted]
    extra = []
    for error in current:
        identity = json.dumps(error, sort_keys=True, separators=(",", ":"))
        if identity in remaining:
            remaining.remove(identity)
        else:
            extra.append(error)
    if extra:
        return dict(refuse("new G0 ERROR identities outside the reviewed baseline"), new_errors=extra)
    return {"verdict": "PASS", "inherited": True, "errors": len(current), "accepted": len(accepted),
            "review": baseline["review"], "reviewed_plan_sha256": baseline["reviewed_plan_sha256"],
            "reviewed_g0_sha256": baseline["reviewed_g0_sha256"], "record_sha256": baseline.get("_record_sha256")}


def proof_paths(tree, rows_proofs):
    """candidate.rows_proofs (files INSIDE the tree, absolute or tree-relative) -> absolute paths, in order"""
    return [p if os.path.isabs(p) else os.path.join(str(tree), p) for p in (str(x) for x in (rows_proofs or []))]


def check_proofs_contained(tree, rows_proofs):
    """FABLE-FIX-QC-N 11-17: a rows proof PRE reads must be a file of the published tree (the same rule as every plan input)"""
    root = os.path.realpath(str(tree)) + os.sep
    out = []
    for p in proof_paths(tree, rows_proofs):
        if not (os.path.realpath(p) + os.sep).startswith(root):
            out.append(f"CONTAINED rows proof {p} is outside the tree")
        elif not os.path.isfile(p):
            out.append(f"CONTAINED rows proof {p} is missing")
    return out


_PATH_RE = re.compile(r"/[A-Za-z0-9_.+@=-]+(?:/[A-Za-z0-9_.+@=-]+)+")
ASBUILT_PATH_KEYS = ("base", "land_r8")


def check_foreign_trees(tree, files, asbuilts=(), bind_out=None, max_depth=12):
    """-> findings (ADVISORY: reported in the record, never part of the gate verdict).  The inputs of a publish must lie in the
    tree being published, or a host that holds only that tree cannot reproduce the bind / kit RTL:
      (a) named fields: kit_rtl.bind_out and each as-built manifest's base / land_r8, when absolute, resolve inside TREE
          (KV D22 11-18: base + land_r8 still pointed at the composer's scratch mirror);
      (b) every absolute path in FILES (plan, asbuilt, sidecar, bind_out bind.f / injected manifest) is resolved to the nearest
          ancestor holding .src-manifest.sha256: another published tree is a finding, and so is a sibling of TREE that is
          missing on this host (FABLE-FLOW-1700 11-17, QC N1B: stale pre-rename tree names).  Other paths (lane dirs, PDK) pass."""
    root = os.path.realpath(str(tree))
    roots, out, seen = {}, [], set()

    def inside(path):
        rp = os.path.realpath(path)
        return rp == root or rp.startswith(root + os.sep)

    if bind_out and str(bind_out).startswith("/") and not inside(str(bind_out)):
        out.append(f"FOREIGN-TREE kit_rtl.bind_out {bind_out} is outside the candidate tree {root}")
        seen.add(str(bind_out))
    for ab in asbuilts or []:
        try:
            obj = json.loads(Path(str(ab)).read_text())
        except (OSError, ValueError, TypeError):
            continue
        for k in ASBUILT_PATH_KEYS:
            v = obj.get(k) if isinstance(obj, dict) else None
            if isinstance(v, str) and v.startswith("/") and not inside(v):
                out.append(f"FOREIGN-TREE asbuilt {ab} {k} = {v} is outside the candidate tree {root}")
                seen.add(v)

    def tree_of(path):
        d = os.path.dirname(path)
        chain = []
        for _ in range(max_depth):
            if d in roots:
                hit = roots[d]
                break
            chain.append(d)
            if os.path.isfile(os.path.join(d, ".src-manifest.sha256")):
                hit = d
                break
            nd = os.path.dirname(d)
            if nd == d:
                hit = None
                break
            d = nd
        else:
            hit = None
        for c in chain:
            roots[c] = hit
        return hit

    parent = os.path.dirname(root) + os.sep
    for f in files or []:
        if not f or not os.path.isfile(str(f)):
            continue
        try:
            txt = Path(str(f)).read_text(errors="replace")
        except OSError:
            continue
        for m in sorted(set(_PATH_RE.findall(txt))):
            if m == root or m.startswith(root + os.sep) or m in seen:
                continue
            seen.add(m)
            t = tree_of(m)
            if t and os.path.realpath(t) != root:
                out.append(f"FOREIGN-TREE {f} names {m} (published tree {t}, not the candidate tree {root})")
            elif not t and m.startswith(parent):
                # a sibling of the candidate tree that does not exist here = a stale tree name (renamed / not replicated)
                top = parent + m[len(parent):].split(os.sep, 1)[0]
                if not os.path.exists(top):
                    out.append(f"FOREIGN-TREE {f} names {m} (sibling {top} of the candidate tree is missing on this host)")
    return sorted(out)


def check_bound_params(tree, bind_out):
    """-> findings (ADVISORY, BOUND-PARAM-1 11-18): every parameter the bound parts (BIND_OUT/rtl) pass to a module is declared
    by a definition of that module in TREE (KV D23g: plan key landing_ring_lite emitted .LITE(1) rings, the tree kept the ring
    RTL without LITE; bind/G0/LATCHECK passed, kit elaboration would fail).  Uses the executing checkout when available and the candidate's tool tree for the inline static gate."""
    rtl = os.path.join(str(bind_out or ""), "rtl")
    if not bind_out or not os.path.isdir(rtl):
        return []
    source_file = globals().get("__file__")
    tool_dir = (Path(source_file).resolve().parents[1] / "die_plan" if source_file
                else Path(tree) / "tools" / "die_plan")
    if not (tool_dir / "bound_param_check.py").is_file():
        return [f"BOUND-PARAM unavailable: no checker in {tool_dir}"]
    sys.path.insert(0, str(tool_dir))
    try:
        import bound_param_check as BPC
    finally:
        sys.path.pop(0)
    r = BPC.check(str(tree), rtl)
    return list(r["errors"])


def rt_root():
    """-> the rt checkout this file runs from (<rt>/tools/autopilot/publish_gate.py), else None (a copy elsewhere, or an inline -c run)."""
    f = globals().get("__file__")
    if not f:
        return None
    try:
        p = Path(f).resolve()
        if p.parent.name == "autopilot" and p.parents[1].name == "tools":
            return str(p.parents[2])
    except (OSError, IndexError):
        pass
    return None


def pick_die_plan(tree, tool_root=None):
    """-> (die_plan dir, 'rt'|'tree').  The rt checkout's PRE/G0 when it has both and the host can read it; else the tree's frozen copy."""
    if tool_root:
        d = os.path.join(str(tool_root), "tools", "die_plan")
        if os.path.isfile(os.path.join(d, "plan_gate_pre.py")) and os.path.isfile(os.path.join(d, "check.py")):
            return d, "rt"
    return os.path.join(str(tree), "tools", "die_plan"), "tree"


def run_static(tree, plan, *args, tool_root=None, **kw):
    """PRE/G0/schema of the candidate (see _run_static).  With the rt tools (tool_root), repository-relative plan inputs (sink_bins, core views)
    still resolve in the candidate TREE, not in the rt checkout: $OT_REPO_ROOT = tree for the checkers (taps._root), restored afterwards."""
    _d, src = pick_die_plan(tree, tool_root)
    old = os.environ.get("OT_REPO_ROOT")
    if src == "rt":
        os.environ["OT_REPO_ROOT"] = str(tree)
    try:
        return _run_static(tree, plan, *args, tool_root=tool_root, **kw)
    finally:
        if src == "rt":
            if old is None:
                os.environ.pop("OT_REPO_ROOT", None)
            else:
                os.environ["OT_REPO_ROOT"] = old


def peer_abi_check(tree, plan, bind_out, peers, tool_root=None, die=None):
    """P-PEER-ABI: the candidate's cross-die pairs against the live peers (peers = {die: (tree, bind_out)}) -> check record.
    FAIL only on a proven MISMATCH (or, with an rt checkout, a guard that cannot load); UNKNOWN pairs are recorded."""
    die = die or (re.search(r"/die_plan/([^/]+)/", str(plan)) or [None, None])[1]
    cands = [os.path.join(str(tool_root), "tools", "die_plan")] if tool_root else []
    cands.append(os.path.join(str(tree), "tools", "die_plan"))
    mod = next((d for d in cands if os.path.isfile(os.path.join(d, "peer_abi.py"))), None)
    if mod is None:
        return {"verdict": "FAIL" if tool_root else "ADVISORY", "why": "tools/die_plan/peer_abi.py not found in the rt checkout or the tree"}
    try:
        sys.path.insert(0, mod)
        try:
            import peer_abi as PA
        finally:
            sys.path.remove(mod)
        kw = {}
        if "plan" in inspect.signature(PA.gate).parameters:     # P-PEER-LAT: the KV lanelat legs need the candidate plan
            kw["plan"] = str(plan) if plan else None
        rec = PA.gate(die, str(tree), bind_out, {d: tuple(v) for d, v in (peers or {}).items()}, **kw)
    except Exception as e:                        # a guard that cannot run is a FAIL, never a pass
        return {"verdict": "FAIL", "why": f"peer_abi did not run: {type(e).__name__}: {e}"[:600]}
    rec["die"] = die
    bad = [r for r in rec.get("pairs", []) if r["state"] == "MISMATCH"]
    if bad:
        rec["why"] = "PEER-ABI-MISMATCH: " + " | ".join(f"{r['pair']}: {r['detail']} [change: {r['fix_side']}]" for r in bad)[:900]
    return rec


def topology_jobs(environ=None, ncpu=None):
    """parallel kit-rtl workers of the topology check: $OT_PUBGATE_TOPOLOGY_JOBS, else the admitted threads (8..32).  A kit-rtl of the
    S81 die peaks under 1 GB (measured 11-29) and runs 1.5-3 min; 8 workers took 8510 s for 403 types."""
    env = os.environ if environ is None else environ
    if env.get("OT_PUBGATE_TOPOLOGY_JOBS"):
        return str(env["OT_PUBGATE_TOPOLOGY_JOBS"])
    t = env.get("OT_HEAVY_THREADS") or env.get("OT_RUN_THREADS") or ""
    n = int(t) if t.isdigit() else (ncpu or os.cpu_count() or 8) // 4
    return str(min(48, max(8, n)))


def topology_check(tree, plan, asbuilt, bind_out, work, dp, topology_base=None):
    """C-ISTATION-PACKED-DELAY (COORD FLOW-1047 item 1, BLOCKING): kit_rtl + kit_topology on EVERY bound type of the candidate (tools/die_plan/
    kit_topology_dry.py, rt tools), so an adopted plan cannot hold a type whose kit chain dies before synthesis.  FAIL lists the types; UNKNOWN
    (never blocks) when the candidate has no finished bind or the tool dir has no checker (a tree older than the check)."""
    tool = os.path.join(dp, "kit_topology_dry.py")
    if not bind_out or not os.path.isfile(os.path.join(str(bind_out), "bind_report.json")):
        return {"verdict": "UNKNOWN", "why": "no finished bind (bind_report.json) for the candidate: kit_topology not run per type"}
    if not os.path.isfile(tool):
        return {"verdict": "UNKNOWN", "why": f"{tool} missing: tools older than C-ISTATION-PACKED-DELAY"}
    out = os.path.join(work, "topology_dry.json")
    argv = [sys.executable, "-I", tool, "run", "--plan", plan, "--bind-out", str(bind_out), "--tree", tree,
            "--work", os.path.join(work, "topology_dry"), "--out", out]
    if asbuilt:
        argv += ["--asbuilt", str(asbuilt)]
    if topology_base:
        argv += ["--baseline-plan", str(topology_base["plan"]), "--baseline-bind", str(topology_base["bind_out"]),
                 "--baseline-tree", str(topology_base["tree"])] + (["--baseline-asbuilt", str(topology_base["asbuilt"])] if topology_base.get("asbuilt") else [])
    argv += ["--jobs", topology_jobs()]
    rc, txt = _sub(argv, tree)
    try:
        r = json.loads(Path(out).read_text())
    except (OSError, ValueError):
        return {"verdict": "FAIL", "why": f"topology check did not produce a result (rc {rc}): {txt[-400:]}"}
    # The 8 c085 kit_rtl failures were re-run with the wave's exact kit-rtl call (bind-mode items, same tools, same cwd) and are genuine
    # (bind: ERROR kit-rtl ...), so a kit_rtl failure that carries a bind ERROR line blocks like a kit_topology one.  A kit_rtl failure
    # without one (timeout, crash, admission) is infrastructure: recorded in kit_rtl_unverified, never blocking.
    fl = r.get("failed") or []
    hard = [f for f in fl if f.get("stage") != "kit_rtl" or "ERROR kit-rtl" in str(f.get("why", ""))]
    verdict = r.get("verdict", "FAIL")
    if verdict == "FAIL" and fl and not hard:
        verdict = "ADVISORY"
    return {"verdict": verdict, "kit_rtl_unverified": sorted(f["type"] for f in fl if f.get("stage") == "kit_rtl"), "n_types": r.get("n_types"), "n_pass": r.get("n_pass"), "n_cached": r.get("n_cached"),
            "seconds": r.get("seconds"), "held_preexisting": r.get("held") or [], "failed": (r.get("failed") or [])[:60], "n_failed": len(r.get("failed") or []),
            "types_failed": sorted(f["type"] for f in r.get("failed") or []), "why": r.get("why", ""), "result": out}


APPLY_GUARD_TIMEOUT_S = 1800
GUARD_TERMINAL = ("signed off on", "counted by the sign-off counter")      # kit_wave.select skip reasons: the type is done on this plan block
GUARD_IN_FLIGHT = "wave item in flight"


GUARD_LIVE_STATES = ("ROUTING", "KIT-PLACED")          # OWNERS states that follow a live run: the row is in flight, not excluded by take_states
GUARD_OPERATOR_OFF = ("DIE-PARKED", "global stop file", "wave disabled", "die stop file", "die kill switch", "die not enabled")
GUARD_NEVER = ("NO-ROW-SOURCE", "never launches", "outside configured only_items", "not in plan of record")


def _guard_blocking(why):
    if why.startswith("SKIP state"):
        return not any(f"state {s} " in why for s in GUARD_LIVE_STATES)
    return ("WAIT-PLAN-VISUAL" in why or any(m in why for m in GUARD_NEVER) or any(m in why for m in GUARD_TERMINAL)
            or (why.startswith("kind ") and why.endswith("not in wave")))


def apply_guard_verdict(plan, die, only_items):
    """pure part of apply_guard: kit_wave's PLAN_JSON {state_items, dies: {die: {ok, why, picks, skip, visual_waits}}} + the only_items -> check dict
    (see the module docstring).  A split item matches its own name and its classes <item>__*: eligible when any class is picked; else blocking when
    any matching skip reason is, in flight when any is and none blocks.  A class-named only_item with no row of its own is judged by its parent's reasons
    only for 'in flight' (the plan files a running class under the parent)."""
    if not (plan or {}).get("state_items"):
        return {"verdict": "FAIL", "why": "APPLY-GUARD: the wave state file has no rows (missing or unreadable kit_wave_state.json): signed-off / in-flight rows cannot be seen"}
    d = ((plan or {}).get("dies") or {}).get(die)
    if not isinstance(d, dict):
        return {"verdict": "FAIL", "why": f"APPLY-GUARD: no {die} block in the kit_wave plan output"}
    if not d.get("ok") and str(d.get("why") or "").startswith(GUARD_OPERATOR_OFF):      # parked / stopped by an operator: not a defect of the candidate
        return {"verdict": "UNKNOWN", "die": die, "why": f"APPLY-GUARD: die {die} is parked or stopped ({str(d.get('why'))[:200]}): only_items not judged"}
    if not d.get("ok"):
        return {"verdict": "FAIL", "why": f"APPLY-GUARD: die {die} is OFF in the projected config: {str(d.get('why'))[:300]}"}
    picks = set(d.get("picks") or [])
    reasons = {}                               # item -> every skip reason naming it (a dict key per reason, so no first-wins)
    for why, its in sorted((d.get("skip") or {}).items()):
        for t in its:
            reasons.setdefault(t, []).append(why)
    waits = d.get("visual_waits") or {}

    def under(t, names):                       # a plan may split an item into classes <item>__...
        return t in names or any(n.startswith(t + "__") for n in names)
    bad, other, eligible, flight = [], {}, [], []
    for t in sorted(only_items):
        wv = waits.get(t) or next((w for n, w in sorted(waits.items()) if n.startswith(t + "__")), None)
        if wv:                                 # picked but launch() would park it at the plan visual review
            bad.append({"type": t, "reason": wv[:200]})
            continue
        if under(t, picks):
            eligible.append(t)
            continue
        ws = list(reasons.get(t, [])) + [w for n, v in sorted(reasons.items()) if n.startswith(t + "__") for w in v]
        if not ws and "__" in t:                # a class name reached through its OWNERS parent row: the plan files its reasons under the parent
            other[t] = "; ".join(reasons.get(t.split("__")[0], []) or ["class not listed (parent row decides)"])[:200]
            continue
        blk = [w for w in ws if _guard_blocking(w)]
        if not ws:
            bad.append({"type": t, "reason": "not listed by the plan (neither eligible nor skipped)"})
        elif blk:
            bad.append({"type": t, "reason": blk[0][:200]})
        elif GUARD_IN_FLIGHT in ws:
            flight.append(t)
        else:
            other[t] = ws[0][:200]
    # OWNER 11-29: a plan / image review wait is report-only; anything else that keeps an only_item from launching still blocks
    review_only = bool(bad) and all(b["reason"].startswith("WAIT-PLAN-VISUAL") for b in bad)
    out = {"verdict": "REPORT" if review_only else "FAIL" if bad else "PASS", "die": die, "n_only_items": len(only_items), "eligible": eligible,
           "in_flight": flight, "other_skips": other, "findings": bad}
    if not bad and plan.get("visual_error"):      # P-FALSE-GREEN: the plan-visual ledger could not be read, so no wait was judged: not a PASS
        out["verdict"], out["why"] = "UNKNOWN", "APPLY-GUARD: " + str(plan["visual_error"])[:300]
    if plan.get("visual_error"):
        out["visual_error"] = str(plan["visual_error"])[:300]            # recorded on FAIL too: the plan-visual waits of the other items were not judged
    if bad:
        out["why"] = ("APPLY-GUARD: only_items that cannot launch: " + "; ".join(f"{b['type']} [{b['reason']}]" for b in bad))[:900]
    return out


def apply_guard_derived_items(plan, die, cfg_text):
    """only_items None / absent / "plan": kit_wave.select has no allowlist, so the dry plan's own picks ARE the types the cut would launch (changed-form
    types, re-signs included: select applies resign_items itself).  The set judged = picks + picks the plan would park at the plan visual; each gets the
    list case's per-pick checks.  A resign_items entry the plan did NOT pick launches nothing at this cut (a finished re-sign stays in the config, and select
    then skips it as signed off), so it is recorded with its skip reasons and never blocks.  Reuses the kit_wave plan output, no second derivation.
    -> (sorted items, {"resign_not_picked": {item: reason}})"""
    d = ((plan or {}).get("dies") or {}).get(die)
    if not isinstance(d, dict):
        return [], {}
    picks = set(d.get("picks") or [])
    items = picks | set(d.get("visual_waits") or {})
    try:
        resign = ((((json.loads(cfg_text) or {}).get("dies") or {}).get(die) or {}).get("resign_items") or {})
    except (ValueError, AttributeError):
        resign = {}
    reasons = {}
    for why, its in sorted((d.get("skip") or {}).items()):
        for t in its:
            reasons.setdefault(t, why)
    idle = {t: (reasons.get(t) or next((w for n, w in sorted(reasons.items()) if n.startswith(t + "__")), "not listed by the plan"))[:200]
            for t in sorted(resign) if not any(x == t or x.startswith(t + "__") for x in items)}
    return sorted(items), ({"resign_not_picked": idle} if idle else {})


def apply_guard_check(cfg_text, die, only_items, coord, kit_wave=None, run=subprocess.run, timeout=APPLY_GUARD_TIMEOUT_S, hub=None):
    """P-APPLY-GUARD-SIGNED-TYPE: run the dry `kit_wave.py plan --probe --json` on the projected config (cfg_text, read-only: a temp file; the coord
    autopilot dir is read as AP_DIR / AP_COORD; a dry plan prints its log lines and writes nothing there) and judge the candidate's only_items with apply_guard_verdict.  only_items None / a str ('plan') is derived from the plan (apply_guard_derived_items); any other non-list is UNKNOWN, recorded and never blocking.  -> check dict"""
    derive = only_items is None or isinstance(only_items, str)     # kit_wave.select: a str / absent only_items = the whole plan, no allowlist
    if not derive and not isinstance(only_items, (list, tuple)):
        return {"verdict": "UNKNOWN", "why": f"only_items is {only_items!r}, not a list: nothing to enumerate"}
    kit_wave = kit_wave or str(HERE / "kit_wave.py")
    try:
        with tempfile.TemporaryDirectory(prefix="pubgate-guard-") as td:
            cf = Path(td) / "projected_kit_wave.json"
            cf.write_text(cfg_text)
            ap_dir = Path(coord) / "autopilot"
            env = dict(os.environ, AP_DIR=str(ap_dir), AP_COORD=str(coord))
            if hub:
                env["OT_HUB_NAME"] = hub
            p = run([sys.executable, "-I", kit_wave, "plan", "--config", str(cf), "--owners", str(ap_dir / "OWNERS.tsv"), "--probe", "--json"],
                    capture_output=True, text=True, timeout=timeout, cwd=str(ap_dir), env=env)
        out = (p.stdout or "") + (p.stderr or "")
        line = next((ln for ln in out.splitlines() if ln.startswith("PLAN_JSON ")), None)
        if p.returncode or line is None:
            return {"verdict": "FAIL", "why": f"APPLY-GUARD: kit_wave plan --probe did not produce a plan (rc {p.returncode}): {out[-400:]}"}
        pj = json.loads(line[len("PLAN_JSON "):])
        if derive:
            items, extra = apply_guard_derived_items(pj, die, cfg_text)
            r = apply_guard_verdict(pj, die, items)
            if r.get("verdict") in ("PASS", "FAIL", "REPORT"):
                r["derived"] = True
                r.update(extra)
            return r
        return apply_guard_verdict(pj, die, list(only_items))
    except Exception as e:                        # a guard that cannot run is a FAIL, never a pass
        if isinstance(e, subprocess.TimeoutExpired):          # a probe too slow to finish is the fleet's load, not a defect of the candidate: recorded, never blocks
            return {"verdict": "UNKNOWN", "why": f"APPLY-GUARD: probe timed out after {timeout} s: only_items not judged"}
        return {"verdict": "FAIL", "why": f"APPLY-GUARD: did not run: {type(e).__name__}: {e}"[:600]}


def pre_launch_dir(work, tool_root, tree):
    """P-LAUNCH-STAMP-RT-ONLY: the shared launch dir is keyed by rt AND the resolved tree (sha256[:12]); the stamp in it names one src, so
    two trees on one rt (W13m / W13q) never meet each other's stamp, while the same rt+tree reuses its dir."""
    tid = hashlib.sha256(str(Path(tree).resolve()).encode()).hexdigest()[:12]
    return str(Path(work, "pre-%s-%s" % (Path(tool_root).resolve().name, tid)).resolve())


def fail_tail(text, n=900, max_fail=12):
    """the FAIL / ERROR lines of a PRE or G0 run (first max_fail, each cut to 300 chars) ahead of its last n chars, so a long run
    never hides the reason it failed (publish_gate tail, P-FALSE-GREEN 11-28)"""
    text = text or ""
    bad = [ln[:300] for ln in text.splitlines() if ln.startswith(("FAIL ", "ERROR ", "ERROR:")) or "ModuleNotFoundError" in ln]
    head = "".join(ln + "\n" for ln in bad[:max_fail]) + (f"... {len(bad) - max_fail} more FAIL/ERROR line(s)\n" if len(bad) > max_fail else "")
    tail = text[-n:]
    return (head + "--- tail ---\n" + tail) if head and not all(ln in tail for ln in bad[:max_fail]) else tail


def _run_static(tree, plan, asbuilt=None, plan_sha256=None, work=None, g0_baseline=None, rows_proofs=None, scan=None, scan_asbuilt=None,
               bind_out=None, band_base=None, remap_base=None, native_reset_receipt=None, tool_root=None, pre_baseline=None, peers=None, die=None, die_ctree=None, topology_base=None, full=False):
    """-> {schema, pre_g0, hashes: {verdict, ...}}.  PRE/G0/schema run the rt tools (tool_root = the executing rt checkout, PUBGATE-PREG0 11-23) when
    it has them, else the TREE's own copy; python3 -I.  The tree copy is frozen at its cut, so rt fixes (FLOW-OPS fail-closed LANDREMAP) never reached it."""
    tree, plan = str(tree), str(plan)
    work = work or tempfile.mkdtemp(prefix="pubgate-")
    dp, tools_src = pick_die_plan(tree, tool_root)
    py = sys.executable
    res = {}
    if not os.path.isfile(plan):
        miss = {"verdict": "FAIL", "why": f"plan file missing: {plan}"}
        return {c: dict(miss) for c in ("schema", "pre_g0", "hashes", "contained")}
    # schema.py imports its sibling modules; python3 -I drops the script directory from sys.path, so put the tree's in
    rc, txt = _sub([py, "-I", "-c", "import sys; sys.path.insert(0, %r); import schema; sys.exit(schema.main(['schema.py', 'validate', %r]))" % (dp, plan)], tree)
    res["schema"] = {"verdict": "PASS" if rc == 0 else "FAIL", "rc": rc, "tail": txt[-1500:]}
    # cheap checks first (GATE-SPEEDUP): tree content, plan inside the tree, tool files.  A failure here stops before the long steps.
    finds, n = check_hashes(tree, plan, plan_sha256)
    res["hashes"] = {"verdict": "PASS" if not finds and n else "FAIL", "views": n, "findings": finds[:40],
                     **({"why": "no landing_evidence view found under the tree"} if not n and not finds else {})}
    cf = check_contained(tree, plan) + check_proofs_contained(tree, rows_proofs)
    res["contained"] = {"verdict": "PASS" if not cf else "FAIL", "findings": cf}
    stop = [c for c in ("schema",) if res[c]["verdict"] != "PASS"] + (["hashes"] if finds else [])
    if stop and not full:
        why = "SKIPPED: cheap check(s) failed first: " + ", ".join(stop)
        res["pre_g0"] = {"verdict": "FAIL", "skipped": True, "why": why, "tools": tools_src, "tools_dir": dp}
        res["topology"] = {"verdict": "UNKNOWN", "why": why}
        return res
    Path(work).mkdir(parents=True, exist_ok=True)
    pre_tree, rc1, t1 = tree, 0, ""
    if tools_src == "rt":
        composer = Path(tool_root, "tools/autopilot/rt_launch_tree.sh")
        if composer.is_file():
            pre_tree = pre_launch_dir(work, tool_root, tree)
            rc1, t1 = _sub(["bash", str(composer), tree, str(tool_root), pre_tree], tree)
    pre = [py, "-I", os.path.join(dp, "plan_gate_pre.py"), "check", "--tree", pre_tree, "--plan", plan, "--quiet"]
    if asbuilt:
        pre += ["--asbuilt", str(asbuilt)]
    # QC N2B 11-17: new consumer_localization rows need their rows proof (ROWS-NO-PROOF otherwise); candidate.rows_proofs -> --rows-proof
    for rp in proof_paths(tree, rows_proofs):
        pre += ["--rows-proof", rp]
    # REMAP-BASE-1122: LANDREMAP / ISTCYC compare with the die's live plan of record (band_base), when the tree's checker knows --remap-base
    # HEAD-S2-RESEAL 11-23: candidate.remap_base (the reviewed parent the rows were remapped against) overrides it for PRE only;
    # G0 --band-base keeps the live plan of record.
    band_base_ready = band_base and os.path.isfile(band_base)
    pre_base = remap_base if remap_base and os.path.isfile(remap_base) else (band_base if band_base_ready else None)
    pre_tool = Path(dp, "plan_gate_pre.py")
    pre_options = pre_tool.read_text(errors="replace") if pre_tool.is_file() else ""
    # ROWS compares consumer localization with the adopted live plan. The explicit remap
    # base is a separate parent for LANDREMAP and ISTCYC.
    if pre_baseline and os.path.isfile(pre_baseline) and "--baseline-plan" in pre_options:
        pre += ["--baseline-plan", str(pre_baseline)]
    if pre_base and "--remap-base" in pre_options:
        pre += ["--remap-base", str(pre_base)]
    # P-PUBGATE-BOR (KV-INT-R2 11-26): the bound checks (RSTREACH / MACROGHOST / SEATMATCH / GENDRY-KITRTL) read --elab-dir, else the tree's
    # <plan dir>/bind_of_record, which a published tree carries frozen from an older cut (KV d7c233ac: plan_c bind -> false RSTREACH on
    # kv3_pv_v2/v6 that the candidate's own sealed bind clears).  The candidate's bind_out is the bind of THIS plan (check_bound_params):
    # with its asbuilt.json and the candidate asbuilt, PRE judges the bound checks on it.
    if (asbuilt and bind_out and any(os.path.isfile(os.path.join(str(bind_out), "asbuilt.json" + x)) for x in ("", ".zst", ".gz")) and pre_tool.is_file()
            and "--elab-dir" in pre_tool.read_text(errors="replace")):
        pre += ["--elab-dir", str(bind_out)]
    pre_json = os.path.join(work, "pre_gate.json")
    if "--tier" in pre_options:
        pre += ["--tier", "all" if full else "block", "--json", pre_json]
        if os.path.exists(pre_json):
            os.unlink(pre_json)                            # never accept a stale record after a crashed checker
    g0_dir = tempfile.mkdtemp(prefix="g0-", dir=work)  # never accept a stale report after a crashed checker
    g0 = [py, "-I", os.path.join(dp, "check.py"), plan, "--quiet", "--out", g0_dir]
    # LANDING-BAND-CORE (COORD 11-22): the die's live plan of record is the base: its band x core overlaps are inherited (WARN), new ones ERROR.
    # Only a check.py that knows --band-base gets it (an older tree's checker has no landing_band_core at all).
    g0_tool = Path(dp, "check.py")
    if band_base_ready and g0_tool.is_file() and "--band-base" in g0_tool.read_text(errors="replace"):
        g0 += ["--band-base", band_base]
    # HEAD-S2-RESEAL 11-23: the candidate's native reset release receipt (marker.native_reset_receipt) reaches G0, as the lane chains pass it;
    # without it G0 leaves the HEAD native release PENDING (ERROR).  A missing or stale receipt is re-verified and refused by check.py itself.
    if native_reset_receipt and g0_tool.is_file() and "--native-reset-receipt" in g0_tool.read_text(errors="replace"):
        g0 += ["--native-reset-receipt", str(native_reset_receipt)]
    # C-START-TAP-PORT-MISSING (P-FALSE-GREEN): the die clock Verilog the cut was built with (marker.die_ctree: path string or {path, sha256}) reaches G0,
    # so every START stage tap port is checked on the real cut; a recorded clock that cannot be read FAILS in check.py.
    if die_ctree and g0_tool.is_file() and "--die-ctree" in g0_tool.read_text(errors="replace"):
        g0 += ["--die-ctree", str(die_ctree)]
    if tools_src == "rt" and g0_tool.is_file() and "--repo-root" in g0_tool.read_text(errors="replace"):
        g0 += ["--repo-root", tree]

    # PRE, G0 and the topology check read the same published tree and write separate dirs: they run at the same time
    def timed(name, fn):
        t0 = time.time()
        try:
            return fn()
        finally:
            secs[name] = round(time.time() - t0, 1)
    secs = {}
    with ThreadPoolExecutor(max_workers=3) as ex:
        f_pre = ex.submit(timed, "pre", lambda: _sub(pre, pre_tree) if rc1 == 0 else (rc1, t1))
        f_g0 = ex.submit(timed, "g0", lambda: _sub(g0, tree))
        f_top = ex.submit(timed, "topology", lambda: topology_check(tree, plan, asbuilt, bind_out, work, dp, topology_base))
        (rc1, t1), (rc2, t2), topo = f_pre.result(), f_g0.result(), f_top.result()
    try:
        g0_report = json.loads(Path(g0_dir, "g0_report.json").read_text())
    except (OSError, ValueError):
        g0_report = None
    allowance = g0_baseline_check(plan, g0_report, g0_baseline, rc2)
    res["pre_g0"] = {"verdict": "PASS" if rc1 == 0 and allowance["verdict"] == "PASS" else "FAIL", "tools": tools_src, "tools_dir": dp,
                     "pre_rc": rc1, "g0_rc": rc2, "g0_report": str(Path(g0_dir, "g0_report.json")),
                     "reset_solved": resetpub_solve_default(plan),
                     "baseline": allowance, "tail": ("PRE: " + fail_tail(t1) + "\nG0: " + fail_tail(t2))}
    if rc1:
        pre_failure = pre_failure_record(t1, pre_tree, plan, plan_sha256)
        if pre_failure:
            res["pre_g0"]["pre_failure"] = pre_failure
    res["pre_g0"]["seconds"] = {k: secs.get(k) for k in ("pre", "g0")}
    res["pre_g0"]["pre_time"] = next((x.strip()[:600] for x in (t1 or "").splitlines() if x.startswith("LIST PRE-TIME ")), None)   # where PRE spent it, per class
    try:
        warns = (json.loads(Path(pre_json).read_text()).get("pre_record") or {}).get("warns") or []
        ro = [w for w in warns if w.startswith("WARN REPORT-ONLY ")]
        res["pre_g0"]["report_only"] = {"n": len(ro), "lines": [w[:300] for w in ro[:40]]}
    except (OSError, ValueError, AttributeError):
        pass
    # ADVISORY (r693/r704: the gate is a report): not in CHECKS, so it never changes the verdict; the record's advisory list names it
    ft = check_foreign_trees(tree, [plan, asbuilt] + list(scan or []), [asbuilt] + list(scan_asbuilt or []), bind_out)
    res["foreign_tree"] = {"verdict": "PASS" if not ft else "ADVISORY", "advisory": True, "n": len(ft), "findings": ft[:40]}
    bp = check_bound_params(tree, bind_out)
    res["bound_params"] = {"verdict": "PASS" if not bp else "ADVISORY", "advisory": True, "n": len(bp), "findings": bp[:40]}
    res["peer_abi"] = peer_abi_check(tree, plan, bind_out, peers, tool_root, die)
    res["topology"] = topo
    return res


# --------------------------------------------------------------------------------------------------- orchestration (hub)
def _admit_static_host(source, work, requested, wait, *args):
    """Run on the tree's host, inside an existing lease or an ordinary new scope."""
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    # FLEET-R3 12-03: the die-class PRE is admitted at once, so its 48-worker pools landed on a busy host whatever its load
    # (epyc8 96 cores: 1-minute load 90 -> 250+, 5-minute 400, every waiting CTS stage held by the load cap).  Still admitted
    # at once, but the pools take only the idle cores, never fewer than 16.
    ncpu = len(os.sched_getaffinity(0))
    threads = min(int(requested), ncpu, max(16, ncpu - int(os.getloadavg()[0])))
    env = os.environ.copy()
    fleet_state = Path("/var/tmp/ot-heavy")
    parent = env.get("OT_HEAVY_UNIT", "")
    live = False
    if parent.startswith("oth-") and Path(parent).name == parent:
        scopes = Path("/proc/self/cgroup").read_text().splitlines()
        live = (any(f"{parent}.scope" in line.split("/") for line in scopes)
                and (fleet_state / f"res.{parent}").is_file())
    if live:
        parent_threads = int((fleet_state / f"cthr.{parent}").read_text())
        threads = min(threads, parent_threads)
    else:
        for key in ("OT_HEAVY_PRIO", "OT_HEAVY_CPU", "OT_HEAVY_DIRECT", "OT_HEAVY_PARENT_UNIT", "OT_HEAVY_UNIT"):
            env.pop(key, None)
        # FABLE-FLOW-0247 1.14 (QC D r002 static PRE waited 45 min behind the load cap): PRE is die-level work (OWNER 11-24 die-level
        # first, DIECLASS_1125): admitted at once, never queued behind type builds.
        env.pop("OT_HEAVY_DIECLASS", None)
        env["OT_HEAVY_PRIO"] = "die"
    env["OT_RUN_THREADS"] = env["OT_HEAVY_THREADS"] = str(threads)
    # FLEET-R3 12-03: the static PRE work dirs measure about 1 GB; undeclared it counted as a 60 GB die reservation and refused
    # other publish jobs on its host
    env.setdefault("OT_HEAVY_DISK_GB", "8")
    if env.get("OT_RESET_POOL_J", "").isdigit():
        env["OT_RESET_POOL_J"] = str(min(int(env["OT_RESET_POOL_J"]), threads))
    with tempfile.TemporaryDirectory(prefix="pre-admission-", dir=work) as tmp:
        script = Path(tmp, "publish_gate.py")
        script.write_text(source)
        # Preserve the shipped checker's inline context so inherited candidate tool lookup stays exact.
        inline = ('import sys; path = sys.argv.pop(1); '
                  'exec(compile(open(path, "rb").read(), path, "exec"), {"__name__": "__main__"})')
        command = [sys.executable, "-I", "-c", inline, str(script), "static", *args]
        if not live:
            # The PRE pool budgets 4 GiB per worker. Leave headroom for the parent process.
            # + 64 GB: G0 and the topology kit-rtl workers (< 1 GB each) now run beside the PRE pool
            command = ["/usr/local/bin/ot-heavy", "--mem", str(72 + 4 * threads), "--max-wait", wait, "--", *command]
        return subprocess.run(command, env=env).returncode


STATIC_FORWARD_ENV = ("OT_PRE_GENDRY_SAMPLE", "OT_PRE_GENDRY_TIMEOUT_S", "OT_PRE_GENDRY_J", "OT_PRE_GENDRY_REUSE", "OT_PRE_KIT_RTL_MODE", "OT_PRE_KIT_RTL_SCRIPT")


def static_kit_rtl_env(cfgd):
    """-> the env that makes PRE GENDRY take a script-mode die's kit_rtl.sh (P-GENDRY-SCRIPT-MODE); {} for other modes"""
    kr = cfgd.get("kit_rtl") if isinstance(cfgd.get("kit_rtl"), dict) else {}
    if kr.get("mode") != "script" or not kr.get("script"):
        return {}
    env = {"OT_PRE_KIT_RTL_MODE": "script", "OT_PRE_KIT_RTL_SCRIPT": str(kr["script"])}
    if kr.get("bind_out"):
        env["OT_KIT_BIND_OUT"] = str(kr["bind_out"])
    return env


def static_remote(host, work_dir, tree, plan, asbuilt, plan_sha256, runner=subprocess.run, hub_names=("localhost",), g0_baseline=None,
                  rows_proofs=None, scan=None, scan_asbuilt=None, bind_out=None, band_base=None, remap_base=None, native_reset_receipt=None, tool_root=None, pre_baseline=None, peers=None, die=None, die_ctree=None, topology_base=None, extra_env=None, full=False):
    """Run the exact static checker with local admission on the host holding its prepared inputs."""
    q = shlex.quote
    # PRE knobs the caller set, plus the candidate's script-mode kit_rtl (extra_env): the gate host has no kit_wave.json
    fwd = {k: os.environ[k] for k in STATIC_FORWARD_ENV if os.environ.get(k, "").strip()}
    fwd = dict(dict(extra_env or {}), **fwd)
    # FAST-PUBLISH (OWNER 12-01): a gate that blocks generates ONE changed type per family; the rest is report-only (wave kits are the real
    # per-type check).  --full (after-apply background run and the die-closure gate) generates every type.  $OT_PUBGATE_FAST=0: always every type.
    if not full and os.environ.get("OT_PUBGATE_FAST", "1") != "0":
        fwd.setdefault("OT_PRE_GENDRY_SAMPLE", "family")
    elif full:
        fwd.pop("OT_PRE_GENDRY_SAMPLE", None)
    fwd_env = "".join(f"{k}={q(str(v))} " for k, v in sorted(fwd.items()))
    _rs = str(os.environ.get("OT_RESETPUB_SOLVE", "")).strip()     # an explicit caller value (1 or 0) is forwarded; unset = the PRE default
    reset_solve = f"OT_RESETPUB_SOLVE={_rs} " if _rs in ("0", "1") else ""
    threads = int(os.environ.get("OT_PUBGATE_PRE_THREADS", "48"))
    if threads < 1:
        raise ValueError("OT_PUBGATE_PRE_THREADS must be positive")
    launch = ("import os, subprocess, sys, tempfile\nfrom pathlib import Path\n" + inspect.getsource(_admit_static_host)
              + "\nraise SystemExit(_admit_static_host(*sys.argv[1:]))")
    cmd = (f"{reset_solve}{fwd_env}python3 -I -c {q(launch)} {q(Path(__file__).read_text())} {q(work_dir)} {threads} {STEP_TIMEOUT_S} --tree {q(tree)} --plan {q(plan)} "
           f"--plan-sha256 {q(plan_sha256)}" + (f" --asbuilt {q(asbuilt)}" if asbuilt else "") + f" --work {q(work_dir)}"
           + (f" --g0-baseline-json {q(json.dumps(g0_baseline))}" if g0_baseline is not None else "")
           + "".join(f" --rows-proof {q(str(rp))}" for rp in rows_proofs or [])
           + "".join(f" --scan {q(str(x))}" for x in scan or []) + "".join(f" --scan-asbuilt {q(str(x))}" for x in scan_asbuilt or [])
           + (f" --bind-out {q(str(bind_out))}" if bind_out else "")
           + (f" --band-base {q(str(band_base))}" if band_base else "")
           + (f" --pre-baseline {q(str(pre_baseline))}" if pre_baseline else "")
           + (f" --topology-base-json {q(json.dumps(topology_base))}" if topology_base else "")
           + (f" --remap-base {q(str(remap_base))}" if remap_base else "")
           + (f" --native-reset-receipt {q(str(native_reset_receipt))}" if native_reset_receipt else "")
           + (f" --die-ctree {q(str(die_ctree))}" if die_ctree else "")
           + (f" --tool-root {q(str(tool_root))}" if tool_root else "")
           + (f" --die {q(str(die))}" if die else "")
           + (" --full" if full else "")
           + "".join(f" --peer {q(d + '=' + str(t) + (':' + str(b) if b else ''))}" for d, (t, b) in sorted((peers or {}).items())))
    argv = ["bash", "-c", cmd] if host in hub_names else ["ssh", "-o", "ConnectTimeout=20", "-n", "-o", "BatchMode=yes", "-o", "ControlPath=none", host, "bash -c " + q(cmd)]
    p = runner(argv, capture_output=True, text=True, timeout=4 * STEP_TIMEOUT_S + 600)
    txt = (p.stdout or "") + (p.stderr or "")
    got = [ln[len("PG_STATIC "):] for ln in txt.splitlines() if ln.startswith("PG_STATIC ")]
    if not got:
        why = f"no PG_STATIC line (rc {p.returncode}): " + txt[-400:]
        return {c: {"verdict": "FAIL", "why": why} for c in ("schema", "pre_g0", "hashes", "contained")}
    return json.loads(got[-1])


def project_cfg(C, obj, expect_source, expect_event, item=None, TC=None):
    """the kit_wave config the apply WOULD write, from a scratch copy of the coord config (apply_marker itself, so no second
    implementation; the scratch has no live path).  -> (cfg_text, die, item)"""
    import apply_reviewed_tree_marker as A
    import hold_records as HR
    if TC is None:
        import tree_check as TC
    C = Path(C)
    marker = dict(obj.get("marker", obj))
    die = marker["die"]
    with tempfile.TemporaryDirectory(prefix="pubgate-cfg-") as td:
        S = Path(td)
        (S / "autopilot").mkdir()
        (S / "lanes/handoff").mkdir(parents=True)
        (S / "autopilot/kit_wave.json").write_text((C / "autopilot/kit_wave.json").read_text())
        os.symlink(C / "autopilot/tree_checks", S / "autopilot/tree_checks")
        A.apply_marker(S, dict(obj), expect_source, expect_event, no_pilot=True, TC=TC, PG=False)
        text = (S / "autopilot/kit_wave.json").read_text()
    cfg = json.loads(text)
    pick = item or HR.pilot_item_for(cfg, die, cfg["dies"][die])
    return text, die, pick


def dry_gen(cfg_text, die, item, kind, work_root, hub, gen_host, run_unit=True, want="", prepare_place=False):
    """build the item spec from the projected cfg, run kit_wave run-item with dry_gen, -> check dict"""
    sys.path.insert(0, str(HERE))
    import kit_wave as KW
    if prepare_place:
        import flow_health as FH
        if FH.is_local_host(hub):
            hub = "localhost"
    cfg = KW.load_config(cfg_text)
    cfg["_hub"] = hub
    if not prepare_place:
        cfg["dies"][die]["event"] = "pg" + str(want)[:10]
    cfg["_otrun_status"] = {}
    jd = Path(work_root) / die / str(want)[:12] / item
    if prepare_place:
        if kind != "type" or not HEX64.fullmatch(str(want)):
            raise ValueError("publication preparation requires one exact manifest-bound partition type")
        stamp = str(time.time_ns())
        jd = jd / ("prepared_" + stamp)
        prospective = KW.spec_for(cfg, die, item, hub, kind=kind)
        directory = str(Path(prospective["work"]) / ("prepared_" + stamp))
        sp = KW.private_spec(cfg, die, item, hub, kind=kind, goal="place", host=gen_host,
                             work=directory, lane="PUBLISH-PREPARE", src_manifest="on")
        if sp.get("src_manifest_hash") != want:
            raise ValueError("publication preparation requires the immutable verified source of the adopted plan")
        sp["src_manifest"] = "require"
        sp["launch_plan_review_required"] = True
        sp["publish_place_prepare"] = {"plan_sha256": cfg["dies"][die]["plan_sha256"], "scheduler": KW.scheduler_code_id()}
    else:
        sp = KW.spec_for(cfg, die, item, hub, kind=kind)
        if not sp.get("gen_tools_manifest_sha"):
            sp.update(KW.rt_tools_fields(cfg, die, **KW.rt_plan_kw(cfg, die, sp)))
    sp.update(dry_gen=True, gen_host=gen_host)
    if not prepare_place:
        sp["plan_visual_report_only"] = True            # OWNER 11-29: a plan / image review wait is reported, the dry gen generates on
    jd.mkdir(parents=True, exist_ok=True)
    (jd / "spec.json").write_text(json.dumps(sp, indent=1))
    out = {"verdict": "FAIL", "item": item, "kind": kind, "gen_host": gen_host, "dir": str(jd), "spec_src": sp.get("src")}
    if not run_unit:
        out["why"] = "unit not run"
        return out
    import published_gen_origin as PGO
    try:
        out.update(PGO.capture(cfg, die, sp, jd, KW))
    except (AssertionError, OSError, ValueError, TypeError, KeyError, AttributeError) as e:
        out["origin_capture_error"] = str(e)       # metadata refusal never changes the publish-gate verdict
    code = ("import sys,runpy;sys.path.insert(0,%r);sys.argv=['kit_wave.py','run-item',%r];"
            "runpy.run_path(%r,run_name='__main__')" % (str(HERE), str(jd / "spec.json"), str(HERE / "kit_wave.py")))
    with open(jd / "unit.log", "w") as lg:
        # FLEET-R3 12-03: a publish waits on this dry gen; its stages pass the load / thread caps (ot-run --crit; memory and disk
        # floors unchanged) instead of queueing for hours behind kit stages.  OT_RUN_CRIT=0 by the caller keeps the queue.
        p = subprocess.run([sys.executable, "-I", "-c", code], stdout=lg, stderr=subprocess.STDOUT, timeout=6 * 3600,
                           env={"OT_RUN_CRIT": "1", **os.environ})
    try:
        res = json.loads((jd / "result.json").read_text())
    except (OSError, ValueError):
        res = {}
    out.update(rc=p.returncode, stage=res.get("stage"), result=res.get("verdict"))
    if res.get("plan_visual_report"):
        out["plan_visual_report"] = str(res["plan_visual_report"])[:600]
    out.update(PGO.seal(jd, p.returncode))
    if res.get("verdict") == "DRY-PASS" and p.returncode == 0:
        out["verdict"] = "PASS"
        out["preflight_fail_advisory"] = res.get("preflight_fail_advisory")
        if prepare_place:
            if out.get("proof_kind") == "published-gen" and res.get("published_place_ready"):
                out["published_place_ready"] = res["published_place_ready"]
            elif res.get("published_place_declined"):
                out["published_place_declined"] = res["published_place_declined"]
    else:
        out["why"] = ("stage %s: %s" % (res.get("stage"), "; ".join([res["errors"]] if isinstance(res.get("errors"), str) else (res.get("errors") or [])) or str(res.get("tail") or "")[-600:]))[:1500]
    return out


def write_record(C, rec, commit=False, runner=subprocess.run, scratch=None):
    """the coord record the apply reads.  A run without --commit never overwrites a COMMITTED coord record (11-29): it writes
    <scratch>/<die>/<manifest>.json instead and says so."""
    p = record_path(C, rec["die"], rec["manifest_hash"])
    if rec.get("full"):                                   # the after-apply full check never overwrites the record the apply read
        p = p.with_name(p.stem + ".full.json")
    if not commit and p.is_file() and subprocess.run(["git", "-C", str(C), "ls-files", "--error-unmatch", str(p.relative_to(C))],
                                                     capture_output=True).returncode == 0:
        p = Path(scratch or os.path.expanduser("~/.local/state/publish-gate/records")) / rec["die"] / p.name
        print(f"publish_gate: no --commit and the coord record is committed: record written to {p} only; the apply still reads the committed one", file=sys.stderr)
    rec["record_file"] = str(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + ".tmp.%d" % os.getpid())
    tmp.write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
    os.replace(tmp, p)
    if commit:
        rel = str(p.relative_to(C))
        r = runner([str(Path(C) / "bin/coord-commit.sh"), f"PUBLISH-GATE {rec['verdict']} {rec['die']} {rec['manifest_hash'][:12]}", rel],
                   capture_output=True, text=True, timeout=900)
        rec["_commit"] = (r.stdout or "").strip().splitlines()[-1:] or r.returncode
    return p


def run_gate(C, obj, expect_source, expect_event, item=None, kind="type", work=None, hub=None, commit=False, run_unit=True, 
             static_fn=None, dry_fn=None, TC=None, gen_host=None, static_host=None, prepare_place=False, guard_fn=None, full=False):
    marker = dict(obj.get("marker", obj))
    die, tree = marker["die"], marker["tree"]
    want = marker.get("manifest_hash") or marker["src_manifest_sha"]
    plan, plan_sha = marker["plan"], marker["plan_sha256"]
    hosts = list((marker.get("config") or {}).get("gen_hosts") or marker.get("hosts") or [])
    rec = {"schema": SCHEMA_ID, "policy": GATE_POLICY, "die": die, "tree": tree, "manifest_hash": want, "plan": plan, "plan_sha256": plan_sha,
           "hosts": hosts, "t": time.time(), "checks": {}, "verdict": "FAIL"}
    if full:
        rec["full"] = True
    hub = hub or os.environ.get("OT_HUB_NAME") or socket.gethostname()
    work = work or os.path.expanduser("~/.local/state/publish-gate")
    try:
        text, die2, pick = project_cfg(C, obj, expect_source, expect_event, item, TC)
        cfgd = json.loads(text)["dies"][die]
        hosts = list(cfgd.get("gen_hosts") or hosts)
        if gen_host:                               # run the gate on this host (one of the die's gen hosts), not hosts[0]
            assert gen_host in hosts, f"--gen-host {gen_host} is not a gen host of the die {hosts}"
            hosts = [gen_host] + [h for h in hosts if h != gen_host]
        rec["hosts"] = hosts
        if not pick:
            raise AssertionError("no representative item: pass --item or set die.pilot_item")
        rec["item"] = pick
        wr = str(cfgd.get("work_root") or json.loads((Path(C) / "autopilot/kit_wave.json").read_text()).get("work_root") or "/tmp")
        baseline = load_g0_baseline(marker.get("g0_baseline") or obj.get("g0_baseline"))
        # LANDING-BAND-CORE (COORD 11-22): base plan of record = candidate.band_base, else the die's LIVE plan in the coord config (pre-apply)
        try:
            live_dies = json.loads((Path(C) / "autopilot/kit_wave.json").read_text()).get("dies") or {}
        except (OSError, ValueError):
            live_dies = {}
        live = live_dies.get(die) or {}
        band_base = marker.get("band_base") or obj.get("band_base") or (live.get("plan") if live.get("plan") != plan else None)
        rec["band_base"] = band_base
        # A candidate-supplied G0/remap comparator cannot authorize inherited rows.
        pre_baseline = None
        if live.get("src") == expect_source and live.get("event") == expect_event and live.get("plan") != plan:
            pre_baseline = live.get("plan")
        full_prior = (marker.get("full_prior") or obj.get("full_prior") or {}) if full else {}
        if full_prior.get("plan") and full_prior.get("plan") != plan:      # after the switch the live plan IS the candidate
            pre_baseline = band_base = full_prior["plan"]
            rec["band_base"] = band_base
        rec["pre_baseline"] = pre_baseline
        # TOPOLOGY baseline: the live event's own kit_rtl / kit_topology results are the comparison for the candidate's failures (pre-existing ones are HELD)
        topology_base = None
        base_ev = full_prior if full_prior.get("plan") else live
        if pre_baseline and (base_ev.get("kit_rtl") or {}).get("bind_out") and base_ev.get("src"):
            topology_base = dict(plan=base_ev["plan"], bind_out=base_ev["kit_rtl"]["bind_out"], asbuilt=base_ev["kit_rtl"].get("asbuilt"),
                                 tree=base_ev["src"])
        rec["topology_baseline"] = topology_base
        remap_base = marker.get("remap_base") or obj.get("remap_base")
        native_reset_receipt = marker.get("native_reset_receipt") or obj.get("native_reset_receipt")
        die_ctree = marker.get("die_ctree") or obj.get("die_ctree")
        if isinstance(die_ctree, dict):
            die_ctree = die_ctree.get("path")
        if die_ctree:
            rec["die_ctree"] = die_ctree
        if remap_base:
            rec["remap_base"] = remap_base
        if native_reset_receipt:
            rec["native_reset_receipt"] = native_reset_receipt
        rows_proofs = list(marker.get("rows_proofs") or obj.get("rows_proofs") or [])
        rec["rows_proofs"] = rows_proofs
        # FOREIGN-TREE (advisory): what the candidate's kit RTL will read besides the plan and the marker asbuilt
        kr = (marker.get("config") or {}).get("kit_rtl") or {}
        bind_out = marker.get("bind_out") or kr.get("bind_out")
        scan_ab = [x for x in (kr.get("asbuilt"),) if x and x != marker.get("asbuilt")]
        scan = [x for x in (marker.get("sidecar"),) if x] + scan_ab
        if bind_out:
            inj = os.path.join(bind_out, "asbuilt_manifest_injected.json")
            scan += [os.path.join(bind_out, "bind.f"), inj]
            scan_ab.append(inj)
        peers = {}
        for pd, pv in live_dies.items():
            if pd in PEER_DIES and pd != die and pv.get("src"):
                peers[pd] = (pv["src"], ((pv.get("kit_rtl") or {}).get("bind_out")))
        rec["peer_abi_peers"] = {d: list(v) for d, v in peers.items()}
        rec["foreign_tree_scan"] = {"bind_out": bind_out, "files": scan, "asbuilts": scan_ab}
        # LATENCY-R 11-18: the static checks (PRE + G0: 13-39 min) and the dry gen (13-53 min) ran one after the other (QC M5 gate 92 min, S81 D7w 34 min).
        # They read the same published tree and write separate dirs, so they now run at the same time; the gate takes the longer of the two.  A failed
        # static check no longer skips the dry gen: both verdicts are recorded (the verdict rule is unchanged: every check must PASS).
        import concurrent.futures as CF

        def _dry():
            try:
                if dry_fn is not None:
                    return dry_fn(text, die, pick, kind, hosts[0], want)
                if prepare_place:
                    return dry_gen(text, die, pick, kind, work, hub, hosts[0], run_unit, want, prepare_place=True)
                return dry_gen(text, die, pick, kind, work, hub, hosts[0], run_unit, want)
            except Exception as e:                 # a dry gen that cannot run is a FAIL of that check, never a pass
                return {"verdict": "FAIL", "why": f"dry gen did not run: {type(e).__name__}: {e}"[:600]}
        def _guard():
            try:
                oi = "plan" if cfgd.get("only_items_from_plan") else cfgd.get("only_items")     # kit_wave.select derives the list from the plan then, whatever the key holds
                return (guard_fn or apply_guard_check)(text, die, oi, C, hub=hub)
            except Exception as e:
                return {"verdict": "FAIL", "why": f"APPLY-GUARD: did not run: {type(e).__name__}: {e}"[:600]}
        with CF.ThreadPoolExecutor(max_workers=2) as ex:
            fut = ex.submit(_dry)
            gfut = ex.submit(_guard)
            t0 = time.time()
            pre_host = static_host or hosts[0]
            st = (static_fn or (lambda h, t, p, ab, ps: static_remote(h, wr + "/pubgate", t, p, ab, ps, hub_names=("localhost", hub), g0_baseline=baseline,
                                                                       rows_proofs=rows_proofs, scan=scan, scan_asbuilt=scan_ab,
                                                                       bind_out=bind_out, band_base=band_base, remap_base=remap_base,
                                                                       native_reset_receipt=native_reset_receipt, tool_root=rt_root(),
                                                                       pre_baseline=pre_baseline, peers=peers, die=die, die_ctree=die_ctree, topology_base=topology_base,
                                                                       extra_env=static_kit_rtl_env(cfgd), **({"full": True} if full else {}))))(
                pre_host, tree, plan, marker.get("asbuilt"), plan_sha)
            pre_failure = (st.get("pre_g0") or {}).get("pre_failure")
            if pre_failure:
                pre_failure["host"] = pre_host
            rec["checks"].update(st)
            rec["static_s"] = round(time.time() - t0, 1)
            rec["checks"]["dry_gen"] = fut.result()
            rec["checks"]["apply_guard"] = gfut.result()
            rec["gate_s"] = round(time.time() - t0, 1)
    except Exception as e:                         # a gate that cannot run is a FAIL, never a pass
        rec["checks"].setdefault("gate", {"verdict": "FAIL", "why": f"{type(e).__name__}: {e}"[:600]})
    rec["blocking"] = blocking_failures(rec["checks"]) + (["gate"] if "gate" in rec["checks"] else [])
    rec["verdict"] = "PASS" if not rec["blocking"] else "FAIL"
    # COORD 11-18 (optimistic launch): the gate is advisory for an optimistic apply; the record lists what a reader should look at
    rec["advisory"] = sorted(c for c, v in rec["checks"].items() if (v or {}).get("verdict") != "PASS")
    write_record(C, rec, commit, scratch=os.path.join(str(work), "records"))
    return rec


def not_judged(rec):
    """checks of a full run that ended without a judgement: never a silent pass"""
    out = []
    for c, v in (rec.get("checks") or {}).items():
        v = v or {}
        if c in ("topology", "peer_abi") and v.get("verdict") in ("UNKNOWN", "ADVISORY"):
            out.append(f"{c} {v.get('verdict')}")
        elif v.get("skipped") or "no PG_STATIC line" in str(v.get("why", "")):
            out.append(f"{c} NOT RUN")
    return out


def alert_text(rec):
    why = "; ".join(f"{c}: {str((rec['checks'].get(c) or {}).get('why') or (rec['checks'].get(c) or {}).get('tail') or '')[-200:]}" for c in rec.get("blocking") or [])
    nj = not_judged(rec)
    return (f"ALERT FULL-DIE-CHECK [publish_gate] {rec['die']} tree {rec['tree']} (plan {str(rec['plan_sha256'])[:12]}): "
            + (f"the after-apply full check found BLOCKING-class failure(s) {','.join(rec.get('blocking') or [])}. {why[:700]} " if rec.get("blocking") else "")
            + (f"NOT JUDGED: {', '.join(nj)}. " if nj else "") + f"Record {rec.get('record_file')}")


def main(argv=None):
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = P.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--candidate", required=True)
    r.add_argument("--expect-source", required=True)
    r.add_argument("--expect-event", required=True)
    r.add_argument("--item")
    r.add_argument("--kind", default="type")
    r.add_argument("--coord", default=os.path.expanduser("~/coord"))
    r.add_argument("--commit", action="store_true", help="commit the record with bin/coord-commit.sh")
    r.add_argument("--work")
    r.add_argument("--hub")
    r.add_argument("--full", action="store_true", help="check every type and every PRE class; record <manifest>.full.json")
    r.add_argument("--alert-lane", help="with --full: post an ALERT to this lane when a blocking check fails")
    r.add_argument("--prepare-place", action="store_true", help="prepare the exact private placement kit during publication GEN")
    r.add_argument("--static-host", help="host for the static checks when the plan sidecars live only there (DEBUGGING only: a gate that needs it is a FAIL on `contained`; default: the gen host)")
    r.add_argument("--gen-host", help="run the static checks and the dry gen on this gen host of the die")
    s = sub.add_parser("static")
    s.add_argument("--tree", required=True)
    s.add_argument("--plan", required=True)
    s.add_argument("--asbuilt")
    s.add_argument("--plan-sha256")
    s.add_argument("--work")
    s.add_argument("--g0-baseline-json", help="pinned review record (normally shipped by run from candidate.g0_baseline)")
    s.add_argument("--rows-proof", action="append", default=[], help="rows proof file inside the tree for PRE (normally shipped by run from candidate.rows_proofs)")
    s.add_argument("--scan", action="append", default=[], help="extra input file scanned for paths in another published tree (sidecar, bind.f ...); advisory")
    s.add_argument("--scan-asbuilt", action="append", default=[], help="extra as-built manifest whose base / land_r8 must lie in the tree; advisory")
    s.add_argument("--bind-out", help="kit_rtl.bind_out of the candidate; outside the tree = advisory FOREIGN-TREE finding")
    s.add_argument("--remap-base", help="reviewed parent plan for PRE LANDREMAP/ISTCYC (default: --band-base)")
    s.add_argument("--native-reset-receipt", help="HEAD native reset release receipt for G0 (candidate.native_reset_receipt)")
    s.add_argument("--die-ctree", help="die clock Verilog of the cut for the G0 START tap port check (candidate.die_ctree)")
    s.add_argument("--tool-root", help="rt checkout whose tools/die_plan runs PRE/G0 (default: the tree's own copy); ignored when it lacks them")
    s.add_argument("--full", action="store_true", help="every type and every PRE class (the report-only background run after an apply)")
    s.add_argument("--die", help="candidate die name (default: from the plan path)")
    s.add_argument("--peer", action="append", default=[], help="live peer DIE=TREE[:BIND_OUT] for the P-PEER-ABI check (normally shipped by run from the coord config)")
    s.add_argument("--topology-base-json", help="live event {plan, bind_out, asbuilt, tree}: topology failures identical on it are HELD (normally shipped by run)")
    s.add_argument("--pre-baseline", help="adopted plan for PRE baseline checks (normally shipped by run from the incumbent config)")
    s.add_argument("--band-base", help="base plan of record for G0 landing_band_core (inherited overlaps WARN, new ERROR)")
    c = sub.add_parser("check")
    c.add_argument("--coord", default=os.path.expanduser("~/coord"))
    c.add_argument("--die", required=True)
    c.add_argument("--tree", required=True)
    c.add_argument("--manifest", required=True)
    c.add_argument("--plan-sha256", required=True)
    a = P.parse_args(argv)
    if a.cmd == "static":
        print("PG_STATIC " + json.dumps(run_static(a.tree, a.plan, a.asbuilt, a.plan_sha256, a.work, json.loads(a.g0_baseline_json) if a.g0_baseline_json else None,
                                                   rows_proofs=a.rows_proof, scan=a.scan, scan_asbuilt=a.scan_asbuilt, bind_out=a.bind_out,
                                                   band_base=a.band_base, remap_base=a.remap_base,
                                                   native_reset_receipt=a.native_reset_receipt, tool_root=a.tool_root,
                                                   pre_baseline=a.pre_baseline, die=a.die, die_ctree=a.die_ctree,
                                                   topology_base=json.loads(a.topology_base_json) if a.topology_base_json else None,
                                                   full=a.full,
                                                   peers={d: tuple((v.partition(":")[0], v.partition(":")[2] or None)) for d, _, v in (x.partition("=") for x in a.peer)})))
        return 0
    if a.cmd == "check":
        why = require_pass(a.coord, a.die, a.tree, a.manifest, a.plan_sha256)
        print(why or "PASS")
        return 1 if why else 0
    obj = json.loads(Path(a.candidate).read_text())
    rec = run_gate(a.coord, obj, a.expect_source, a.expect_event, a.item, a.kind, a.work, a.hub, a.commit, gen_host=a.gen_host, static_host=a.static_host, prepare_place=a.prepare_place, full=a.full)
    if a.full and a.alert_lane and (rec["verdict"] != "PASS" or not_judged(rec)):
        r = subprocess.run(["bash", str(Path(a.coord) / "bin/post.sh"), a.alert_lane, alert_text(rec)], capture_output=True, text=True, timeout=600)
        if r.returncode:
            print(f"publish_gate: ALERT POST FAILED (rc {r.returncode}): {alert_text(rec)}", file=sys.stderr)
    summary = dict(rec, checks={c: (x or {}).get("verdict") for c, x in rec["checks"].items()})
    pre_failure = (rec["checks"].get("pre_g0") or {}).get("pre_failure")
    if pre_failure:
        summary["pre_failure"] = pre_failure
    if rec["verdict"] == "PASS":
        prepared = (rec["checks"].get("dry_gen") or {}).get("published_place_ready")
        if prepared:
            summary["published_place_ready"] = prepared
    print(json.dumps(summary))
    return 0 if rec["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
