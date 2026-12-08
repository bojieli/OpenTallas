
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
