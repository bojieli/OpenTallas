# COORD snapshot 2026-12-25 05:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 9e56ed18935c

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 48 live
- SVC-LO-B agent ? last post 2026-12-25 04:59 DIED
- S81-LEAF agent ? last post 2026-12-25 04:57 DIED
- KV-PC-ROWS agent ? last post 2026-12-25 04:54 DIED
- DIE-S81 agent ? last post 2026-12-25 04:54 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-25 04:54 DIED
- hub-coord agent ? last post 2026-12-25 04:52 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-25 04:52 STATE
- kw43-wave-1109n agent ? last post 2026-12-25 04:51 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-25 04:49 ALERT
- HEAD-DRC-FIX agent ? last post 2026-12-25 04:48 DIED
- SMELL-WATCH agent ? last post 2026-12-25 04:47 RENDER
- KV-HUBS agent ? last post 2026-12-25 04:47 DIED
- FLEET-FIX agent ? last post 2026-12-25 04:45 KEEP-SWEEP
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-25 04:44 STATUS
- S81-LEAF-LIBS agent ? last post 2026-12-25 04:37 DIED
- private agent ? last post 2026-12-25 04:36 DIED
- DIE-QC2 agent ? last post 2026-12-25 04:35 DIED
- KV-HGI-WIDE agent ? last post 2026-12-25 04:30 DIED
- S81-SLICE agent ? last post 2026-12-25 04:29 DIED
- SVC-LO-C agent ? last post 2026-12-25 04:27 DIED
- C1X-B agent ? last post 2026-12-25 04:20 DIED
- IQ-LEPW-KV512 agent ? last post 2026-12-25 04:20 DIED
- VIEW-CANARY agent ? last post 2026-12-25 04:18 ALERT
- CBC-RULES-1119 agent ? last post 2026-12-25 04:17 HOURLY
- TOOLFIX-O agent ? last post 2026-12-25 04:17 DIED
- KV-PV-REBUILD agent ? last post 2026-12-25 04:13 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-25 04:07 STATE
- DIE-HEAD-QC agent ? last post 2026-12-25 03:53 DIED
- S81-DEAD-TRIAGE agent ? last post 2026-12-25 03:50 ALARM
- FLEET-OPS-R agent ? last post 2026-12-25 03:47 ALERT
- PVSO agent ? last post 2026-12-25 03:39 DIED
- S81-SLICE-GUNIT agent ? last post 2026-12-25 03:33 DIED
- HEAD-REBUILD agent ? last post 2026-12-25 03:30 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-25 03:25 NEEDS-ACTION
- S81-RTL-MAIN agent ? last post 2026-12-25 03:23 DIED
- s81 agent ? last post 2026-12-25 03:12 KIT-WAVE
- C3X-LEPE agent ? last post 2026-12-25 03:09 DIED
- DIE-KV agent ? last post 2026-12-25 02:47 DIED
- KVLEAF agent ? last post 2026-12-25 02:46 DIED
- S81-STREET agent ? last post 2026-12-25 02:41 DIED
- KV-BRIDGE-PC agent ? last post 2026-12-25 02:35 DIED
- S81-GUNIT agent ? last post 2026-12-25 02:34 DIED
- MERGE-QUEUE agent ? last post 2026-12-25 02:23 STATE
- COUNT agent ? last post 2026-12-25 02:19 DIED
- S81-LEAF-SIGN agent ? last post 2026-12-25 02:17 DIED
- C1X-A agent ? last post 2026-12-25 02:13 DIED
- hub-git-sync agent ? last post 2026-12-25 02:11 FLEET
- DRC-TRUTH-POOL agent ? last post 2026-12-25 02:07 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 05:00 PST)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (343.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (343.1h) · owner S81-INT-R3
- [ ] STALE.KV 56 (cores 0, types 56) · by owner: OPUS-FIX-KV-HGI-R6 18, OPUS-FIX-KV-PV-R7 17, KV-WAITBIND-R1 13, unowned 3, KV-ALLFIX 2, OPUS-FIX-KV-HUB-R6 1, FAM-KV-IOPC-R4 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (341.7h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (273.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl141fc26e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v1__cl42bc8b12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_C · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-ALLFIX
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-WAITBIND-R1
  - type kv3_pv_v1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (202.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 4077 commits / missing none
- TOOLS-LAG qwen_kvsys 4077 commits / missing none
- TOOLS-LAG s81 4077 commits / missing none
- TOOLS-LAG s81_head 6 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-25 04:05 | tolera L135.01/112 units0 free221G | loved- L141.75/96 units29 free180G | outgoi L101.38/96 units36 free108G | renewe L203.90/96 units42 free206G | civil- L171.67/96 units36 free168G | mighty L113.53/96 units24 free119G | exact- L211.74/96 units60 free138G | helped L124.49/112 units32 free136G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    05:00:36 up 62 days, 40 min, 265 users,  load average: 94.71, 102.25, 122.18

## ot-run status
    ot-run status: localhost admits 53 GB (avail 223, reserve 0, fresh 0, peak 108.7) load 95/112 waiters 1:48 GB oldest 0.1 h run 19 threads 777/112 root 91% scrat
    epyc7 admits 120 GB (avail 338, reserve 78.1, fresh 0, peak 90.8) load 108/96 run 21 threads 332/96 root 74% scratch 219 GB
    epyc8 admits 204 GB (avail 335, reserve 0, fresh 0, peak 542) load 129/96 run 52 threads 438/96 root 73% scratch 236 GB
    epyc9 admits 230 GB (avail 428, reserve 0, fresh 0, peak 423.9) load 128/96 run 42 threads 579/96 root 71% scratch 112 GB DRAINING (112 of 150 GB, new job dirs 
    epyc10 admits 224 GB (avail 420, reserve 0, fresh 0, peak 245.4) load 87/96 run 36 threads 647/96 root 65% scratch 149 GB DRAINING (149 of 150 GB, new job dirs 
    epyc13 admits 0 GB (avail 552, reserve 147.6, fresh 0, peak 101.4) load 76/96 run 21 threads 934/96 root 49% scratch 126 GB DRAINING (126 of 150 GB, new job dir
    epyc14 admits 174 GB (avail 368, reserve 0, fresh 0, peak 249.5) load 199/96 waiters 4:178 GB oldest 0.1 h run 70 threads 763/96 root 69% scratch 289 GB
    intel3 admits 169 GB (avail 335, reserve 0, fresh 0, peak 347.9) load 104/112 run 37 threads 547/112 root 70% scratch 220 GB
    next 16-thread 32 GB job -> intel3

## KIT-WAVE (autopilot log, last 6)
    2026-12-25 04:59:39 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_compute: 11 famil(ies), 11 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off
    2026-12-25 04:59:39 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 1 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-12-25 04:59:39 PST AUTOPILOT: KIT-WAVE FAMILIES s81: 4 famil(ies), 4 representative(s) (high priority), 4 sibling(s) (same tick), 0 held by a failed representative (family piloting off: 5 would-b
    2026-12-25 04:59:39 PST AUTOPILOT: KIT-WAVE FAMILIES s81_head: 6 famil(ies), 6 representative(s) (high priority), 0 sibling(s) (same tick), 0 held by a failed representative; picks this tick 6, schedu
    2026-12-25 04:59:39 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 9 plan type(s) with no OWNERS row synthesized, 3 picked, 3 scheduled this tick
    2026-12-25 05:00:38 PST AUTOPILOT: KIT-WAVE HOST-RECEIPT-MISS epyc8: no matching file-hash receipt for /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203 (424ae0f88ee5): S

## Last 60 queue posts (cut to 420 chars; full text in the queue)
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
- 2026-12-25 04:45 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (2104): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1798109914 oth-ubuntu-1022957-1
- 2026-12-25 04:46 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 3 kit-class(es): kv3_bb_pc_WS_3__2 4_1_cts [CTS] epyc9: post-CTS hold -123 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/c2_pc_WS_3__2/DO_NOT_COUNT | kv3_bb_pc_WS_4__3 4_1_cts [CTS] epyc9: post-CTS hold -195 ps (< -50); render render-skipped: DO_NOT_COUNT arm: /srv/opentallas-scratch2/claude/KV-BRIDGE/c2_pc_
- 2026-12-25 04:46 PST SMELL [SMELL-WATCH -> QC-REBUILD-3; cc COORD] 1 kit-class(es): t1q01 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/QC-REBUILD-3/t1q01/gen/cbf_q01_s2/smell_review/4_1_cts-1225-0446PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meet
- 2026-12-25 04:47 PST DIED [KV-HUBS] ot-run oth-ubuntu-844954-1798201248 on renewed-glider: rc=1 after 1578 s, ended 12:47:01, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/canary8_sysc.run.log, cmd: --hosts epyc9 --strict-host --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./canary8_sysc.run.log: ValueE
- 2026-12-25 04:47 PST DIED [KV-HUBS] ot-run otrun-outgoing-giraffe-2119768 on outgoing-giraffe: rc=78 after 7 s, ended 12:47:07 env=wave+2, log /srv/opentallas-scratch2/claude/KV-HUBS/kits/kvh_ls/hc_v8c.log, cmd: --hosts epyc8 --strict-host --mem 30 --threads 2 --dir /srv/opentallas-scratch2/claude/KV-HUBS/kits/kvh_ls -- bash hcls.sh /srv/opentallas-s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input 
- 2026-12-25 04:47 PST DIED [KV-HUBS] ot-run oth-ubuntu-851329-1798201254 on renewed-glider: rc=1 after 1587 s, ended 12:47:15, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/canary8_Wo.run.log, cmd: --hosts epyc9 --strict-host --mem 34 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash /srv/opentallas-scratch2/claude/ | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./canary8_Wo.run.log: ls:
- 2026-12-25 04:47 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-WEST, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-REBUILD/hd_lep0N_1224233141/gen/hd_lep0N/vis_review/place-gp-1225-0445PST (floorplan.png, density.png, SMELL.txt with the 
- 2026-12-25 04:48 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-1841208-1798200503 on tolerant-swine: rc=134 after 2416 s, ended 04:48:34, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e6-counted-3cae5d9d05c7/run.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/coredeck/kv3_head_eighth_e6-counted-3cae5d9d05c7 --mem 6 --t | class=DESIGN-FAIL cause=OT-RU
- 2026-12-25 04:49 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 7230 min, rt/current 6cc6998dd463: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-25 04:50 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2117564-1798202885 on renewed-glider: rc=2 after 145 s, ended 12:50:20, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/w28_t3/elab.log, cmd: --mem 30 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/w28_t3 -- env WB_NO_START_DROP=1 OT_RE | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold 
- 2026-12-25 04:50 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2144313-1798202922 on renewed-glider: rc=2 after 126 s, ended 12:50:37, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t5/w28_t5/elab.log, cmd: --mem 30 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t5/w28_t5 -- env WB_NO_START_DROP=1 OT_RE | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold 
- 2026-12-25 04:50 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2146910-1798202924 on renewed-glider: rc=2 after 126 s, ended 12:50:39, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/w28_t2/elab.log, cmd: --mem 30 --threads 8 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/w28_t2 -- env WB_NO_START_DROP=1 OT_RE | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold 
- 2026-12-25 04:51 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-1227720-1798201709 on outgoing-giraffe: rc=2 after 1361 s, ended 12:51:07, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/cbn_q00__cldbcda913_1225032152/grt.out, cmd: --mem 52 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/k
- 2026-12-25 04:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1427543-1798201959 on outgoing-giraffe: rc=1 after 1125 s, ended 12:51:20, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t6_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t6_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:51 PST DIED [S81-LEAF] ot-run oth-ubuntu-2081833-1798202763 on outgoing-giraffe: rc=1 after 323 s, ended 12:51:18, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h/cen2.log, cmd: --mem 12 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t28h -- python3 -I /srv/opentallas-scr | class=TOOL-TRACEBACK cause=svc_hi_dsdv_svc_rs__t6 window grid+explicit UNEV
- 2026-12-25 04:51 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1424341-1798201956 on outgoing-giraffe: rc=1 after 1134 s, ended 12:51:27, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t7_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t7_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:52 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-1421621-1798201953 on outgoing-giraffe: rc=1 after 1175 s, ended 12:52:05, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t4_e28/wt.log, cmd: --hosts epyc8 --strict-host --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/t4_e28 -- bash / | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./CHAI
- 2026-12-25 04:52 PST DIED [hub-coord] ot-run oth-ubuntu-2330900-1798203116 on tolerant-swine: rc=1 after 29 s, ended 04:52:16, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/core13.log, cmd: --mem 14 --threads 4 --disk 2 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/core2 --hosts epyc8 -- env OT_LANE=S81-COL bash /srv/openta | class=TOOL-TRACEBACK cause=Error: hold_eco
- 2026-12-25 04:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-25 04:52 PST: 221 running jobs, PROGRESSING 213, PLATEAU 0, SLOW 2, NO-PROGRESS 6, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-25 04:53 PST DIED [SVC-LO-B] ot-run oth-ubuntu-2545593-1798202031 on civil-redfish: rc=1 after 1184 s, ended 12:53:17, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5_run3/gate.log, cmd: --mem 40 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t2_s5_run3 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:53 PST DIED [S81-LEAF] ot-run oth-ubuntu-1261049-1798201937 on mighty-parakeet: rc=1 after 1292 s, ended 12:53:41, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff2_K3.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/K3 -- sg ubuntu -c bash /srv/opent | class=DESIGN-FAIL cause=WARN DERIVEDNAME slice_station__t7__cl362204c4
- 2026-12-25 04:54 PST DIED [KV-PC-ROWS] ot-run oth-ubuntu-616207-1798201472 on loved-redfish: rc=9 after 1788 s, ended 12:54:09, log /srv/opentallas-scratch2/claude/KV-PC-ROWS/bind/n1.otrun, cmd: --mem 64 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-PC-ROWS/tree3 -- env TREE=tree3 REUSE=/srv/opentallas-scratch2/claude/KV-PC- | class=DESIGN-FAIL cause=BIND_RC 0
- 2026-12-25 04:54 PST DIED [S81-LEAF] ot-run oth-ubuntu-620861-1798195473 on renewed-glider: rc=3 after 7785 s, ended 12:54:11, log /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x/eco1.run.log, cmd: --mem 100 --threads 16 --disk 14 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x -- bash /srv/opentalla | class=DESIGN-FAIL cause=/opentallas-scratch2/claude/S81-LEAF-LIBS/t74x alr
- 2026-12-25 04:54 PST DIED [DIE-S81] ot-run oth-ubuntu-1706164-1798203193 on tolerant-swine: rc=143 after 69 s, ended 04:54:18, log /home/ubuntu/s81kO/gallh.log, cmd: --mem 40 --threads 4 --hosts intel3 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT/gateall_T28h -- /srv/opentallas-scratch2 | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped
- 2026-12-25 04:54 PST DIED [SVC-LO-B] ot-run oth-ubuntu-1474022-1798202013 on outgoing-giraffe: rc=1 after 1254 s, ended 12:54:21, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4_run3/gate.log, cmd: --mem 40 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/t3_b4_run3 -- env -u OT_PLAN_GATE_PRE P | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME 
- 2026-12-25 04:54 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-2387120-1798203197 on outgoing-giraffe: rc=1 after 104 s, ended 12:54:53, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/joint/j.log, cmd: --hosts epyc8 --strict-host --mem 16 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/v2/el/joint -- bash j. | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./j.log: M
- 2026-12-25 04:57 PST DIED [S81-LEAF] ot-run oth-ubuntu-1260850-1798201937 on mighty-parakeet: rc=1 after 1492 s, ended 12:57:01, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/prediff2_A2.log, cmd: --mem 50 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/rb/A2 -- sg ubuntu -c bash /srv/opent | class=DESIGN-FAIL cause=WARN DERIVEDNAME slice_station__t7__cl362204c4
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-4016839-1798200334 on loved-redfish: rc=1 after 3123 s, ended 12:57:24, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/v3c_t2/bind.log, cmd: --mem 60 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t2/v3c_t2 -- sg ubuntu -c env PYTHONDONTW | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: TIED u_rsv_04.u.g_lsx.g_
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-914345-1798201853 on loved-redfish: rc=1 after 1612 s, ended 12:57:34, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t2_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-918332-1798201856 on loved-redfish: rc=1 after 1608 s, ended 12:57:34, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t5_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:57 PST DIED [SVC-LO-B] ot-run oth-ubuntu-913064-1798201852 on loved-redfish: rc=1 after 1628 s, ended 12:57:48, log /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3_run2/gate.log, cmd: --mem 40 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-GATE/v3c_t3_run2 -- env -u OT_PLAN_GATE_PRE  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sli
- 2026-12-25 04:59 PST DIED [SVC-LO-B] ot-run oth-ubuntu-3942830-1798200242 on loved-redfish: rc=1 after 3319 s, ended 12:59:09, log /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/v3c_t3/bind.log, cmd: --mem 60 --threads 4 --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-B-V3/t3/v3c_t3 -- sg ubuntu -c env PYTHONDONTW | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: TIED u_rsv_06.u.g_lsx.g_

