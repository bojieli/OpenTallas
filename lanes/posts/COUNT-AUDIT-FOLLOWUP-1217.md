# COUNT-AUDIT follow-up to the COORD rulings (2026-12-16 ~20:00 PST)

Read-only again. P0 is in COUNT-AUDIT-P0-1217.md (four S81 SVC cores lost by a plan-key rename after PR #88; fix = commit the four prov1119 pins files).

## I12 - the 4 counted units with SHORT markers: physical or same-pin
Rule applied (COORD ruling + owner 12-01): merged_gds_drc.apply_witness (tools/die_plan/merged_gds_drc.py:350) drops SHORT markers proven same-pin; "every other marker, foreign or unresolved, keeps gating". A FAIL row from a tool newer than the in-tool witness fix (3904d958155, 12-02) therefore lists SHORT markers that the witness did NOT clear. Rows come from MERGED-DRC.tsv (column 9 = tool sha that judged it). The per-marker net_witness.json files are not retained for these runs (run dirs gone: epyc8 MERGED-DRC/ahub_ks1_exact_1206, epyc10 abstract-exact/probe_qc4, epyc7 QC-OWNER/cbn...-stage1-nonport-1206 do not exist; intel3 MERGED-DRC/rec holds only signoff.json stubs), so no per-marker net names: marker-level NOT VERIFIED.

| unit | counted db | row | tool | SHORT markers in the FAIL row | class |
|---|---|---|---|---|---|
| KV qkd_ahub | c159d5ddb291 | 12-14, 87 markers | 994f3d6944f9 (post witness) | SHORT.M3 2, M4 3, M5 23, M6 10 | PHYSICAL by rule (witness-era FAIL, markers survive = foreign or unresolved). 38 markers. |
| QC cbn_q00__cl622f65d2 | 5817226bdb27 record, db 76765eae9667 | 12-08, 37 markers | 21eba91f1782 (post witness) | SHORT.M6 1 | PHYSICAL by rule, 1 marker. |
| S81 col_h9_r0_p2__t1__cl9f71e63d__pva4376595 | fe36b61f3c94 | 12-13, 47 markers | 994f3d6944f9 (post witness) | SHORT.M5 1 | PHYSICAL by rule, 1 marker. Same class as pv291547b4 (net1454 / missing M5 OBS in cfg7_seq_bfp, NET1454-SWEEP.tsv, S81-COLMERGE-R2.md line 134/171); same cfg7 view family, so likely the net1454 gap: NOT VERIFIED per marker. |
| QC slw_st_a_v2__clf4365a62 | ee9bc57c97b7 | 11-30, 1304 markers | NO tool sha (pre-witness row) | SHORT.M5 151, SHORT.M4 1035 | UNCLASSIFIED: the row predates the in-tool witness (12-02), so same-pin markers were never filtered. Not evidence of a physical short either way. Needs a current-tool merged-DRC run. |

Proposed (no hold touched): (1) the three witness-era units: mark "MERGED-DRC PHYSICAL SHORT" (mark only) and give the markers to their owners (KV-DISPATCH, QC-OWNER, S81-COLMERGE-R2) for repair; (2) slw_st_a_v2__clf4365a62: queue a merged-DRC run through the MERGED-DRC lane queue (cron 7-57/10, not by me on a build host), then reclassify; (3) rule whether physical SHORT keeps a counted unit counted (12-01 says physical markers block) - if yes the three witness-era units leave stage 1 until repaired, which is a count change COORD must order.

## I3 - the 3 REAL-CANDIDATE Short M4 on kv3_pc_v1__cl7f648944__r8f64f1de3 (a7c641ab2f14)
Not classified, honestly: the record keeps only real_first (5 entries: Metal Spacing M1 x1 "own-metal cover 0.00", Metal Spacing M4 x4 "short or non-net source"); the 3 Short M4 entries are not among them. drc_truth derives from a bare check_drc of the final database (report_markers 1405); the router report 5_route_drc.rpt is empty (router_drc 0) and the full marker file is not on the run dir (epyc9 KV-OVF/pc_r8f64_A/gen/.../run, stage1_rel). Counter-evidence for a real short: the record's own all-layer net/net short scan on the same sha reports shorts 0, short_pairs 0 over 175,508,884 shapes. Needed: re-run drc_truth with the full marker dump on c7d74a9a (KV-PC, via the sweep queue). 

## I4 / I2 - requests that need the owners' channels
- I4 net1454 check on the three columns (cb07f83643a7, b1535bdcab70, 458ea7d87b5e): the two tools live at epyc7 /srv/opentallas-scratch2/claude/MERGED-DRC-2/mdrc/ (net1454_check.py, net1454_refine.py); they read the final routed 6_final.odb of each column (kits on epyc14, private/S81-NOMOVER/...). I have not run them: they need an openroad container per ODB (not a plain read), which on a build host needs the sweep/disk lane's admission. Request: S81-COLMERGE-R2 or the disk/sweep lane runs both steps on the three ODBs and appends rows to NET1454-SWEEP.tsv.
- I2 sweep of the 3 counted shas (7e9e4e8583f5..., 2d6ac1eb336c..., 0b1241897b41...): queue through the SIGNED-DRC-SWEEP2 channel; I have not launched anything.

## Status of the placed requests (updated after COORD placement)
- I2 PARKED by COORD: counted database off-fleet, not sweepable, label unchanged (the label stays at its current DRC status; no change to "unknown" or "fail" on this account). Evidence: KV-PV-REBUILD searched epyc7/8/9/10/13/14 and intel1/2/3 plus /srv /archive /mnt to depth 6; the only hits are two EMPTY dirs on epyc8 explorer-store-r1/incoming/archive (7e9e4e85..., 2d6ac1eb...); nothing for 0b1241897b41. Hub rows (DB-OUTLINE.tsv) cite only /archive/opentallas-signed-1114/qwen_kvsys/<unit>__ax_<sha10>/signoff.json (record json, "no DEF"). KV sign-off is outside the Dec 31 need; stage 1 already counts them as routed.
- I3 pc_v1: RUNNING on epyc7 (KV-PV-REBUILD): sha-verified copy c7d74a9a... (2,082,988,379 bytes, sha equal on source before/after and on the copy), drc_truth keeping every classified row plus the pins-only sweep. Verdict pending.
- I4 net1454 on the three col_h9_r2 kits: with the S81 relaunch lane (a479a2b116360fddc); no report yet.
- I12 slw_st_a_v2__clf4365a62: COORD chose option 2. SIGN-QC-HEAD-R2 runs the merged DRC by hand on epyc7, report-only, net witness on, staged copy of db ee9bc57c97b7 (sha checked), nothing published, hold row 494 untouched. Cause of the refusal to queue: the queue's held() refuses any KNOWN-DEFECT hold matching the record dir (COUNT-DO-NOT-COUNT.tsv line 494); only the logic-empty form is reopened. Split pending.

## PRs (isolated worktrees from origin/main a315866a827, never merged by me)
Status in the final report.
