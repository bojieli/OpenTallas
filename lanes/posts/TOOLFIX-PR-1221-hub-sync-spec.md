# Hub flat-copy sync spec: merged-DRC WAIVED (#638) + DECK-ONLY (#639) reach the hub's release tree

Author TOOLFIX-PR, 2026-12-22. Nothing under ~/coord was edited. Deployment is FLEET-FIX's, after #638 and #639 merge.

## Why a plain copy of the repo gate does NOT work
The hub's `~/coord/tools/merged_drc_gate.py` (159 lines, flat, stdlib) is a DIFFERENT file from `tools/autopilot/merged_drc_gate.py` (404 lines): it has `load_failed` (the repo file has none) and its `load_passed` rule is stricter (a PASS counts only with NO FAIL row of that database anywhere; the repo rule is "the latest decisive row"). The hub's `release_tree_plan.py` uses exactly: `VERDICTS, load_passed, load_failed, passed, mgd_needed, mgd_hard_macros, logic_released` (hold_ids appears only in a comment). So the flat file is EXTENDED, not replaced.

## The files
| file | before | after |
|---|---|---|
| `~/coord/tools/merged_drc_gate.py` (intel2) | sha256 `45e2ca65919d9c4d8d105d036d48d43909cec3d558edb5a04c189fb0544545a1`, 159 lines | sha256 `60cfbd4539d0732baa4eaaf7e5a016361680187857104ac7f9d2308e359041b7`, 327 lines = the old file unchanged + an appended block (`import os`; `_rows`, `latest_verdicts`, the WAIVED block of #638, the DECK-ONLY block of #639, and two glue functions `load_gate_passed`, `load_failed_gate`) |
| `~/coord/tools/release_tree_plan.py` | sha256 `7a851f4f179cbf83d763b0522a6e96591a74d76e25545b804763f8bf44edc5db`, 2816 lines | the same file with ONE line changed (below); sha256 to be taken after the edit |

The "after" gate is the file `TOOLFIX-PR-1221-merged_drc_gate.flat.py` beside this spec; it is built by `/tmp/tfa/mk_flat.py` from the hub's current flat file + the blocks of the branches `toolfix-wv2-1222` (#638) and `toolfix-deck-1222` (#639) as they are NOW. If either PR changes in review, REBUILD it: re-take the blocks from the merged repo file (`# MERGED-DRC WAIVED` .. before `def load_gate_passed(`, `# DECK-ONLY` .. before `def load_passed(`, `_rows`, `latest_verdicts`).

## The one-line change (release_tree_plan.py line 2464)
```
-        recs, gone = split_mgd(recs, merged_drc_gate.load_passed(mgd_file), merged_drc_gate.load_failed(mgd_file))
+        recs, gone = split_mgd(recs, merged_drc_gate.load_gate_passed(mgd_file), merged_drc_gate.load_failed_gate(mgd_file))
```
`load_gate_passed` = flat `load_passed` | waived rows in force | deck-only FAIL rows. `load_failed_gate` = flat `load_failed` minus the databases whose LATEST decisive row is an in-force waiver or a deck-only FAIL (without it the flat "any FAIL ever" rule would keep a waived / deck-only database retired as KNOWN-DEFECT[C-MERGED-DRC]). The allowlist `lanes/MDRC-WAIVER-ALLOW.tsv` and `lanes/COUNT-DIRECT.tsv` are read from the directory of `lanes/MERGED-DRC.tsv` (`<coord>/lanes/`), as in the repo.

## What changes in the count (measured, read-only dry run, 12-22 08:3x UTC)
Dry run = `/tmp/dry_split.py` on intel2 (also in the posts dir): it extracts `split_mgd` verbatim from the hub's `release_tree_plan.py` and feeds it the 119 `MERGED-DRC-PENDING` / `KNOWN-DEFECT[C-MERGED-DRC]` records of the live cache, with the old and the new gate, on a COPY of the live ledger in `/tmp/syncdry_tfa/` (nothing under ~/coord written):
- A. real ledger, no allowlist / COUNT-DIRECT: old keeps 0 of the 119; new keeps 3. **The 3 are deck-only FAILs on the live ledger**, odb `5d2ab64b3761`, `8d42660c6a8e`, `dedb1e4f36ed`: on sync those 3 records leave the retired list and COUNT (the OWNER 12-22 deck-only ruling). Nothing else moves; no WAIVED effect until COORD writes allowlist lines.
- B. synthetic rows on the copy: a WAIVED row + allowlist line (+direct) frees its record; a deck-only FAIL frees its record; a blocking FAIL (M4.S.5 + V4.S.1-2-3) stays retired; a database with an EARLIER blocking FAIL and a LATER deck-only FAIL is freed (latest decisive row wins); every other record unchanged.
- C. allowlist emptied: the waived record is retired again.

## How FLEET-FIX verifies (read-only, ~1 minute)
1. `sha256sum ~/coord/tools/merged_drc_gate.py ~/coord/tools/release_tree_plan.py` equals the "before" column.
2. `python3 -I dry_split.py OLD_GATE NEW_GATE ~/coord/tools/release_tree_plan.py ~/.local/state/fleet-viz/release_tree_plan_cache.json ~/coord/lanes/MERGED-DRC.tsv /tmp/syncdry_x` prints A / B / C as above (expect A: old kept 0, new kept 3, listing the three odbs; B: waived freed True, deck-only freed True, blocking stays out True, everything else unchanged True; C False).
3. Apply: copy the new gate, change line 2464, `python3 -c "import ast; ast.parse(open('release_tree_plan.py').read())"`, then run ONE counter refresh (`count-hub.service`) and diff `res['retired_records']`: exactly the 3 deck-only records of A must leave `MERGED-DRC-PENDING / KNOWN-DEFECT[C-MERGED-DRC]` (and no other); NET moves by the 3 only if they are not blocked by another gate.
4. Roll back = restore the two files (keep the old ones as `.bak-mdrc-1222`).

## Not covered
The remote-scan embedding (`REMOTE_PY`, line 1003) uses `inspect.getsource` of `mgd_hard_macros` and `mgd_needed` only: unchanged in the flat file. `count_hourly` (a stub that exec's rt/current) already uses the repo gate through rt promotion once #638 / #639 are in rt/current.

## Exact rollback (the same commands, in this order; the .bak files are made by step 0 of the deploy)
```
cd ~/coord/tools
# deploy step 0 (before any change):
cp -p merged_drc_gate.py merged_drc_gate.py.bak-mdrc-1222 && cp -p release_tree_plan.py release_tree_plan.py.bak-mdrc-1222
# rollback:
cp -p merged_drc_gate.py.bak-mdrc-1222 merged_drc_gate.py && cp -p release_tree_plan.py.bak-mdrc-1222 release_tree_plan.py
sha256sum merged_drc_gate.py release_tree_plan.py     # must print 45e2ca65919d9c4d8d105d036d48d43909cec3d558edb5a04c189fb0544545a1 and 7a851f4f179cbf83d763b0522a6e96591a74d76e25545b804763f8bf44edc5db
```
Then one counter refresh; the 3 databases below are retired again.
Shas: release_tree_plan.py before 7a851f4f179cbf83d763b0522a6e96591a74d76e25545b804763f8bf44edc5db, after 046fefab779fbc0f618206096373e3a8b3196fdb82b21c91621024f030424512 (computed on a copy with exactly the one-line replacement); merged_drc_gate.py before 45e2ca65919d9c4d8d105d036d48d43909cec3d558edb5a04c189fb0544545a1, after 60cfbd4539d0732baa4eaaf7e5a016361680187857104ac7f9d2308e359041b7 (with the branch heads of 12-22 08:30 UTC; rebuild with `TOOLFIX-PR-1221-mk_flat.py <repo checkout> <copy of the hub flat gate> <out> [<ref #638> <ref #639>]`, after both merge pass `origin/main origin/main`; reproduced: same sha).

## The 3 databases that leave the retired list (live ledger, no allowlist)
| odb | unit (die / element) | ledger row | records freed (release-tree copies) | other databases of the unit |
|---|---|---|---|---|
| `5d2ab64b3761` | S81 / `ot_s81_spine_h10r2__t1` (plan name `dp_ot_s81_spine_h10r2__t1`) | FAIL `{'M5.S.5': 2}` 12-06 | 4 KNOWN-DEFECT[C-MERGED-DRC] copies (epyc9 x3, epyc13 s2close); the epyc7 copy stays retired (DO_NOT_COUNT) | NO signed record of this unit on another database in the cache, no row in STAGE1-TALLY: the freed records would be NEW signed records of this unit (+1 unit in the release tree if no later gate drops it) |
| `8d42660c6a8e` | S81 / `ot_s81_bfwing__t1` (`dp_ot_s81_bfwing__t1`) | FAIL `{'M4.S.5': 94}` 12-05 | 1 KNOWN-DEFECT copy (epyc8 s2close/so0); the epyc13 / epyc8 `signoff` copies stay retired (DO_NOT_COUNT) | SIGNED ON ANOTHER DB: the cache already holds 2 signed records of this unit on `ee06d5df92cb` (epyc8 WING-NM): no new unit, only an extra record; no STAGE1-TALLY row |
| `dedb1e4f36ed` | QC (qwen_compute) / `sle_sc_v1__cl115da35f` | FAIL `{'M5.S.5': 2}` 12-04 | 1 KNOWN-DEFECT copy (intel1 work/signoff) | SIGNED ON ANOTHER DB: counted + signed in STAGE1-TALLY (basis EVIDENCE) on `1c4c88463481` (cache signed record epyc10 QC-FIX/SCSEAM): no new unit |

Expected count effect: at most +1 unit (the spine unit), and only if it is in the current plan and passes the later gates (`split_pc_unchecked`, `split_wrong_outline`; signing / revoke / hold rows are applied by the same counter); the other two units are already counted on another database. COUNT-AUDIT should confirm the spine unit's plan membership and that no INDEX hold names it.
