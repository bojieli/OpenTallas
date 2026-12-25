# COORD snapshot 2026-12-25 00:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 872ea253745a

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 0 live

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-25 00:00 PST)
count_hourly (row 2026-12-24 23:05): signed any plan 655 | current plan 502 | deferred re-sign 21 (kv 3, qc 12, s81 6) | retired-plan 132 (head 1, kv 23, qc 77, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 62 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (338.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.1h) · owner S81-INT-R3
- [ ] STALE.KV 56 (cores 1, types 55) · by owner: OPUS-FIX-KV-PV-R7 18, KV-WAITBIND-R1 15, OPUS-FIX-KV-HGI-R6 14, unowned 3, OPUS-FIX-KV-HUB-R6 2, KV-AREA 1, KIT-WAVE-1 1, KV-ALLFIX 1, FAM-KV-HUBC-SYSC-R2 1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (338.1h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (268.9h) · owner FAM-KV-HUBC-SYSC-R2
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cl2862d491 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v2__cle0015330 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v3 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v6 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hgi_v7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Eo · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-WAITBIND-R1
  - type kv3_pv · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KIT-WAVE-1
  - type kv3_pv_v12e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v1e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v2ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v3ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4n · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v4ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v5ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v6ne · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pv_v8e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner OPUS-FIX-KV-PV-R7
  - type kv3_pve · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.9h) · owner KV-ALLFIX
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3888 commits / missing none
- TOOLS-LAG qwen_kvsys 3888 commits / missing none
- TOOLS-LAG s81 3888 commits / missing none
- TOOLS-LAG s81_head 22 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 23:05 | tolera L41.32/112 units0 free199G | loved- L113.09/96 units26 free186G | outgoi L122.05/96 units33 free183G | renewe L139.96/96 units32 free109G | civil- L98.25/96 units26 free136G | mighty L65.08/96 units22 free115G | exact- L85.37/96 units24 free250G | helped L62.45/112 units17 free156G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  404G   41G  91% /
    00:00:37 up 61 days, 19:40, 266 users,  load average: 235.16, 194.92, 147.58

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 94 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, O
    epyc7 REFUSED (scratch disk /srv/opentallas-scratch has 43 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc8 admits 270 GB (avail 401, reserve 0, fresh 0, peak 338) load 181/96 run 34 threads 364/96 root 72% scratch 80 GB DRAINING (80 of 90 GB, new job dirs refus
    epyc9 admits 96 GB (avail 223, reserve 0, fresh 0, peak 368.4) load 198/96 run 40 threads 382/96 root 67% scratch 144 GB DRAINING (144 of 150 GB, new job dirs r
    epyc10 admits 193 GB (avail 371, reserve 0, fresh 0, peak 143.7) load 148/96 run 26 threads 262/96 root 64% scratch 106 GB DRAINING (106 of 150 GB, new job dirs
    epyc13 admits 175 GB (avail 392, reserve 48.9, fresh 0, peak 120.1) load 193/96 run 26 threads 862/96 root 60% scratch 68 GB DRAINING (68 of 150 GB, new job dir
    epyc14 admits 174 GB (avail 342, reserve 0, fresh 0, peak 331.7) load 143/96 waiters 10:543 GB oldest 0.2 h run 37 threads 374/96 root 66% scratch 111 GB
    intel3 admits 311 GB (avail 509, reserve 0, fresh 0, peak 767.8) load 143/112 run 36 threads 1006/112 root 70% scratch 90 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 30 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__clac068e56: 23:51 --disk 40 GB; no refusal on the ot-r

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 23:59:22 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 23:59:28 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 23:59:46 PST AUTOPILOT: KIT-WAVE auto-rejudge c166dae3eb60: reclassified 1, geom re-judged 0, released 0
    2026-12-25 00:00:20 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-25 00:00:20 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank
    2026-12-25 00:00:23 PST AUTOPILOT: KIT-WAVE RT-RECAPTURE tools tools:fe8c53a88ea0 -> tools:df2c55fb4abf (rt 2d7f359551e3): 0 unstarted row(s) re-captured this tick; 0 started row(s) kept; 0 pinned A/B

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 23:16 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-905289-1798182880 on civil-redfish: rc=127 after 86 s, ended 07:16:00, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t27/ck_gate.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t27 --mem 20 --threads 2 -- docker run --rm --network n | class=SETUP cause=OT-RUN-EVIDENCE ./ck_gate.log: /o/in.sh: line 6: o
- 2026-12-24 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-24 23:18 PST DIED [DIE-KV] ot-run oth-ubuntu-581104-1798182414 on tolerant-swine: rc=1 after 688 s, ended 23:18:18, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit_A.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit_B/kit.log: KIT_PREFLIGHT: 309 failures (no
- 2026-12-24 23:18 PST DIED [DIE-KV] ot-run oth-ubuntu-584114-1798182417 on tolerant-swine: rc=1 after 686 s, ended 23:18:19, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit_B.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit_B/kit.log: KIT_PREFLIGHT: 309 failures (no
- 2026-12-24 23:21 PST DIED [TOOLFIX] ot-run oth-ubuntu-1143652-1798183278 on mighty-parakeet: rc=1 after 7 s, ended 07:21:21, log /srv/opentallas-scratch2/claude/TOOLFIX-O/rn/prof.out, cmd: --hosts epyc13 --mem 12 --threads 1 --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/rn -- python3 -B rnprof.py /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'schema'
- 2026-12-24 23:21 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1891): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 23:21 PST DIED [C1X-A] ot-run oth-ubuntu-1106998-1798183228 on mighty-parakeet: rc=1 after 94 s, ended 07:21:57, log /srv/opentallas-scratch2/claude/C1X-A/t8g/swap.log, cmd: --hosts epyc13 --mem 40 --threads 2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g -- docker run --rm --network none --memory 40g --user 10 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./swap.log: IndexError: list index out of range
- 2026-12-24 23:23 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc14: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc8: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc9: rt/current ef2701189444 != hub 3dc59d4f4e84 ; intel3: rt/current ef2701189444 != hub 3dc59d4f4e84
- 2026-12-24 23:24 PST DIED [DIE-KV] ot-run oth-ubuntu-2479169-1798183435 on tolerant-swine: rc=1 after 23 s, ended 23:24:14, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/z4a.ot, cmd: --mem 24 --threads 2 --disk 3 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/dn_1224 -- bash /srv/o | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./z4/z4a.log: AssertionError: (43, [3816.736, 113.7
- 2026-12-24 23:27 PST DIED [DIE-HEAD] ot-run oth-ubuntu-2751553-1798183630 on loved-redfish: rc=1 after 17 s, ended 07:27:22, log /srv/opentallas-scratch2/claude/DIE-HEAD/qc3cell/fix1.log, cmd: --mem 16 --threads 2 --hosts epyc7 -- env FIX=1 OT_DIE_PG_MODEL=stack13 OT_CLOCK_BAY_MAX_MOVE_UM=600 OT_CLOCK_BAY_REACH_UM=600 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=TypeError: '<' not supported between instances of 'tupl
- 2026-12-24 23:28 PST DIED [private] ot-run otrun-outgoing-giraffe-2880321 on outgoing-giraffe: rc=78 after 5 s, ended 07:28:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_gate.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr
- 2026-12-24 23:29 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1749053-1798181722 on outgoing-giraffe: rc=1 after 2036 s, ended 07:29:14, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl27/swap/so.log, cmd: --mem 45 --threads 8 --disk 12 --hosts epyc8 --strict-host --max-wait 14400 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl27/swap -- en | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | eviden
- 2026-12-24 23:29 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1366399 on mighty-parakeet: rc=78 after 6 s, ended 07:29:52 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594913 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t4_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t4 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594924 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t6_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t6 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594956 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t7_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t7 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): qcrb_gate out [SILENT] epyc9: log silent 4.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 23:31 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1402976 on mighty-parakeet: rc=78 after 5 s, ended 07:30:58 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:31 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7s2/cl141/gen/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1224-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-24 23:31 PST DIED [SVC-LO-T3] ot-run oth-ubuntu-3003093-1798183893 on outgoing-giraffe: rc=1 after 11 s, ended 07:31:39, log /srv/opentallas-scratch2/claude/SVC-LO-T3/stamp_b3.log, cmd: --mem 30 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T3 -- env PYTHONDONTWRITEBYTECODE=1 RT=dd9cb3f | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./stamp_b3.log: ModuleNotFoundError: N
- 2026-12-24 23:32 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1445761 on mighty-parakeet: rc=78 after 7 s, ended 07:32:05 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1238265-1798183284 on tolerant-swine: rc=1 after 683 s, ended 23:32:43, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit2_A.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc10: f
- 2026-12-24 23:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1240784-1798183287 on tolerant-swine: rc=1 after 681 s, ended 23:32:44, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit2_B.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc10: f
- 2026-12-24 23:32 PST DIED [private] ot-run oth-ubuntu-2703795-1798173082 on outgoing-giraffe: rc=2 after 10901 s, ended 07:32:51, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/b_r4_q01.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/tree -- env OT_REPO_ROOT= | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refus
- 2026-12-24 23:33 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1476000 on mighty-parakeet: rc=78 after 6 s, ended 07:33:11 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:33 PST DIED [hub-coord] ot-run oth-ubuntu-1748123-1798182427 on tolerant-swine: rc=8 after 1593 s, ended 23:33:27, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pvea45abf3.log, cmd: --mem 40 --threads 2 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pvea45abf3 --hosts epyc7 -- env PADSEL= | class=TOOL-TRACEBA
- 2026-12-24 23:34 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1506456 on mighty-parakeet: rc=78 after 7 s, ended 07:34:19 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 23:35 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1533942 on mighty-parakeet: rc=78 after 9 s, ended 07:35:28 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:36 PST DIED [hub-coord] ot-run oth-ubuntu-1812468-1798182514 on tolerant-swine: rc=8 after 1673 s, ended 23:36:13, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pv6398a5b7.log, cmd: --mem 16 --threads 2 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv6398a5b7 --hosts epyc7 -- env PADSEL= | class=TOOL-TRACEBA
- 2026-12-24 23:36 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1574151 on mighty-parakeet: rc=78 after 10 s, ended 07:36:38 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scra
- 2026-12-24 23:37 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2804617-1798184189 on renewed-glider: rc=2 after 46 s, ended 07:37:10, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/keep1.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9 -- bash hgibind.sh keep1 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./keep1.run.log: bind: TREE-PRECHECK FAIL I
- 2026-12-24 23:37 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1599870 on mighty-parakeet: rc=78 after 9 s, ended 07:37:47 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:38 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 23:38 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1625854 on mighty-parakeet: rc=78 after 7 s, ended 07:38:54 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:39 PST DIED [S81-SLICE] ot-run otrun-loved-redfish-3375624 on loved-redfish: rc=78 after 7 s, ended 07:39:35, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f/lo.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f --mem 84 --threads  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETU
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332658 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v1.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v1
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332660 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v3.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v3
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332659 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v2.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v2
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332661 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_base.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /kit/run/r
- 2026-12-24 23:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:42Z: MemAvailable 405 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 23:46 PST DIED [hub-coord] ot-run oth-ubuntu-3622003-1798184803 on tolerant-swine: rc=3 after 25 s, ended 23:46:54, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r1__t1__cl49d7a23e__pv70f04488.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cla
- 2026-12-24 23:46 PST DIED [private] ot-run oth-ubuntu-3266019-1798184327 on outgoing-giraffe: rc=1 after 510 s, ended 07:46:56, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/quick2/gate.log, cmd: --mem 48 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/quick2 -- env OT_REPO_ROOT=/srv/opentallas-scratch2/cla | class=DESIGN-FAIL cause=WARN DERIVEDNAME slw_hc0__cl4f54b7a3__pvd
- 2026-12-24 23:47 PST DIED [C1X-B] ot-run oth-ubuntu-3108901-1798184075 on outgoing-giraffe: rc=1 after 794 s, ended 07:47:43, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9b.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./stamp_c1xb9b/sidecar.log: V
- 2026-12-24 23:48 PST DIED [IQ-LEPW-KV512] ot-run oth-ubuntu-3617028-1798184894 on outgoing-giraffe: rc=2 after 16 s, ended 07:48:18, log /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/bind_iq2/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/IQ-LEPW-KV512/bind_iq2 -- sg ubuntu -c env PYTHONDONT | class=SETUP cause=OT-RUN-EVIDENCE ./bind.log: usage: bind.py [-h] | 
- 2026-12-24 23:49 PST DIED [hub-coord] ot-run oth-ubuntu-3629193-1798184828 on tolerant-swine: rc=3 after 147 s, ended 23:49:22, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r2__t1__clb8d86cd5__pv8d57997d.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cl
- 2026-12-24 23:49 PST DIED [hub-coord] ot-run oth-ubuntu-3682702-1798184976 on tolerant-swine: rc=3 after 20 s, ended 23:49:42, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/restore_col_h9_r2__t1__clce45cab5__pv2833ee2b.log, cmd: --mem 8 --threads 2 --disk 100 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE --hosts epyc14 -- env OT_LANE=S81-COL python3 -I /srv/open | cla
- 2026-12-24 23:49 PST DIED [private] ot-run oth-ubuntu-3561881-1798184802 on outgoing-giraffe: rc=2 after 200 s, ended 07:49:55, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/sub_f1316359.out, cmd: --hosts outgoing-giraffe --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/md/cbx_q10__cl94a12200_h/j_f1316359 --mem 72  | class=NO-PATTERN cause=ot-run: io pressure fu
- 2026-12-24 23:51 PST DIED [C1X-B] ot-run oth-ubuntu-3725115-1798185054 on outgoing-giraffe: rc=1 after 31 s, ended 07:51:20, log /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b/stamp_c1xb9c.out, cmd: --mem 30 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/S81-DSDV-LIVE/t9b -- bash /srv/opentallas-scratch2/cl | class=TOOL-TRACEBACK cause=json.decoder.JSONDecodeError: Expecting value:
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-3223848-1798185068 on renewed-glider: rc=1 after 9 s, ended 07:51:12, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 8 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind/pairregen_try -- env PYTHONDONTWRITEBYTE | class=VERDICT-FAIL cause={"verdict": "FAIL", "why": "Refuse: compiler root /sr
- 2026-12-24 23:51 PST DIED [KV-HUBS] ot-run oth-ubuntu-2333678-1798183113 on renewed-glider: rc=1 after 1966 s, ended 07:51:13, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_s1h.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash sbind3.sh /srv/opentallas-scratc | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./sysc_s1h.run.log: bind: plan_gate_p
- 2026-12-24 23:52 PST ALARM [S81-DEAD-TRIAGE -> COORD] epyc14 scratch2 free 142 GB < 145. Writers: dpkit-dsdv_slice_lepe_mu_LP__t2-3500810  MB-upper;
- 2026-12-24 23:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-24 23:52 PST: 232 running jobs, PROGRESSING 224, PLATEAU 0, SLOW 3, NO-PROGRESS 5, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) PAUSES NO-PROGRESS jobs (fairshare hold of the exact unit; not a stop or kill), except that a standalone LEC container (no ot-heavy scope) is still docker-stopped, per-h
- 2026-12-24 23:53 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc10: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc14: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc8: rt/current 2d7f359551e3 != hub 83b7e6034749 ; epyc9: rt/current 2d7f359551e3 != hub 83b7e6034749 ; intel3: rt/current 2d7f359551e3 != hub 83b7e6034749. Any live fix must l
- 2026-12-24 23:53 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749
- 2026-12-24 23:55 PST DIED [PVSO] ot-run oth-ubuntu-3858017-1798185260 on outgoing-giraffe: rc=1 after 48 s, ended 07:55:01, log /srv/opentallas-scratch2/claude/PVSO/t2_rs/den/cuts.log, cmd: --mem 24 --threads 2 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/PVSO/t2_rs/den -- docker run --rm --network none --me | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./cuts.log: AttributeError: module 'odb' h
- 2026-12-24 23:55 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1933): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 23:59 PST RESULT [AUTO-CLOSE stage2_queue, mighty-parakeet] dp_phy_bridge__eng: PASS: extracted TT setup 148.36 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 151.06, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -160.4, "internal_hold_ends": 1770, "port_hold_ends_parent": 1204, "passed": false} | final {"tt_wns_ps": 148.36, "setup_ends_below_gat
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1976950 on tolerant-swine: rc=78 after 4 s, ended 23:59:41, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t68.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental
- 2026-12-24 23:59 PST DIED [S81-LEAF] ot-run otrun-tolerant-swine-1984062 on tolerant-swine: rc=78 after 4 s, ended 23:59:48, log /srv/opentallas-scratch2/claude/S81-LEAF-PATHS/t13.log, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-PATHS --mem 24 --threads 4 -- bash /srv/opentallas-scratch2/clau | class=RAIL-KILL cause=NOT-RUN no host qualifies (localhost: scratch disk /srv/opental

