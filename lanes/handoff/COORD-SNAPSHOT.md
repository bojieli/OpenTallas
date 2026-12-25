# COORD snapshot 2026-12-25 09:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 4fa559346926

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 46 live
- DIE-HEAD-QC agent ? last post 2026-12-25 09:43 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 09:41 DIED
- KV-HUBS agent ? last post 2026-12-25 09:40 DIED
- S81-LEAF-REBUILD agent ? last post 2026-12-25 09:37 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 09:36 DIED
- SMELL-WATCH agent ? last post 2026-12-25 09:30 SMELL
- FLEET-FIX agent ? last post 2026-12-25 09:30 KEEP-SWEEP
- hub-coord agent ? last post 2026-12-25 09:30 DIED
- DIE-QC2 agent ? last post 2026-12-25 09:24 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 09:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 09:17 HOURLY
- S81-STREET agent ? last post 2026-12-25 09:11 DIED
- S81-LEAF-TIMING agent ? last post 2026-12-25 09:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 09:07 STATE
- QC-REBUILD-B agent ? last post 2026-12-25 09:07 DIED
- COUNT agent ? last post 2026-12-25 09:05 DIED
- C1X-A agent ? last post 2026-12-25 09:03 DIED
- SVC-RTL agent ? last post 2026-12-25 09:03 DIED
- SVC-HI agent ? last post 2026-12-25 09:02 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 09:00 STATE
- KV-HUB-HGI agent ? last post 2026-12-25 08:59 DIED
- DRC-FIX agent ? last post 2026-12-25 08:56 DIED
- S81-LEAF agent ? last post 2026-12-25 08:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 08:52 STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 08:50 STATUS
- S81-SLICE-GUNIT agent ? last post 2026-12-25 08:50 DIED
- S81-LEAF-RING agent ? last post 2026-12-25 08:37 DIED
- S81-LEAF-LIBS agent ? last post 2026-12-25 08:34 DIED
- DIE-S81 agent ? last post 2026-12-25 08:31 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 08:29 DIED
- FLOW-HEALTH-1 agent ? last post 2026-12-25 08:26 ALERT
- S81-GUNIT-SCAN agent ? last post 2026-12-25 08:19 DIED
- SVC-LO-C agent ? last post 2026-12-25 08:13 DIED
- private agent ? last post 2026-12-25 08:12 DIED
- hub-git-sync agent ? last post 2026-12-25 08:12 FLEET
- QC-REBUILD-A agent ? last post 2026-12-25 07:59 DIED
- TOOLFIX agent ? last post 2026-12-25 07:56 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 07:55 DIED
- S81-SLICE agent ? last post 2026-12-25 07:54 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 07:53 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 07:52 DIED
- KIT-WAVE agent ? last post 2026-12-25 07:44 WAIT-STATE
- AUTO-CLOSE agent ? last post 2026-12-25 07:26 RESULT
- PLATEAU-ACT agent ? last post 2026-12-25 07:16 PLATEAU-ACT
- S81-RTL-MAIN agent ? last post 2026-12-25 06:49 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 06:46 ALARM

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 09:45 PST)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 59 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (347.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (347.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (347.9h) · owner S81-INT-R3
- [ ] STALE.KV 52 (cores 0, types 52) · by owner: OPUS-FIX-KV-HGI-R6 20, KV-WAITBIND-R1 14, OPUS-FIX-KV-PV-R7 14, KV-ALLFIX 2, unowned 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (278.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-ALLFIX
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (207.7h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4207 commits / missing none
- TOOLS-LAG qwen_kvsys 4207 commits / missing none
- TOOLS-LAG s81 4207 commits / missing none
- TOOLS-LAG s81_head 133 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 09:05 | tolera L122.31/112 units0 free89G | loved- L62.24/96 units16 free131G | outgoi L78.83/96 units28 free81G | renewe L57.32/96 units13 free66G | civil- L132.98/96 units54 free128G | mighty L141.85/96 units39 free268G | exact- L96.47/96 units30 free84G | helped L156.01/112 units23 free98G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  405G   40G  92% /
    09:45:35 up 62 days,  5:25, 234 users,  load average: 77.36, 62.88, 86.75

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 109 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 326 GB (avail 552, reserve 94.3, fresh 8, peak 75.5) load 81/96 run 17 threads 316/96 root 79% scratch 97 GB DRAINING (97 of 150 GB, new job dirs r
    epyc8 admits 69 GB (avail 192, reserve 0, fresh 0, peak 624.4) load 356/96 run 39 threads 455/96 root 73% scratch 57 GB DRAINING (57 of 90 GB, new job dirs refu
    epyc9 admits 302 GB (avail 432, reserve 0, fresh 0, peak 151.9) load 121/96 run 18 threads 228/96 root 77% scratch 65 GB DRAINING (65 of 150 GB, new job dirs re
    epyc10 admits 535 GB (avail 632, reserve 0, fresh 0, peak 160.7) load 84/96 run 46 threads 796/96 root 65% scratch 124 GB DRAINING (124 of 150 GB, new job dirs 
    epyc13 admits 245 GB (avail 473, reserve 89.8, fresh 0, peak 89.7) load 128/96 run 44 threads 970/96 root 68% scratch 215 GB
    epyc14 admits 374 GB (avail 650, reserve 0, fresh 0, peak 424.8) load 97/96 run 30 threads 490/96 root 70% scratch 92 GB
    intel3 admits 533 GB (avail 675, reserve 0, fresh 0, peak 238) load 40/112 run 16 threads 324/112 root 71% scratch 86 GB DRAINING (86 of 90 GB, new job dirs ref
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 09:44:41 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-25 09:44:43 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-25 09:45:19 PST AUTOPILOT: KIT-WAVE GEN-DISK-LOW epyc8=57 GB < 60: new/restaged attempts go to gen hosts with room (KW-FIX-24)
    2026-12-25 09:45:21 PST AUTOPILOT: KIT-WAVE GEN-DISK-LOW work_root epyc8: qwen_compute=58<60 s81=58<60 s81_head=58<60 GB free<needed (root-fs lane: root_floor_gb + root_gen_room_gb; scratch lane: gen_
    2026-12-25 09:45:31 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-25 09:45:31 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 08:50 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 08:51 PST DIED [hub-coord] ot-run oth-ubuntu-3763815-1798185116 on tolerant-swine: rc=1 after 32378 s, ended 08:51:28, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h10_r0_p4__t1__pvd8c0565f.route.log, cmd: --mem 100 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r0_p4__t1__pvd8c0565f --hosts epyc8 -- env OT_ | class=DESI
- 2026-12-25 08:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 08:52 PST: 133 running jobs, PROGRESSING 122, PLATEAU 0, SLOW 2, NO-PROGRESS 9, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 08:54 PST DIED [S81-LEAF] ot-run oth-ubuntu-3215764-1798217626 on renewed-glider: rc=1 after 21 s, ended 16:53:59, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out/ot_s81sl_leaf__t59.log, cmd: --mem 14 --threads 1 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/facts/out -- docker run --rm --name lp | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__t59
- 2026-12-25 08:55 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-2163987-1798217321 on outgoing-giraffe: rc=137 after 434 s, ended 16:55:45, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/trial5_a.log, cmd: --mem 17 --threads 6 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scr | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=.
- 2026-12-25 08:56 PST DIED [DRC-FIX] ot-run oth-ubuntu-557806-1798217678 on mighty-parakeet: rc=1 after 93 s, ended 16:56:04, log /srv/opentallas-scratch3/claude/DRC-FIX/pkt/qfd_dv_s8x_btab-4bc4f616620d_ck24/fix/fix.log, cmd: --hosts epyc13 --strict-host --threads 1 --dir /srv/opentallas-scratch3/claude/DRC-FIX/pkt/qfd_dv_s8x_btab-4bc4f616620d_ck24 --mem 9 -- dock | class=DESIGN-FAIL cause=ot-run: WARNING: epyc13: -
- 2026-12-25 08:56 PST DIED [S81-STREET] ot-run otrun-outgoing-giraffe-2469305 on outgoing-giraffe: rc=78 after 0 s, ended 16:56:58, log none, cmd: --mem 40 --threads 8 --hosts epyc8 --strict-host --dir /dev/shm/S81-STREET/r29 -- bash /dev/shm/S81-STREET/r29/run.sh | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/S81-STREET/r29 is under /dev/shm, a RAM filesystem (its records spend memory and its di
- 2026-12-25 08:57 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2084): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194
- 2026-12-25 08:57 PST DIED [KV-HUBS] ot-run oth-ubuntu-211299-1798217137 on mighty-parakeet: rc=1 after 725 s, ended 16:57:35, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold -- bash /srv/opentallas-scratch2/claud | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./bind.log: FileNotFo
- 2026-12-25 08:58 PST DIED [hub-coord] ot-run oth-ubuntu-1136891-1798216984 on tolerant-swine: rc=7 after 907 s, ended 08:58:00, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/c3_pvf71da13a.log, cmd: --mem 100 --threads 16 --disk 10 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p5__t1__pvf71da13a --hosts epyc14 -- env OT_ | class=NO-PATTERN cause=C3 16:58:00
- 2026-12-25 08:58 PST DIED [SVC-RTL] ot-run otrun-outgoing-giraffe-2524044 on outgoing-giraffe: rc=78 after 0 s, ended 16:58:47, log none, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /dev/shm/SVC-RTL-rbw-t9 -- sg ubuntu -c env OT_PLAN_GATE_PRE=warn PYTHONDONTWRITEBYTE | class=NOT-RUN cause=NOT-RUN --dir /dev/shm/SVC-RTL-rbw-t9 is under /dev/shm, a RAM filesystem (its records spend memory and its di
- 2026-12-25 08:59 PST DIED [KV-HUB-HGI] ot-run otrun-renewed-glider-3462471 on renewed-glider: rc=78 after 1 s, ended 16:59:15, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_e2.log, cmd: --hosts epyc9 --strict-host --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/an/chk_e2 -- bash /srv/opentallas-scratch2 | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc9 DRAINING (70
- 2026-12-25 09:00 PST DIED [SVC-RTL] ot-run otrun-outgoing-giraffe-2577637 on outgoing-giraffe: rc=78 after 4 s, ended 17:00:20, log none, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/rbw_trial/run -- sg ubuntu -c env OT_PLAN_GAT | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc8 DRAINING (83 of 90 GB scratch free); a draining host takes no 
- 2026-12-25 09:00 PST SMELL [SMELL-WATCH -> HEAD-DRC-FIX; cc COORD] 1 kit-class(es): tmpld9p_jbo lb_1995_1995 [SILENT] intel2: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 09:01 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbn_q01__cldd6ea846 deck_pin [SILENT] epyc10: log silent 2.4 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 09:02 PST RENDER [SMELL-WATCH -> S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t27 GRT on epyc13: epyc13:/srv/opentallas-scratch3/claude/S81-LEAF/sign/ot_s81sl_leaf__t27/ot_s81sl_leaf__t27/vis_review/grt-1225-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-25 09:02 PST DIED [SVC-HI] ot-run otrun-mighty-parakeet-884423 on mighty-parakeet: rc=78 after 7 s, ended 17:02:35, log /srv/opentallas-scratch2/claude/SVC-HI/cut/otrun_t6e.log, cmd: --mem 14 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-HI/cut --hosts epyc13 -- bash -c bash go3.sh t6 e > go_t6e.log 2>&1 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input go3.sh (under /srv/opentallas-s
- 2026-12-25 09:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 3 flagged of 124 containers {'NO-PROGRESS': 3, 'YOUNG': 88, 'NO-DATA': 20, 'KEEP': 9, 'PROGRESS': 4}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 663214 otrun [NO-PROGRESS: no new non-iteration log line for 15.8 h] REPORT-ONLY: lane-own kit (Q; epyc9 festive_antonelli f_lk_phase.eq_ok [NO-PROGRESS: no new non-iteration log line for 12.5 
- 2026-12-25 09:03 PST DIED [C1X-A] ot-run otrun-loved-redfish-2937495 on loved-redfish: rc=78 after 4 s, ended 17:03:21, log /srv/opentallas-scratch2/claude/C1X-A/t8g/g/short.log, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/t8g/g/work --mem 45 --threads 4 -- env OT_LANE=C1X-A python3 -I /srv | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc7 DRAINING (132 of 150 GB
- 2026-12-25 09:03 PST DIED [SVC-RTL] ot-run otrun-civil-redfish-359225 on civil-redfish: rc=78 after 3 s, ended 17:03:20, log none, cmd: --mem 54 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-RTL/rbw_trial/run -- sg ubuntu -c env OT_PLAN_GA | class=NOT-RUN cause=NOT-RUN every requested host is draining: epyc10 DRAINING (128 of 150 GB scratch free); a draining host takes 
- 2026-12-25 09:03 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-2700105-1798217914 on loved-redfish: rc=1 after 319 s, ended 17:03:48, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/kv2.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./chain2_kv.log: CHAIN_END STOP cwban
- 2026-12-25 09:05 PST DIED [COUNT] ot-run otrun-mighty-parakeet-985616 on mighty-parakeet: rc=80 after 6 s, ended 17:05:21, log /srv/opentallas-scratch3/claude/COUNT/nl/new.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch3/claude/COUNT/nl --mem 8 --threads 1 -- docker run --rm --network none -u 1000:10 | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-scratch3/claude/COUNT/nl on
- 2026-12-25 09:05 PST DIED [COUNT] ot-run otrun-mighty-parakeet-993266 on mighty-parakeet: rc=80 after 7 s, ended 17:05:29, log /srv/opentallas-scratch3/claude/COUNT/nl/old.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch3/claude/COUNT/nl --mem 8 --threads 1 -- docker run --rm --network none -u 1000:10 | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentallas-scratch3/claude/COUNT/nl on
- 2026-12-25 09:07 PST DIED [KV-HUBS] ot-run oth-ubuntu-2470455-1798214575 on civil-redfish: rc=143 after 3875 s, ended 17:07:25 env=wave+7, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/v2/grt1.log, cmd: --hosts epyc10 --strict-host --mem 80 --threads 16 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/ls_replay/v2/gen -- env OT_RESUME=0 OT | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-25 09:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 09:07 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-2710970-1798218227 on outgoing-giraffe: rc=137 after 244 s, ended 17:07:45, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/kt5.log, cmd: --mem 17 --threads 6 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scr | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./kt5.
- 2026-12-25 09:08 PST DIED [S81-LEAF-TIMING] ot-run oth-ubuntu-3977572-1798218462 on renewed-glider: rc=1 after 37 s, ended 17:08:17, log none, cmd: --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-TIMING/run/ot_s81sl_leaf__t62__d67a8288e282_ten3 --mem 8 --thread | class=DESIGN-FAIL cause=./split/tt/run.log: SO STD_MIN_NONPORT n 1244 wns -138.11 core_n 831 core_wns -138.11 | evidence=./spli
- 2026-12-25 09:09 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2768232-1798218316 on outgoing-giraffe: rc=1 after 250 s, ended 17:09:20, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./all.log: SEQ2 FA
- 2026-12-25 09:10 PST DIED [hub-coord] ot-run otrun-tolerant-swine-355705 on tolerant-swine: rc=78 after 7 s, ended 09:10:07, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/ports_intel3.log, cmd: --mem 15 --threads 1 --disk 1 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts intel3 -- env OT_LANE=S81-COL bash /srv/opentallas- | class=NOT-RUN cause=NOT-RUN SETUP: NOT
- 2026-12-25 09:11 PST DIED [S81-STREET] ot-run oth-ubuntu-1203266-1798218656 on mighty-parakeet: rc=1 after 24 s, ended 17:11:15, log /srv/opentallas-scratch2/claude/S81-STREET/r29/run.log, cmd: --mem 45 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-STREET/r29 -- bash /srv/opentallas-scratch2/clau | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run.log: T29_STREETS STOP die wire over 
- 2026-12-25 09:11 PST DIED [KV-HUBS] ot-run oth-ubuntu-669097-1798217860 on mighty-parakeet: rc=1 after 860 s, ended 17:11:55, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2 -- bash /srv/opentallas-scratch2/claude/KV-HU | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scratch2/
- 2026-12-25 09:12 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3129227-1798218460 on loved-redfish: rc=143 after 272 s, ended 17:12:07, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29/otrun_c2_kv.log, cmd: --mem 20 --threads 2 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/t29 -- bash /srv/opentallas-scratch2/cl | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | e
- 2026-12-25 09:15 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-2965030-1798218643 on outgoing-giraffe: rc=1 after 292 s, ended 17:15:31, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./all.log: SEQ2 FA
- 2026-12-25 09:15 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 2 kit-class(es): cbn_q11__cl5cc92dfe deck_pin [SILENT] epyc10: log silent 2.8 h (> 1 h); render no-odb-yet | cbx_q10__cl89936551_h deck_pin [SILENT] epyc7: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-25 09:16 PST RENDER [SMELL-WATCH -> S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t27 GRT on epyc13: epyc13:/srv/opentallas-scratch3/claude/S81-LEAF/sign/ot_s81sl_leaf__t27/ot_s81sl_leaf__t27/vis_review/grt-1225-0900PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: sel
- 2026-12-25 09:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-25 09:17 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3416706-1798218923 on loved-redfish: rc=143 after 138 s, ended 17:17:33, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=CANCEL cause=Terminated python3 -B trunk.py ../m6_tree.json m
- 2026-12-25 09:17 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3156830-1798218957 on outgoing-giraffe: rc=1 after 98 s, ended 17:17:31, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v5neXa/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v5neXa -- bash /srv/opentallas-scrat | class=CANCEL cause=OT-RUN-EVIDENCE ./all.log: Terminated p
- 2026-12-25 09:18 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-2134864-1798208587 on tolerant-swine: rc=3 after 10511 s, ended 09:18:15, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_bb_hg_EN_0__1_m2eol/r1/g/drc_truth.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/kv3_bb_hg_EN_0__1_m2eol --mem 90 --threads 8 -- env OT_LANE=HEAD-DRC-FIX O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1
- 2026-12-25 09:19 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 17:19Z: MemAvailable 395 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-25 09:21 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3499555-1798219062 on loved-redfish: rc=143 after 229 s, ended 17:21:23, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk2.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=CANCEL cause=OT-RUN-EVIDENCE ./job_trunk2.log: Terminated py
- 2026-12-25 09:23 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3741709-1798219408 on loved-redfish: rc=1 after 8 s, ended 17:23:30, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/job_leg7.log, cmd: --mem 40 --threads 4 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13 -- bash legsolo_dhq.sh m | class=SETUP cause=FileNotFoundError: [Errno 2] No such file or directory: 
- 2026-12-25 09:24 PST DIED [DIE-QC2] ot-run oth-ubuntu-2098640-1798182297 on outgoing-giraffe: rc=1 after 37161 s, ended 17:24:11, log /srv/opentallas-scratch2/claude/DIE-QC2/v5bkit/ot_r150.log, cmd: --mem 230 --threads 10 --disk 20 --hosts epyc8 --priority die -- /srv/opentallas-scratch2/claude/DIE-QC2/v5bkit/bin/qc5.sh r150 150 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./.local/state/ot-deaths.log: 1798219451 mem 6
- 2026-12-25 09:25 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3662716-1798219292 on loved-redfish: rc=143 after 249 s, ended 17:25:32, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk3.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=CANCEL cause=OT-RUN-EVIDENCE ./job_trunk3.log: Terminated py
- 2026-12-25 09:26 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-3855652-1798219538 on loved-redfish: rc=1 after 35 s, ended 17:26:08, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7/job_trunk4.log, cmd: --mem 24 --threads 3 --disk 2 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/v7 -- bash trunk_dhq.sh | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./job_trunk4.log: AssertionErro
- 2026-12-25 09:26 PST DIED [KV-HUBS] ot-run oth-ubuntu-1627009-1798219324 on mighty-parakeet: rc=1 after 258 s, ended 17:26:19, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g1.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g1 -- bash /srv/opentallas-scratch2/claude/KV-HU | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-scratch2
- 2026-12-25 09:26 PST DIED [KV-HUBS] ot-run oth-ubuntu-1627018-1798219324 on mighty-parakeet: rc=1 after 258 s, ended 17:26:19, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2_nohold -- bash /srv/opentallas-scratch2/claud | class=RUNTIME-INPUT-MISSING cause=ls: cannot access '/srv/opentallas-s
- 2026-12-25 09:26 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3180888-1798218993 on outgoing-giraffe: rc=1 after 615 s, ended 17:26:44, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp1 -- bash /srv/opentallas-scratc | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./all.log: BIND_RC
- 2026-12-25 09:28 PST DIED [KV-HUBS] ot-run oth-ubuntu-1823289-1798219585 on mighty-parakeet: rc=143 after 149 s, ended 17:28:48, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_b2 -- bash /srv/opentallas-scratch2/claude/KV-HU | class=CANCEL cause=Terminated python3 -I -B tools/die_plan/bind.py bind $1 
- 2026-12-25 09:30 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2071): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-1003550-1798204300 oth-ubuntu-1003554-1798204300 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015939-1798214285 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194
- 2026-12-25 09:30 PST DIED [hub-coord] ot-run otrun-tolerant-swine-2172270 on tolerant-swine: rc=80 after 9 s, ended 09:30:06, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/so13_pvfd79e8b6.log, cmd: --mem 50 --threads 8 --disk 6 --dir /srv/opentallas-scratch3/claude/S81-COL/kits --hosts epyc13 -- env OT_LANE=S81-COL KIT0=/srv/opentallas- | class=NOT-RUN cause=NOT-RUN WILL N
- 2026-12-25 09:30 PST SMELL [SMELL-WATCH -> S81-LEAF-LIBS; cc COORD] 2 kit-class(es): kit gate.ys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet | kit gate.ys [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-
- 2026-12-25 09:36 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3826105-1798219882 on outgoing-giraffe: rc=1 after 341 s, ended 17:36:59, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp2/all.log, cmd: --plan-job bind --mem 15 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/v3Y_1225/tab_v3Yp2 -- bash /srv/opentallas-scratc | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./all.lo
- 2026-12-25 09:37 PST DIED [S81-LEAF-REBUILD] ot-run oth-ubuntu-4029194-1798220232 on outgoing-giraffe: rc=1 after 17 s, ended 17:37:23, log /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/ol/run.log, cmd: --mem 24 --threads 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-REBUILD/ol -- bash /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=Error: ol.tcl, 1 invalid command name "ot_
- 2026-12-25 09:40 PST DIED [KV-HUBS] ot-run oth-ubuntu-2118020-1798219995 on mighty-parakeet: rc=1 after 465 s, ended 17:40:54, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2e.run.log, cmd: --hosts epyc13 --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_g2e -- bash /srv/opentallas-scratch2/claude/KV-H | class=DESIGN-FAIL cause=BIND_RC 1 | evidence=./bind.log: bind: plan_gate_pre
- 2026-12-25 09:40 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-667936-1798220361 on renewed-glider: rc=137 after 103 s, ended 17:40:58, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_iq29/run.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c29 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_iq29/
- 2026-12-25 09:41 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-667905-1798220361 on renewed-glider: rc=137 after 105 s, ended 17:41:00, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_iqold/run.log, cmd: --mem 24 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c29 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_iq29
- 2026-12-25 09:41 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1556561-1798220363 on civil-redfish: rc=137 after 111 s, ended 17:41:08, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_kv29/run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c2 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_kv29/
- 2026-12-25 09:41 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-1556560-1798220363 on civil-redfish: rc=137 after 113 s, ended 17:41:10, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/c29_kvold/run.log, cmd: --mem 24 --threads 2 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512 -- docker run --rm --name iqlk-cm29-c2 | class=OOM cause=SIGKILL (rc 137), memory limit | evidence=./c29_kv29
- 2026-12-25 09:43 PST DIED [DIE-HEAD-QC] ot-run oth-ubuntu-147831-1798220231 on loved-redfish: rc=2 after 358 s, ended 17:43:01, log /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13/job_chain.log, cmd: --mem 50 --threads 26 --disk 3 --hosts epyc7 --priority die --dir /srv/opentallas-scratch2/claude/DIE-HEAD-QC/tree13 -- bash chain_dhq.sh | class=CANCEL cause=./job_chain.log: Terminated ( cd /srv/opentallas-scratch

