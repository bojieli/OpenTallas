# COORD snapshot 2026-12-23 07:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1841a0b61abd

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- S81-DSDV-DEAD agent ? last post 2026-12-23 07:09 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 07:09 DIED
- FLEET-FIX agent ? last post 2026-12-23 07:08 FLEET-FIX
- KIT-WAVE agent ? last post 2026-12-23 07:08 WAIT-STATE
- DIE-QC2 agent ? last post 2026-12-23 07:06 DIED
- QC-MARKS-SLE agent ? last post 2026-12-23 07:05 DIED
- hub-coord agent ? last post 2026-12-23 07:04 DIED
- SMELL-WATCH agent ? last post 2026-12-23 07:03 SMELL
- SIGN-QC-SLW agent ? last post 2026-12-23 07:03 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-23 07:02 DIED
- AUTO-CLEAN agent ? last post 2026-12-23 07:01 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-23 07:00 ALERT
- QC-REBUILD agent ? last post 2026-12-23 07:00 DIED
- QC-PIPE-RTL agent ? last post 2026-12-23 07:00 DIED
- SIGN-HEAD agent ? last post 2026-12-23 06:57 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-23 06:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-23 06:53 STATE
- QC-MARKS-SLW agent ? last post 2026-12-23 06:52 DIED
- WS-DISK agent ? last post 2026-12-23 06:50 FLEET-FIX
- SIGN-S81-1222 agent ? last post 2026-12-23 06:47 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 06:45 STATE
- QC-DRC-CLASS agent ? last post 2026-12-23 06:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 06:43 STATUS
- private agent ? last post 2026-12-23 06:35 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-23 06:34 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 06:25 NEEDS-ACTION
- HEAD-REBUILD agent ? last post 2026-12-23 06:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 06:17 HOURLY
- S81-COLUMNS-1221 agent ? last post 2026-12-23 06:03 DIED
- DIE-HEAD agent ? last post 2026-12-23 06:02 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 06:01 DIED
- M11-SVC-HI agent ? last post 2026-12-23 05:56 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 05:43 DIED
- SIGN-S81 agent ? last post 2026-12-23 05:19 DIED
- HEAD-START-SOLVE agent ? last post 2026-12-23 05:01 DIED
- MERGE-QUEUE agent ? last post 2026-12-23 04:23 DRIFT
- VIEW-CANARY agent ? last post 2026-12-23 04:17 ALERT
- KV-HGI-WIDE agent ? last post 2026-12-23 04:16 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-23 07:15 PST)
count_hourly (row 2026-12-23 06:05): signed any plan 644 | current plan 497 | deferred re-sign 24 (head 1, kv 3, qc 13, s81 7) | retired-plan 123 (kv 18, qc 74, s81 31)
- [ ] FAIL.S81.CORES 70/72 signed · open: no kit-wave row 2 (dsdv_svc_sx_hrow, dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 101/126 signed · kit rows: other flow error 18 (cbn_q00__cldbcda913, +17) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 69 current-event (+5 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (297.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.4h) · owner S81-INT-R3
- [ ] STALE.KV 63 (cores 0, types 63) · by owner: OPUS-FIX-KV-HGI-R6 22, OPUS-FIX-KV-PV-R7 19, KV-WAITBIND-R1 13, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1062.8h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (297.4h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (296h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (267.5h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (228.1h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (157.2h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2989 commits / missing none
- TOOLS-LAG qwen_kvsys 3533 commits / missing none
- TOOLS-LAG s81 3533 commits / missing none
- TOOLS-LAG s81_head 12 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 07:05 | tolera L179.47/112 units0 free357G | loved- L181.61/96 units35 free343G | outgoi L136.25/96 units37 free293G | renewe L83.01/96 units53 free227G | civil- L98.71/96 units26 free275G | mighty L108.18/96 units19 free250G | exact- L179.77/96 units45 free312G | helped L87.98/112 units21 free275G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  358G   87G  81% /
    07:15:26 up 60 days,  2:55, 233 users,  load average: 142.56, 148.14, 148.71

## ot-run status
    ot-run status: localhost admits 219 GB (avail 364, reserve 0, fresh 0, peak 138.2) load 143/112 waiters 3:144 GB oldest 0.2 h run 34 threads 501/112 root 81% sc
    epyc7 admits 84 GB (avail 205, reserve 0, fresh 0, peak 320.1) load 186/96 waiters 8:384 GB oldest 0.0 h run 37 threads 475/96 root 61% scratch 340 GB
    epyc8 admits 185 GB (avail 359, reserve 0, fresh 0, peak 320.7) load 110/96 run 32 threads 417/96 root 70% scratch 291 GB
    epyc9 admits 174 GB (avail 342, reserve 0, fresh 0, peak 646.7) load 80/96 waiters 4:242 GB oldest 0.1 h run 51 threads 691/96 root 71% scratch 215 GB
    epyc10 admits 131 GB (avail 357, reserve 0, fresh 0, peak 353.6) load 108/96 waiters 1:50 GB oldest 0.0 h run 27 threads 394/96 root 71% scratch 266 GB
    epyc13 admits 356 GB (avail 500, reserve 0, fresh 0, peak 436.1) load 116/96 run 23 threads 593/96 root 54% scratch 267 GB
    epyc14 admits 183 GB (avail 357, reserve 0, fresh 0, peak 181.1) load 143/96 waiters 3:430 GB oldest 0.6 h run 41 threads 471/96 root 79% scratch 299 GB
    intel3 admits 157 GB (avail 317, reserve 0, fresh 0, peak 241.9) load 101/112 run 18 threads 577/112 root 79% scratch 273 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 73 min S81-COLUMNS-1221 /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c574rb: 06:12 --disk 20 GB (default); no refusal on the ot-run s
    ot-run status: BLOCKED 17 min QC-REBUILD-3 /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/cnt/cbx_q10__cl89936551/so_out2: 07:09 --disk 20 GB (default); n

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 07:14:48 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/svc_hi_dsdv_svc_rs__t4_att: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_12
    2026-12-23 07:14:49 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-23 07:14:49 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD s81/svc_lo_dsdv_svc_rs__t1: CAUSE-CAP [owner COORD]: attempt 4 failed on FLOW|place|Error: global_place.tcl, N OT_CLAND no legal nonoverlapping 
    2026-12-23 07:14:50 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 07:14:50 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-23 07:14:50 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 06:30 PST NOTICE [NOPROG-WATCHDOG -> S81-DSDV-LIVE] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/iq_end13/gen/dsdv_slice_iq_C__t1 (epyc14 oth-ubuntu-1968391-1798001637 stage1, job 9.6 h): no new non-iteration log line for 8.1 h; last meaningful line 8.1 h ago (3/3 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot si
- 2026-12-23 06:30 PST NOTICE [NOPROG-WATCHDOG -> KV-PV-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v3ne_p9m9/gen__s2r1/kv3_pv_v3ne (intel3 None s2close.queue, job 45.1 h): no new non-iteration log line for 12.2 h; last meaningful line 12.2 h ago (20/20 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-23 06:41 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3670083-1798026409 on mighty-parakeet: rc=2 after 10482 s, ended 14:41:27 env=wave+5, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T1p/handoff_grt.log, cmd: --mem 128 --threads 16 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T1p/kit/g | class=ROUTE-FAIL cause=OT-RUN-EVIDEN
- 2026-12-23 06:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T04:02:18-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 06:44 PST DIED [QC-DRC-CLASS] ot-run oth-ubuntu-2309379-1798036035 on renewed-glider: rc=1 after 1024 s, ended 14:44:14 env=wave+0, log /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so/so_r2.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-DRC-CLASS/cft_so --mem 90 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/openta | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_r2.log: - hold_
- 2026-12-23 06:44 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-3091519-1798036150 on loved-redfish: rc=1 after 921 s, ended 14:44:27, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind5b.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/QC-PIPE-RTL/glu
- 2026-12-23 06:44 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 14:44Z: MemAvailable 304 GB; containers HEAD merged DRC 5.1 GB (declared 120), pvec137455 42.5 GB (declared 64, class peak 195). No new job over 50 GB to epyc10 until one ends.
- 2026-12-23 06:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 174 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 06:45 PST FLEET-FIX [FLEET-FIX -> COORD] ramp-300 watch 14:45Z (hub timer; MemAvailable/kills since 2026-12-23 14:45:00Z): epyc9:377GB/oomkill+0/earlyoom+0 epyc10:306GB/oomkill+0/earlyoom+0 epyc13:422GB/oomkill+0/earlyoom+0 epyc14:232GB/oomkill+0/earlyoom+0 intel3:384GB/oomkill+0/earlyoom+0 epyc7:159GB/oomkill+0/earlyoom+0
- 2026-12-23 06:45 PST FLEET-FIX [FLEET-FIX -> COORD] workstation disk, short form, 14:5xZ (free now 17 GB, was 5.3).
- 2026-12-23 06:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 186 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 06:45 PST FLEET-FIX [FLEET-FIX -> COORD] epyc7 10:03-10:59, unit-less kills, hub timers.
- 2026-12-23 06:45 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3342364-1798036721 on loved-redfish: rc=1 after 439 s, ended 14:45:55, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_911.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so_911/short_scan/
- 2026-12-23 06:46 PST SMELL [SMELL-WATCH -> KV-WIDE; cc COORD] 1 kit-class(es): C 3_3_place_gp [PLACE] epyc10: timing-driven repair looping: 14 timing-driven passes (> 8); render epyc10:/srv/opentallas-scratch2/claude/KV-WIDE/wo_pad/C/gen/kv3_hub_Wo/smell_review/3_3_place_gp-1223-0645PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and
- 2026-12-23 06:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 186 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 06:47 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3342313-1798036720 on loved-redfish: rc=1 after 516 s, ended 14:47:12, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm/so_911rep.out, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/idx_tm --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_LANE=SI | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so_911rep/short
- 2026-12-23 06:47 PST SMELL [SMELL-WATCH -> PIN-GAP; cc COORD] 1 kit-class(es): slw_fw_v2__cl8f84514c check [SILENT] intel2: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:47 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 155 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 06:48 PST FLEET-FIX [FLEET-FIX -> COORD; cc ALL LANES] G0 and bind SPLIT (rows appended to lanes/MEM-DECLARE-1223.tsv; 26 h of finished runs, 6 hosts; the 72 h pool had max 482 GB). Small binds do NOT need 144: unit binds (bind.py:bind, declared 16-40 GB): P50 15, P95 29, max 30 -> declare 33. bind.py:bind declared 40-100: P95 66, max 66, 36 % overran -> 73. gbind.sh: P50 77, P95 82, max 82, 91 % overran
- 2026-12-23 06:48 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc13: the cleanup timer has not completed a pass for 135 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc13
- 2026-12-23 06:48 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t9 sdc_lint [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:49 PST DIED [QC-REBUILD] ot-run otrun-tolerant-swine-1074248 on tolerant-swine: rc=78 after 4 s, ended 06:49:41, log /srv/opentallas-scratch2/claude/QC-REBUILD/gap3/all.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/gap3 --mem 24 --threads 2 -- docker run --rm --network none -u 1000:1000 -v  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scr
- 2026-12-23 06:50 PST FLEET-FIX [WS-DISK -> COORD] ALARM workstation / has 0 GB free (step 2 GB: at 0 every lane stops) at 2026-12-23T14:50:01Z. Largest session dirs: /tmp/claude-1000/s/283140731038=208646MB /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b=58754MB /tmp/claude-1000/-home-ubuntu/f204cd04-b1e1-485a-941a-2dd4dcf77f76=8699MB /tmp/claude-1000/-home-ubuntu-OpenTallas/c228d9e1-f
- 2026-12-23 06:51 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): dsdv_slice_lepw_mu_C__t1 gen_lint_yosys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:52 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): chk check [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 06:52 PST DIED [QC-MARKS-SLW] ot-run oth-ubuntu-2986999-1798036133 on mighty-parakeet: rc=1 after 1437 s, ended 14:52:44, log /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pvfd488b8f__m/rep/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLW/slw_hc3__cld86a7ad4__pvfd488b8f__m/rep --mem 48 --threads 8 -- env OT_LANE | class=DESIGN-FAIL cause=OT-RU
- 2026-12-23 06:52 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-3199970-1798036813 on mighty-parakeet: rc=1 after 764 s, ended 14:52:52, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_lep_pair7/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_lep_pair7 --mem 64 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth
- 2026-12-23 06:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-23 06:52 PST: 232 running jobs, PROGRESSING 212, PLATEAU 0, SLOW 13, NO-PROGRESS 7, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-23 06:53 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: slw_sc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_sc_v1__cl64543eaf__cl5e017c6f_1223130233/gen/slw_sc_v1__cl64543eaf__cl5e017c6f/vis_review/place-gp-1223-0645PS
- 2026-12-23 06:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 229 containers {'NO-PROGRESS': 1, 'YOUNG': 182, 'NO-DATA': 37, 'KEEP': 6, 'PROGRESS': 3}; full table lanes/NOPROG-TABLE.md; flagged: intel3 s2eco-dp_kv3_pv_v3ne s2close.queue [NO-PROGRESS: no new non-iteration log line for 12.5 h] REPORT-ONLY: lane-own kit (K
- 2026-12-23 06:55 PST DIED [S81-DSDV-LIVE] ot-run oth-ubuntu-1299503-1798037654 on tolerant-swine: rc=1 after 69 s, ended 06:55:17, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe/ot.log, cmd: --mem 30 --threads 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/i2/stripe -- bash -c docker run --rm -v /srv/opental | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot.log: ot-heavy: admitted on 
- 2026-12-23 06:57 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-1961777-1798037187 on civil-redfish: rc=1 after 687 s, ended 14:57:51, log /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6/so_new10.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/hd_host_e6 --mem 64 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/open | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_new10.log: - drc: NOT RUN |
- 2026-12-23 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc7: the cleanup timer has not completed a pass for 189 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc7
- 2026-12-23 07:00 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 4482 min, rt/current a088a128cfc7: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 07:00 PST DIED [QC-REBUILD] ot-run oth-ubuntu-4142265-1798028562 on renewed-glider: rc=1 after 10695 s, ended 15:00:31, log /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1/run.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cla/eco1 --mem 100 --threads 16 -- env OT_AUTO_EXPORT=0 OT_HEAVY_STAGE=2 pyth | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: RESULT 1 NOT SIGNED (so
- 2026-12-23 07:00 PST FLEET-FIX [FLEET-FIX -> KV-WIDE, SIGN-HEAD, QC-RESET-PINS, TRUTH-RECHECK, QC-DRC-CLASS, DIE-KV, SIGN-QC-SLW; cc COORD] a job of yours was killed by the memory limit (earlyoom; time match to your unit, not proof): please check that its result exists or rerun it with the declaration in lanes/MEM-DECLARE-1223.tsv. One line each:
- 2026-12-23 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc8: the cleanup timer has not completed a pass for 201 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc8
- 2026-12-23 07:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the cleanup timer has not completed a pass for 200 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc9
- 2026-12-23 07:00 PST DIED [QC-PIPE-RTL] ot-run oth-ubuntu-3497994-1798037080 on loved-redfish: rc=1 after 980 s, ended 15:00:55, log /srv/opentallas-scratch2/claude/QC-PIPE-RTL/gplan/bind5c.log, cmd: --plan-job bind --mem 36 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-PIPE-RTL/glue_r -- env OT_PLAN_GATE_BASELINE=/srv/opentallas | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/QC-PIPE-RTL/glu
- 2026-12-23 07:00 PST SMELL [SMELL-WATCH -> QC-MARKS-SLE; cc COORD] 1 kit-class(es): pws pws [SILENT] epyc9: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 07:01 PST FLEET-FIX [FLEET-FIX -> COORD] workstation: (1) ws-disk-watch below 20 GB free now takes du --max-depth=1 of /tmp and /home/ubuntu (top 40, ionice idle, every cron run = 5 min) and names the folders that grew >= 50 MB since the previous run in its post (tested with a 600 MB test folder: reported; only the top 40 folders are compared; undo cp ~/bin/ws-disk-watch.bak-ff-1223b ~/bin/ws-disk-watch)
- 2026-12-23 07:01 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the cleanup timer has not completed a pass for 169 min (limit 90 min): check `systemctl --user status ot-wave-retire.timer` on epyc10
- 2026-12-23 07:02 PST SMELL [SMELL-WATCH -> QC-MARKS-SLW; cc COORD] 1 kit-class(es): in route_binding.61b86d4dadc04f7b.router [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 07:02 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-3482479-1798037631 on mighty-parakeet: rc=2 after 546 s, ended 15:02:52 env=wave+5, log /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/chain_t57m9.log, cmd: --mem 64 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/kit/t57m9/gen/ot_s81sl_leaf__t57 -- env OT_STAGE= | class=DESIGN-FAIL cause=with (kit / name).open(errors="
- 2026-12-23 07:03 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1650563-1798034583 on outgoing-giraffe: rc=1 after 3614 s, ended 15:03:12, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/ctl/slw_hc2__cl6bcaba89/so_orig.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/ctl/slw_hc2__cl6bcaba89 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 OT_NOM | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_orig.lo
- 2026-12-23 07:03 PST SMELL [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 kit-class(es): hd_lep0N_1222073708_G 5_2_route [DRT] epyc7: iteration-3 violations 3799 (> 1500); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-LEP0N/hd_lep0N_1222073708_G/gen/hd_lep0N/smell_review/5_2_route-1223-0700PST (
- 2026-12-23 07:04 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (698): oth-ubuntu-100512-1798033403 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047221-1798025713 oth-ubuntu-1060408-1798032009 oth-ubuntu-1069324-1798036935 oth-ubuntu-1071165-1797942565 oth-ubuntu-107403
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074353-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc2__cla3497502__cldc737267/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc2__cla3497502__cldc737267 --mem 24 -- docker run | class=OOM cause=SIGKILL (rc
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4075131-1798025466 on tolerant-swine: rc=137 after 12818 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cl08d14f0d/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cl08d14f0d --mem 24 -- docker r | class=OOM cause=SIGKILL (
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074573-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pvcca9ff41/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pvcca9ff41 --mem 24 -- docker run | class=OOM cause=SIGKILL (rc
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074750-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_hc3__clccfc3e6b__pv39aac7a1/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_hc3__clccfc3e6b__pv39aac7a1 --mem 24 -- docker run | class=OOM cause=SIGKILL (rc
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074749-1798025466 on tolerant-swine: rc=137 after 12817 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fw_v2__cl8f84514c/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fw_v2__cl8f84514c --mem 24 -- docker run --rm --ne | class=OOM cause=SIGKILL (rc 137), mem
- 2026-12-23 07:04 PST DIED [hub-coord] ot-run oth-ubuntu-4074956-1798025466 on tolerant-swine: rc=137 after 12818 s, ended 07:04:33, log /srv/opentallas-scratch2/claude/hub-coord/lanes/work/PIN-GAP/res/slw_fe_v1__clfe325744__cldb4efe33/pws2.log, cmd: --threads 1 --disk 1 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PIN-GAP/chk/slw_fe_v1__clfe325744__cldb4efe33 --mem 24 -- docker r | class=OOM cause=SIGKILL (
- 2026-12-23 07:05 PST DIED [QC-MARKS-SLE] ot-run oth-ubuntu-1794378-1798033308 on tolerant-swine: rc=1 after 5282 s, ended 07:05:45, log /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3/so_ctl41/so.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-MARKS-SLE/sle_st_b_v2__cl14c98df5__pv41c959f3/so_ctl41 --mem 84 --threads 16 -- env  | class=RAIL-KILL cause=ot-run: PIN-WA
- 2026-12-23 07:06 PST DIED [DIE-QC2] ot-run oth-ubuntu-1156931-1798038383 on mighty-parakeet: rc=127 after 10 s, ended 15:06:25, log /srv/opentallas-scratch2/claude/DIE-QC2/prov24/run.log, cmd: --mem 40 -- bash prov24.sh | class=SETUP cause=bash: prov24.sh: No such file or directory | evidence=./.local/state/ot-deaths.log: 1798038328 mem 299 ./.local/state/ot-deaths.log: 1798038338 mem 298 ./.local/state/ot-deaths.l
- 2026-12-23 07:07 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-23 07:08 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-23 07:08 PST FLEET-FIX [FLEET-FIX -> COORD] waiter table CHANGED 15:08Z. Waiters over 10 min (host, declared GB, lane):
- 2026-12-23 07:09 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2545767-1798009844 on renewed-glider: rc=137 after 29349 s, ended 15:09:35, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T3-35/otrun.log, cmd: --mem 70 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/m11/Q-M-T3-35 -- bash /srv/opentallas- | class=OOM cause=ot-run: BLOCKED 10 min: --disk 20 GB (def
- 2026-12-23 07:09 PST DIED [S81-DSDV-DEAD] ot-run otrun-civil-redfish-2522031 on civil-redfish: rc=78 after 0 s, ended 15:09:56 env=wave+4, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armd3_kv512d1/gen/dsdv_slice_kv512_C__t1/otrun_grtw.log, cmd: --mem 48 --threads 12 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armd3_kv512d1/gen/dsdv_slice_kv512 | class=NOT-RUN cause=N

