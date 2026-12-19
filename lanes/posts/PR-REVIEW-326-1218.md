# Review of PR #326 (apply_cabind_settle_sync.py), head 82a6c8cc3ea86b38e15e132e5d7c6663c4e10b27

VERDICT: APPROVE at 82a6c8cc (tool + tests only; nothing on the fleet changes at merge). Three small non-blocking requests below.

## Findings, ranked
1. (non-blocking, spec gap) Tool never checks settle >= ready bound itself. It only requires --settle == sidecar value (guards: plan/sidecar sha, settle==sidecar, differs). If a sidecar ever carried a value below boot_budget.ready_at_glue_max_cycles the tool would sync to it; START-SETTLE (plan_gate_pre:2181, FAIL level) is the downstream catch and CABIND's receipt does not run it. Cheap fix: refuse if settle < sidecar boot_budget.ready_at_glue_max_cycles when present. For the real pair 796 >= 763 so no effect today.
2. (non-blocking) No flock and no .bak. Instead: hard-link keep (PLAN.pre-cabind-settle.<sha12>) + temp(xb)+fsync+os.replace, with sha re-hash of plan and sidecar just before the swap. That is equivalent-or-better than .bak (new inode, old name kept) but a small TOCTOU remains between the re-hash and os.replace (microseconds); an flock on the plan would close it. If the kept link already exists it is not verified to hold the same bytes (survivor 'keep-exists-guard').
3. (non-blocking) Dry-run is not a flag: the default requires OUT or --replace (exactly one, else rc 2), so the shared file is never written unless --replace is given; OUT mode on a copy is the dry run. Acceptable and matches apply_type_m9_grant_override pattern. Receipt is written non-atomically and temp file is not cleaned on an exception between create and replace (survivor 'tmp-xb' is cosmetic).
4. Blast radius is accurately documented (see 3 below); only the post-merge ordering needs care: between step 1 (apply) and step 2 (adopted_plans re-record PR) test_adopted_plans_schema is red on 3 hosts; merge step-2 PR immediately or apply on a window.

## (1) Behaviour verified on the real files
Real plan copy (sha 8357b39a..., from CODEX-VISUAL-1212/hgi-reset-1217/c5/view/tree/.../plan_of_record) + real sidecar (sha 3c1b7044...), run to a separate OUT:
- cmp -l: exactly 2 bytes differ (offset 15577 '6'->'7', 15578 '3'->'6' = 763 -> 796). out sha 85dccdba7bb0..., canonical 0cc362caefad... : matches the PR body.
- receipt cabind_after: [] ; plan count_aligned_bind {pad 0, root hub_C, root_settle_cycles 763, schema v2}; compact form enforced (re-serialises byte for byte), so format/key order kept.
- Refusals by code reading + tests: sha mismatch (rc 2), settle != sidecar, already synced, other bind key differs, non-compact, token not once, parsed diff != one path, missing bind / sidecar key (sidecar-key case ends in an uncaught KeyError traceback, still writes nothing), idempotent (second run refuses 'already 796', rc 1).
- Never writes shared file by default; OUT must not exist.

## (2) Mutation (copy of the PR head, condition broken, 19-test file run)
Killed (22): plan-sha, sidecar-sha, settle==sidecar, compact, already-synced, other-bind-keys, diff-one-path, token-once, byte-proof, no-clobber-out, one-of-out/replace, missing-bind, keep-old-link, race-plan, race-sidecar, new-inode (in-place write), plus ca.get other-key compare. 
Survivors (9), none guarding the one-field claim: settle-type check, old-type check (both subsumed by other guards/argparse int), missing-sidecar-key check (falls to KeyError, still refuses), symlink refusal, is_file refusal (CLI-only input checks, untested), keep-exists-guard (os.link on existing name would raise FileExistsError, refuses safely), post-write readback, fsync, tmp 'xb' flag, receipt cabind_after (receipt content only). Recommend adding tests for symlink/non-file/readback at leisure. The author's 16 claims reproduce (all 16 killed). The disarmed-CABIND contract test was not re-run by me.

## (3) Blast radius
- Repo grep of 8357b39a / 96839e75 at head: only tools/die_plan/adopted_plans.json (qwen_kvsys) plus comments in adv_band_seat_anchor.py, clock_landing_plan.py, col_occupancy.py and two tests. No code pins the sha, so the only repo test that breaks is adopted_plans schema (on epyc7/10/13), fixed by the documented re-record PR (step 2). Documented.
- Generators (rows_start_settle, rows_kv_pvresetrefs, kv_arm_fix, clock_landing_plan) write the bind from the sidecar, so a regenerated plan comes out with 796, consistent with this sync; nothing counted regenerates from this edit. I could not check the hub-side claims (SLOT-OUTLINES annotation text, kit_wave.json, the 7 overlays / fleet scan, the epyc hard-link inodes): they are not in the repo and I was told not to touch ledgers; treated as the author's EXTRACTED claims. Plausible and consistent with type_overlay base_plan_sha256 mechanics.
- Seven overlays refused until re-based: documented with paths; owning lanes need a notice (not in the PR's action list beyond the body text).
- New inode: other hard-linked names (KV-HUBC trees) stay at 763: documented.

## (4) Is 796 right
- Sidecar count_aligned.root_settle_cycles = 796 (real file), boot_budget.ready_at_glue_max_cycles = 763 (real file: the origin of the plan's stale value). 796 >= 763 holds.
- Bound RTL: CODEX-QC-CONSUMER-1217/auth/kv3_hub_C_part.sv:3830 `ot_dp_landing_root #(.SETTLE(796)) u_cland_origin`. Confirmed. The plan's 763 therefore disagrees with the RTL that was built; syncing is correct direction (plan follows sidecar/RTL, not reverse).
- Caveat: a separate 'clock-landing table' file was not located; the sidecar's count_aligned.root_settle_cycles stands as that source.
