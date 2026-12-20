#!/usr/bin/env python3
"""apply_cabind_settle_sync.py PLAN SIDECAR (OUT | --replace) --settle N --expect-plan-sha256 SHA
                                --expect-sidecar-sha256 SHA --why TEXT

KV-PV-REBUILD / KVPVR-SETTLE 2026-12-19 (COORD order 12-19).  Syncs ONE field of a live, non-git plan of record,
clock.landing_network.count_aligned_bind.root_settle_cycles, to the value its landing sidecar already carries in
count_aligned.root_settle_cycles, so plan_gate_pre CABIND passes without --skip CABIND.

Why (EXTRACTED 2026-12-18 on epyc7/epyc10/epyc13, all three byte-identical):
  * the counted KV plan of record plan_row_KV-AREA-C5.json (sha256 8357b39a4765..., adopted_plans.json "qwen_kvsys") has
    count_aligned_bind = {root: hub_C, pad: 0, root_settle_cycles: 763, schema: opentallas.count_align_bind.v2};
  * its sidecar sidecar_kvdie_row6_1201.json (sha256 3c1b7044a233...) has count_aligned.root_settle_cycles = 796, and the
    bound RTL instantiates ot_dp_landing_root #(.SETTLE(796)) u_cland_origin (kv3_hub_C_part.sv);
  * 763 is that sidecar's boot_budget.ready_at_glue_max_cycles -- the ready bound, copied into the plan and never re-synced
    (kv_arm_fix.py: the plan's count_aligned_bind.root_settle_cycles "follows" the sidecar's);
  * plan_gate_pre.check_cabind on that pair gives exactly one FAIL: "count_aligned_bind root_settle_cycles plan 763 !=
    sidecar 796".  START-SETTLE reads the sidecar's 796, not the plan's, so its verdict does not move.

The pattern is apply_type_m9_grant_override.py (ed5217454ba): a receipted tool that changes nothing but the one field and
refuses otherwise.  Refuses (rc 1 or 2, writes nothing) unless ALL of:
  * PLAN's and SIDECAR's sha256 equal --expect-plan-sha256 / --expect-sidecar-sha256 (no applying to a file that moved);
  * --settle equals the sidecar's count_aligned.root_settle_cycles (the value is the sidecar's, not the caller's);
  * --settle >= the START-SETTLE ready bound (plan_gate_pre.start_settle_bound at the sidecar's own
    collector.boot_budget.raw_reset_release_max_cycles; 796 at release 447 for sidecar_kvdie_row6_1201), and the sidecar
    carries the boot budget to compute it;
  * the plan's count_aligned_bind exists, its root_settle_cycles differs from --settle, and every OTHER key of it already
    equals the sidecar's (syncing one field must be what makes CABIND's count_aligned_bind equality hold);
  * the file is the compact form (json.dumps(separators=(",", ":")) + "\\n") and re-serialises byte for byte, so the
    output differs from the input only in that one number's digits;
  * the parsed output differs from the parsed input in exactly that one path, and the only byte change is the single
    '"root_settle_cycles":OLD' -> '"root_settle_cycles":NEW' in the plan's own count_aligned_bind;
  * OUT does not exist (a separate output), or --replace and OUT is omitted (in-place).

--replace (the post-merge apply on the plan of record, after a COORD go): keeps the old bytes as
PLAN.pre-cabind-settle.<old sha12> (a hard link, so nothing is deleted), writes the new bytes to a temp file in the same
directory and os.replace()s it over PLAN.  PLAN gets a NEW inode: other hard-linked names of the old file (other lanes'
trees, e.g. KV-HUBC/* on epyc7) keep the old 763 bytes and are not changed by this tool.  The SIDECAR is only read.

Writes OUT (or PLAN) plus <it>.cabind_settle.receipt.json: input/output/sidecar sha256 and canonical sha256 (the value
type_overlay.base_plan_sha256 compares against), the one changed path and both values, the hard-link count, the
plan_gate_pre CABIND lines after the change, --why and a timestamp.  After --replace, re-record the plan's shas with
adopted_plans_record.py (adopted_plans.json would otherwise FAIL test_adopted_plans_schema on its hosts).
"""
import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

KEY_PATH = ("clock", "landing_network", "count_aligned_bind", "root_settle_cycles")
TOKEN = '"root_settle_cycles":'


class SyncError(Exception):
    pass


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def canonical_sha(raw):
    """type_overlay.plan_sha / adopted_plans.canonical_sha: sorted, compact json."""
    return sha256_bytes(json.dumps(raw, sort_keys=True, separators=(",", ":")).encode())


def serialise(raw):
    """the live plan's on-disk form: compact json in key order, one trailing newline"""
    return json.dumps(raw, separators=(",", ":")).encode() + b"\n"


def diff_paths(a, b, path=()):
    """-> every path at which two parsed json documents differ (a key present on one side only counts as a difference)"""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append(path + (k,))
            else:
                out.extend(diff_paths(a[k], b[k], path + (k,)))
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [path]
        out = []
        for i, (x, y) in enumerate(zip(a, b)):
            out.extend(diff_paths(x, y, path + (i,)))
        return out
    if type(a) is not type(b) or a != b:
        return [path]
    return []


def ready_bound(sidecar_raw):
    """-> (START-SETTLE ready bound, raw release it was computed at): plan_gate_pre.start_settle_bound at the sidecar's own
    collector.boot_budget.raw_reset_release_max_cycles (START-SETTLE FAILs separately when that release is not the plan's).
    Raises SyncError when the sidecar carries no boot budget to compute it from: a settle value is never synced unchecked."""
    import plan_gate_pre as G
    bud = ((sidecar_raw.get("collector") or {}).get("boot_budget") or {})
    rel = bud.get("raw_reset_release_max_cycles")
    if type(rel) is not int:
        raise SyncError("sidecar collector.boot_budget has no integer raw_reset_release_max_cycles: the ready bound cannot be checked")
    need = G.start_settle_bound(sidecar_raw, rel)
    if need is None:
        raise SyncError("sidecar collector has no boot_budget.local_registered_depths / root: the ready bound cannot be checked")
    return int(need), rel


def sync(plan_bytes, sidecar_raw, settle):
    """-> (new_bytes, old_value).  Raises SyncError on every refusal listed in the module docstring."""
    ca = (sidecar_raw or {}).get("count_aligned") if isinstance(sidecar_raw, dict) else None
    if not isinstance(ca, dict) or "root_settle_cycles" not in ca:
        raise SyncError("sidecar has no count_aligned.root_settle_cycles")
    want = ca["root_settle_cycles"]
    if type(want) is not int or type(settle) is not int or want != settle:
        raise SyncError(f"--settle {settle!r} != sidecar count_aligned.root_settle_cycles {want!r}: the value is the sidecar's")
    need, rel = ready_bound(sidecar_raw)
    if settle < need:
        raise SyncError(f"--settle {settle} < the collector ready bound {need} (plan_gate_pre.start_settle_bound at the sidecar's "
                        f"boot_budget.raw_reset_release_max_cycles {rel}): START could fire before the last partition leaves reset")
    try:
        raw = json.loads(plan_bytes)
    except ValueError as e:
        raise SyncError(f"plan is not json: {e}")
    if serialise(raw) != plan_bytes:
        raise SyncError("plan is not in the compact on-disk form (json.dumps(separators=(',', ':')) + newline): refusing, "
                        "a rewrite would change more than one field's bytes")
    bb = ((raw.get("clock") or {}).get("landing_network") or {}).get("count_aligned_bind")
    if not isinstance(bb, dict) or "root_settle_cycles" not in bb:
        raise SyncError("plan has no clock.landing_network.count_aligned_bind.root_settle_cycles")
    old = bb["root_settle_cycles"]
    if type(old) is not int:
        raise SyncError(f"plan count_aligned_bind.root_settle_cycles is {old!r}, not an integer")
    if old == settle:
        raise SyncError(f"plan count_aligned_bind.root_settle_cycles is already {settle}: nothing to sync")
    others = [k for k in sorted(bb) if k != "root_settle_cycles" and bb[k] != ca.get(k)]
    if others:
        raise SyncError("plan count_aligned_bind disagrees with the sidecar beyond root_settle_cycles ("
                        + "; ".join(f"{k} plan {bb[k]!r} != sidecar {ca.get(k)!r}" for k in others)
                        + "): syncing one field would not make the CABIND equality hold")
    new_raw = json.loads(plan_bytes)
    new_raw["clock"]["landing_network"]["count_aligned_bind"]["root_settle_cycles"] = settle
    new_bytes = serialise(new_raw)
    d = diff_paths(raw, json.loads(new_bytes))
    if d != [KEY_PATH]:
        raise SyncError(f"the change touches {d}, not exactly {list(KEY_PATH)}")
    old_tok, new_tok = f"{TOKEN}{old}".encode(), f"{TOKEN}{settle}".encode()
    if plan_bytes.count(old_tok) != 1:
        raise SyncError(f"{old_tok.decode()!r} occurs {plan_bytes.count(old_tok)} times in the plan, not once: the byte "
                        "change could not be proven to be the one field")
    if new_bytes != plan_bytes.replace(old_tok, new_tok):
        raise SyncError("the rewritten plan differs from the input by more than the one root_settle_cycles token")
    return new_bytes, old


def cabind_after(plan_path, sidecar_path):
    """plan_gate_pre CABIND FAIL/WARN lines for the written plan (the LIST table is dropped); ['not run: ...'] on error"""
    try:
        import plan_gate_pre as G
        return [l for l in G.check_cabind(str(plan_path), str(sidecar_path)) if not l.startswith("LIST ")]
    except Exception as e:  # report, never block the receipt: the byte proof above is the refusal
        return [f"not run: {type(e).__name__}: {str(e)[:200]}"]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("sidecar")
    ap.add_argument("out", nargs="?", help="new file to write (must not exist); omit with --replace")
    ap.add_argument("--replace", action="store_true", help="replace PLAN itself (new inode; old bytes kept as a hard link)")
    ap.add_argument("--settle", type=int, required=True, help="the sidecar's count_aligned.root_settle_cycles (cross-check)")
    ap.add_argument("--expect-plan-sha256", required=True)
    ap.add_argument("--expect-sidecar-sha256", required=True)
    ap.add_argument("--why", required=True, help="reason, recorded in the receipt")
    a = ap.parse_args(argv)

    plan, sidecar = Path(a.plan), Path(a.sidecar)
    if a.replace == bool(a.out):
        print("apply_cabind_settle_sync: give exactly one of OUT or --replace", file=sys.stderr)
        return 2
    out = plan if a.replace else Path(a.out)
    if not a.replace and (out.exists() or out.is_symlink()):
        print(f"apply_cabind_settle_sync: {out} already exists: refusing to overwrite", file=sys.stderr)
        return 2
    for p in (plan, sidecar):
        if not p.is_file():
            print(f"apply_cabind_settle_sync: {p} is not a file", file=sys.stderr)
            return 2
    if a.replace and plan.is_symlink():
        print(f"apply_cabind_settle_sync: {plan} is a symlink: replace its target by its real path", file=sys.stderr)
        return 2

    plan_bytes, sc_bytes = plan.read_bytes(), sidecar.read_bytes()
    plan_sha, sc_sha = sha256_bytes(plan_bytes), sha256_bytes(sc_bytes)
    if plan_sha != a.expect_plan_sha256:
        print(f"apply_cabind_settle_sync: {plan} sha256 {plan_sha} != --expect-plan-sha256 {a.expect_plan_sha256}", file=sys.stderr)
        return 2
    if sc_sha != a.expect_sidecar_sha256:
        print(f"apply_cabind_settle_sync: {sidecar} sha256 {sc_sha} != --expect-sidecar-sha256 {a.expect_sidecar_sha256}", file=sys.stderr)
        return 2
    try:
        new_bytes, old = sync(plan_bytes, json.loads(sc_bytes), a.settle)
    except (SyncError, ValueError) as e:
        print(f"apply_cabind_settle_sync: {e}", file=sys.stderr)
        return 1
    nlink = os.stat(plan).st_nlink

    tmp = out.with_name(f".{out.name}.cabind_settle.{os.getpid()}.tmp")
    with open(tmp, "xb") as f:
        f.write(new_bytes)
        f.flush()
        os.fsync(f.fileno())
    kept = None
    if sha256_bytes(sidecar.read_bytes()) != sc_sha:  # the value we synced to moved: write nothing
        tmp.unlink()
        print(f"apply_cabind_settle_sync: the sidecar {sidecar} changed during the run: nothing written", file=sys.stderr)
        return 1
    if a.replace:
        if sha256_bytes(plan.read_bytes()) != plan_sha:  # moved while we worked: leave it alone
            tmp.unlink()
            print(f"apply_cabind_settle_sync: {plan} changed during the run: nothing replaced", file=sys.stderr)
            return 2
        kept = plan.with_name(f"{plan.name}.pre-cabind-settle.{plan_sha[:12]}")
        if not kept.exists():
            os.link(plan, kept)
    os.replace(tmp, out)  # atomic: no reader sees a partial plan; a NEW inode, other hard links keep the old bytes
    if sha256_bytes(out.read_bytes()) != sha256_bytes(new_bytes):
        print(f"apply_cabind_settle_sync: {out} does not read back as written", file=sys.stderr)
        return 1

    new_raw = json.loads(new_bytes)
    receipt = {
        "schema": "opentallas.apply_cabind_settle_sync.v1",
        "tool": "apply_cabind_settle_sync.py",
        "lane": "KV-PV-REBUILD/KVPVR-SETTLE",
        "utc": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
        "plan_in": str(plan.resolve()),
        "plan_in_sha256": plan_sha,
        "plan_in_canonical_sha256": canonical_sha(json.loads(plan_bytes)),
        "plan_in_nlink": nlink,
        "plan_in_kept_as": str(kept) if kept else None,
        "out": str(out.resolve()),
        "out_sha256": sha256_bytes(new_bytes),
        "out_canonical_sha256": canonical_sha(new_raw),
        "sidecar": str(sidecar.resolve()),
        "sidecar_sha256": sc_sha,
        "changed": {"path": ".".join(KEY_PATH), "from": old, "to": a.settle},
        "cabind_after": cabind_after(out, sidecar),
        "why": a.why,
    }
    rpath = Path(str(out) + ".cabind_settle.receipt.json")
    with open(rpath, "w") as f:
        json.dump(receipt, f, indent=1)
        f.write("\n")
    print(f"APPLY-CABIND-SETTLE-SYNC OK {'.'.join(KEY_PATH)} {old} -> {a.settle} plan_in_sha256={plan_sha[:12]} "
          f"out={out} out_sha256={receipt['out_sha256'][:12]} canonical={receipt['out_canonical_sha256'][:12]} "
          f"nlink_before={nlink} receipt={rpath}")
    for l in receipt["cabind_after"]:
        print(f"  CABIND after: {l}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
