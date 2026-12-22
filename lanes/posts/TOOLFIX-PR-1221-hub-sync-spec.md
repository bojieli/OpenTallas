# Hub flat-copy sync spec, WAIVED-ONLY variant: merged-DRC WAIVED (#638, merged) reaches the hub's release tree

Author TOOLFIX-PR, 2026-12-22 (supersedes the earlier spec, whose deck-only variant waits for #639; that variant is the appendix). Nothing under ~/coord was edited; FLEET-FIX deploys.
Built from origin/main `ea2ae5b54814` (repo gate sha256 `d4e5ae27b7d9b17e50cddaafb7cc873dee3d84963a1fefb49ed467fd1dba929d`, #638 merged) and the hub's flat gate as it is now.

## What this does
The flat `release_tree_plan.py` frees a record that `split_mgd` retired as MERGED-DRC-PENDING only if its database or record id is in `load_passed` of the flat gate. With this change it also frees the records of databases whose LATEST decisive MERGED-DRC.tsv row is a WAIVED row that is in force: allowlisted in `lanes/MDRC-WAIVER-ALLOW.tsv` (COORD-issued, closed), the row's record sha starting with the line's record_sha12, and (QC325 rule) a COUNT-DIRECT row naming the record or database id, or `+direct` on the line. **No deck-only rule is included** (the three live deck-only FAIL databases stay retired). The flat file is EXTENDED, never replaced: the hub's `load_passed` (a PASS counts only with no FAIL row of the database anywhere) and `load_failed` are untouched.

## The files
| file | before | after |
|---|---|---|
| `~/coord/tools/merged_drc_gate.py` | sha256 `45e2ca65919d9c4d8d105d036d48d43909cec3d558edb5a04c189fb0544545a1`, 159 lines | sha256 `014fb280c69af30cb9426180b6beb8969413bc56d2bf327d79fbcfbff67f0bf5`, 283 lines = the old file byte-unchanged + an appended block: `import os`, `_rows`, `latest_verdicts`, the WAIVED block of #638 (`parse` / `load_waiver_allow`, `direct_ids`, `waived_in_force`, `waived_rows`, `load_waived`), and two glue functions `load_gate_passed` (= flat `load_passed` | `load_waived`) and `load_failed_gate` (= flat `load_failed` minus the databases whose latest decisive row is an in-force waiver) |
| `~/coord/tools/release_tree_plan.py` | sha256 `7a851f4f179cbf83d763b0522a6e96591a74d76e25545b804763f8bf44edc5db`, 2816 lines | the same file with ONE line changed (below), sha256 `046fefab779fbc0f618206096373e3a8b3196fdb82b21c91621024f030424512` (computed on a copy with exactly that replacement) |

The proposed gate is the file `TOOLFIX-PR-1221-merged_drc_gate.flat-waived.py` in the posts dir. Reproduce it: `python3 -I TOOLFIX-PR-1221-mk_flat.py <repo checkout> <copy of the hub flat gate> <out> origin/main -` (the trailing `-` = waived-only). If main's merged_drc_gate.py changes before the deploy, rebuild and re-take the sha.

## The one-line change (release_tree_plan.py line 2464)
```
-        recs, gone = split_mgd(recs, merged_drc_gate.load_passed(mgd_file), merged_drc_gate.load_failed(mgd_file))
+        recs, gone = split_mgd(recs, merged_drc_gate.load_gate_passed(mgd_file), merged_drc_gate.load_failed_gate(mgd_file))
```
The allowlist `lanes/MDRC-WAIVER-ALLOW.tsv` and `lanes/COUNT-DIRECT.tsv` are read from the directory of `lanes/MERGED-DRC.tsv` (`<coord>/lanes/`). Absent = nothing is waived. (Header note for the allowlist file: the FIRST valid line of a database wins.)

## Dry run on the live hub data (read only; `TOOLFIX-PR-1221-dry_split2.py`, 2026-12-22)
It extracts `split_mgd` verbatim from the hub's `release_tree_plan.py` and feeds it the 119 MERGED-DRC-PENDING / KNOWN-DEFECT[C-MERGED-DRC] records of the live cache, with the old and the new gate, on a COPY of the live ledger / COUNT-DIRECT in `/tmp/syncdry_w` (removed afterwards).
- **A. live ledger, EMPTY allowlist: old keeps 0, new keeps 0; identical: True. 0 records freed.**
- **B. the 8-line draft allowlist (`COUNT-AUDIT-WAIVER-ALLOW-LINES-1222.tsv`) + one WAIVED row per database appended to the COPY of the ledger: 7 records over 7 databases freed** (cbf_q00__cl1b5a6458 2b1bd399b2b9, cbf_q01 ba8a826d1a4d, cbf_q11 f7e6717e7a4a, cbn_q00__cld7bf7197 a3f3e72c8116, cbn_q01__cld9ff4c40 cebe1f666110, cbn_q01__cldd6ea846 666e79b70ea7, cbx_q10__cl89936551_h e30c31447553; 1 record each). Every other record unchanged.
- The 8th line (QC325, cbx_q10__cl94a12200_h, db b46255cf0c0a, record 227dfd33fd2a) has NO `+direct` and the live COUNT-DIRECT.tsv names neither the record nor the database: **it frees 0 records, by design**.
- **B2. the same plus a COUNT-DIRECT row naming 227dfd33fd2a (on the COPY only): 9 records over 8 databases** (QC325 frees its 2 retired copies, the `signed2` record 227dfd33fd2a and the INDEX record be4ba17759c0 copy) = COUNT-AUDIT's prediction. Alternatively add `+direct` to the QC325 line.
- **C. allowlist emptied again: 0 freed beyond the old gate.**
Verify before and after the deploy with the same script (below); the allowlist and the WAIVED rows are the only inputs that move the result.

## How FLEET-FIX verifies and deploys (~1 minute)
1. `sha256sum ~/coord/tools/merged_drc_gate.py ~/coord/tools/release_tree_plan.py` equals the "before" column.
2. `python3 -I dry_split2.py OLD_GATE NEW_GATE ~/coord/tools/release_tree_plan.py ~/.local/state/fleet-viz/release_tree_plan_cache.json ~/coord/lanes/MERGED-DRC.tsv ~/coord/lanes/COUNT-DIRECT.tsv ~/coord/lanes/posts/COUNT-AUDIT-WAIVER-ALLOW-LINES-1222.tsv /tmp/syncdry_x` prints A / B / B2 / C as above (OLD_GATE = a copy of the current flat gate, NEW_GATE = the flat-waived file).
3. Step 0 (backups), apply, check:
```
cd ~/coord/tools
cp -p merged_drc_gate.py merged_drc_gate.py.bak-mdrc-waived-1222 && cp -p release_tree_plan.py release_tree_plan.py.bak-mdrc-waived-1222
cp ~/coord/lanes/posts/TOOLFIX-PR-1221-merged_drc_gate.flat-waived.py merged_drc_gate.py
sed -i 's/merged_drc_gate\.load_passed(mgd_file), merged_drc_gate\.load_failed(mgd_file)/merged_drc_gate.load_gate_passed(mgd_file), merged_drc_gate.load_failed_gate(mgd_file)/' release_tree_plan.py
sha256sum merged_drc_gate.py release_tree_plan.py        # 014fb280... and 046fefab...
python3 -c "import ast; ast.parse(open('release_tree_plan.py').read()); ast.parse(open('merged_drc_gate.py').read())"
```
4. ONE counter refresh (`count-hub.service`) with the allowlist still absent: `res['retired_records']` must be identical to before (0 freed). Then COORD writes the allowlist + WAIVED rows; the next refresh frees exactly the records of B/B2.
5. **Exact rollback**:
```
cd ~/coord/tools
cp -p merged_drc_gate.py.bak-mdrc-waived-1222 merged_drc_gate.py && cp -p release_tree_plan.py.bak-mdrc-waived-1222 release_tree_plan.py
sha256sum merged_drc_gate.py release_tree_plan.py        # 45e2ca65919d9c4d8d105d036d48d43909cec3d558edb5a04c189fb0544545a1 and 7a851f4f179cbf83d763b0522a6e96591a74d76e25545b804763f8bf44edc5db
```
then one counter refresh; the freed records are retired again.

## Not in this variant / not covered
- The DECK-ONLY block (#639) is not merged and is excluded; when it merges, rebuild with `mk_flat.py <checkout> <hub flat gate> <out> origin/main origin/main` (the earlier spec's numbers: it would free 3 live deck-only records) and redo the dry run.
- `count_hourly` already uses the repo gate through rt promotion; the remote-scan embedding (`REMOTE_PY`) uses `mgd_hard_macros` / `mgd_needed` only: unchanged in the flat file.
- The R100 asks (a closed `lanes/MDRC-WAIVER-RULED.tsv` the allowlist must be a subset of; COUNT-DIRECT third column) are repo changes still to come; this variant is exactly main's #638 rule.
