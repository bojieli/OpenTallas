# COORD snapshot 2026-12-25 04:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6cc6998dd463

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 04:44 STATUS
- S81-LEAF agent ? last post 2026-12-25 04:43 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 04:38 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 04:37 DIED
- FLEET-FIX agent ? last post 2026-12-25 04:36 FLEET-FIX
- private agent ? last post 2026-12-25 04:36 DIED
- DIE-QC2 agent ? last post 2026-12-25 04:35 DIED
- SMELL-WATCH agent ? last post 2026-12-25 04:33 SMELL
- KV-HGI-WIDE agent ? last post 2026-12-25 04:30 DIED
- SVC-LO-B agent ? last post 2026-12-25 04:29 DIED
- S81-SLICE agent ? last post 2026-12-25 04:29 DIED
- SVC-LO-C agent ? last post 2026-12-25 04:27 DIED
- KV-HUBS agent ? last post 2026-12-25 04:27 DIED
- DIE-S81 agent ? last post 2026-12-25 04:27 DIED
- C1X-B agent ? last post 2026-12-25 04:20 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 04:20 DIED
- VIEW-CANARY agent ? last post 2026-12-25 04:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-25 04:17 HOURLY
- TOOLFIX-O agent ? last post 2026-12-25 04:17 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 04:13 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 04:07 STATE
- hub-coord agent ? last post 2026-12-25 04:04 DIED
- DIE-HEAD-QC agent ? last post 2026-12-25 03:53 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 03:52 STATE
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 03:50 ALARM
- FLEET-OPS-R agent ? last post 2026-12-25 03:47 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-25 03:44 ALERT
- PVSO agent ? last post 2026-12-25 03:39 DIED
- kw43-wave-1109n agent ? last post 2026-12-25 03:37 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 03:33 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 03:30 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-25 03:25 NEEDS-ACTION
- S81-RTL-MAIN agent ? last post 2026-12-25 03:23 DIED
- s81 agent ? last post 2026-12-25 03:12 KIT-WAVE
- C3X-LEPE agent ? last post 2026-12-25 03:09 DIED
- DIE-KV agent ? last post 2026-12-25 02:47 DIED
- KVLEAF agent ? last post 2026-12-25 02:46 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 02:41 DIED
- S81-STREET agent ? last post 2026-12-25 02:41 DIED
- KV-BRIDGE-PC agent ? last post 2026-12-25 02:35 DIED
- S81-GUNIT agent ? last post 2026-12-25 02:34 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 02:23 STATE
- COUNT agent ? last post 2026-12-25 02:19 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 02:17 DIED
- C1X-A agent ? last post 2026-12-25 02:13 DIED
- hub-git-sync agent ? last post 2026-12-25 02:11 FLEET
- DRC-TRUTH-POOL agent ? last post 2026-12-25 02:07 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 01:51 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 04:45 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 152 (col_h10_r1__t1__cl95b37463__pv0713a75a, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · signed record held from the count (C-CONNECTION) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 63 current-event (+2 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 0, types 9) · by owner: S81-INT-R3 9
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (342.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (342.9h) · owner S81-INT-R3
- [ ] STALE.KV 56 (cores 0, types 56) · by owner: OPUS-FIX-KV-HGI-R6 17, OPUS-FIX-KV-PV-R7 16, KV-WAITBIND-R1 15, unowned 3, KV-ALLFIX 2, OPUS-FIX-KV-HUB-R6 1, FAM-KV-IOPC-R4 1, KIT-WAVE-1 1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (341.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4067 commits / missing none
- TOOLS-LAG qwen_kvsys 4067 commits / missing none
- TOOLS-LAG s81 4067 commits / missing none
- TOOLS-LAG s81_head 32 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 04:05 | tolera L135.01/112 units0 free221G | loved- L141.75/96 units29 free180G | outgoi L101.38/96 units36 free108G | renewe L203.90/96 units42 free206G | civil- L171.67/96 units36 free168G | mighty L113.53/96 units24 free119G | exact- L211.74/96 units60 free138G | helped L124.49/112 units32 free136G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    04:45:33 up 62 days, 25 min, 276 users,  load average: 138.27, 165.41, 152.25

## ot-run status
    ot-run status: localhost admits 82 GB (avail 245, reserve 0, fresh 0, peak 171.4) load 138/112 waiters 3:119 GB oldest 0.1 h run 21 threads 802/112 root 91% scr
    epyc7 admits 88 GB (avail 252, reserve 42.3, fresh 0, peak 73.4) load 142/96 run 26 threads 387/96 root 74% scratch 194 GB
    epyc8 admits 236 GB (avail 368, reserve 0, fresh 0, peak 487.6) load 142/96 waiters 1:46 GB oldest 0.0 h run 47 threads 363/96 root 73% scratch 161 GB
    epyc9 admits 209 GB (avail 396, reserve 0, fresh 0, peak 358.9) load 183/96 run 51 threads 605/96 root 71% scratch 130 GB DRAINING (130 of 150 GB, new job dirs 
    epyc10 admits 151 GB (avail 307, reserve 0, fresh 0, peak 216.2) load 128/96 run 45 threads 735/96 root 65% scratch 125 GB DRAINING (125 of 150 GB, new job dirs
    epyc13 admits 478 GB (avail 547, reserve 0, fresh 0, peak 20.1) load 113/96 run 21 threads 929/96 root 49% scratch 131 GB DRAINING (131 of 150 GB, new job dirs 
    epyc14 admits 261 GB (avail 475, reserve 0, fresh 0, peak 199.6) load 190/96 run 50 threads 635/96 root 69% scratch 325 GB
    intel3 admits 217 GB (avail 409, reserve 0, fresh 0, peak 378.1) load 103/112 run 33 threads 544/112 root 70% scratch 216 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 04:45:20 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl76fb247e: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 04:45:21 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX s81/svc_lo_dsdv_svc_rs__t1: changed overlay+env (env keys: OT_MULTIVT,OT_TOOLPLACE)
    2026-12-25 04:45:25 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/sle_su_l0__cl086d85ba: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 04:45:25 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1a1c1f8f: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 04:45:25 PST AUTOPILOT: KIT-WAVE RELAUNCH-ON-FIX qwen_compute/slw_su_l0__cl1e5219ea: changed env (env keys: OT_MULTIVT,OT_PAD_CHAIN_SITE,OT_TOOLPLACE)
    2026-12-25 04:45:26 PST AUTOPILOT: KIT-WAVE TOOL-SKEW-SKIP tick 4936 (every 3, rt tools:315a7e): last measurement reused

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 04:09 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1906574-1798200547 on tolerant-swine: rc=4 after 47 s, ended 04:09:50, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_phy_pad-c4e0930fa7b7/del.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dtool --mem 12 --threads 1 -- bash /srv/opentallas-scratch2/ | class=NO-PATTERN cause=<stdin>:11: DeprecationWarn
- 2026-12-25 04:13 PST DIED [KV-HUBS] ot-run oth-ubuntu-1211035-1798200222 on civil-redfish: rc=137 after 580 s, ended 12:13:14 env=wave+7, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/sysc_TXDPwrong_trial2/place11.log, cmd: --hosts epyc10 --strict-host --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/sysc_TXDPwrong_trial2/gen -- env OT_LEC | class=OOM cause=SIGKILL (rc 137), memory limit |
- 2026-12-25 04:13 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-1691965-1798200786 on civil-redfish: rc=1 after 12 s, ended 12:13:13, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/sim_l2830/run4.log, cmd: --mem 4 --threads 5 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/sim_l2830 -- bash /srv/opentallas-scratch2/claude/KV- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run4.log: v7p.sv:8500: error:
- 2026-12-25 04:14 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2091): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-25 04:16 PST SMELL [SMELL-WATCH -> QC-REBUILD-B; cc COORD] 1 kit-class(es): r2_slw_su_c__cl19bb38ef 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 138 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsig
- 2026-12-25 04:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 04:17 PST RENDER [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 checkpoint render(s) started: cbf_q00_s2 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/QC-REBUILD-3/t1q00/gen/cbf_q00_s2/vis_review/place-gp-1225-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no
- 2026-12-25 04:17 PST DIED [TOOLFIX-O] ot-run otrun-loved-redfish-308965 on loved-redfish: rc=78 after 6 s, ended 12:17:05, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/gt/can3 --mem 24 --threads 4 -- python3 ../can_kv.py /srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/TOOLFIX-O/gt/can_kv.py exists on none of the candidate h
- 2026-12-25 04:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-25 04:18 PST DIED [C1X-B] ot-run oth-ubuntu-825742-1798201084 on outgoing-giraffe: rc=14 after 9 s, ended 12:18:08 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/floorplan_c1xr9b.out, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/kit_c1xr9b/gen/dsdv_slice_c1x_C__t9 --stage /srv/opentallas-scr | class=SETUP cause=FAIL_PREFLOOR ENV-PROVENANCE FAIL: kit en
- 2026-12-25 04:18 PST RENDER [SMELL-WATCH -> S81-SLICE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_lepe_nh_mus_LP__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-SLICE/trial/dsdv_slice_lepe_nh_mus_LP__t1_r3/gen/dsdv_slice_lepe_nh_mus_LP__t1/vis_review/place-gp-1225-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there)
- 2026-12-25 04:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-25 04:18 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1225021141/gen/hd_lep0N/vis_review/place-gp-1225-0415PST (floorplan.png, density.png, SMELL.txt with the GR
- 2026-12-25 04:19 PST RENDER [SMELL-WATCH -> S81-INT-R3, SVC-LO-C, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: phy_bridge__eng PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/cts_engw/phy_bridge__eng/vis_review/place-gp-1225-0415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-25 04:19 PST DIED [DIE-S81] ot-run oth-ubuntu-368630-1798200899 on tolerant-swine: rc=1 after 282 s, ended 04:19:38, log /home/ubuntu/s81kO/gall.log, cmd: --mem 80 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/gateall_T28b -- /srv/opentallas-scratch2 | class=DESIGN-FAIL cause=PLAN-GATE-PRE FAIL tree=/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/tree_real plan=/sr
- 2026-12-25 04:20 PST DIED [C1X-B] ot-run oth-ubuntu-896719-1798201199 on outgoing-giraffe: rc=14 after 6 s, ended 12:20:01 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/floorplan_c1xr7c.out, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/kit_c1xr7c/gen/dsdv_slice_c1x_C__t7 --stage /srv/opentallas-scr | class=SETUP cause=FAIL_PREFLOOR ENV-PROVENANCE FAIL: kit en
- 2026-12-25 04:20 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1427079-1798194386 on civil-redfish: rc=1 after 6864 s, ended 12:20:43, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/iqfix/dt3.log, cmd: --mem 80 --threads 32 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/iqfix -- sg ubuntu -c env OT_DRC_TRUT | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt3.log: DRC_TRUTH markers 3906
- 2026-12-25 04:22 PST DIED [KV-HG] ot-run otrun-loved-redfish-513478 on loved-redfish: rc=78 after 8 s, ended 12:21:58, log /srv/opentallas-scratch2/claude/KV-HG/bench_ectl/build43.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/KV-HG/bench_ectl --mem 100 --threads 12 -- bash /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratc
- 2026-12-25 04:22 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2958472-1798182446 on tolerant-swine: rc=3 after 18880 s, ended 04:22:04, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/cl42_fix/RB/check.log, cmd: --hosts intel2 --strict-host --mem 72 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/cl42_fix/RB -- python3 -I /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check.log: ROUTE_BIND REFU
- 2026-12-25 04:24 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2266356-1798200817 on tolerant-swine: rc=134 after 655 s, ended 04:24:27, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_btab_nw-aba225c442d9_n24/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qfd_dv_s8x_btab_nw-aba225c442d9_n24 --mem 6 --threa | class=DESIGN-FAIL cause=OT-RUN-EVI
- 2026-12-25 04:26 PST DIED [SVC-LO-C] ot-run otrun-civil-redfish-2279307 on civil-redfish: rc=78 after 3 s, ended 12:26:57, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gate_812.out, cmd: --hosts epyc10 --strict-host --mem 34 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gate_812 -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (136 
- 2026-12-25 04:26 PST DIED [SVC-LO-C] ot-run otrun-civil-redfish-2279308 on civil-redfish: rc=78 after 4 s, ended 12:26:58, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gate_eng.out, cmd: --hosts epyc10 --strict-host --mem 34 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/gate_eng -- bash /srv/opentallas-scrat | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (136 
- 2026-12-25 04:27 PST DIED [KV-HUBS] ot-run oth-ubuntu-1708384-1798200797 on civil-redfish: rc=2 after 839 s, ended 12:27:11, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/new.log, cmd: --hosts epyc10 --strict-host --mem 26 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/new/gen -- docker run --rm -- | class=ROUTE-FAIL cause=make: *** [Makefile:511: do-3_5_place_dp] Error 1
- 2026-12-25 04:27 PST DIED [KV-HUBS] ot-run oth-ubuntu-1712234-1798200801 on civil-redfish: rc=2 after 835 s, ended 12:27:12, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/old.log, cmd: --hosts epyc10 --strict-host --mem 26 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/old/gen -- docker run --rm -- | class=ROUTE-FAIL cause=make: *** [Makefile:511: do-3_5_place_dp] Error 1
- 2026-12-25 04:27 PST DIED [DIE-S81] ot-run oth-ubuntu-552667-1798201276 on tolerant-swine: rc=1 after 367 s, ended 04:27:19, log /home/ubuntu/s81kO/gall.log, cmd: --mem 80 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/gateall_T28b -- /srv/opentallas-scratch2 | class=DESIGN-FAIL cause=PLAN-GATE-PRE FAIL tree=/srv/opentallas-scratch2/claude/S81-DIE-KIT/gtree plan=/srv/open
- 2026-12-25 04:27 PST DIED [SVC-LO-C] ot-run otrun-loved-redfish-725675 on loved-redfish: rc=78 after 4 s, ended 12:27:20, log /srv/opentallas-scratch2/claude/SVC-LO-C/st1/gate_t1.out, cmd: --hosts epyc7 --strict-host --mem 34 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/st1/gate_t1 -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (146 of 1
- 2026-12-25 04:27 PST DIED [SVC-LO-C] ot-run otrun-loved-redfish-725677 on loved-redfish: rc=78 after 4 s, ended 12:27:20, log /srv/opentallas-scratch2/claude/SVC-LO-C/st1/gate_w.out, cmd: --hosts epyc7 --strict-host --mem 34 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/st1/gate_w -- bash /srv/opentallas-scratch2/ | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (146 of 15
- 2026-12-25 04:28 PST DIED [S81-SLICE] ot-run oth-ubuntu-1162673-1798201616 on outgoing-giraffe: rc=6 after 97 s, ended 12:28:30, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_lepw_mus_LP__t2__bd005888ff30/lo.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_lepw_mus_LP__t2__bd005888ff30 --mem 50 --threads  | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./i
- 2026-12-25 04:28 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-4188941-1798199207 on mighty-parakeet: rc=1 after 2528 s, ended 12:28:48, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl141-eol/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/KVHGI-cl141-eol --mem 80 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-25 04:29 PST DIED [S81-SLICE] ot-run oth-ubuntu-1162674-1798201616 on outgoing-giraffe: rc=6 after 134 s, ended 12:29:07, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_lepw_mus_C__t1__eb6c99f6bf7e/lo.out, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_lepw_mus_C__t1__eb6c99f6bf7e --mem 50 --threads 1 | class=CHECKER-RC cause=OT-RUN-EVIDENCE ./i
- 2026-12-25 04:29 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1266617-1798201748 on outgoing-giraffe: rc=3 after 9 s, ended 12:29:13, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_order-0cfa3044f7d8/rb.log, cmd: --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_order-0cfa3044f7d8 --mem 33 --threads 8 -- py | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./short.
- 2026-12-25 04:29 PST DIED [SVC-LO-B] ot-run oth-ubuntu-738941-1798201647 on loved-redfish: rc=1 after 123 s, ended 12:29:14, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2 -- env -u OT_PLAN_GATE_PRE PYTHO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=/s
- 2026-12-25 04:29 PST DIED [SVC-LO-B] ot-run oth-ubuntu-738594-1798201646 on loved-redfish: rc=1 after 132 s, ended 12:29:23, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3 -- env -u OT_PLAN_GATE_PRE PYTHO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=/s
- 2026-12-25 04:29 PST DIED [SVC-LO-B] ot-run oth-ubuntu-738943-1798201647 on loved-redfish: rc=1 after 137 s, ended 12:29:29, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5 -- env -u OT_PLAN_GATE_PRE PYTHO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=/s
- 2026-12-25 04:29 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1238806-1798201716 on outgoing-giraffe: rc=1 after 74 s, ended 12:29:43, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4/gate.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4 -- env -u OT_PLAN_GATE_PRE PYTHON | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=
- 2026-12-25 04:29 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2352429-1798201716 on civil-redfish: rc=1 after 95 s, ended 12:29:52, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5/gate.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5 -- env -u OT_PLAN_GATE_PRE PYTHO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: PLAN-GATE-PRE FAIL tree=/sr
- 2026-12-25 04:30 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-1209077-1798201646 on renewed-glider: rc=2 after 175 s, ended 12:30:15 env=wave+2, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/kits/v2cl2862d/place16.log, cmd: --hosts epyc9 --strict-host --mem 16 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/kits/v2cl2862d/gen -- env OT_LEC_AS | class=ROUTE-FAIL cause=FAIL_route make exit 2: 
- 2026-12-25 04:30 PST SMELL [SMELL-WATCH -> HEAD-DRC-FIX; cc COORD] 1 kit-class(es): parent check [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 04:31 PST SMELL [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 kit-class(es): kv3_hgi_v8 4_1_cts [CTS] epyc8: post-CTS hold -67 ps (< -50); render epyc8:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit8/rootfix/v8c/gen/kv3_hgi_v8/smell_review/4_1_cts-1225-0430PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled u
- 2026-12-25 04:31 PST DIED [S81-LEAF] ot-run oth-ubuntu-1323249-1798201799 on renewed-glider: rc=1 after 102 s, ended 12:31:33, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t42.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t4
- 2026-12-25 04:31 PST DIED [S81-LEAF] ot-run oth-ubuntu-1322920-1798201799 on renewed-glider: rc=1 after 104 s, ended 12:31:35, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t9.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc
- 2026-12-25 04:31 PST DIED [S81-LEAF] ot-run oth-ubuntu-842289-1798200897 on mighty-parakeet: rc=143 after 1013 s, ended 12:31:42, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/bind_A2b.log, cmd: --mem 64 --threads 4 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/A2 -- sg ubuntu -c bash /srv/opent | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 04:31 PST DIED [S81-LEAF] ot-run oth-ubuntu-1017482-1798201321 on mighty-parakeet: rc=143 after 590 s, ended 12:31:42, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff_K3.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/K3 -- sg ubuntu -c bash /srv/opent | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 04:31 PST DIED [DIE-QC2] ot-run oth-ubuntu-3844669-1798199330 on outgoing-giraffe: rc=143 after 2585 s, ended 12:31:50, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/jobqdi.log, cmd: --mem 24 --threads 4 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- ./qdi.sh | class=CANCEL cause=OT-RUN-EVIDENCE ./jobqdi.log: Terminated python3 -B $C/qdi.py C 3 > $C/q
- 2026-12-25 04:31 PST DIED [S81-LEAF] ot-run oth-ubuntu-1047882-1798201406 on mighty-parakeet: rc=143 after 508 s, ended 12:31:46, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff_A2.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/A2 -- sg ubuntu -c bash /srv/opent | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 04:32 PST SMELL [SMELL-WATCH -> QC-REBUILD-B; cc COORD] 1 kit-class(es): r2_sle_su_c 4_1_cts [CTS] epyc10: CTS stage 2.2 h (> 2 h); render host-unfit: /srv/opentallas-scratch2 has 136 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ov
- 2026-12-25 04:32 PST SMELL [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 kit-class(es): ot_s81sl_leaf__t31 3_3_place_gp [SILENT] intel3: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 139 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the 
- 2026-12-25 04:33 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1471856-1798201982 on renewed-glider: rc=3 after 16 s, ended 12:33:11, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_peer-8ef3c8866570/rb.log, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qkd_hr_core_peer-8ef3c8866570 --mem 33 --threads 8 -- pyt | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rb.log: 
- 2026-12-25 04:33 PST DIED [S81-LEAF] ot-run oth-ubuntu-1408436-1798201900 on renewed-glider: rc=1 after 112 s, ended 12:33:26, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t6.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t38
- 2026-12-25 04:33 PST DIED [S81-LEAF] ot-run oth-ubuntu-1409338-1798201902 on renewed-glider: rc=1 after 113 s, ended 12:33:29, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t38.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t6
- 2026-12-25 04:33 PST SMELL [SMELL-WATCH -> S81-SLICE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: dsdv_slice_lepe_nh_mus_LP__t1 PLACE-GP: WNS -1463.7 ps, TNS -59991, 132 endpoints < -150; epyc14:/srv/opentallas-scratch2/claude/S81-SLICE/trial/dsdv_slice_lepe_nh_mus_LP__t1_r3/gen/dsdv_slice_lepe_nh_mus_LP__t1/vis_review/place-gp-1225-0415PST. Early trigger: start the
- 2026-12-25 04:35 PST DIED [DIE-QC2] ot-run oth-ubuntu-1395689-1798201917 on outgoing-giraffe: rc=1 after 196 s, ended 12:35:09, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/jobqdj.log, cmd: --mem 60 --threads 8 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- bash qdj.sh small | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./jobqdj.log: QJEND rc=1; job log tail: ./jobq
- 2026-12-25 04:36 PST DIED [private] ot-run oth-ubuntu-3620341-1798199665 on renewed-glider: rc=1 after 3118 s, ended 12:36:04, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbx_q10__cl89936551_h/submit.out, cmd: --hosts renewed-glider --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/v5slw/par_cee8def0/cbx_q10__cl89936551_h/j --me | class=DESIGN-FAIL cause=ot-run: BLOC
- 2026-12-25 04:36 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 12:36Z: MemAvailable 283 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 04:37 PST DIED [S81-LEAF-LIBS] ot-run oth-ubuntu-1288680-1798200307 on civil-redfish: rc=1 after 1976 s, ended 12:37:58, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/gen/ot_s81ph_hq_pk2_plan_h2_2249.json/ot_s81ph_hq_pk2_pk.cts.log, cmd: --mem 32 --threads 8 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/cap/gen/ot_s81ph_hq_pk2_plan_h2_2249.j | class=SETUP cause=
- 2026-12-25 04:38 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-11712-1798202222 on tolerant-swine: rc=1 after 122 s, ended 04:38:59, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/qfd_dv_s8x_btab_nw-aba225c442d9/del.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/dtool --mem 12 --threads 2 -- bash /srv/opentallas-scratch2/ | class=RUNTIME-INPUT-MISSING cause=FileNotFoundE
- 2026-12-25 04:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 04:43 PST DIED [S81-LEAF] ot-run otrun-outgoing-giraffe-1943307 on outgoing-giraffe: rc=78 after 5 s, ended 12:43:30, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h/cen.log, cmd: --mem 12 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h -- python3 -I /srv/opentallas-scr | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/rt
- 2026-12-25 04:43 PST DIED [S81-LEAF] ot-run oth-ubuntu-2694562-1798191228 on civil-redfish: rc=4 after 11394 s, ended 12:43:36 env=wave+9, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t53__cl958451dd_r2/gen/grt_ot_s81sl_leaf__t53__cl958451dd.log, cmd: --mem 44 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t53__cl958451dd_r2/gen/ot_s81sl_leaf__t53__cl9
- 2026-12-25 04:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0

