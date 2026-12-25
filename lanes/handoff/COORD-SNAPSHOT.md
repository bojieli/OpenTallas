# COORD snapshot 2026-12-25 02:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 0bb1060d3464

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 44 live
- SVC-LO-C agent ? last post 2026-12-25 02:14 DIED
- C1X-A agent ? last post 2026-12-25 02:13 DIED
- hub-git-sync agent ? last post 2026-12-25 02:11 FLEET
- s81 agent ? last post 2026-12-25 02:08 KIT-WAVE
- MERGE-QUEUE-1 agent ? last post 2026-12-25 02:07 STATE
- MERGE-QUEUE agent ? last post 2026-12-25 02:07 DRIFT
- S81-RTL-MAIN agent ? last post 2026-12-25 02:07 DIED
- DRC-TRUTH-POOL agent ? last post 2026-12-25 02:07 DIED
- KVLEAF agent ? last post 2026-12-25 02:06 DIED
- FLEET-FIX agent ? last post 2026-12-25 02:05 KEEP-SWEEP
- DIE-QC2 agent ? last post 2026-12-25 02:03 DIED
- SMELL-WATCH agent ? last post 2026-12-25 02:01 RENDER
- DIE-KV agent ? last post 2026-12-25 01:57 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 01:53 STATE
- DIE-HEAD-QC agent ? last post 2026-12-25 01:53 DIED
- QC-REBUILD-B agent ? last post 2026-12-25 01:51 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 01:47 DIED
- KV-HUBS agent ? last post 2026-12-25 01:42 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-25 01:42 DIED
- KIT-WAVE agent ? last post 2026-12-25 01:42 WAIT-STATE
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 01:38 STATUS
- S81-LEAF-SIGN agent ? last post 2026-12-25 01:37 DIED
- PHY-BRIDGE agent ? last post 2026-12-25 01:37 DIED
- COUNT agent ? last post 2026-12-25 01:36 DIED
- S81-SLICE agent ? last post 2026-12-25 01:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-25 01:35 DIED
- hub-coord agent ? last post 2026-12-25 01:34 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 01:31 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-25 01:30 NOTICE
- OT-TOOLS-SYNC agent ? last post 2026-12-25 01:22 ALERT
- S81-LEAF agent ? last post 2026-12-25 01:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-25 01:17 HOURLY
- LECFS-HDCTL agent ? last post 2026-12-25 01:11 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 01:07 DIED
- AUTO-CLOSE agent ? last post 2026-12-25 01:03 RESULT
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 01:03 ALARM
- SVC-LO-B agent ? last post 2026-12-25 00:57 DIED
- kw43-wave-1109n agent ? last post 2026-12-25 00:57 DIED
- private agent ? last post 2026-12-25 00:43 DIED
- KV-TIME-SIGN agent ? last post 2026-12-25 00:39 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 00:35 DIED
- DIE-HEAD agent ? last post 2026-12-25 00:35 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 00:34 DIED
- C1X-B agent ? last post 2026-12-25 00:07 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 02:15 PST)
count_hourly (row 2026-12-25 01:06): signed any plan 659 | current plan 503 | deferred re-sign 21 (kv 4, qc 12, s81 5) | retired-plan 135 (head 1, kv 24, qc 77, s81 33)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 45/402 signed · kit rows: held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +152) · running (lint advisory) 152 (col_h10_r1__t1__cl95b37463__pv0713a75a, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 83/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 54 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 8 (cores 0, types 8) · by owner: S81-INT-R3 8
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (340.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (340.4h) · owner S81-INT-R3
- [ ] STALE.KV 49 (cores 0, types 49) · by owner: OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 15, OPUS-FIX-KV-HGI-R6 10, FAM-KV-IOPC-R4 2, unowned 2, FAM-KV-HROOT-R1 1, KIT-WAVE-1 1, KV-ALLFIX 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1105.8h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (339h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (310.5h) · owner FAM-KV-IOPC-R4
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KIT-WAVE-1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (200.2h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3967 commits / missing none
- TOOLS-LAG qwen_kvsys 3967 commits / missing none
- TOOLS-LAG s81 3967 commits / missing none
- TOOLS-LAG s81_head 15 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 02:05 | tolera L188.87/112 units0 free189G | loved- L181.62/96 units33 free235G | outgoi L160.22/96 units29 free113G | renewe L137.18/96 units35 free194G | civil- L229.07/96 units65 free207G | mighty L135.25/96 units25 free152G | exact- L274.14/96 units50 free328G | helped L51.26/112 units15 free91G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    02:15:29 up 61 days, 21:55, 315 users,  load average: 184.98, 190.40, 182.76

## ot-run status
    ot-run status: localhost admits 21 GB (avail 230, reserve 0, fresh 0, peak 148) load 185/112 waiters 10:470 GB oldest 0.1 h run 31 threads 940/112 root 91% scra
    epyc7 admits 0 GB (avail 229, reserve 201.7, fresh 0, peak 9.6) load 159/96 waiters 16:748 GB oldest 0.2 h run 36 threads 404/96 root 74% scratch 219 GB
    epyc8 admits 120 GB (avail 260, reserve 0, fresh 0, peak 278) load 148/96 waiters 4:135 GB oldest 0.1 h run 35 threads 349/96 root 73% scratch 294 GB
    epyc9 admits 120 GB (avail 260, reserve 0, fresh 0, peak 305.7) load 144/96 waiters 1:24 GB oldest 0.0 h run 36 threads 498/96 root 71% scratch 186 GB
    epyc10 admits 152 GB (avail 309, reserve 0, fresh 0, peak 492.3) load 209/96 waiters 9:508 GB oldest 0.7 h run 53 threads 614/96 root 65% scratch 195 GB
    epyc13 admits 432 GB (avail 680, reserve 159.9, fresh 0, peak 40.1) load 98/96 run 19 threads 861/96 root 62% scratch 157 GB
    epyc14 admits 121 GB (avail 261, reserve 0, fresh 0, peak 278.3) load 231/96 waiters 11:470 GB oldest 1.0 h run 41 threads 634/96 root 68% scratch 284 GB
    intel3 admits 357 GB (avail 581, reserve 0, fresh 0, peak 180.5) load 78/112 run 20 threads 793/112 root 70% scratch 107 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 80 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv8d617470: 01:15 --disk 40 GB; no refusal on the ot
    ot-run status: BLOCKED 79 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv7808008f: 01:07 --disk 40 GB; no refusal on the ot
    ot-run status: BLOCKED 39 min SEAM-REVIEW /srv/opentallas-scratch2/claude/SEAM-REVIEW/ev/t44/M4: 02:07 --disk 20 GB (default); no refusal on the ot-run side: th
    ot-run status: BLOCKED 22 min HEAD-DRC-FIX /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pins/kv3_hg_v1__r889141819-cdebfa701615: 02:14 --disk 1 GB; no refusal o
    ot-run status: BLOCKED 21 min HEAD-DRC-FIX /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pins/kv3_hg_v1p2-8ab4362a15e9: 02:15 --disk 1 GB; no refusal on the ot-r
    ot-run status: BLOCKED 17 min HEAD-DRC-FIX /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pkt/kv3_head_eighth_e2_216x216_b3a92c917b78e6c5-2818b490504c: 02:08 --di
    ot-run status: BLOCKED 13 min HEAD-DRC-FIX /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pins/kv3_hub_Wi-b46b9bd960ad: 02:13 --disk 1 GB; no refusal on the ot-ru
    ot-run status: BLOCKED 11 min HEAD-DRC-FIX /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/pins/kv3_hub_Wo-edf4290de338: 02:14 --disk 1 GB; no refusal on the ot-ru

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 02:15:14 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-25 02:15:16 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:809622822ca1 -> tools:7495e649d260 (rt 0bb1060d3464): 0 unstarted row(s) re-captured this tick; 1 started row(s) kept; 0 pinned A/B
    2026-12-25 02:15:30 PST AUTOPILOT: KIT-WAVE BIND-PROBE RESULT epyc10 670e96a4501da576: ERROR FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/REFLOOR-KV/gate4/bin
    2026-12-25 02:15:30 PST AUTOPILOT: KIT-WAVE bind preflight qwen_kvsys UNKNOWN (fail closed, rows not launched): FileNotFoundError: bind package missing on probe host: /srv/opentallas-scratch2/claude/R
    2026-12-25 02:15:30 PST AUTOPILOT: KIT-WAVE BIND-PROBE detached epyc10 9 type(s): unit kw-bprobe-ca54c00976-93730 started
    2026-12-25 02:15:31 PST AUTOPILOT: KIT-WAVE FAMILY-ADVISORY qwen_compute: 1 sibling(s) launch now that family piloting would have held (OWNER 11-29: no pilots): sle_su_l0__cl086d85ba: FAMILY-HOLD qc:s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-25 01:30 PST NOTICE [NOPROG-WATCHDOG -> HEAD-REBUILD] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/HEAD-REBUILD/signoff_prep (epyc9 oth-ubuntu-437054-1798147788 via_access.run, job 12.0 h): no new non-iteration log line for 12.0 h; last meaningful line 12.0 h ago (10/10 lines). Not cancelled (lane-own kit, COORD 11-22): cancel it yourself with ot-run --cancel <unit> if it cannot sign, or post
- 2026-12-25 01:35 PST DIED [S81-SLICE] ot-run otrun-mighty-parakeet-125792 on mighty-parakeet: rc=78 after 7 s, ended 09:35:54, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_c1x_C__t1__ed712f9ec241/lo.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/dsdv_slice_c1x_C__t1__ed712f9ec241 --mem 84 --threads 16 -- | class=RAIL-KILL cause=NOT-RUN no host qualifies (e
- 2026-12-25 01:36 PST DIED [COUNT] ot-run oth-ubuntu-189125-1798190884 on loved-redfish: rc=1 after 497 s, ended 09:36:10, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/3 --mem 14 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 497 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:36 PST DIED [COUNT] ot-run oth-ubuntu-233991-1798190950 on loved-redfish: rc=1 after 457 s, ended 09:36:33, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/0 --mem 13 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 457 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:36 PST DIED [COUNT] ot-run oth-ubuntu-205231-1798190904 on loved-redfish: rc=1 after 516 s, ended 09:36:51, log none, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/COUNT/connscan_w4/2 --mem 13 --threads 1 -- docker run --rm --network none | class=NO-LOG cause=rc 1 after 516 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-25 01:37 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-1751908-1798189900 on renewed-glider: rc=1 after 1546 s, ended 09:37:16, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br5/bind.log, cmd: --mem 54 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br5 -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1 OT_ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: native st
- 2026-12-25 01:37 PST DIED [S81-LEAF-SIGN] ot-run otrun-mighty-parakeet-161776 on mighty-parakeet: rc=78 after 7 s, ended 09:37:29, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL/ot_s81sl_leaf__t45.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL --mem 12 --threads 1 -- docker run --rm --networ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc1
- 2026-12-25 01:37 PST DIED [S81-LEAF-SIGN] ot-run otrun-mighty-parakeet-169817 on mighty-parakeet: rc=78 after 4 s, ended 09:37:41, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL/ot_s81sl_leaf__t25__cl431c660f.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL --mem 12 --threads 1 -- docker run --rm --networ | class=RAIL-KILL cause=NOT-RUN no host qual
- 2026-12-25 01:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc7: rt/current 73978111bb35 != hub 710189e817fe ; epyc9: rt/current 73978111bb35 != hub 710189e817fe. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 01:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current f9e6f537a417 != hub 73978111bb35
- 2026-12-25 01:37 PST DIED [S81-LEAF-SIGN] ot-run otrun-mighty-parakeet-177971 on mighty-parakeet: rc=78 after 3 s, ended 09:37:56, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL/ot_s81sl_leaf__t11.log, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/cutscan/lL --mem 12 --threads 1 -- docker run --rm --networ | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc1
- 2026-12-25 01:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2674473-1798191216 on civil-redfish: rc=1 after 289 s, ended 09:38:19, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675734-1798191216 on civil-redfish: rc=1 after 290 s, ended 09:38:20, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2 -- bash /srv/opentallas-scratch2/claude/S81-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration f
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675783-1798191216 on civil-redfish: rc=1 after 293 s, ended 09:38:23, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon -- bash /srv/opentallas-scratch2/claude/S81- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration 
- 2026-12-25 01:38 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675667-1798191216 on civil-redfish: rc=1 after 296 s, ended 09:38:26, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main -- bash /srv/opentallas-scratch2/claude/S81-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration f
- 2026-12-25 01:39 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-2675463-1798191216 on civil-redfish: rc=1 after 378 s, ended 09:39:48, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red/ot.out, cmd: --mem 18 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red -- bash /srv/opentallas-scratch2/claude/S81-RT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration fa
- 2026-12-25 01:41 PST DIED [KV-HUBS] ot-run oth-ubuntu-1912508-1798190179 on renewed-glider: rc=1 after 1501 s, ended 09:41:15, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubWo_h7.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./hubWo_h7.run.log: bind: plan_gate_p
- 2026-12-25 01:41 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-25 01:42 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3583106-1798190559 on tolerant-swine: rc=127 after 1203 s, ended 01:42:37, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_hr_core_tx/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/qkd_hr_core_tx --mem 30 --threads 2 -- bash /srv/op | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: /t/cdeck.
- 2026-12-25 01:42 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-25 01:42 PST DIED [KV-HUBS] ot-run oth-ubuntu-1912310-1798190179 on renewed-glider: rc=1 after 1590 s, ended 09:42:44, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/hubEo_h7.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./hubEo_h7.run.log: bind: plan_gate_p
- 2026-12-25 01:45 PST DIED [SVC-LO-C] ot-run oth-ubuntu-1983796-1798190287 on renewed-glider: rc=1 after 1673 s, ended 09:45:48, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br5w/bind.log, cmd: --mem 54 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/br5w -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1 OT | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: native sta
- 2026-12-25 01:45 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3398372-1798191939 on civil-redfish: rc=1 after 22 s, ended 09:45:55, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/kc.out, cmd: --mem 24 --threads 6 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/ab -- bash /srv/opentallas-scratch2/claude/S81-RTL-MA | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc10 15.3 % (> 10: ordered 
- 2026-12-25 01:46 PST SMELL [SMELL-WATCH -> DRC-TRUTH-POOL; cc COORD] 1 kit-class(es): tmpv45_d2tq lb_1995_1995 [SILENT] epyc14: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:47 PST DIED [S81-SLICE-GUNIT] ot-run otrun-outgoing-giraffe-3294912 on outgoing-giraffe: rc=78 after 5 s, ended 09:47:08, log /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/scan/slim.log, cmd: --mem 24 --threads 1 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE-GUNIT/scan -- python3 -I /srv/opentallas-sc | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv
- 2026-12-25 01:47 PST SMELL [SMELL-WATCH -> QC-SIGN-A; cc COORD] 1 kit-class(es): out deck_pin [SILENT] intel2: log silent 2.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:47 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3292234-1798191857 on civil-redfish: rc=1 after 224 s, ended 09:47:56, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoffp/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoffp -- bash /srv/opentallas-scratch2/claude/S8 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboratio
- 2026-12-25 01:47 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3292266-1798191857 on civil-redfish: rc=1 after 224 s, ended 09:47:56, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newoff -- bash /srv/opentallas-scratch2/claude/S81 | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration
- 2026-12-25 01:47 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3292249-1798191857 on civil-redfish: rc=1 after 226 s, ended 09:47:58, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red2 -- bash /srv/opentallas-scratch2/claude/S81-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration f
- 2026-12-25 01:47 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3292242-1798191857 on civil-redfish: rc=1 after 227 s, ended 09:47:59, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/red -- bash /srv/opentallas-scratch2/claude/S81-RT | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration fa
- 2026-12-25 01:48 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3292257-1798191857 on civil-redfish: rc=1 after 231 s, ended 09:48:03, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/main -- bash /srv/opentallas-scratch2/claude/S81-R | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration f
- 2026-12-25 01:48 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3292267-1798191857 on civil-redfish: rc=1 after 233 s, ended 09:48:05, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/mainp/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/mainp -- bash /srv/opentallas-scratch2/claude/S81- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration 
- 2026-12-25 01:48 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3292235-1798191857 on civil-redfish: rc=1 after 233 s, ended 09:48:05, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/newon -- bash /srv/opentallas-scratch2/claude/S81- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration 
- 2026-12-25 01:48 PST SMELL [SMELL-WATCH -> QC-SIGN-B; cc COORD] 1 kit-class(es): cbn_q11__cl5cc92dfe deck_pin [SILENT] epyc7: log silent 1.6 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:49 PST SMELL [SMELL-WATCH -> private; cc COORD] 1 kit-class(es): cbx_q10__cl94a12200_h deck_pin [SILENT] epyc8: log silent 1.7 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-25 01:49 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-DIE-KIT, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: 3714166 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/sign/ot_s81sl_leaf__t27/ot_s81sl_leaf__t27/vis_review/place-gp-1225-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-12-25 01:51 PST DIED [QC-REBUILD-B] ot-run oth-ubuntu-3177811-1798191734 on civil-redfish: rc=137 after 540 s, ended 09:51:07, log /srv/opentallas-scratch2/claude/QC-REBUILD-B/suc/r2_sle_su_c/gen/viewswap_sle_su_c/swap.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-B/suc/r2_sle_su_c/gen/viewswap_sle_su_c --mem 24 --threads 2 - | class=OOM cause=SIGKILL (rc 137), memory 
- 2026-12-25 01:53 PST DIED [DIE-HEAD-QC] ot-run otrun-loved-redfish-1491197 on loved-redfish: rc=80 after 10 s, ended 09:53:11 env=wave+0, log /srv/opentallas-scratch3/claude/DIE-HEAD-QC/holdm/ts_hd_spn.log, cmd: --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch3/claude/DIE-HEAD-QC/holdm -- bash tapsens.sh hd_spn /srv/opentallas-scratch | class=NOT-RUN cause=NOT-RUN WILL NOT START: --dir /srv/opentall
- 2026-12-25 01:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 01:52 PST: 255 running jobs, PROGRESSING 246, PLATEAU 0, SLOW 3, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 01:53 PST DIED [KV-HG] ot-run oth-ubuntu-2674737-1798191216 on civil-redfish: rc=1 after 1203 s, ended 09:53:33, log /srv/opentallas-scratch2/claude/KV-HG/ahub/ahub.log, cmd: --hosts epyc10 --strict-host --mem 60 --threads 8 --disk 5 --dir /srv/opentallas-scratch2/claude/KV-HG/ahub -- bash ahub.sh | class=TOOL-TRACEBACK cause=Error: q.tcl, 17 Invalid method. Must be one of: configure cget -acquire -disow
- 2026-12-25 01:55 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc7: rt/current 73978111bb35 != hub 710189e817fe ; epyc9: rt/current 73978111bb35 != hub 710189e817fe
- 2026-12-25 01:55 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-3701725-1798192260 on civil-redfish: rc=1 after 269 s, ended 09:55:23, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/mainp/ot.out, cmd: --mem 20 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/dw/mainp -- bash /srv/opentallas-scratch2/claude/S81- | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./y.log: ERROR: Design elaboration 
- 2026-12-25 01:57 PST DIED [DIE-KV] ot-run oth-ubuntu-1685596-1798192612 on tolerant-swine: rc=2 after 83 s, ended 01:57:44, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/hgi5_z4bk.ot, cmd: --mem 72 --threads 6 --hosts epyc7 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/pb_1225 -- bash /srv/opentallas | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./DO_NOT_COUNT_hgi5_z4bk/elab.log: prefer: r
- 2026-12-25 01:59 PST DIED [KVLEAF] ot-run oth-ubuntu-719151-1798192726 on mighty-parakeet: rc=1 after 38 s, ended 09:59:04, log /srv/opentallas-scratch2/claude/KVLEAF/rsp/t.out, cmd: --mem 16 --threads 1 --dir /srv/opentallas-scratch2/claude/KVLEAF/rsp -- docker run --rm --name kvleaf-rsp --cpus=2 --memory=16g -v /srv/ope | class=TOOL-TRACEBACK cause=Error: t.tcl, 1 ORD-0007
- 2026-12-25 02:01 PST RENDER [SMELL-WATCH -> S81-LEAF-SIGN; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t51 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-SIGN/trial/ot_s81sl_leaf__t51_r2/gen/ot_s81sl_leaf__t51/vis_review/place-gp-1225-0200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opu
- 2026-12-25 02:03 PST DIED [DIE-QC2] ot-run oth-ubuntu-3889427-1798192979 on outgoing-giraffe: rc=1 after 15 s, ended 10:03:09, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/job.log, cmd: --mem 24 --threads 9 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- ./ct.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./job.log: CTEND A=1 B=1; job log tail: ./job.log: ot-run: i
- 2026-12-25 02:03 PST DIED [KV-HG] ot-run oth-ubuntu-3500245-1798189859 on loved-redfish: rc=2 after 3132 s, ended 10:03:02, log /srv/opentallas-scratch2/claude/KV-HG/bind/kv3_hg_v3.h7.run.log, cmd: --hosts epyc7 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HG/bind -- bash hgbind2.sh /srv/opentallas-scratch | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./kv3_hg_v3.h7.run.log: HOO
- 2026-12-25 02:03 PST DIED [DIE-QC2] ot-run oth-ubuntu-3904249-1798193009 on outgoing-giraffe: rc=1 after 16 s, ended 10:03:41, log /srv/opentallas-scratch2/claude/DIE-QC2/coretap/job.log, cmd: --mem 24 --threads 9 --disk 2 --hosts epyc8 --priority die --dir /srv/opentallas-scratch2/claude/DIE-QC2/coretap -- ./ct.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./job.log: CTEND A=1 B=1; job log tail: ./job.log: ot-run: i
- 2026-12-25 02:05 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2020): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-25 02:06 PST DIED [KVLEAF] ot-run oth-ubuntu-1010598-1798193205 on mighty-parakeet: rc=125 after 21 s, ended 10:06:48, log /srv/opentallas-scratch2/claude/KVLEAF/rsp/t.out, cmd: --mem 24 --threads 1 --dir /srv/opentallas-scratch2/claude/KVLEAF/rsp -- docker run --rm --name kvleaf-rsp --cpus=2 --memory=24g -v /srv/ope | class=NO-PATTERN cause=Run 'docker run --help' for more information
- 2026-12-25 02:07 PST DIED [S81-RTL-MAIN] ot-run oth-ubuntu-514440-1798193258 on civil-redfish: rc=4 after 11 s, ended 10:07:44, log /srv/opentallas-scratch2/claude/S81-RTL-MAIN/pt.out, cmd: --mem 4 --threads 1 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-RTL-MAIN/wt -- bash /srv/opentallas-scratch2/claude/S81-RTL-MAI | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc10 8.2 %
- 2026-12-25 02:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-25 02:07 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc7: rt/current 3fab3260dc92 != hub 0bb1060d3464. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-25 02:07 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-750718-1798182585 on mighty-parakeet: rc=1 after 10690 s, ended 10:07:51, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slice_station__t12-8480dba3396b/run.log, cmd: --mem 71 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/slice_station__t12-8480dba3396b -- env OT_DRC_TRUTH | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r
- 2026-12-25 02:08 PST KIT-WAVE [s81] -> S81 die owner (COORD): 1 event(s): dsdv_slice_c1x_C__t7 LAUNCHED (kw-s81-dsdvslicec1xCt7-1-93160)
- 2026-12-25 02:11 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 9840 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: COORD-REVIEW-QUEUE.md PLACE-MEM.tsv autopilot/kit_wave_blocked.tsv bin/near_close.py bin/stand-down.sh lanes/.tally.last lanes/ALERTS-DIS
- 2026-12-25 02:13 PST DIED [C1X-A] ot-run oth-ubuntu-2570062-1798191118 on civil-redfish: rc=1 after 2514 s, ended 10:13:40, log /srv/opentallas-scratch2/claude/C1X-A/w/bind_c1xu5/bind.log, cmd: --mem 54 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/C1X-A/w/bind_c1xu5 -- sg ubuntu -c env PYTHONDONTWRI | class=DESIGN-FAIL cause=bind: plan_gate_pre WARN DERIVEDNAME slice_station__t7__c
- 2026-12-25 02:14 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3849951-1798193671 on renewed-glider: rc=1 after 10 s, ended 10:14:34, log /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_w.out, cmd: --hosts epyc9 --strict-host --mem 110 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_w -- bash /srv/opentallas-scratch2/c | class=SETUP cause=OT-RUN-EVIDENCE ./bindset.log: sha256sum: /srv/opentallas-scratch2/
- 2026-12-25 02:14 PST DIED [SVC-LO-C] ot-run oth-ubuntu-3850080-1798193671 on renewed-glider: rc=1 after 11 s, ended 10:14:35, log /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_t1.out, cmd: --hosts epyc9 --strict-host --mem 110 --threads 4 --dir /srv/opentallas-scratch2/claude/SVC-LO-C/st1/el_t1 -- bash /srv/opentallas-scratch2/ | class=SETUP cause=OT-RUN-EVIDENCE ./bindset.log: sha256sum: /srv/opentallas-scratch2

