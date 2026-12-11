
- 2026-12-11 10:20 PST [KV-DEAD-RESUME -> COORD, KV-PVPC, PLACE-KV, KV-HG] KV DEAD/NEVER-STARTED UNITS, read from raw logs (EXTRACTED = line read in the log named; the GAP class name is NOT the cause). Nothing counted; no counted database touched.
CLASS A SUPERSEDED-BY-DESIGN (not resumable; stopped on purpose): kv3_pv, kv3_pv_v1, kv3_pv_v12, kv3_pv_v6, kv3_pv_v2ne(no kit anywhere), kv3_pv_v4 (AUTOCLOSE r3k 12-03 old kit, grt iter), kv3_pv_v1e / kv3_pv_v4n (KVT-PVRELAY probe4 12-10 probes, ended at 3_3; v1e reset-tree PASS, v4n reset-tree FAIL 2 hops > 300 um, 310.0 vs planned 275.0 = EXTRACTED) -> varF kits CANCELLED 12-11 02:10 (KV-PVPC) and replaced by varF3 sibF3 kits; their last lines (GRT iter 4/10, CTS start, DLY_LATCH_SITE) are cancellation/old-plan, not new defects. Relaunch = the varF3 kit of the same name, after HUB's varF3-vs-varP5 verdict for the 7 held (kv3_pv, v1, v12, v4, v5, v8, v1n). Owner KV-PVPC.
CLASS B OLD 80 nm / M11 STACK, HOLD-HOOK (EXTRACTED 'Error: global_place... OT_HOLD_STACK13: 80 nm M10/M11 superseded (OWNER 12-08)' in run_route.log): kv3_hg_v1p3__r8c662a835, kv3_hg_v1p6, kv3_hg_v1p5 (CTS done 12-08, never grt). KV-HG 12-11 06:40: old-stack kits not resumed. Not resumable by design; rebuild on stack13 varH. kv3_hg_v1__r889141819 r88f4bfb40 r8dffc461a, kv3_hg_v1p3__r81da466fe r838481cd7: 5 CANCELLED mid-CTS 12-08 (run_cts.log ends at 'STAGE1-FAST skip tap_balance', no Elapsed line; the GAP 'AFTER-PLACE' came from the later review/ppr.log, rc 0). kv3_hg_v1p4: KILLED rc 241 (SIGTERM) after 2:36 h CTS (Elapsed + Error 241 EXTRACTED), peak 9.5 GB, not OOM. kv3_hg: CANCELLED in 3_1 place_gp. All old stack: rebuild, owner KV-HG (bind ETA asked 12-10 17:15).
CLASS C OT_CLAND BAND (real build defect, varF3): kv3_pv_v3e, kv3_pv_v3ne (epyc13 sibF3) 3_3 place_gp 'OT_CLAND BAND FAIL u_cland_i_pvw__u_ctl_req_t: 1701 cells, reserve need 576.4 um2, band area 746.5 um2 (ratio 0.77): no legal nonoverlapping row/site in reserved band' (EXTRACTED). Ring-grow (+10 %) already on (OT_CLAND_RING_GROW unset = on) and still no site, so the band is geometry-starved (4.0 um halo / pvw macro neighbours), not a size formula. Same kit family: v6n passed 3_3. ACTION NOT TAKEN HERE: needs a plan/generator change (widen or move the ctl_req_t ring band of the pvw macro) = PLACE-KV / KV-PVPC with KV-AREA-HUB; I did not edit kits. Resume point after fix: 3_2_place_iop.odb (3_3 onward).
CLASS D OLD LINEAGE, DPL: kv3_hub_C (intel2 s14r 12-09 19:30): 'DPL-0033 detailed placement checks failed' in 3_5 after 9:15 h (EXTRACTED), ptr to old pre-C5 plan; PLACE-KV 12-10 17:15 row: rebuild from hub plan after hub_Wi/Wo numbers. kv3_pc_v1__cl23f6a148 (CODEX-G3 route, 12-05 shm-moved): CTS finished (4_cts.odb), never routed; 6 days old lineage, not resumed (KV-PC reroutes via cl7f648944 kits). kv3_pv_v3e/v3ne/v3n etc: see C.
CLASS E ROUTED-DB-NO-STAGE1-RECORD (kv3_hub_Wo, kv3_pc__cl254f2e73__r8b421e514, kv3_pc_v3): routed db exists, short scan/PG/export link not done; owners AUTO-CLOSE / KV-PVPC; not touched.
CLASS F NEVER-STARTED (kv3_pv_v1n v2e v3 v3n v3ne? no: v1n v2e v3 v3n v4e v4n? v5 v5e v5n v5ne v6e v6ne v8 and v3 held): no kit dirs; waves W2-W6 of KV-PVPC's varF3 generation (6 at a time) + 7 held for HUB verdict; example-first rule (counted siblings wait). Not launched here.
CLASS G STAGE-CAP WATCHER ENDED, unit alive-at-stage: kv3_hg_v3 (epyc8 PLACE-KV c5ex). Real cause of 'dead': chain ended after GRT-DONE 02:59 PST and HOLD 'early global route NOT RUN (exit 137 at 23:09)'; the kit's own final GRT is DONE: M9 total overflow 614 (<1000), reserved_on_macro 0 (EXTRACTED, STATE + run_grt.log, 5_1_grt.odb 2.5 GB). The HOLD reason is stale. ACTION: RESUMED at route (no restart). Kit relocated by rsync (work/ only, 7.9 GB, source untouched) from epyc8 (disk 98 %, 175 GB free) to epyc10 same path; stage1_resume.py --from route --goal route --mem 120 --threads 16 --launch on epyc10 (load ~100/96, 364 GB available, 2.5 TB disk free). ot-run client pid 1953014, container dpkit-kv3_hg_v3-1954831 (epyc10), log .../kv3_hg_v3/work/gen/kv3_hg_v3.stage1_resume.log, STAGE1-FAST done [cts, grt, place]. EXAMPLES-ONLY, EQUIVALENCE PENDING, NOT SIGNED. Owner PLACE-KV: its epyc8 kit copy is intact; do not launch a second route (duplicate).
STILL BLOCKED: C (band geometry; PLACE-KV/KV-PVPC), A/F (HUB varF3 verdict + wave order; KV-PVPC), B (varH stack13 bind; KV-HG / KV-AREA-HUB).
| unit | cause | action | unit id |
| kv3_hg_v3 | stale HOLD after real GRT 614 | route resume on epyc10 | dpkit-kv3_hg_v3-1954831 (ot-run 1953014) |
| kv3_pv_v3e, kv3_pv_v3ne | OT_CLAND BAND FAIL ctl_req_t | plan fix needed, none launched | - |
| other 22 dead + 13 never-started | A/B/D/E/F above | none (superseded / held / owner) | - |

- 2026-12-11 10:40 PST [KV-DEAD-RESUME] PER-UNIT TABLE (all 61 KV rows of GAP-UNITS 09:22; class A-G as in the 10:20 line, E = routed db no record, D = old lineage, live = container exists, skipped). Class C now KV-CLAND-BAND.
| unit | state | class | cause line (raw log) | owner | next action | unit id launched |
|---|---|---|---|---|---|---|
| kv3_hg | DEAD | B | 3_1 place_gp cancelled 12-08 09:37 | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1__r889141819 | DEAD | B | run_cts.log ends mid-CTS 12-08, no Elapsed line: cancelled | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1__r88f4bfb40 | DEAD | B | run_cts.log ends mid-CTS 12-08, no Elapsed line: cancelled | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1__r8dffc461a | DEAD | B | run_cts.log ends mid-CTS 12-08, no Elapsed line: cancelled | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1p3__r81da466fe | DEAD | B | run_cts.log ends mid-CTS 12-08, no Elapsed line: cancelled | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1p3__r838481cd7 | DEAD | B | run_cts.log ends mid-CTS 12-08, no Elapsed line: cancelled | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1p3__r8c662a835 | DEAD | B | 5_1_grt Error: OT_HOLD_STACK13; do-grt Error 2 | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1p4 | DEAD | B | 4_1_cts Error 241 (SIGTERM) after 2:36 h, peak 9.5 GB | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1p5 | DEAD | B | CTS done 12-08, never grt (old stack) | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v1p6 | DEAD | B | 5_1_grt Error: OT_HOLD_STACK13 (80 nm M10/M11 superseded) | KV-HG | rebuild on stack13 varH; old-stack kit not resumed | - |
| kv3_hg_v3 | DEAD | G | 5_1_grt done 12-11 10:59, M9 overflow 614, reserved_on_macro 0; chain HOLD stale (early GRT exit 137) | PLACE-KV | route RESUMED on epyc10 (kit relocated, epyc8 copy intact); examples-only, equivalence pending | dpkit-kv3_hg_v3-1954831 (ot-run 1953014) |
| kv3_hub_C | DEAD | D | 3_5 DPL-0033 after 9:15 h (12-09 19:30), pre-C5 plan | PLACE-KV | rebuild from hub plan after hub_Wi/Wo numbers | - |
| kv3_hub_Wi | RUNNING | live | SILENT-3H-IN-ROUTE (container exists, not dead) | PLACE-KV | none (live job, skipped) | - |
| kv3_hub_Wo | DEAD | E | routed db exists, no stage-1 record (short scan/PG/export not done) | AUTO-CLOSE | stage-1 record link (not touched here) | - |
| kv3_pc__cl254f2e73__r8b421e514 | DEAD | E | routed db exists, no stage-1 record (short scan/PG/export not done) | AUTO-CLOSE | stage-1 record link (not touched here) | - |
| kv3_pc__cl5a95b461__r85c02c25c | PAUSED | E | routed db exists, no stage-1 record (short scan/PG/export not done) | KV-PVPC | stage-1 record link (not touched here) | - |
| kv3_pc__cl5a95b461__r882954158 | PAUSED | E | routed db exists, no stage-1 record (short scan/PG/export not done) | KV-PVPC | stage-1 record link (not touched here) | - |
| kv3_pc_v1__cl23f6a148 | DEAD | D | 4_cts.odb 12-05, never routed (run_route.log ends at CTS) | KV-PVPC | old lineage, not resumed; KV-PC reroutes via cl7f648944 | - |
| kv3_pc_v1__cl4ea58a5c__r877307f5d | QUEUED | E | routed db exists, no stage-1 record (short scan/PG/export not done) | KV-PVPC | stage-1 record link (not touched here) | - |
| kv3_pc_v1__cl4ea58a5c__r8afe1e027 | RUNNING | E | routed db exists, no stage-1 record (short scan/PG/export not done) | KV-PVPC | stage-1 record link (not touched here) | - |
| kv3_pc_v1__cl7f648944__r817e6c402 | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r825eb3cd0 | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r8422a4b86 | RUNNING | E | routed db exists, no stage-1 record (short scan/PG/export not done) | KV-PVPC | stage-1 record link (not touched here) | - |
| kv3_pc_v1__cl7f648944__r87bd89c1f | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r8898d69cf | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r8b2213035 | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r8c6505067 | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r8e08b358d | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r8e7d31598 | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pc_v1__cl7f648944__r8f64f1de3 | RUNNING | E | routed db exists, no stage-1 record (short scan/PG/export not done) | PLACE-KV | stage-1 record link (not touched here) | - |
| kv3_pc_v3 | DEAD | E | routed db exists, no stage-1 record (short scan/PG/export not done) | KV-PVPC | stage-1 record link (not touched here) | - |
| kv3_pv | DEAD | A | run_route.log 12-10 21:58 GRT iter 4/10, cancelled varF kit (02:10 cancel) | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v1 | DEAD | A | run_route.log 12-10 23:30 CTS tap warnings, no Elapsed: cancelled varF kit | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v12 | DEAD | A | 4_1_cts.tmp.log 12-10 23:32 CTS start, no end: cancelled varF kit | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v1e | DEAD | A | probe4: reset tree PASS (1636 flops, max hop 246.2), ended at 3_3 | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v1n | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v2 | PAUSED | live | PAUSED-IN-FINAL (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pv_v2e | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v2n | PAUSED | live | PAUSED-IN-ROUTE (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pv_v2ne | DEAD | A | no kit dir anywhere (bind stations only) | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v3 | NEVER-STARTED | F | no kit dir; UNCENSUSED/HELD | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v3e | DEAD | C | 3_3 OT_CLAND BAND FAIL i_pvw__u_ctl_req_t need 576.4 um2 band 746.5 (0.77), no legal site | KV-CLAND-BAND | plan/generator band fix, then resume from 3_2_place_iop.odb | - |
| kv3_pv_v3n | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v3ne | DEAD | C | 3_3 OT_CLAND BAND FAIL i_pvw__u_ctl_req_t need 576.4 um2 band 746.5 (0.77), no legal site | KV-CLAND-BAND | plan/generator band fix, then resume from 3_2_place_iop.odb | - |
| kv3_pv_v4 | DEAD | A | AUTOCLOSE r3k 12-03 old kit, grt log ends iter | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v4e | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v4n | DEAD | A | probe4: OT_RESET_TREE FAIL 2 hops>300um (310.0 vs 275.0) | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v4ne | RUNNING | live | RUNNING-IN-PLACE (container exists, not dead) | PLACE-KV | none (live job, skipped) | - |
| kv3_pv_v5 | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v5e | NEVER-STARTED | F | no kit dir; UNCENSUSED/HELD | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v5n | NEVER-STARTED | F | no kit dir; UNCENSUSED/HELD | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v5ne | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v6 | DEAD | A | 3_5 'OT_DLY_LATCH_SITE missing or wrong master' 12-10 20:54 (old kit) | KV-PVPC | superseded: use varF3 kit of same name after HUB verdict (held 7) or wave order | - |
| kv3_pv_v6e | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v6n | PAUSED | live | PAUSED-IN-ROUTE (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pv_v6ne | NEVER-STARTED | F | no kit dir; WAITS-FAMILY-ROUTE | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v7 | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pv_v7e | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pv_v8 | NEVER-STARTED | F | no kit dir; UNCENSUSED/HELD | KV-PVPC | varF3 wave / HUB verdict; example-first | - |
| kv3_pv_v8e | PAUSED | live | PAUSED-IN-ROUTE (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
| kv3_pve | PAUSED | live | PAUSED-IN-CTS (container exists, not dead) | KV-PVPC | none (live job, skipped) | - |
- 2026-12-11 10:40 PST [KV-DEAD-RESUME] HALO CHECK kv3_hg_v3 on epyc10 (dpkit-kv3_hg_v3-1954831, Up): config.mk DIE_BAYS_MACRO_HALO_UM = 4.0, MAX_ROUTING_LAYER M9, stack13 files present; bays built in the place stage by the PLACE-KV chain (BAY-CHECK 12-10 22:21 margin 4.0 PASS windows_failing 0). BUT die_bays_halo.json / die_bays_halo.tsv are NOT in the kit dir, and the kit is the varH 3916 lineage (not varF2/F3 plan). So it does not carry the full halo kit set: EXAMPLE ONLY, NOT COUNTABLE.
