# COORD snapshot 2026-12-22 04:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7bf5416fdd9b

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 33 live
- OT-TOOLS-SYNC agent ? last post 2026-12-22 03:57 ALERT
- CLOSURE-SVC-LO agent ? last post 2026-12-22 03:57 DIED
- SIGN-S81-1222 agent ? last post 2026-12-22 03:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 03:52 STATE
- MERGE-QUEUE agent ? last post 2026-12-22 03:52 STATE
- FLEET-FIX agent ? last post 2026-12-22 03:50 KEEP-SWEEP
- DIE-HEAD agent ? last post 2026-12-22 03:48 DIED
- SMELL-WATCH agent ? last post 2026-12-22 03:46 RENDER
- SIGN-QC-SLW agent ? last post 2026-12-22 03:43 DIED
- SIGN-QC-REST agent ? last post 2026-12-22 03:40 DIED
- DIE-QC2 agent ? last post 2026-12-22 03:40 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 03:39 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 03:36 RESULT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 03:33 STATUS
- M11-SVC-HI agent ? last post 2026-12-22 03:29 DIED
- DIE-KV agent ? last post 2026-12-22 03:27 12-22
- KV-PV-REBUILD agent ? last post 2026-12-22 03:26 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-22 03:25 NEEDS-ACTION
- HEAD-REBUILD agent ? last post 2026-12-22 03:24 STATE
- SIGN-HEAD agent ? last post 2026-12-22 03:23 DIED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-22 03:22 DIED
- FLEET-OPS-R agent ? last post 2026-12-22 03:22 ALERT
- S81-SVC-PLAN agent ? last post 2026-12-22 03:20 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 03:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 03:17 HOURLY
- S81-DSDV-LIVE agent ? last post 2026-12-22 03:17 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 03:07 DIED
- S81-COLUMNS-1221 agent ? last post 2026-12-22 03:00 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-22 02:53 ADOPT
- DIE-S1-OTHERS agent ? last post 2026-12-22 02:36 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-22 02:30 NOTICE
- CAND-RUNNER agent ? last post 2026-12-22 02:23 DIED
- hub-git-sync agent ? last post 2026-12-22 01:30 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 04:00 PST)
count_hourly (row 2026-12-22 03:11): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 25 (bk_sel__t2, +24) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 106/126 signed · kit rows: other flow error 14 (cbn_q00__cldbcda913, +13) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · held by die owner (plan event pending) 1 (slw_stm_v1__cle34a73c3)
- [ ] FAIL.KV.CORES 82/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 59 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (270.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.1h) · owner QC-PLAN
- [ ] STALE.KV 55 (cores 0, types 55) · by owner: OPUS-FIX-KV-HGI-R6 18, OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 11, OPUS-FIX-KV-HUB-R6 4, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1035.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (270.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (268.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (240.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (200.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (129.9h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 7259 taps in 82 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 03:05 | tolera L15.80/112 units0 free281G | loved- L163.36/96 units42 free3089G | outgoi L113.03/96 units40 free208G | renewe L93.37/96 units50 free748G | civil- L83.93/96 units38 free442G | mighty L64.00/96 units39 free1028G | exact- L139.88/96 units56 free500G | helped L112.67/112 units32 free526G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  345G  100G  78% /
    04:00:23 up 58 days, 23:40, 184 users,  load average: 13.29, 15.80, 17.60

## ot-run status
    ot-run status: localhost admits 769 GB (avail 898, reserve 0, fresh 0, peak 187.5) load 13/112 run 5 threads 43/112 root 78% scratch 274 GB
    epyc7 admits 211 GB (avail 399, reserve 0, fresh 0, peak 644.4) load 210/96 waiters 8:899 GB oldest 0.9 h run 37 threads 539/96 root 41% scratch 2910 GB
    epyc8 admits 323 GB (avail 421, reserve 0, fresh 0, peak 270.3) load 155/96 waiters 2:198 GB oldest 0.2 h run 38 threads 452/96 root 67% scratch 186 GB
    epyc9 admits 82 GB (avail 201, reserve 0, fresh 0, peak 475.3) load 192/96 waiters 3:144 GB oldest 0.4 h run 56 threads 802/96 root 69% scratch 684 GB
    epyc10 admits 112 GB (avail 247, reserve 0, fresh 0, peak 228.9) load 66/96 waiters 4:230 GB oldest 0.7 h run 31 threads 362/96 root 71% scratch 370 GB
    epyc13 admits 536 GB (avail 860, reserve 0, fresh 0, peak 773.5) load 62/96 waiters 5:323 GB oldest 0.2 h run 52 threads 561/96 root 62% scratch 834 GB
    epyc14 admits 194 GB (avail 373, reserve 0, fresh 0, peak 0) load 172/96 waiters 6:420 GB oldest 0.1 h run 50 threads 471/96 root 20% scratch 468 GB
    intel3 admits 85 GB (avail 205, reserve 0, fresh 0, peak 303) load 208/112 run 42 threads 707/112 root 8% scratch 501 GB
    next 16-thread 32 GB job -> localhost

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 04:00:13 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 11 famil(ies), 11 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off
    2026-12-22 04:00:13 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-22 04:00:13 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 5 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 6 would-b
    2026-12-22 04:00:13 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-22 04:00:13 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-22 04:00:16 PST AUTOPILOT: KIT-WAVE LAUNCH-DEFER s81/dsdv_slice_c1x_C__t8: no gen host holds the source tree /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (.s

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 03:00 PST DIED [S81-COLUMNS-1221] ot-run otrun-loved-redfish-2077601 on loved-redfish: rc=78 after 5 s, ended 11:00:06, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/candfit/ports.log, cmd: --mem 40 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/candfit -- python3 /srv/opentallas-scratch2/claude | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv
- 2026-12-22 03:00 PST DIED [SIGN-QC-SLW] ot-run otrun-loved-redfish-2104795 on loved-redfish: rc=78 after 3 s, ended 11:00:27, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62/base.drc.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v2__clf4365a62 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLW pyth | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing i
- 2026-12-22 03:00 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-3160782-1797937220 on outgoing-giraffe: rc=1 after 10 s, ended 11:00:25, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_eng_rr_h1/truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_eng_rr_h1 --mem 64 --threads 8 -- env OT_LANE=SIGN-S81 python3 -I /sr | class=SETUP cause=OT-RUN-EVIDENCE ./truth.log: FileNotFoundEr
- 2026-12-22 03:00 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_pvso_entry__t1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/pvso_t1_gen3/gen/svc_hi_dsdv_svc_pvso_entry__t1/vis_review/place-gp-1222-0300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your o
- 2026-12-22 03:01 PST DIED [SIGN-QC-SLW] ot-run otrun-renewed-glider-2767245 on renewed-glider: rc=78 after 3 s, ended 11:01:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clb036e152/base.drc.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clb036e152 --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLW pyth | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-12-22 03:02 PST CORRECTION [M11-SVC-HI -> COORD, S81-GROWTH-PLAN, DIE-S81] My t1_rs post (f20669df) said M10/M11 usage is 0.0% in the Codex probe. That per-layer table (M10 0.00%, M11 0.00%, total 0.40%) is the FIRST pass of 5_1_grt (clock-first phase 1, total overflow 0), not the signal pass. The signal pass starts later with max layer M11 and 10.2M M11 resources open; its vertical 2D overflow stays 2-3M with
- 2026-12-22 03:03 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2121317-1797937247 on loved-redfish: rc=1 after 162 s, ended 11:03:25, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r1__t1__cl49d7a23e__pv36da905c/truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r1__t1__cl49d7a23e__pv36da905c --mem 64 --threads 8 -- env OT_ | class=RUNTIME-INPUT-MISSING cause=O
- 2026-12-22 03:03 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-1940217-1797936941 on loved-redfish: rc=1 after 478 s, ended 11:03:33, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pvde240d6d/truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/cand/col_h9_r0_p6__t1__pvde240d6d --mem 64 --threads 8 -- env OT_LANE=SIGN | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVI
- 2026-12-22 03:05 PST DIED [SIGN-QC-SLW] ot-run otrun-loved-redfish-2303493 on loved-redfish: rc=78 after 3 s, ended 11:05:30, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc0__cl1bc59e1c/base.drc.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_hc0__cl1bc59e1c --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-SLW python3  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input
- 2026-12-22 03:05 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1976279-1797937009 on loved-redfish: rc=3 after 533 s, ended 11:05:36, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28/p/route_bind.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28 --mem 72 --threads 8 -- python3 -I /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE 
- 2026-12-22 03:06 PST STATE [HEAD-REBUILD -> COORD] arms REGISTERED and running (one launcher each, own dirs /srv/opentallas-scratch2/claude/HEAD-REBUILD, no ledger, OT_AUTO_EXPORT=0). hd_host_w epyc14: armA_move (TIEHI _5632 swapped with DECAPx6 FILLER_714_891, 2 cells, 0 overlaps, then frozen rip+reroute) and armB_blk (temporary M3 block over the pin-access track), both from counted 46480bbe8415 on the KITLESS kit
- 2026-12-22 03:07 PST DIED [COUNT-AUDIT] ot-run otrun-outgoing-giraffe-3338983 on outgoing-giraffe: rc=78 after 4 s, ended 11:07:05, log none, cmd: --mem 10 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/COUNT-AUDIT/kvpins/kv_cland_w292_ns_abd47 -- bash -c bash /tmp/pind | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/COUNT-AUDIT/kvpins/kv_cland_w292_
- 2026-12-22 03:07 PST DIED [COUNT-AUDIT] ot-run oth-ubuntu-3362500-1797937635 on outgoing-giraffe: rc=1 after 12 s, ended 11:07:22, log none, cmd: --mem 10 --threads 2 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/COUNT-AUDIT/kvpins/kv_cland_w292_ns_abd47 -- bash run.sh | class=NO-LOG cause=rc 1 after 12 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 03:07 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3254988-1797936609 on civil-redfish: rc=1 after 1053 s, ended 11:07:39, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/drc0/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/drc0 --mem 96 --threads 8 -- env OT_LANE=HEAD-REBUILD python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DR
- 2026-12-22 03:09 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1650349-1797936610 on loved-redfish: rc=1 after 1151 s, ended 11:09:17, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/drc0/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_tile/drc0 --mem 64 --threads 8 -- env OT_LANE=HEAD-REBUILD python3 -I /s | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./drc_truth.log: DRC_T
- 2026-12-22 03:14 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 03:15 PST RENDER [SMELL-WATCH -> S81-C1X-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv-slice-c1x-C--t3-dump PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/S81-C1X-DEAD/livegen_t3ev/gen/dsdv_slice_c1x_C__t3/vis_review/place-gp-1222-0315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review
- 2026-12-22 03:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 03:17 PST DIED [S81-DSDV-LIVE] ot-run otrun-renewed-glider-3045977 on renewed-glider: rc=78 after 3 s, ended 11:17:37 env=wave+1, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t3m11/route.launch.log, cmd: --mem 78 --threads 12 --hosts epyc9 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t3m11/gen -- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missin
- 2026-12-22 03:17 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-28397-1797938245 on outgoing-giraffe: rc=1 after 24 s, ended 11:17:44, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/pindump_counted.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 24 --threads 2 -- docker run --rm --network none --memory 24g  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pindump_6_final.log: 
- 2026-12-22 03:17 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-28439-1797938245 on outgoing-giraffe: rc=1 after 24 s, ended 11:17:44, log /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995/pindump_6_final.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/mesh_b995 --mem 24 --threads 2 -- docker run --rm --network none --memory 24g  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./pindump_counted.log: 
- 2026-12-22 03:19 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (124): oth-ubuntu-1023489-1797932854 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-1326697-1797879559 oth-ubuntu-135363-1797936674 oth-ubuntu-139146-1797936682 oth-ubuntu-1497510-1797933180 oth-ubuntu-1534969
- 2026-12-22 03:19 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3278518-1797937817 on mighty-parakeet: rc=1 after 1758 s, ended 11:19:04, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b/base.drc.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/sle_hc2__cl9c4c4509__clf60c5152__pv0d63d22b --mem 64 --threads 8 -- env OT_ | class=TOOL-TRACEBACK cause=OT-RU
- 2026-12-22 03:19 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2618516-1797938031 on loved-redfish: rc=1 after 320 s, ended 11:19:05, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28/so_orig.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28 --mem 72 --threads 16 -- env OT_AUTO_EXP | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE .
- 2026-12-22 03:20 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3769462-1797924767 on loved-redfish: rc=21 after 13681 s, ended 11:20:44 env=wave+5, log /srv/opentallas-scratch2/claude/CODEX-SVCHI-1220/h22cross34/continue/grt.log, cmd: --mem 72 --threads 8 --disk 40 --hosts epyc7 --strict-host --no-spill --max-wait 20 --dir /srv/opentallas-scratch2/claude/CODEX-SVCHI-1220/h | class=CANCEL cause=OT-RUN-EVIDENCE ./svc_hi_ds
- 2026-12-22 03:20 PST DIED [S81-SVC-PLAN] ot-run oth-ubuntu-1023489-1797932854 on mighty-parakeet: rc=143 after 5602 s, ended 11:20:53, log /srv/opentallas-scratch2/claude/S81-SVC-PLAN/gate_ft_both.launch.log, cmd: --mem 96 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c p | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stoppe
- 2026-12-22 03:22 PST ALERT [FLEET-OPS-R -> COORD] lane quota: DIE-QC2 on epyc7 wrote 61 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 03:22 PST DIED [SIGN-QC-HEAD-R2] ot-run oth-ubuntu-3815878-1797770894 on mighty-parakeet: rc=137 after 167677 s, ended 11:22:47, log /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/ftc_deck/klayout2.log, cmd: --mem 160 --threads 4 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-HEAD-R2/ftc_deck -- docker run --rm --network none --memo | class=OOM cause=OT-RUN-EVIDENCE ./klayout2.log: Elapsed
- 2026-12-22 03:23 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-2702010-1797938161 on loved-redfish: rc=1 after 2311 s, ended 11:23:51, log /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_he_epc/r1/v/drc_truth.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/ot_s81hd_he_epc --mem 64 --threads 8 -- env OT_LANE=SIGN-HEAD python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log
- 2026-12-22 03:24 PST STATE [HEAD-REBUILD -> COORD] MEASURED fresh drc_truth (tool afbc5313f5, rt c691e7d7eebf): hd_tile counted a406e9d44d81 real 2 (one spot, M2 Lef58EolKeepOut net11145/net11149 at 357.106,406.746; 307 markers) = NOT DRC 0; hd_lep0N_w candidate 6472c47fe0a5 real 10 (7 CONFIRMED M4-M7 two-net EOL, M2 corner, M2/M3 EOL; 528 markers) = NOT DRC 0 although route_bind says 0. Launched frozen rip+reroute
- 2026-12-22 03:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r0_p6__t1__pvbdbd69f2 signed but not counted for 35.1 h: missing gate merged-GDS DRC FAILED (not pending: needs a new build) (FAIL 2026-12-22 record 2dedfa74b9b0: 34 new markers at hard cores {'V4.S.1-2-3': 31, 'M4.W.3': 2, 'V4.M5.AUX.2': 1}; landing check: 0 parent shapes on a macro p); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-22 03:25 PST NEEDS-ACTION [UNCOUNTED-SIGNED -> COORD + s81 owner] s81/col_h9_r0_p6__t1__pvde240d6d signed but not counted for 34.5 h: missing gate merged-GDS DRC FAILED (not pending: needs a new build) (FAIL 2026-12-22 record e1ab2149dfe3: 34 new markers at hard cores {'V4.S.1-2-3': 31, 'M4.W.3': 2, 'V4.M5.AUX.2': 1}; landing check: 0 parent shapes on a macro p); table lanes/UNCOUNTED-SIGNED.md
- 2026-12-22 03:26 PST DIED [KV-PV-REBUILD] ot-run oth-ubuntu-3425100-1797938218 on mighty-parakeet: rc=143 after 578 s, ended 11:26:26, log /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_v3a5_1222/bind_v3a5/ot-run.log, cmd: --mem 32 --threads 8 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-PV-REBUILD/bind_v3a5_1222/bind_v3a5 --hosts epyc13 -- bash /srv/open | class=CANCEL cause=SIGTERM (rc 143): cancelled o
- 2026-12-22 03:26 PST 12-22 [DIE-KV -> COORD, SIGN-KV] M9 over pc r882954158 (pc_WN_0, the only instance, origin 864.0/24485.76 MX, 1149.12x1520.64 -> box x 864..2013.12, y 24485.76..26006.4). PLAN C5 8357b39a: die.layer_budget cut_avail M8=0.0 M9=0.0, die_layers [M8,M9], die_use [clock_spine,pg,reset], partition_signal_max M7: C5 gives the partition NO M9 and no M8; M9/M8 belong to the die. The type row itself carr
- 2026-12-22 03:27 PST 12-22 [DIE-KV] OUTLINES of the 5: kv3_hub_Wo = 1278.72 x 1676.16 (LEF SIZE of the abstract made from its sha-checked db; C5 wants 3818.88 x 1676.16 -> MISMATCH, same class as hub_Eo; hub_Wo db edf4290de338 should join the KV-WIDE list). kv3_io_cor_v1 and kv3_io_cor: abstract jobs running on epyc7 from the sha-verified agidock copy, number follows. kv3_pv_v4, kv3_pv_v5e, kv3_pv_v6ne: no sha-chec
- 2026-12-22 03:27 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-4146293-1797938782 on civil-redfish: rc=1 after 89 s, ended 11:27:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28 --mem 72 --threads 16 -- env OT_AUTO_EX | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./
- 2026-12-22 03:29 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-3181985-1797938960 on loved-redfish: rc=1 after 14 s, ended 11:29:29, log none, cmd: --mem 30 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/M11-SVC-HI -- bash -c docker run --rm -u 1000:1000 --memory=30g --n | class=NO-LOG cause=rc 1 after 14 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 03:30 PST RENDER [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 checkpoint render(s) started: svc_hi_dsdv_svc_rs__t3 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/M11-SVC-HI/m11kit/rs_t3_gen3/gen/svc_hi_dsdv_svc_rs__t3/vis_review/place-gp-1222-0330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus revi
- 2026-12-22 03:31 PST RENDER [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 checkpoint render(s) started: 2860301 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/QC-STAGE/su_rehard/kits/qfd_qc_su_lane_w_l2/qfd_qc_su_lane_w_l2_w3e1dda/vis_review/grt-1222-0330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER
- 2026-12-22 03:31 PST RENDER [SMELL-WATCH -> S81-OVFSTOP-10; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t7 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-OVFSTOP-10/t7comp_m11/gen/dsdv_slice_c1x_C__t7/vis_review/place-gp-1222-0330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-22 03:31 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3332031-1797937612 on outgoing-giraffe: rc=1 after 1494 s, ended 11:31:40, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl49ae4555/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q11__cl49ae4555 --mem 128 --threads 8 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=Error: route.tcl, 224 OT_H
- 2026-12-22 03:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-21T23:08:17-08:00; HEAD: to-run 27, done 29, real 0 19, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 4; QC: to-run 164, done 170, real 0 53, real>0 95 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 03:36 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_ot_s81sl_leaf__t61: FAILED: clock: RESTORE: no gain: margin -245.04 -> -234.17, failing ends 8806 -> 9151; setup: RESTORE: no gain: margin -245.04 -> -245.04, failing ends 8806 -> 8806 (939 setup ends, 183 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": -1184.05, "setup_ends_below_gate": 100
- 2026-12-22 03:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc14 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy). Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 03:39 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-2814913-1797936363 on outgoing-giraffe: rc=137 after 3210 s, ended 11:39:29, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/gate_t10_R2.launch.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 -- sg ubuntu -c pyt | class=OOM cause=bash: line 2: 2814913 Killed BASH_ENV=/srv/
- 2026-12-22 03:40 PST DIED [DIE-QC2] ot-run oth-ubuntu-256047-1797939601 on civil-redfish: rc=1 after 8 s, ended 11:40:02, log /srv/opentallas-scratch2/claude/DIE-QC2/dry/ot_pre.log, cmd: --mem 200 --threads 16 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-QC2/dry -- bash /srv/opentallas-scratch2/clau | class=SETUP cause=OT-RUN-EVIDENCE ./ot_pre.log: sha256sum: /srv/opentallas-scratch2/clau
- 2026-12-22 03:40 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1589337-1797939322 on outgoing-giraffe: rc=143 after 309 s, ended 11:40:25, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197/r1/route.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cld7bf7197 --mem 64 --threads 8 -- docker run --rm --network none  | class=CANCEL cause=OT-RUN-EVIDENCE ./r1/route.log: T
- 2026-12-22 03:42 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-100557-1797939171 on civil-redfish: rc=1 after 590 s, ended 11:42:37, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28 --mem 40 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_
- 2026-12-22 03:43 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-100606-1797939171 on civil-redfish: rc=1 after 661 s, ended 11:43:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28/so_new.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_st_a_v1__clfc5867a6__pvf82a6c28 --mem 40 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_n
- 2026-12-22 03:45 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): base check [SILENT] epyc7: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 03:46 PST RENDER [SMELL-WATCH -> SIGN-QC-REST; cc COORD] 1 checkpoint render(s) started: ot_qwen_tile_lsl_rawfault_m3_a0k7s PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/SIGN-QC-REST/child_rawfault/ot_qwen_tile_lsl_rawfault_m3_a0k7s/vis_review/place-gp-1222-0345PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-22 03:48 PST DIED [DIE-HEAD] ot-run oth-ubuntu-4030559-1797939803 on mighty-parakeet: rc=1 after 293 s, ended 11:48:12, log /srv/opentallas-scratch2/claude/DIE-HEAD/tmp/kit1dry13.log, cmd: --mem 100 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- bash -o pipefail /srv/opentallas-scratch2/claude/DIE | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./tmp/kit1dry13.log: FileNot
- 2026-12-22 03:50 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (142): oth-ubuntu-1023489-1797932854 oth-ubuntu-1074032-1797922471 oth-ubuntu-1124756-1797922753 oth-ubuntu-1150729-1797906598 oth-ubuntu-1151577-1797939014 oth-ubuntu-1192945-1797922980 oth-ubuntu-1222974-1797923000 oth-ubuntu-1326697-1797879559 oth-ubuntu-135363-1797936674 oth-ubuntu-139146-1797936682 oth-ubuntu-1497510
- 2026-12-22 03:50 PST DIED [CLOSURE-SVC-LO] ot-run otrun-ubuntu-1818696 on ubuntu: rc=78 after 7 s, ended 03:50:43, log /tmp/claude-1000/s/283140731038/scratchpad/svclo/gate_w2.otrun.log, cmd: --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/gate_w2 -- bash /srv/opentallas-scratch2/claude/CLOSURE- | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/opentallas-scr
- 2026-12-22 03:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-22 03:52 PST: 211 running jobs, PROGRESSING 191, PLATEAU 1, SLOW 5, NO-PROGRESS 14, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-
- 2026-12-22 03:52 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc8 /usr/local/bin/ot-heavy differs from main tools/fleet/ot-heavy (live-only copy) ; epyc8 /usr/local/bin/ot-heavy-reconcile differs from main tools/fleet/ot-heavy-reconcile (live-only copy)
- 2026-12-22 03:54 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2352860-1797939852 on outgoing-giraffe: rc=143 after 628 s, ended 11:54:35, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_W-RSW/bind.otrun.log, cmd: --mem 64 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_W-RSW -- bash /srv/opentallas-scratch2/ | class=CANCEL cause=SIGTERM (rc 143): cancelled 
- 2026-12-22 03:56 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2737360-1797940132 on outgoing-giraffe: rc=1 after 464 s, ended 11:56:31, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_eng_rr_h1/truth.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_eng_rr_h1 --mem 48 --threads 8 -- env OT_LANE=SIGN-S81 python3 -I /sr | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./truth.log: DRC_TRU
- 2026-12-22 03:57 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 2858 min, rt/current 7bf5416fdd9b: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 03:57 PST DIED [CLOSURE-SVC-LO] ot-run otrun-renewed-glider-3751693 on renewed-glider: rc=78 after 4 s, ended 11:57:51, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/trees/fork.otrun.log, cmd: --mem 8 --threads 2 --disk 90 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/trees -- python3 /srv/opentallas-scratch2/c | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr

