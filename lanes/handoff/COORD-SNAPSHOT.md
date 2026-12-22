# COORD snapshot 2026-12-22 11:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: be3cbb03f38d

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 41 live
- SIGN-S81-1222 agent ? last post 2026-12-22 11:44 DIED
- S81-START-PROVIDER agent ? last post 2026-12-22 11:44 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-22 11:43 STATUS
- M11-SVC-HI agent ? last post 2026-12-22 11:40 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-22 11:39 DIED
- AUTO-CLEAN agent ? last post 2026-12-22 11:39 INFO
- SIGN-QC-REST agent ? last post 2026-12-22 11:38 DIED
- MERGE-QUEUE agent ? last post 2026-12-22 11:37 STATE
- S81-GROWTH-PLAN agent ? last post 2026-12-22 11:36 DIED
- SIGN-QC-SLW agent ? last post 2026-12-22 11:35 DIED
- SIGN-S81 agent ? last post 2026-12-22 11:35 DIED
- SMELL-WATCH agent ? last post 2026-12-22 11:31 SMELL
- FLEET-OPS-R agent ? last post 2026-12-22 11:24 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-22 11:22 DIED
- AUTO-CLOSE agent ? last post 2026-12-22 11:19 RESULT
- S81-OUTLINE-FIT agent ? last post 2026-12-22 11:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-22 11:18 HOURLY
- FLEET-FIX agent ? last post 2026-12-22 11:17 KEEP-SWEEP
- NOPROG-WATCHDOG agent ? last post 2026-12-22 11:15 STATE
- HEAD-LEP0N agent ? last post 2026-12-22 11:14 DIED
- DIE-KV agent ? last post 2026-12-22 11:13 DIED
- TRUTH-RECHECK agent ? last post 2026-12-22 11:13 DIED
- HEAD-REBUILD agent ? last post 2026-12-22 11:12 DIED
- DIE-QC2 agent ? last post 2026-12-22 11:11 DIED
- QC-START agent ? last post 2026-12-22 11:11 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-22 11:06 ALERT
- DIE-HEAD agent ? last post 2026-12-22 11:06 DIED
- SIGN-QC-SLE agent ? last post 2026-12-22 11:04 DIED
- PR-REVIEW-3 agent ? last post 2026-12-22 11:02 FOLLOW-UPS
- PHY-BRIDGE agent ? last post 2026-12-22 10:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-22 10:52 STATE
- PIN-GAP agent ? last post 2026-12-22 10:45 DIED
- QC-DRC-CLASS agent ? last post 2026-12-22 10:30 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-22 10:15 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-22 10:15 ALARM
- HEAD-START-SOLVE agent ? last post 2026-12-22 10:07 DIED
- PR-REVIEW-2 agent ? last post 2026-12-22 09:57 DIED
- SIGN-QC-QFD agent ? last post 2026-12-22 09:40 DIED
- COUNT-AUDIT agent ? last post 2026-12-22 09:32 DIED
- EPYC7-TREE agent ? last post 2026-12-22 09:01 DIED
- QC-REBUILD agent ? last post 2026-12-22 08:56 STATUS

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-22 11:45 PST)
count_hourly (row 2026-12-22 11:05): signed any plan 641 | current plan 503 | deferred re-sign 17 (head 1, kv 2, qc 9, s81 5) | retired-plan 121 (kv 16, qc 74, s81 31)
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
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 42 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 9 (cores 1, types 8) · by owner: S81-INT-R3 9
  - core dsdv_svc_sx_hrow · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (277.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (277.9h) · owner S81-INT-R3
- [ ] STALE.KV 37 (cores 0, types 37) · by owner: KV-WAITBIND-R1 12, OPUS-FIX-KV-PV-R7 11, OPUS-FIX-KV-HGI-R6 9, FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, unowned 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (1043.3h) · owner FAM-KV-HROOT-R1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (276.5h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (248h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (208.6h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner KV-WAITBIND-R1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (137.7h) · owner OPUS-FIX-KV-PV-R7
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 2457 commits / missing none
- TOOLS-LAG qwen_kvsys 23 commits / missing none
- TOOLS-LAG s81 3001 commits / missing none
- TOOLS-LAG s81_head 23 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6508 taps in 74 types, 16 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 468 ps, skew max 66 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-22 11:05 | tolera L17.26/112 units0 free280G | loved- L163.84/96 units39 free1043G | outgoi L84.01/96 units19 free49G | renewe L151.06/96 units57 free106G | civil- L122.10/96 units28 free119G | mighty L165.39/96 units41 free356G | exact- L150.42/96 units32 free60G | helped L158.42/112 units33 free229G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  354G   91G  80% /
    11:45:22 up 59 days,  7:25, 200 users,  load average: 15.39, 15.29, 14.66

## ot-run status
    ot-run status: localhost admits 818 GB (avail 948, reserve 0, fresh 0, peak 0) load 15/112 run 3 threads 19/112 root 80% scratch 273 GB
    epyc7 admits 60 GB (avail 167, reserve 0, fresh 0, peak 487) load 165/96 waiters 35:1315 GB oldest 0.2 h run 45 threads 699/96 root 41% scratch 877 GB
    epyc8 admits 749 GB (avail 833, reserve 0, fresh 0, peak 135.7) load 34/96 run 12 threads 300/96 root 67% scratch 123 GB
    epyc9 admits 91 GB (avail 214, reserve 0, fresh 0, peak 335.2) load 151/96 waiters 3:136 GB oldest 0.1 h run 52 threads 553/96 root 69% scratch 56 GB DRAINING (
    epyc10 admits 327 GB (avail 488, reserve 0, fresh 0, peak 352.6) load 82/96 waiters 1:128 GB oldest 0.1 h run 24 threads 530/96 root 77% scratch 100 GB
    epyc13 admits 110 GB (avail 243, reserve 0, fresh 0, peak 740.3) load 168/96 run 31 threads 504/96 root 67% scratch 318 GB
    epyc14 admits 354 GB (avail 534, reserve 0, fresh 0, peak 387.5) load 83/96 run 21 threads 371/96 root 21% scratch 61 GB DRAINING (61 of 90 GB, new job dirs ref
    intel3 admits 119 GB (avail 258, reserve 0, fresh 0, peak 188.9) load 152/112 run 32 threads 412/112 root 8% scratch 208 GB
    next 16-thread 32 GB job -> localhost
    ot-run status: BLOCKED 56 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_b: 11:40 --disk 8 GB; no refusal on the ot-run side: the host queue
    ot-run status: BLOCKED 56 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/mdrc_q_a: 11:20 --disk 8 GB; epyc14: scratch disk /srv/opentallas-scratch 

## KIT-WAVE (autopilot log, last 6)
    2026-12-22 11:44:26 PST AUTOPILOT: KIT-WAVE ORPHAN epyc8 not checked: skipped: host unreadable or over 2x its cores this tick
    2026-12-22 11:44:46 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-22 11:44:46 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-22 11:44:47 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:bcda32e8cfe9 -> tools:f27f42918bb0 (rt 46a50bb96679): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B
    2026-12-22 11:45:07 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc8: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S
    2026-12-22 11:45:13 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc10: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): 

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-22 11:05 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-1380494-1797964914 on loved-redfish: rc=1 after 1426 s, ended 19:05:30, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5/bind.log, cmd: --mem 64 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/bind_t5 -- sg ubuntu -c env PYTHONDO | class=BIND-FAIL cause=File "/srv/opentallas-scratch2/claude/rt/3950
- 2026-12-22 11:05 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-3112020-1797966339 on mighty-parakeet: rc=1 after 14 s, ended 19:05:49, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/q.log, cmd: --mem 6 --threads 1 --disk 1 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- python3 -I /srv/opentallas-scratch2/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./logs/q.log: KeyError:
- 2026-12-22 11:06 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 3288 min, rt/current ddfb9f54584d: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-22 11:06 PST DIED [DIE-HEAD] ot-run oth-ubuntu-1998026-1797965979 on loved-redfish: rc=1 after 445 s, ended 19:06:46, log /srv/opentallas-scratch2/claude/DIE-HEAD/real3/kit2.stage.log, cmd: --mem 120 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-HEAD -- env PIPE_RT=/srv/opentallas-scratch2/c | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./real3/kit2.stage.log: PIPE_FAIL 
- 2026-12-22 11:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877492-1797966385 on civil-redfish: rc=1 after 37 s, ended 19:06:57, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q11__cl5cc92dfe.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbn_q11__cl5c
- 2026-12-22 11:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877940-1797966385 on civil-redfish: rc=1 after 38 s, ended 19:06:58, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q00__cldbcda913.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbn_q11__cl5c
- 2026-12-22 11:06 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877921-1797966385 on civil-redfish: rc=1 after 39 s, ended 19:06:59, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbf_q00_s2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbf_q00_s2.log: $.part
- 2026-12-22 11:07 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3877947-1797966385 on civil-redfish: rc=1 after 40 s, ended 19:07:00, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbx_q10__cl89936551.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./g4_cbx_q10__cl89
- 2026-12-22 11:08 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1797001-1797962965 on mighty-parakeet: rc=1 after 3529 s, ended 19:08:09, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR/r1/v/drc_truth.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR --mem 52 --threads 8 -- env OT_LANE=HEAD-REBUILD python3 - | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_t
- 2026-12-22 11:08 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-2376224-1797966528 on loved-redfish: rc=1 after 24 s, ended 19:08:55, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/swap_bt3/ot3.out, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/mdrc/swap_bt3 --mem 24 --threads 2 -- bash -c bash /srv/opent | class=SETUP cause=/srv/opentallas-scratch2/claude/SIGN-QC-SLW/.wdef.sh:
- 2026-12-22 11:10 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_phy_bridge__6: PASS: extracted TT setup 429.14 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 429.14, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 2492, "passed": true} | final {"tt_wns_ps": 429.14, "setup_ends_below_gate": 0, "in
- 2026-12-22 11:11 PST DIED [DIE-QC2] ot-run oth-ubuntu-155476-1797963052 on loved-redfish: rc=1 after 3631 s, ended 19:11:07, log /srv/opentallas-scratch2/claude/DIE-QC2/kit3/otrun.log, cmd: --mem 150 --threads 16 --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-QC2 -- bash /srv/opentallas-scratch2/claude/DI | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./kit3/kit.log: ValueError: entry footprin
- 2026-12-22 11:11 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-3299798-1797966242 on loved-redfish: rc=1 after 537 s, ended 19:11:14, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/elemA_ctl/so.log, cmd: --hosts epyc14,epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/elemA_ctl --mem 48 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I / | class=DESIGN-FAIL cause=- drc: NOT RUN | evidence=./so/short_scan/scan.lo
- 2026-12-22 11:11 PST DIED [QC-START] ot-run oth-ubuntu-2033427-1797962227 on civil-redfish: rc=1 after 4463 s, ended 19:11:25, log /srv/opentallas-scratch2/claude/QC-START/logs/start_dry2.log, cmd: --mem 36 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-START/runs/dry2 -- env KEEP_GB=0 PIPE_RT=/srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./start/ca/CHAIN.log: STA_LEGACY 0 (LE
- 2026-12-22 11:11 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917805-1797966479 on civil-redfish: rc=1 after 228 s, ended 19:11:43, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbf_q00_s2.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./g4_cbf_q00_s2.log: V
- 2026-12-22 11:12 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-3273785-1797966742 on mighty-parakeet: rc=3 after 13 s, ended 19:12:27, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR/r1/rb/check.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/hd_lep0N_w/armR --mem 34 --threads 8 -- python3 -I /srv/opentallas-scratch | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./r1/rb/check.log:
- 2026-12-22 11:12 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917879-1797966479 on civil-redfish: rc=1 after 275 s, ended 19:12:30, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbx_q10__cl89936551.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./g4_c
- 2026-12-22 11:12 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917669-1797966479 on civil-redfish: rc=1 after 285 s, ended 19:12:40, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q11__cl5cc92dfe.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./g4_c
- 2026-12-22 11:13 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3917893-1797966479 on civil-redfish: rc=1 after 312 s, ended 19:13:07, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit/g4_cbn_q00__cldbcda913.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/genkit --mem 24 --threads 4 -- env PYTHONDONTWRITEBYTECODE=1 OT_REPO_ROOT= | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./g4_c
- 2026-12-22 11:13 PST DIED [DIE-KV] ot-run oth-ubuntu-2299605-1797966648 on renewed-glider: rc=1 after 167 s, ended 19:13:30, log /srv/opentallas-scratch2/claude/DIE-KV/r1222x/kit_c12t.run, cmd: --mem 44 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-KV/r1222x --hosts epyc9 -- bash kit_c12t.sh | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./c12t/kit.log: ValueError: landing route target requires a valid physic
- 2026-12-22 11:13 PST DIED [TRUTH-RECHECK] ot-run oth-ubuntu-2368344-1797954332 on mighty-parakeet: rc=1 after 12509 s, ended 19:13:45, log none, cmd: --die --mem 40 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/TRUTH-RECHECK/dp/slw_fe_v2__cle312294d-ad1a053eb525 -- bash  | class=NO-LOG cause=rc 1 after 12509 s: no log at none (the job named no log; stdout/stderr were not files); job log tail: ./d
- 2026-12-22 11:14 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1910079-1797962018 on civil-redfish: rc=1 after 4854 s, ended 19:14:27 env=wave+3, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl19bb38ef_P/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_su_c__cl19bb38ef_P --mem 40 --threads 16 -- env OT_AUTO_EXPORT=0 OT_EXP | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_
- 2026-12-22 11:14 PST DIED [HEAD-LEP0N] ot-run oth-ubuntu-1942477-1797954487 on ubuntu: rc=143 after 12409 s, ended 11:14:49, log /tmp/claude-1000/s/283140731038/scratchpad/HEAD-LEP0N/bench7.epyc9.otrun.log, cmd: --mem 24 --threads 32 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/HEAD-LEP0N/bench7 -- bash /srv/opentallas-scratch2/claude/HEAD-LEP | class=CANCEL cause=OT-RUN-EVIDENCE ./stages/case_mut_rxhprectl/
- 2026-12-22 11:15 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): cbn_q11__cl5cc92dfe regrid2 [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 11:16 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle_su_l0 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD/sle_su_l0__cl7a55c676_1222054435/gen/sle_su_l0__cl7a55c676/vis_review/place-gp-1222-1115PST (floorplan.png, density.pn
- 2026-12-22 11:16 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-35303-1797965906 on outgoing-giraffe: rc=1 after 1093 s, ended 19:16:34, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hd_ctl_n/base.drc.log, cmd: --hosts epyc8,epyc14 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hd_ctl_n --mem 56 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3 -I | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.log: TypeErr
- 2026-12-22 11:16 PST RESULT [AUTO-CLOSE stage2_queue, loved-redfish] dp_col_h9_r0_p5__t1__pvee6f8140: FAILED: clock: RESTORE: the step's database has 169 shorts (short scan FAIL); pads: RESTORE: the step's database has 250 shorts (short scan FAIL) (0 setup ends, 2723 internal hold ends still open) | timed from fresh (no record of this database) | first {"tt_wns_ps": 51.13, "setup_ends_below_gate": 0, "internal_hold
- 2026-12-22 11:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 149 containers {'NO-PROGRESS': 1, 'DRT-BOX-STALL': 2, 'YOUNG': 104, 'NO-DATA': 23, 'KEEP': 11, 'PROGRESS': 8}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 so_3574064_tt_85642 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.3 h] REPORT-ONLY: lane-own kit (K
- 2026-12-22 11:17 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (300): oth-ubuntu-1020820-1797940702 oth-ubuntu-1023489-1797932854 oth-ubuntu-1036052-1797957919 oth-ubuntu-1071165-1797942565 oth-ubuntu-1074032-1797922471 oth-ubuntu-1079388-1797958039 oth-ubuntu-1124756-1797922753 oth-ubuntu-1137292-1797951812 oth-ubuntu-1139079-1797959258 oth-ubuntu-1150729-1797906598 oth-ubuntu-11515
- 2026-12-22 11:18 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-22 11:18 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-1438832-1797965003 on loved-redfish: rc=1 after 2128 s, ended 19:18:41, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/B5s3/all.otrun, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 32 --threads 2 -- b | class=RUNTIME-INPUT-MISSING cause=sha256sum: /srv/opentallas-scratch
- 2026-12-22 11:19 PST RESULT [AUTO-CLOSE stage2_queue, renewed-glider] dp_phy_bridge__4: PASS: extracted TT setup 429.14 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 429.14, "setup_ends_below_gate": 0, "internal_hold_wns_ps": 0.0, "internal_hold_ends": 0, "port_hold_ends_parent": 2492, "passed": true} | final {"tt_wns_ps": 429.14, "setup_ends_below_gate": 0, "in
- 2026-12-22 11:19 PST DIED [S81-OUTLINE-FIT] ot-run oth-ubuntu-2833253-1797967147 on loved-redfish: rc=1 after 28 s, ended 19:19:30, log none, cmd: --mem 8 --threads 2 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-OUTLINE-FIT/pinfix -- docker run --rm -v /srv/opentallas-scratch | class=NO-LOG cause=rc 1 after 28 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-12-22 11:19 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-2724471-1797967006 on loved-redfish: rc=3 after 9915 s, ended 19:19:34, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_n/s2close.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_n --mem 50 --threads 16 -- python3 -I /srv/opentallas-scratch2/claude/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./s2close.log: ot-run: BLOCKED
- 2026-12-22 11:22 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-35306-1797965906 on outgoing-giraffe: rc=1 after 1438 s, ended 19:22:19, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hd_spn_end/base.drc.log, cmd: --hosts epyc8,epyc14 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/hd_spn_end --mem 72 --threads 8 -- env OT_LANE=HEAD-DRC-FIX python3  | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./base.drc.log: TypeE
- 2026-12-22 11:22 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current ddfb9f54584d != hub 48c7ee436e21 ; epyc8: rt/current ddfb9f54584d != hub 48c7ee436e21. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 11:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 11:24 PST ALERT [FLEET-OPS-R -> COORD] lane quota: FLEET-FIX on epyc7 wrote 30 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); owner please prune or confirm
- 2026-12-22 11:30 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3415199-1797965328 on civil-redfish: rc=1 after 2481 s, ended 19:30:05, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm/r1/v/drc_truth.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/coll_ftm --mem 64 --threads 8 -- env OT_LANE=SIGN-QC-REST python3 -I /srv/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./r1/v/drc_truth.log:
- 2026-12-22 11:30 PST SMELL [SMELL-WATCH -> M11-SVC-HI; cc COORD] 1 kit-class(es): nr34_rs_t6 otrun [SILENT] epyc7: log silent 1.1 h (> 1 h); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_rs_t6/DO_NOT_COUNT. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the un
- 2026-12-22 11:31 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-1321699-1797964548 on renewed-glider: rc=1 after 3317 s, ended 19:31:00 env=wave+5, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01_s2/so1.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbf_q01_s2 --mem 32 --threads 16 -- env OT_AUTO_EXPORT=0 python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so1.log: - hold_
- 2026-12-22 11:31 PST SMELL [SMELL-WATCH -> QC-DRC-CLASS; cc COORD] 1 kit-class(es): dbkeep2 check [SILENT] intel3: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-22 11:31 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3369331-1797967830 on loved-redfish: rc=1 after 89 s, ended 19:31:42, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/pre/B5rs.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- p | class=DESIGN-FAIL cause=PRECHECK native stations / price: FAIL 1 lines
- 2026-12-22 11:31 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3369759-1797967831 on loved-redfish: rc=1 after 97 s, ended 19:31:50, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/pre/B5sr.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- p | class=DESIGN-FAIL cause=PRECHECK native stations / price: FAIL 18 lines
- 2026-12-22 11:33 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2951142-1797936879 on mighty-parakeet: rc=137 after 31115 s, ended 19:33:06 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2/route.launch.log, cmd: --mem 64 --threads 12 --hosts epyc13 --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/m11arm/pvso_t2 | class=OOM cause=SIGKILL (rc 137), memory limi
- 2026-12-22 11:34 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-3113693-1797955498 on civil-redfish: rc=1 after 12583 s, ended 19:34:35, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37/so_orig.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_fw_v1__clf51c11d8__cl592e3d37 --mem 80 --threads 16 -- env OT_AUTO_EXPO | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so
- 2026-12-22 11:35 PST DIED [SIGN-S81] ot-run oth-ubuntu-2698211-1797967478 on renewed-glider: rc=1 after 666 s, ended 19:35:39, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf/so_U/drc_truth.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf --threads 8 --mem 30 -- python3 -I /srv/opentallas-scrat | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so_U/drc_trut
- 2026-12-22 11:35 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1753076-1797962846 on mighty-parakeet: rc=1 after 5302 s, ended 19:35:40, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f_P/so_orig.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/slw_sc_v1__cl64543eaf__cl5e017c6f_P --mem 40 --threads 16 -- env OT_AUTO_EX | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE .
- 2026-12-22 11:35 PST DIED [SIGN-S81] ot-run oth-ubuntu-3055173-1797968149 on renewed-glider: rc=3 after 11 s, ended 19:35:53, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf/rbU/check.log, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/dsdv_gunit_l1f_bf --threads 8 --mem 64 -- python3 -I /srv/opentallas-scrat | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./rbU/check.log: ROUTE
- 2026-12-22 11:36 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2727774-1797967012 on loved-redfish: rc=1 after 13367 s, ended 19:36:10, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l0/run.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/seampass/dsdv_gunit_l0 --mem 28 --threads 8 -- /srv/opentallas-scratch2/cl | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: drc_
- 2026-12-22 11:36 PST DIED [S81-GROWTH-PLAN] ot-run oth-ubuntu-3515871-1797968047 on loved-redfish: rc=1 after 145 s, ended 19:36:14, log /srv/opentallas-scratch2/claude/S81-GROWTH-PLAN/pre/B5rs_oldrt.log, cmd: --priority die --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 --mem 24 --threads 2 -- e | class=DESIGN-FAIL cause=PRECHECK native stations / price: FAIL 1 
- 2026-12-22 11:37 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc14: rt/current ddfb9f54584d != hub cd41fdef4fc2 ; epyc8: rt/current ddfb9f54584d != hub cd41fdef4fc2. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-22 11:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc14: rt/current ddfb9f54584d != hub 48c7ee436e21 ; epyc8: rt/current ddfb9f54584d != hub 48c7ee436e21
- 2026-12-22 11:38 PST DIED [SIGN-QC-REST] ot-run oth-ubuntu-3134773-1797964607 on civil-redfish: rc=1 after 3683 s, ended 19:38:06 env=wave+0, log /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2/so1.log, cmd: --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGN-QC-REST/cbn_q00__cl622f65d2 --mem 84 --threads 16 -- env OT_AUTO_EXPORT=0 python3  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so1.log:
- 2026-12-22 11:39 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 19 GB, top writers 4 h: moved 31 GB, autopilot 1 GB, precheck-cache 0 GB, AUTO-CLOSE 0 GB, CLOSURE-SVC-LO 0 GB | epyc7 freed 0 GB, top writers 4 h: DIE-HEAD-PIPE 213 GB, FLEET-FIX 40 GB, DIE-KV 24 GB, DIE-S81 22 GB, SIGN-QC-SLE 17 GB | epyc8 freed 7 GB, top writers 4 h: SIGN-QC-REST 21 GB, CLOSURE-SVC-LO 8 GB, PHY-BRIDGE 8 GB, HEA
- 2026-12-22 11:39 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-506592-1797941255 on mighty-parakeet: rc=137 after 27127 s, ended 19:39:38, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_c3x/trial.launch.log, cmd: --mem 64 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/A_c3x/gen/dsdv_slice_c3x_C__t1 -- env OT_STAGE=1 bas | class=OOM cause=bash: line 2: 506592 Killed BASH_ENV=/srv/op
- 2026-12-22 11:40 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-1844231-1797965619 on renewed-glider: rc=2 after 4026 s, ended 19:40:06 env=wave+4, log /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1/otrun_grt.log, cmd: --mem 64 --threads 12 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/dpl/nr34_pvso_t1 -- bash -c docker run -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./otrun_grt
- 2026-12-22 11:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-22T09:44:50-08:00; HEAD: to-run 27, done 29, real 0 21, real>0 6 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_st_n3_turn', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 56, real>0 92 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'sta_cland_w515_s_s10', '
- 2026-12-22 11:44 PST DIED [S81-START-PROVIDER] ot-run oth-ubuntu-4035760-1797968488 on mighty-parakeet: rc=1 after 178 s, ended 19:44:23, log /srv/opentallas-scratch2/claude/S81-START-PROVIDER/logs/k4b.otrun.log, cmd: --priority die --mem 58 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-START-PROVIDER -- bash /srv/opentalla | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./logs/k4b.otrun.l
- 2026-12-22 11:44 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-3314859 on renewed-glider: rc=78 after 4 s, ended 19:44:54, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/ot_s81sl_vn_b/run_sigF.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/ot_s81sl_vn_b --mem 32 --threads 8 -- env OT_LANE=SIGN-S81 KIT=/srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input

