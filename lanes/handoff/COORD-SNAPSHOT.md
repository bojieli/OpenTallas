# COORD snapshot 2026-12-20 02:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 2e3bbe6b0a50

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 13 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-20 01:59 STATUS
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-20 01:58 DIED
- AUTO-CLOSE agent ? last post 2026-12-20 01:56 RESULT
- NOPROG-FIX-1115 agent ? last post 2026-12-20 01:52 STATE
- SMELL-WATCH agent ? last post 2026-12-20 01:45 RENDER
- CODEX-H8 agent ? last post 2026-12-20 01:32 DIED
- S81-OVFSTOP-10 agent ? last post 2026-12-20 01:29 DIED
- CBC-RULES-1119 agent ? last post 2026-12-20 01:17 HOURLY
- CODEX-HD-TT-1220 agent ? last post 2026-12-20 01:15 DIED
- hub-git-sync agent ? last post 2026-12-20 01:12 FLEET
- CLOSURE-DRC agent ? last post 2026-12-20 01:00 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-20 00:45 STATE
- KIT-WAVE agent ? last post 2026-12-20 00:29 WAIT-STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-20 02:00 PST)
count_hourly (row 2026-12-20 01:05): signed any plan 641 | current plan 502 | deferred re-sign 18 (head 1, kv 2, qc 10, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 13 (cbn_q00__cldbcda913, +12) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 2 (sle_su_l1__clc6d66f5b, +1) · running 1
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 12 (cores 1, types 11) · by owner: S81-INT-R3 12
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (220.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (220.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (220.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (220.1h) · owner QC-PLAN
- [ ] STALE.KV 55 (cores 0, types 55) · by owner: OPUS-FIX-KV-HGI-R6 21, OPUS-FIX-KV-PV-R7 15, KV-WAITBIND-R1 10, OPUS-FIX-KV-HUB-R6 3, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, KIT-WAVE-1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (985.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (220.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (218.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (190.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (150.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner KIT-WAVE-1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (79.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 2484 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 7388 taps in 83 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-20 01:05 | tolera L364.44/112 units0 free657G | loved- L346.26/96 units31 free3472G | outgoi L234.26/96 units35 free597G | renewe L155.48/96 units52 free1769G | civil- L69.67/96 units19 free598G | mighty L11.02/96 units24 free3123G | exact- L35.87/96 units17 free1782G | helped L20.33/112 units13 free552G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  335G  110G  76% /
    02:00:34 up 56 days, 21:40, 185 users,  load average: 354.50, 360.84, 364.16

## ot-run status
    ot-run status: localhost admits 0 GB (avail 55, reserve 0, fresh 0, peak 0) load 354/112 waiters 10:152 GB oldest 0.2 h run 37 threads 327/112 root 76% scratch 
    epyc7 admits 71 GB (avail 184, reserve 0, fresh 0, peak 770) load 323/96 waiters 19:1604 GB oldest 17.1 h run 34 threads 421/96 root 55% scratch 3452 GB
    epyc8 admits 261 GB (avail 412, reserve 0, fresh 0, peak 543.9) load 177/96 run 32 threads 310/96 root 67% scratch 546 GB
    epyc9 admits 247 GB (avail 454, reserve 0, fresh 0, peak 948.5) load 139/96 run 45 threads 611/96 root 69% scratch 1702 GB
    epyc10 admits 311 GB (avail 554, reserve 0, fresh 0, peak 65.7) load 75/96 run 23 threads 666/96 root 55% scratch 586 GB
    epyc13 HELD (HOLD DISK-LATENCY OPS-LANE canary above 20 s twice in a row (COORD rule 12-13): no new ot-run jobs, running jobs untouched. Revert: delete this lin
    epyc14 admits 540 GB (avail 840, reserve 0, fresh 0, peak 60.9) load 9/96 run 17 threads 537/96 root 20% scratch 1796 GB
    intel3 admits 466 GB (avail 756, reserve 0, fresh 0, peak 162) load 24/112 run 14 threads 229/112 root 8% scratch 584 GB
    next 16-thread 32 GB job -> epyc14
    ot-run status: BLOCKED 916 min PLACE-S81-LEAF /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/review: 01:
    ot-run status: BLOCKED 900 min PLACE-S81-LEAF /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/vis_review/
    ot-run status: BLOCKED 825 min CLOSURE-DSDV-A /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/t9_halo/halo/kit/smell_review/3_5_place_dp-1219-1215PST: 02:00 --di
    ot-run status: BLOCKED 809 min S81-LEAF-OVF /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t5/armB_relayout/kit/gen/ot_s81sl_leaf__t5/smell_review/stage2_queue.si
    ot-run status: BLOCKED 780 min CLOSURE-DSDV-A /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/iq_ins/gen/dsdv_slice_iq_C__t1/smell_review/5_2_route-1219-1300PST:
    ot-run status: BLOCKED 765 min PLACE-S81-LEAF /srv/opentallas-scratch2/claude/PLACE-S81-LEAF/w61b-1210/ot_s81sl_leaf__t61/kit/gen/ot_s81sl_leaf__t61/smell_revie
    ot-run status: BLOCKED 645 min CLOSURE-DSDV-A /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/iq_pair/m9/kit/smell_review/5_1_grt-1219-1515PST: 01:55 --disk 20 G
    ot-run status: BLOCKED 615 min CLOSURE-DSDV-A /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/t9_halo/ctl/kit/smell_review/5_1_grt-1219-1545PST: 01:55 --disk 20 
    ot-run status: BLOCKED 555 min CLOSURE-DSDV-A /srv/opentallas-scratch2/claude/CLOSURE-DSDV-A/t9_halo/ctl/kit/smell_review/5_1_grt-1219-1645PST: 01:54 --disk 20 
    ot-run status: BLOCKED 450 min KV-PV-REBUILD /srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v6_p14o/gen__s2r1/kv3_pv_v6/smell_review/5_2_route-1219-1830PST: 0
    ot-run status: BLOCKED 418 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 01:51 --disk 20 GB (default); no refusal on the ot-run side:

## KIT-WAVE (autopilot log, last 6)
    2026-12-20 02:00:20 PST AUTOPILOT: KIT-WAVE WARN s81: event 33aebeb712 is not in the repo mirror: ancestry from 1dfae74037a unresolvable, treated as current
    2026-12-20 02:00:20 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 10 famil(ies), 10 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off
    2026-12-20 02:00:20 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-20 02:00:20 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 3 famil(ies), 3 representative(s) (high priority), 3 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 4 would-b
    2026-12-20 02:00:20 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-20 02:00:20 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-20 00:30 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r2__t1__clce45cab5__pvd60e699f: FAILED: clock: RESTORE: setup gate passed before and fails now (-51.85); pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 34 GB; cause not classified (0 setup ends, 5560 internal hold ends still open) | timed from fresh (no record of this databa
- 2026-12-20 00:30 PST RENDER [SMELL-WATCH -> CODEX-LEAF-1220; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t8 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX-LEAF-1220/t8-m9/gen/ot_s81sl_leaf__t8/vis_review/place-gp-1220-0030PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04
- 2026-12-20 00:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 9 flagged of 174 containers {'NO-PROGRESS': 8, 'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 45, 'NO-DATA': 21, 'KEEP': 85, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5
- 2026-12-20 00:32 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2001301-1797754296 on civil-redfish: rc=1 after 1233 s, ended 08:32:04, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pvcd1d9f5f/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pvcd1d9f5f -- p | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-20 00:32 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:32:06-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 00:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:32:06-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 00:35 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h9_r2__t1__clce45cab5__pve171243a: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 21 GB; cause not classified; pads: RESTORE: the step's database has 517 shorts (short scan FAIL) (0 setup ends, 3815 internal hold ends still open) | timed from fresh (no record of thi
- 2026-12-20 00:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:34:48-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 00:41 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r2__t1__clce45cab5__pv06a1adf6: FAILED: clock: RESTORE: setup gate passed before and fails now (-57.08); pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 34 GB; cause not classified (0 setup ends, 6407 internal hold ends still open) | timed from fresh (no record of this databa
- 2026-12-20 00:42 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h9_r1__t1__cl49d7a23e__pv461b5256: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 21 GB; cause not classified; pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 5226 internal hold ends still open) | timed from fresh (no record of this databa
- 2026-12-20 00:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:34:48-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 00:45 PST RENDER [SMELL-WATCH -> KVPVR-RESUME; cc COORD] 1 checkpoint render(s) started: kv3_pv_v4ne GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v4ne_p18v/gen/kv3_pv_v4ne/vis_review/grt-1220-0045PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, 
- 2026-12-20 00:45 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 10 flagged of 164 containers {'NO-PROGRESS': 9, 'GRT-LABEL': 1, 'YOUNG': 43, 'NO-DATA': 19, 'KEEP': 78, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGRESS: no new non-iteration log line for 20.1 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_hi_dsdv_svc_rs__t1 3_5_place_dp [NO-PROGR
- 2026-12-20 00:48 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r1__t1__cl49d7a23e__pv0bab1162: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 32 GB; cause not classified; pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 30 GB; cause not classified (0 setup ends, 5536
- 2026-12-20 00:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:34:48-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 00:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-20 00:52 PST: 151 running jobs, PROGRESSING 96, PLATEAU 1, SLOW 39, NO-PROGRESS 15, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-20 00:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:34:48-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 00:56 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3131912-1797755706 on civil-redfish: rc=1 after 1292 s, ended 08:56:33, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pvdc7d4221/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pvdc7d4221 -- p | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-20 00:58 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r1__t1__cl49d7a23e__pv4593e8e5: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 42 GB; cause not classified; pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 22 GB; cause not classified (0 setup ends, 6674
- 2026-12-20 00:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:56:35-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 00:59 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r1__t1__cl49d7a23e__pva7e46565: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 27 GB; cause not classified; pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 28 GB; cause not classified (0 setup ends, 6996
- 2026-12-20 01:00 PST DIED [CLOSURE-DRC] ot-run oth-ubuntu-3574830-1797756265 on mighty-parakeet: rc=6 after 951 s, ended 09:00:14, log /srv/opentallas-scratch2/claude/CLOSURE-DRC/resign/spn_so/so.log, cmd: --mem 96 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CLOSURE-DRC/resign/spn_so -- python3 -I /srv/opentallas-scratch3/c | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: EXPORT-GATE DRC-NOT
- 2026-12-20 01:00 PST SMELL [SMELL-WATCH -> CODEX-RSW1220; cc COORD] 1 kit-class(es): svc_lo_dsdv_svc_rs_w__t1 3_5_place_dp [SILENT] epyc13: log silent 1.2 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/CODEX-RSW1220/arm_w/gen/svc_lo_dsdv_svc_rs_w__t1/smell_review/3_5_place_dp-1220-0100PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep
- 2026-12-20 01:01 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r1__t1__cl49d7a23e__pvc25aad1b: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 45 GB; cause not classified; pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 32 GB; cause not classified (0 setup ends, 6691
- 2026-12-20 01:03 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-951133-1797747845 on mighty-parakeet: rc=21 after 9584 s, ended 09:03:45, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t1x_m9/t1x_m9.otrun.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/t | class=CANCEL cause=OT-RUN-EVIDENCE ./dsdv_slice_c1
- 2026-12-20 01:04 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r1__t1__cl49d7a23e__pve3f8a86c: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 26 GB; cause not classified; pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 26 GB; cause not classified (0 setup ends, 6969
- 2026-12-20 01:04 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T00:56:35-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:06 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_kv3_pc_v1__cl7f648944__r8422a4b86: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 29 GB; cause not classified; pads: step failed: incremental route failed (ins/route.log); setup: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host Me
- 2026-12-20 01:06 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:04:21-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:09 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:04:21-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:09 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h9_r2__t1__clce45cab5__pv1aac64f0: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 19 GB; cause not classified; pads: RESTORE: the step's database has 676 shorts (short scan FAIL) (0 setup ends, 5560 internal hold ends still open) | timed from fresh (no record of thi
- 2026-12-20 01:12 PST FLEET [hub-git-sync tolerant-swine] HUB-SYNC-FAILED for 2581 min (since 2026-12-18 06:11 PST): non-log local edits (COMMIT them; never git checkout/restore/stash this checkout) in the hub checkout, not touched; the append logs were committed and synced first: lanes/.tally.last lanes/ALERTS-DISK.txt lanes/posts/COUNT-AUDIT-SHADOW-DRCSERIES-DRYDIFF-1220.diff lanes/posts/COUNT-AUDIT-SHADOW-DRCSERI
- 2026-12-20 01:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:04:21-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:15 PST DIED [CODEX-HD-TT-1220] ot-run oth-ubuntu-3326725-1797758083 on renewed-glider: rc=1 after 22 s, ended 09:15:00, log none, cmd: --mem 32 --threads 8 --hosts epyc9 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-HD-TT-1220/relocate -- bash probe.sh | class=NO-LOG cause=rc 1 after 22 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-20 01:15 PST RENDER [SMELL-WATCH -> CODEX-LEAF-1220; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t8 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX-LEAF-1220/t8-east/gen/ot_s81sl_leaf__t8/vis_review/place-gp-1220-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 
- 2026-12-20 01:16 PST RENDER [SMELL-WATCH -> KV-HUBC; cc COORD] 1 checkpoint render(s) started: kv3_hub_Wi GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/KV-HUBC/hubWi_e10/kv3_hub_Wi_1219055147/gen/kv3_hub_Wi/vis_review/grt-1220-0115PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-laun
- 2026-12-20 01:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-20 01:19 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:04:21-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:20 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1014480-1797757011 on civil-redfish: rc=1 after 1451 s, ended 09:20:56, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pve171243a/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pve171243a -- p | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-20 01:21 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:20:58-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:23 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_ot_s81sl_leaf__t17: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 32 GB; cause not classified; setup: step failed: incremental route failed (ins/route.log) (32 setup ends, 3718 internal hold ends still open) | 
- 2026-12-20 01:24 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:20:58-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:29 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:20:58-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:29 PST DIED [S81-OVFSTOP-10] ot-run oth-ubuntu-1120397-1797748384 on mighty-parakeet: rc=21 after 10586 s, ended 09:29:26, log /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/iqx_m9/iqx_m9.otrun.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-OVFSTOP-10/m11regen/i | class=CANCEL cause=OT-RUN-EVIDENCE ./dsdv_slice_
- 2026-12-20 01:30 PST SMELL [SMELL-WATCH -> KVPVR-RESUME; cc COORD] 1 kit-class(es): kv3_pv_v1n 4_1_cts [SILENT] epyc10: log silent 1.1 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_p18k/gen/kv3_pv_v1n/smell_review/4_1_cts-1220-0130PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled un
- 2026-12-20 01:32 PST DIED [CODEX-H8] ot-run oth-ubuntu-247145-1797759167 on mighty-parakeet: rc=1 after 11 s, ended 09:32:55, log none, cmd: --mem 48 --threads 4 --hosts epyc13 --strict-host --no-spill --dir /srv/opentallas-scratch2/claude/CODEX-H8/a406-extract -- bash /srv/openta | class=TOOL-TRACEBACK cause=./extract.log: [ERROR ORD-0013] Command units uninitialized. Use the read_liberty or set_cmd_units command 
- 2026-12-20 01:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:20:58-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:36 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r2__t1__clce45cab5__pv7a260fc0: FAILED: clock: step failed: incremental route failed (ins/route.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 2982 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 13.63, "setup_ends_below_gate": 0, "internal_hold_wns_ps
- 2026-12-20 01:39 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:36:21-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:36:21-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:44 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2709476-1797758472 on civil-redfish: rc=1 after 1426 s, ended 09:44:53, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pvf9c773d5/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/col_h9_r2__t1__clce45cab5__pvf9c773d5 -- p | class=DESIGN-FAIL cause=OT-RUN-EV
- 2026-12-20 01:44 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:44:55-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:45 PST RENDER [SMELL-WATCH -> CODEX-LEAF-1220; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t72 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/CODEX-LEAF-1220/t72-mid/gen/ot_s81sl_leaf__t72/vis_review/place-gp-1220-0145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNE
- 2026-12-20 01:46 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_kv3_hroot: FAILED: clock: RESTORE: the step's database is physically worse than its base: the base's router DRC count is unreadable: cannot show the step adds none; pads: RESTORE: the step's database is physically worse than its base: the base's router DRC count is unreadable: cannot show the step adds none; setup: RESTORE: the step's databa
- 2026-12-20 01:49 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:44:55-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-20 01:52 PST: 148 running jobs, PROGRESSING 106, PLATEAU 0, SLOW 27, NO-PROGRESS 15, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-20 01:54 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:44:55-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla
- 2026-12-20 01:56 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_col_h9_r1__t1__cl49d7a23e__pv58f6356d: FAILED: clock: step failed: insert failed (ins/drv.log): rc 137 SIGKILL (memory kill or docker kill); host MemAvailable 21 GB; cause not classified; pads: RESTORE: the step's database has 668 shorts (short scan FAIL) (0 setup ends, 6995 internal hold ends still open) | timed from fresh (no record of thi
- 2026-12-20 01:58 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-3305492-1797750684 on civil-redfish: rc=2 after 10010 s, ended 09:58:11 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/fz_real_1219_e10/pads1/lec.log, cmd: --mem 96 --threads 16 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/fz_real_1219_e10/pads1 -- python3 -I /srv/opental | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-20 01:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-20T01:44:55-08:00; HEAD: to-run 27, done 29, real 0 16, real>0 9 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_a', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 51, real>0 97 ['sta_cland_w259_s_s6', 'sle_cla

