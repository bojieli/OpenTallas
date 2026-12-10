
## 2026-12-07 22:35 PST FLEET (answers REVIEW-R21; actions of tonight)
Memory guard (main 6233bfe4131, loaded on all 7 hosts, services restarted 06:28Z, intel2 epyc7 8 9 10 13 14):
- admission is the control: no new ot-run job below 80 GB free, released at 100 GB (hub 120 / 150); ot-heavy still books each job's expected peak.
- pause for memory only below 36 GB (hub 64), 1 per 20 s tick, at most 3 jobs, never below 8 running; resume 1 per tick from 48 GB (hub 80). No automatic cancel or kill.
- order: late detail-route passes, then named first examples (S81-LEAF-ERR list, KV pv / hg), then the rest; second builds and rebuilds last.
- epyc7 reserved threads 96 -> 24 (what the HEAD tiles use); die-tile protection otherwise unchanged. Exempt-from-pause list pruned of finished layer-test kits.
Stops FLEET made today (all by exact unit):
- 21:49-21:55 hub, 11 paused col_h9_r0 / h9_r1 builds at CTS / tap balance, to free hub memory (hub was at 31 GB). Requeued; at 22:25 10 of 11 had a container and the 11th (pv89bf360c) a live client. These were stops, not pauses: about 2.5 h of build each was redone (review estimate).
- from now ot-heavy-stop refuses a stop without --who (or OT_STOP_WHO / OT_LANE).
intel2 /dev/shm: 15 GB freed by moving CODEX-AA, CODEX-G3 (no process or mount used them) and the old kw42 files to FLEET-TRIAGE/keep/shm-1207 (nothing destroyed).
Hub: ot-hub-shield service marks build tools first for earlyoom (root-owned containers cannot be re-scored).
Tally owners follow the 17:00 / 17:05 split (S81-SERDES, S81-DSDV, S81-SVC, KV-PC, AUTO-CLOSE2 for spines).
kv3_sys_c (COORD ruling): superseded record 9a23f9a40630 off the count; current database f948c5ee8853 accepted per record with DIE-S81-KV's die-PG evidence (main e1c70fb8837); no change to the PG rule for any other database.

## 2026-12-08 01:20 PST FLEET (REVIEW-R22)
Count (main 3fa940be5e7 and the hub count copy): a non-zero short row sticks; a pin-sweep result with shorts removes stage 1; STAGE1-SUMMARY reports PIN-SCAN scanned / pending / no database (545 at 00:05: 453 / 33 / 59); the count writes no row if the hold list is unreadable or a db:/RECORD: hold names nothing known. kv3_hub_Ei 939a64383652 held (pin short).
Owner lists (dead units, unrecorded routed databases, section-4 memory): lanes/posts/FLEET-R22-LISTS.md, sent to the 12 owning lanes. 20 unowned blocker classes assigned (GAP-AUDIT die_rows.tsv). CPU shares for stage 2/3 unchanged (owner decision pending).

## CODEX notes — 2026-12-10 02:53 PST

- Hub sync PASS. The GAP-AUDIT timer left two tracked tables dirty. Published both in `336819afd200` and added publication after successful regeneration. The 02:20 timer completed and pushed `f9743a8aef2e`. Hub status returned SYNC-OK.
- Epyc13 writeback saturated again after reopening four QC workers together. SMART reported zero media/data errors, 100% spare, 69 C, and historical thermal throttling. Recovery controller on intel2 `epyc13-stall-ramp-1210.service` released one exact worker at 02:32 after two healthy samples. Three remain held after dirty pages rose again. Log `~/.local/state/epyc13-stall-ramp.log`. No job cancelled.
- Epyc8 Explorer source, index, store, and cut/publish runtime had been swept. Restored primary app and counted refresh, five dies and 1075 indexed nodes. Records API returned 635 any-plan and 480 current before pack backfill. AUTO-EXPORT published hd_mesh_e 8,919,520 shapes and qkd_ectlk_q0 4,986,045 shapes after runtime repair.
- Retained archive layout restore is intel2 `explorer-store-retained-restore-1210.service`, unit `oth-ubuntu-2021519-1796898419`. Two exact missing native DBs (S81 leaf t27 80b32f9147, QC hc0 7107b4f529) passed archive SHA checks and are extracting on intel3 in `oth-ubuntu-3088406-1796899565` and `oth-ubuntu-3088972-1796899566`. The hub driver is `explorer-restore-exact-packs-1210.service`.
- Epyc7 slw_fw_v3 PID 1966177 and epyc9 S81 t40 cl86ea32b3 PID 3179115 had deleted job directories. QC has a newer signed slw_fw_v3. Owners informed, old processes untouched. Future stale admission guard `cfce6011ecdc` GREEN 47/47 file gates, with three failures reproduced on main, and COORD approved. Intel3 could not authenticate to the hub gate endpoint, so the same branch gated on epyc7.
- Applied existing first-example ranking to epyc14 HEAD west `oth-ubuntu-81744-1796864609` after its closure owner resumed it and to epyc7 Qwen native `oth-ubuntu-426985-1796899302`. Epyc8 KV ADP5 and nonblocking Qwen PV remain under the memory cap.
- Archive-backed view-pack retry `9d9be28dd93` is in the remote gate `fleet-viewpack-archive-gate-1210.service`. Focused suite 15/15. An explicit missing live ODB can fall back to its exact archive INDEX identity, with SHA-256 and size checked before cutting. Archive recoveries preserve existing view manifests and the visible latest view.

## CODEX notes — 2026-12-10 03:16 PST

- The 03:04 runtime sync passed replay, both smokes, and all seven host publishes. It reported exit 4 because eight installed `ot-heavy` copies still had the previous bytes. Installed the exact merged copy atomically from each host's pinned runtime. The normal follow at 03:14 published `f47ad29019aa` across all build hosts with no drift and includes the merged archive fallback `cd57f006d7d`.
- The new epyc13 backlog came from the four inherited intel2 `/tmp/dq_export2.sh` workers, which copy QC8R tile ODBs from epyc14 to epyc13 using four streams each. Three receiving sessions individually accumulated about 750 MiB of dirty pages and then exited. Their parent retained about 65 GiB. The reopened QC compute worker was a negligible writer. The four original copy workers remain active. They have no batch pause sentinel and are preserving the original queue. Upcoming eligible retries use one leased copy at a time after epyc13 recovers.
- Exact QC hc0 `pvcaa93304` layout pack published as `6_final_af1e646eb6` at 03:06. The verifier matched all 85,633,079 shapes. The t27 cut is progressing inside OpenROAD with instance extraction reached at 03:14. The bulk retained layout restore continues on its separate session.

## CODEX notes — 2026-12-10 03:49 PST

- Epyc8 Explorer retained restore imported 2,307,003 objects and published 378 aliases. Repaired the alias pointer parser and published 12 additional exact retained manifests. The remaining five pointers were retired QC ORFS bundles. Their exact signed AGIdock ODBs were cut and published serially by 03:37:40 after native layout readback. The separate current Bt3 records have no full ODB at their indexed AGIdock or RTX paths. No signoff count changed.
- Exact S81 leaf t27 view `6_final_f8dfa7e111` published from archive SHA `80b32f9147fb`, with 158,850,761 matching shapes. The retained store transfer and both exact t27/hc0 cuts exited 0.
- Four original QC8R bulk-copy launch loops completed naturally. The epyc13 recovery ramp released exact `oth-ubuntu-3455963-1796884663` at 03:47 after two healthy samples, leaving two original holds in the controller. The separately staged archive retry found a stock COPY CLASS setup refusal when generic preflight classified its deliberately absent destination as an input. No transfer began. The narrow fix `304700196ec` is running the standard epyc7 gate before the serial retry resumes.
- Epyc13 completed its normal 03:30 wave retirement at 03:38:18 with 594 guard refusals and no deletion. The earlier 03:30 alert missed a successful 02:36 pass because its completion was in the durable log only. Watchdog receipt fix `9cfaf97f5e4` passed the stock gate, merged, and is deployed in `rt/current=520706dc02c2`.

## CODEX notes — 2026-12-10 04:20 PST

- Epyc13 writeback drained after the inherited archive workers finished. The ramp released `oth-ubuntu-3455963-1796884663` at 03:47, `oth-ubuntu-201419-1796885594` at 03:57 and `oth-ubuntu-3412454-1796884648` at 04:08 after successive clear samples. Controller exit 0.
- Cleanup on epyc14 found the normal 03:53 wave-retire pass guarded all 570 candidates. Stock emergency pruning threshold is 65 GiB free. E14 had 1,227 GiB free at 04:10 with a current net fall of 81.6 GiB/h. The active QC8R routed writes totalled 145.7 GiB over the preceding hour. Current QC, HEAD and V4 inputs stay protected.
- Exact epyc7 gate `oth-ubuntu-2146700-1796903229` reached 39,126 tasks and its 20 GiB memory cap inside the f96 spill fixture. Standard cancellation stopped only this scope at 04:14:51. Retained fixture state is `/srv/opentallas-scratch2/claude/mq-gate/slot0/wt/tmp/gc-304700196e-f96`. The fixture now pins the real tar before installing mock commands. The isolated 14-case replay passed in 15.6 seconds with TasksMax 128 and 96.3 MiB peak.
- Copy preflight branch `0402642e5e4` runs the stock epyc13 gate as exact `oth-ubuntu-3390335-1796905208` with TasksMax 512. Versioned QC archive retry remains pending that rollout. The t4_21 exact triplet is first after its DRC and shorts passed. Stale metadata-only originals remain immutable.

## QC8R archive recovery — 2026-12-10

The guarded pilot and batch recovered 31 exact archives using one copy stream at a time. Twenty-one fills reused original paths after matching both archived DRT metadata files. The ten versioned counterparts below preserve the original metadata and point to coherent `routed.odb`, `drt.log`, and `drt_drc.rpt` triplets. These are scratch archive pointers for DIE-QC.

The pilot was `oth-ubuntu-709125-1796909954` and the first batch scope for t50_21 was `oth-ubuntu-846372-1796910408`. Final scope `oth-ubuntu-1939303-1796913448` copied t40_23 successfully. Its publisher's SSH acknowledgment timed out after 55 seconds while remote SHA-256 continued. The verifier then published the expected 817,808,163-byte ODB under `qc8r_export/t40_23/routed.odb`, digest `b8bede262a8da158867bd5473376c80badf8a99a8cb6836b0348caebaa8c2096`. That resolves the controller's terminal t40_23 record. The serial controller now allows up to 900 seconds for that exact readback step.

Paths are relative to `epyc13:/srv/opentallas-scratch2/claude/DIE-QC/qc8r_archive_recovery_1210/incoming/`.

| Tile | Versioned directory | routed.odb SHA-256 |
| --- | --- | --- |
| t4_21 | `t4_21__c1b89a98ba09` | `c1b89a98ba09a0acd6c4d81920e14fd00c9a84689ea99fe947aaaca1ee829309` |
| t50_21 | `t50_21__110ef33963a3` | `110ef33963a3bfb087f11a2ac9beff5da06a5612743ebad87a5e9b8baaed5a8d` |
| t20_20 | `t20_20__6cfb9ad7d525` | `6cfb9ad7d525af5e4fedc5894b5726257dbdbc4bb2fa2930e0accbc57085a1d0` |
| t20_22 | `t20_22__a44a874c579c` | `a44a874c579c7975caf96873776341c9fa35d1028861d1f91b13d5aa7b85c4f1` |
| t22_20 | `t22_20__1f979f378c8a` | `1f979f378c8a9a01632b6b53ea416a63599d9340e23ab575886074deec17427b` |
| t22_21 | `t22_21__ae5c1e7651c3` | `ae5c1e7651c309c01411c875e25cfe2bb1e7ce6d037a1b242b15ee50b7a67918` |
| t24_19 | `t24_19__a51905ca9fbc` | `a51905ca9fbc91613999ab642f641a6d6af1d8357d97fb9010aca282c1536a7e` |
| t24_21 | `t24_21__6b23d5e89ebf` | `6b23d5e89ebfb5a0963e93765cb46649997bc9574d75317a1dcaf243de3c6319` |
| t24_22 | `t24_22__43a0287eff23` | `43a0287eff23d09cf52fcc0c5e4433b89c74ba5bd86f4e6214a94d9cac417f9f` |
| t25_19 | `t25_19__4a5f9a074d7f` | `4a5f9a074d7ff9223f9de34c68aa83c0923f2252dd425e22372c27f5afc92b59` |
