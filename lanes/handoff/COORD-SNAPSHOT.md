# COORD snapshot 2026-12-25 03:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 30afb6730c25

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 49 live
- S81-SLICE-GUNIT agent ? last post 2026-12-25 02:58 DIED
- private agent ? last post 2026-12-25 02:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 02:54 STATE
- hub-coord agent ? last post 2026-12-25 02:52 DIED
- SMELL-WATCH agent ? last post 2026-12-25 02:49 SMELL
- TOOLFIX-O agent ? last post 2026-12-25 02:49 DIED
- SVC-LO-C agent ? last post 2026-12-25 02:47 DIED
- S81-LEAF agent ? last post 2026-12-25 02:47 DIED
- DIE-KV agent ? last post 2026-12-25 02:47 DIED
- KVLEAF agent ? last post 2026-12-25 02:46 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 02:45 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 02:45 DIED
- FLEET-FIX agent ? last post 2026-12-25 02:43 FLEET-FIX
- KV-PC-ROWS agent ? last post 2026-12-25 02:41 DIED
- S81-STREET agent ? last post 2026-12-25 02:41 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 02:40 STATUS
- KV-HUBS agent ? last post 2026-12-25 02:39 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 02:37 ALERT
- KV-BRIDGE-PC agent ? last post 2026-12-25 02:35 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 02:34 DIED
- S81-GUNIT agent ? last post 2026-12-25 02:34 DIED
- S81-RTL-MAIN agent ? last post 2026-12-25 02:31 DIED
- DIE-QC2 agent ? last post 2026-12-25 02:30 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-25 02:25 NEEDS-ACTION
- SVC-LO-B agent ? last post 2026-12-25 02:23 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 02:23 STATE
- COUNT agent ? last post 2026-12-25 02:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 02:17 HOURLY
- S81-LEAF-SIGN agent ? last post 2026-12-25 02:17 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 02:17 DIED
- C1X-A agent ? last post 2026-12-25 02:13 DIED
- hub-git-sync agent ? last post 2026-12-25 02:11 FLEET
- s81 agent ? last post 2026-12-25 02:08 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-25 02:07 STATE
- DRC-TRUTH-POOL agent ? last post 2026-12-25 02:07 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 01:51 DIED
- KIT-WAVE agent ? last post 2026-12-25 01:42 WAIT-STATE
- PHY-BRIDGE agent ? last post 2026-12-25 01:37 DIED
- S81-SLICE agent ? last post 2026-12-25 01:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-25 01:35 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 01:30 NOTICE
- LECFS-HDCTL agent ? last post 2026-12-25 01:11 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 01:03 RESULT
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 01:03 ALARM
- kw43-wave-1109n agent ? last post 2026-12-25 00:57 DIED
- KV-TIME-SIGN agent ? last post 2026-12-25 00:39 DIED
- DIE-HEAD agent ? last post 2026-12-25 00:35 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 00:34 DIED
- C1X-B agent ? last post 2026-12-25 00:07 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 03:00 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 152 (col_h10_r1__t1__cl95b37463__pv0713a75a, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 58 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (341.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (341.1h) · owner S81-INT-R3
- [ ] STALE.KV 52 (cores 0, types 52) · by owner: KV-WAITBIND-R1 15, OPUS-FIX-KV-PV-R7 15, OPUS-FIX-KV-HGI-R6 14, unowned 3, KV-ALLFIX 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-IOPC-R4 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1106.6h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (339.7h) · owner FAM-KV-IOPC-R4
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3992 commits / missing none
- TOOLS-LAG qwen_kvsys 3992 commits / missing none
- TOOLS-LAG s81 3992 commits / missing none
- TOOLS-LAG s81_head 2 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 02:05 | tolera L188.87/112 units0 free189G | loved- L181.62/96 units33 free235G | outgoi L160.22/96 units29 free113G | renewe L137.18/96 units35 free194G | civil- L229.07/96 units65 free207G | mighty L135.25/96 units25 free152G | exact- L274.14/96 units50 free328G | helped L51.26/112 units15 free91G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    03:00:29 up 61 days, 22:40, 271 users,  load average: 130.64, 183.63, 203.17

## ot-run status
    ot-run status: localhost admits 70 GB (avail 306, reserve 0, fresh 0, peak 121.2) load 131/112 waiters 1:73 GB oldest 0.1 h run 23 threads 877/112 root 91% scra
    epyc7 admits 0 GB (avail 349, reserve 283.3, fresh 0, peak 22.9) load 125/96 waiters 10:362 GB oldest 0.2 h run 34 threads 434/96 root 73% scratch 157 GB
    epyc8 admits 149 GB (avail 303, reserve 0, fresh 0, peak 487.2) load 153/96 waiters 15:543 GB oldest 0.2 h run 44 threads 379/96 root 73% scratch 190 GB
    epyc9 admits 241 GB (avail 445, reserve 0, fresh 0, peak 625.9) load 164/96 waiters 2:111 GB oldest 0.1 h run 42 threads 472/96 root 71% scratch 350 GB
    epyc10 admits 107 GB (avail 239, reserve 0, fresh 0, peak 346.5) load 178/96 waiters 3:228 GB oldest 1.4 h run 42 threads 591/96 root 65% scratch 226 GB
    epyc13 admits 306 GB (avail 507, reserve 38.5, fresh 0, peak 114.3) load 130/96 run 29 threads 960/96 root 63% scratch 131 GB DRAINING (131 of 150 GB, new job d
    epyc14 admits 144 GB (avail 296, reserve 0, fresh 0, peak 568.8) load 168/96 waiters 10:316 GB oldest 0.1 h run 47 threads 433/96 root 68% scratch 206 GB
    intel3 admits 207 GB (avail 394, reserve 0, fresh 0, peak 556.5) load 163/112 run 45 threads 515/112 root 70% scratch 104 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 67 min HEAD-DRC-FIX /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pins/kv3_hg_v1__r889141819-cdebfa701615: 02:54 --disk 1 GB; no refusal o

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 02:59:45 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl7a55c676: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 02:59:46 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-25 02:59:46 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/coll_core: LBL-FAIL: lanes/VIS-COVERAGE.tsv row coll_core is FAIL: no relaunch / first attempt until its family row is PROBE-PASS 
    2026-12-25 02:59:46 PST AUTOPILOT: KIT-WAVE LAUNCH-HELD qwen_compute/coll_core: CAUSE-CAP [owner QC-INT-R3]: attempt 4 failed on ROUTING|geom|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=
    2026-12-25 02:59:50 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 02:59:51 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4924 (every 3, rt tools:cee396): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 02:19 PST DIED [COUNT] ot-run oth-ubuntu-870757-1798193671 on civil-redfish: rc=1 after 299 s, ended 10:19:25, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w5/4 --mem 9 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 299 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 02:19 PST DIED [COUNT] ot-run oth-ubuntu-832171-1798193648 on civil-redfish: rc=1 after 343 s, ended 10:19:47, log none, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w5/5 --mem 21 --threads 1 -- docker run --rm --network non | class=NO-LOG cause=rc 1 after 343 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 02:20 PST DIED [hub-coord] ot-run oth-ubuntu-315007-1798193660 on tolerant-swine: rc=1 after 357 s, ended 02:20:04, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/wi_col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47.log, cmd: --mem 26 --threads 4 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p3__t1__cl8ce97bcb__pv625eef47 --hosts epyc14 - | class
- 2026-12-25 02:21 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-1731920-1798192668 on loved-redfish: rc=1 after 1429 s, ended 10:21:28, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/p2r_first.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree2 -- env TREE=tree2 REUSE=/srv/opentallas-scratch2/claude/KV-PC- | class=NO-PATTERN cause=BIND_RC 1
- 2026-12-25 02:23 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 3fab3260dc92 != hub 0bb1060d3464
- 2026-12-25 02:22 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1266999-1798194150 on civil-redfish: rc=1 after 30 s, ended 10:22:55, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t3_a6.log, cmd: --mem 16 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env BOX=1 bash /srv/opentallas-scr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t3_a6.log: FileExistsError: [Errno 17]
- 2026-12-25 02:23 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1274087-1798194156 on civil-redfish: rc=1 after 34 s, ended 10:23:05, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t2_a6.log, cmd: --mem 16 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env BOX=1 bash /srv/opentallas-scr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t2_a6.log: FileExistsError: [Errno 17]
- 2026-12-25 02:23 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1264134-1798194147 on civil-redfish: rc=1 after 68 s, ended 10:23:29, log /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st/t5_a8.log, cmd: --mem 16 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T2T5/st -- env BOX=1 bash /srv/opentallas-scr | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./t5_a8.log: FileExistsError: [Errno 17]
- 2026-12-25 02:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/ot_qwen_tp8_pv_join_t signed but not counted for 2.8 h: missing gate export (set aside: record 648efa774adc4a98 is not in the INDEX although its database is (ledger skip); not dropped as "already exported": /srv/opentallas-scratch2/claud); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-25 02:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + ? owner] ?/qkd_hr_cdc_ch signed but not counted for 2.7 h: missing gate export (set aside: record 46cc9e0ef74c5f96 is not in the INDEX although its database is (ledger skip); not dropped as "already exported": /srv/opentallas-scratch2/claud); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-25 02:27 PST DIED [private] ot-run oth-ubuntu-2960612-1798189206 on loved-redfish: rc=1 after 5856 s, ended 10:27:12, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/run/slw_st_b_v1__cl6357f1cc__pvffd43fdc/submit.out, cmd: --hosts loved-redfish --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/run/slw_st_b_v1__cl6357f1cc__pvffd43fdc/j  | class=DESIGN-FAIL cause=ot-run: 
- 2026-12-25 02:28 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1348449-1798192471 on tolerant-swine: rc=134 after 2036 s, ended 02:28:23, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_astk-1aeabd409cf3_n24/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_astk-1aeabd409cf3_n24 --mem 30 --threads 2 -- b | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r
- 2026-12-25 02:30 PST DIED [DIE-QC2] ot-run oth-ubuntu-3939450-1798193082 on outgoing-giraffe: rc=143 after 1574 s, ended 10:30:51, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/job.log, cmd: --mem 24 --threads 9 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- ./ct.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./job.log: ot-run: io
- 2026-12-25 02:30 PST DIED [DIE-QC2] ot-run oth-ubuntu-167976-1798193781 on outgoing-giraffe: rc=143 after 876 s, ended 10:30:51, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/jobC.log, cmd: --mem 20 --threads 9 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- ./ctC.sh | class=CANCEL cause=Terminated python3 -B $C/ctC.py C > $C/C.log 2>&1 | evidence=./job.log: ot-r
- 2026-12-25 02:31 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-926860-1798193727 on civil-redfish: rc=143 after 940 s, ended 10:31:02, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/sc.out, cmd: --mem 12 --threads 5 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/ab -- bash /srv/opentallas-scratch2/claude/S81-RTL-MA | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 02:31 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-567886-1798193317 on civil-redfish: rc=143 after 1349 s, ended 10:31:02, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/pt.out, cmd: --mem 4 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/wt -- bash /srv/opentallas-scratch2/claude/S81-RTL-MAI | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 02:31 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-630975-1798193416 on civil-redfish: rc=143 after 1252 s, ended 10:31:03, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/pt.out, cmd: --mem 4 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/wt -- bash /srv/opentallas-scratch2/claude/S81-RTL-MAI | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 02:31 PST SMELL [SMELL-WATCH -> HEAD-DRC-FIX; cc COORD] 1 kit-class(es): slice_station__t17-64c453af2476 run [SILENT] intel2: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 02:33 PST RENDER [SMELL-WATCH -> QC-REBUILD-B; cc COORD] 1 checkpoint render(s) started: sle_su_c PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-REBUILD-B/suc/r2_sle_su_c/gen/sle_su_c/vis_review/place-gp-1225-0230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-25 02:34 PST DIED [S81-LEAF] ot-run oth-ubuntu-1929478-1798194725 on mighty-parakeet: rc=139 after 121 s, ended 10:34:00, log none, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckfix --mem 12 --threads 1 -- docker run --rm --network non | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-25 02:34 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-2914963-1798193978 on loved-redfish: rc=1 after 873 s, ended 10:34:04, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/qc9bm/bm.log, cmd: --mem 36 --threads 3 --disk 3 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/qc9bm -- bash bmfix.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bm.log: BMEND 7 of 9; job log tail: ./bm.log: B
- 2026-12-25 02:34 PST DIED [S81-GUNIT] ot-run oth-ubuntu-1493018-1798194060 on mighty-parakeet: rc=143 after 831 s, ended 10:34:46, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/sim/job.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/sim --mem 16 --threads 6 -- bash /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=
- 2026-12-25 02:35 PST RENDER [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 2 checkpoint render(s) started: 3385797 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t16_r2/gen/ot_s81sl_leaf__t16/vis_review/place-gp-1225-0230PST | ot_s81sl_leaf__t37 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t37_r2/gen/ot_s81sl_leaf__t37/vis_review/
- 2026-12-25 02:35 PST DIED [KV-BRIDGE-PC] ot-run oth-ubuntu-907386-1798194875 on tolerant-swine: rc=1 after 60 s, ended 02:35:13, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/KV-BRIDGE/wave12-24b/spec6_hgi_EN_0__1/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-BRIDGE/w6_hgi_EN_0__1 --hosts epyc14 --priority die -- bash -c [ -f /srv/opent | class=NO-PATTERN cause=OT-A
- 2026-12-25 02:35 PST DIED [KV-BRIDGE-PC] ot-run oth-ubuntu-900862-1798194865 on tolerant-swine: rc=1 after 72 s, ended 02:35:15, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/KV-BRIDGE/wave12-24b/spec6_pc_WS_4__3/gen.live.log, cmd: --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-BRIDGE/w6_pc_WS_4__3 --hosts epyc14 --priority die -- bash -c [ -f /srv/openta | class=NO-PATTERN cause=OT-AC
- 2026-12-25 02:36 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1473312-1798192590 on tolerant-swine: rc=134 after 2389 s, ended 02:36:13, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e1-040dfb6e50c6_n24/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e1-040dfb6e50c6_n24 --mem 30 --thre | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-25 02:36 PST DIED [hub-coord] ot-run oth-ubuntu-3544986-1798194721 on tolerant-swine: rc=1 after 268 s, ended 02:36:15, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/near_r1.log, cmd: --mem 16 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/r1_pv2f96c04f/kit/s2t2/eco/ins/route --hosts epyc7 -- env O | class=TOOL-TRACEBACK cause=TypeError: Wr
- 2026-12-25 02:37 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 7099 min, rt/current 732a668c294d: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-25 02:38 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2061): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-25 02:38 PST DIED [SVC-LO-C] ot-run oth-ubuntu-998744-1798195090 on outgoing-giraffe: rc=1 after 11 s, ended 10:38:15, log /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_t1.out, cmd: --hosts epyc8 --strict-host --mem 110 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_t1 -- bash /srv/opentallas-scratch2/ | class=SETUP cause=OT-RUN-EVIDENCE ./prep.log: FileNotFoundError: [Errno 2] No such 
- 2026-12-25 02:38 PST DIED [SVC-LO-C] ot-run oth-ubuntu-999984-1798195092 on outgoing-giraffe: rc=1 after 10 s, ended 10:38:16, log /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_w.out, cmd: --hosts epyc8 --strict-host --mem 110 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_w -- bash /srv/opentallas-scratch2/c | class=SETUP cause=OT-RUN-EVIDENCE ./prep.log: FileNotFoundError: [Errno 2] No such f
- 2026-12-25 02:39 PST DIED [KV-HUBS] ot-run oth-ubuntu-410013-1798195157 on renewed-glider: rc=1 after 10 s, ended 10:39:22, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_pcd.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=SETUP cause=OT-RUN-EVIDENCE ./sysc_pcd.run.log: cp: cannot remove 'tools/
- 2026-12-25 02:40 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 02:40 PST DIED [hub-coord] ot-run oth-ubuntu-3815985-1798195039 on tolerant-swine: rc=1 after 226 s, ended 02:40:50, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/near_r1.log, cmd: --mem 16 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/r1_pv2f96c04f/kit/s2t2/eco/ins/route --hosts epyc7 -- env O | class=TOOL-TRACEBACK cause=AttributeErro
- 2026-12-25 02:41 PST DIED [KVLEAF] ot-run oth-ubuntu-2234727-1798195247 on mighty-parakeet: rc=1 after 31 s, ended 10:41:12, log /srv/opentallas-scratch2/claude/KVLEAF/fx.out, cmd: --mem 24 --threads 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KVLEAF/rA -- docker run --rm --name kvleaf-fx --cpus=2 --memory=24 | class=TOOL-TRACEBACK cause=Error: fx.tcl, 8 ORD-0007
- 2026-12-25 02:41 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-3219169-1798194331 on loved-redfish: rc=1 after 965 s, ended 10:41:30, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/p2c_first.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- env TREE=tree3 REUSE=/srv/opentallas-scratch2/claude/KV-PC- | class=NO-PATTERN cause=BIND_RC 1
- 2026-12-25 02:41 PST DIED [S81-STREET] ot-run oth-ubuntu-404445-1798195151 on renewed-glider: rc=7 after 147 s, ended 10:41:32, log /srv/opentallas-scratch2/claude/S81-STREET/t9/red30/street_stn__s_3S_C__stp__s_3S_C__s_4S_C__pass/run_route.log, cmd: --mem 16 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-STREET/t9/red30/street_stn__s_3S_C__stp__s_3S_C__ | class=DESIGN-FAIL cause=F
- 2026-12-25 02:43 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1582449-1798192704 on tolerant-swine: rc=134 after 2719 s, ended 02:43:38, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e2_216x216_b3a92c917b78e6c5-2818b490504c_n24/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e2_216x216_b3a92c917b78e6c5-2818b49 | class=DE
- 2026-12-25 02:43 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 10:43Z: MemAvailable 372 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 02:44 PST DIED [private] ot-run otrun-loved-redfish-10401 on loved-redfish: rc=78 after 5 s, ended 10:44:46, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/tstart/t_pvffd.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/tstart/j --mem 24 --threads 2 --max-wait 14400 -- bash / | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentall
- 2026-12-25 02:45 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1697872-1798192820 on tolerant-swine: rc=134 after 2689 s, ended 02:45:04, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e6-3cae5d9d05c7_n24/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e6-3cae5d9d05c7_n24 --mem 30 --thre | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-25 02:45 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-202759-1798194809 on renewed-glider: rc=2 after 733 s, ended 10:45:38, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/seatv2.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9 -- bash seatbind.sh seatv2 /srv/ope | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./seatv2.run.log: bind: plan_gat
- 2026-12-25 02:45 PST DIED [S81-LEAF] ot-run oth-ubuntu-34899-1798195506 on loved-redfish: rc=1 after 25 s, ended 10:45:24, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/w5/w5.out, cmd: --mem 24 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/w5 -- env PYTHONDONTWRITEBYTECODE=1 | class=DESIGN-FAIL cause=FAIL landing setup: LandingError SIDECAR_STALE: clock-land
- 2026-12-25 02:46 PST DIED [KVLEAF] ot-run oth-ubuntu-1175200-1798193563 on mighty-parakeet: rc=137 after 2339 s, ended 10:46:24, log /srv/opentallas-scratch2/claude/KVLEAF/rA/t.out, cmd: --mem 56 --threads 8 --dir /srv/opentallas-scratch2/claude/KVLEAF/rA -- docker run --rm --name kvleaf-rA --cpus=8 --memory=56g -e ARM=A -v / | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-25 02:46 PST SMELL [SMELL-WATCH -> QC-SIGN-A; cc COORD] 1 kit-class(es): out deck_pin [SILENT] intel2: log silent 3.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 02:46 PST DIED [KVLEAF] ot-run oth-ubuntu-1261480-1798193692 on mighty-parakeet: rc=137 after 1922 s, ended 10:46:36, log /srv/opentallas-scratch2/claude/KVLEAF/rB/t.out, cmd: --mem 56 --threads 8 --dir /srv/opentallas-scratch2/claude/KVLEAF/rB -- docker run --rm --name kvleaf-rB --cpus=8 --memory=56g -e ARM=B -v / | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-25 02:46 PST DIED [KVLEAF] ot-run oth-ubuntu-1540090-1798194116 on mighty-parakeet: rc=137 after 1498 s, ended 10:46:51, log /srv/opentallas-scratch2/claude/KVLEAF/rB2/t.out, cmd: --mem 56 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/KVLEAF/rB2 -- docker run --rm --name kvleaf-rB2 --cpus=8 --memory= | class=OOM cause=SIGKILL (rc 137), memory limit
- 2026-12-25 02:47 PST DIED [SVC-LO-C] ot-run otrun-renewed-glider-742454 on renewed-glider: rc=78 after 3 s, ended 10:47:28, log /srv/opentallas-scratch2/claude/SVC-LO-C/st1/stamp2.out, cmd: --hosts epyc9 --strict-host --mem 24 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/st1/stamp2 -- bash /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (139 of 
- 2026-12-25 02:47 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v3e 5_2_route [SILENT] epyc14: log silent 1.0 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/pvkit_1224/kv3_pv_v3e_sp/c5_v3e_sp/gen/kv3_pv_v3e/smell_review/5_2_route-1225-0246PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits ke
- 2026-12-25 02:47 PST DIED [DIE-KV] ot-run oth-ubuntu-1829694-1798192773 on tolerant-swine: rc=1 after 2912 s, ended 02:47:37, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/hgi5_z4bk.ot, cmd: --mem 72 --threads 6 --hosts epyc7 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/pb_1225 -- bash /srv/opentallas | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./DO_NOT_COUNT_hgi5_z4bk/bind.log: Val
- 2026-12-25 02:47 PST DIED [S81-LEAF] ot-run oth-ubuntu-165291-1798195641 on loved-redfish: rc=1 after 23 s, ended 10:47:36, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/w5/w5b.out, cmd: --mem 24 --threads 1 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/w5 -- env PYTHONDONTWRITEBYTECODE=1 | class=TOOL-TRACEBACK cause=AttributeError: 'B' object has no attribute 'ab'
- 2026-12-25 02:48 PST DIED [hub-coord] ot-run oth-ubuntu-729004-1798195623 on tolerant-swine: rc=1 after 77 s, ended 02:48:14, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/hop_pvf390b1f5.log, cmd: --mem 24 --threads 2 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r2__t1__clce45cab5__pvf390b1f5 --hosts epyc9 -- en | class=TOOL-TRACEBACK cause=Error: h
- 2026-12-25 02:49 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t16 PLACE-GP: WNS -4384.3 ps, TNS -2794335, 2689 endpoints < -150; epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t16_r2/gen/ot_s81sl_leaf__t16/vis_review/place-gp-1225-0230PST | ot_s81sl_leaf__t37 PLACE-GP: WNS -3469.9 ps, T
- 2026-12-25 02:49 PST DIED [TOOLFIX-O] ot-run oth-ubuntu-680983-1798195559 on tolerant-swine: rc=1 after 233 s, ended 02:49:45, log /srv/opentallas-scratch2/claude/TOOLFIX-O/phl/out/s2.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/phl/job/s2 --mem 40 --threads 2 -- docker run --rm --network no | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments for overl
- 2026-12-25 02:51 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1026671-1798195136 on outgoing-giraffe: rc=143 after 747 s, ended 10:51:18, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/proof/otrun2.log, cmd: --mem 16 --threads 32 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/proof -- bash s81_torn_proof.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 02:51 PST DIED [private] ot-run oth-ubuntu-18012-1798195487 on loved-redfish: rc=3 after 406 s, ended 10:51:27, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/hold_pvffd/submit.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/hold_pvffd/j --mem 72 --threads 24 --max-wait 14400 -- b | class=TOOL-TRACEBACK cause=Error: route.tcl, 6 DRT-0415
- 2026-12-25 02:52 PST DIED [hub-coord] ot-run oth-ubuntu-359488-1798195865 on tolerant-swine: rc=4 after 71 s, ended 02:52:02, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/hop_pv4754d912.log, cmd: --mem 44 --threads 4 --disk 6 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r2__t1__clce45cab5__pv4754d912 --hosts epyc7 -- en | class=TOOL-TRACEBACK cause=OT-RUN-E
- 2026-12-25 02:54 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 02:52 PST: 249 running jobs, PROGRESSING 240, PLATEAU 0, SLOW 1, NO-PROGRESS 8, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 02:55 PST DIED [private] ot-run oth-ubuntu-1229540-1798195454 on outgoing-giraffe: rc=3 after 1308 s, ended 10:55:35, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/sf_cl1b5/submit.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/sf_cl1b5/jr --mem 72 --threads 24 --max-wait 14400 -- ba | class=TOOL-TRACEBACK cause=Error: route.tcl, 6 DRT-0415
- 2026-12-25 02:58 PST DIED [S81-SLICE-GUNIT] ot-run oth-ubuntu-1529758-1798195883 on outgoing-giraffe: rc=143 after 414 s, ended 10:58:11, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/proof/otrun3.log, cmd: --mem 16 --threads 12 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/proof -- bash s81_torn_iv.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped

