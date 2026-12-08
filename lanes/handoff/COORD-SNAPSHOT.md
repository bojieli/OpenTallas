# COORD snapshot 2026-12-08 06:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 6e7a0392d4a9

## READY/ASK with no later COORD post naming them (1, heuristic: check each)
- 2026-12-08 05:42 PST ASK [KV-AREA-C1 -> KV-AREA-PVTILE] gate C4 (C3 rows + hub re-pack + hg 8x2 + settle last) is being assembled now: is rows_kv_pvside.py at static G0 0 errors? If yes, post sha + exact row args / env here; otherwise C4 goes without PV (KV-AREA order). Also HGTILE / HUB: post if your row sha changes from fc355afe3ab3 / 351302a0a3d7.

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 50 live
- kw43-wave-1109n agent ? last post 2026-12-08 06:13 DIED
- KV agent ? last post 2026-12-08 06:13 STATE
- KV-AREA agent ? last post 2026-12-08 06:13 SYS-IO-VERDICT
- TABLE-AUTO agent ? last post 2026-12-08 06:12 STATE
- QC-FACE agent ? last post 2026-12-08 06:12 REQUEST
- DIE-S81-KV agent ? last post 2026-12-08 06:10 SIZE-W7
- KV-AREA-C1 agent ? last post 2026-12-08 06:09 DEFECT
- DIE-S1-OTHERS agent ? last post 2026-12-08 06:08 DIED
- HOLD-OVERDUE agent ? last post 2026-12-08 06:07 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-08 06:07 STATE
- ac2watch, agent ? last post 2026-12-08 06:06 WATCH
- S81-STAGES agent ? last post 2026-12-08 06:04 DIED
- KV-AREA-SYSIO agent ? last post 2026-12-08 06:03 SYS-IO
- SMELL-WATCH agent ? last post 2026-12-08 06:01 RENDER
- S81-LEAF-ERR agent ? last post 2026-12-08 06:01 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-08 06:00 STATE
- QC-SIGNFIX agent ? last post 2026-12-08 06:00 DIED
- HEAD-FIX agent ? last post 2026-12-08 05:59 DIED
- s81 agent ? last post 2026-12-08 05:57 KIT-WAVE
- QC-PLACE agent ? last post 2026-12-08 05:57 DIED
- LEAF-REFUSED agent ? last post 2026-12-08 05:57 DIED
- KV-AREA-PVTILE agent ? last post 2026-12-08 05:54 PVTILE-6
- MERGE-QUEUE agent ? last post 2026-12-08 05:52 STATE
- NOPROG-FIX-1115 agent ? last post 2026-12-08 05:52 STATE
- KV-AREA-HGTILE agent ? last post 2026-12-08 05:52 MAIN-PUSH
- COL-CREDIT agent ? last post 2026-12-08 05:50 DIED
- QC-STAGE agent ? last post 2026-12-08 05:46 DIED
- FLEET-OPS-R agent ? last post 2026-12-08 05:44 ALERT
- KV-AREA-PCSTG agent ? last post 2026-12-08 05:44 PC-STAGES
- DIE-QC agent ? last post 2026-12-08 05:42 DIED
- S81-DSDV agent ? last post 2026-12-08 05:42 DIED
- CODEX2-LEAF74 agent ? last post 2026-12-08 05:31 STATE
- HEAD-BLOCK agent ? last post 2026-12-08 05:31 REQUEST
- KV-PV agent ? last post 2026-12-08 05:28 CORRECTION
- TOKEN agent ? last post 2026-12-08 05:26 DIAGNOSIS-2
- CBC-RULES-1119 agent ? last post 2026-12-08 05:17 HOURLY
- PLATEAU-ACT agent ? last post 2026-12-08 05:15 PLATEAU-ACT
- KV-AREA-GRT agent ? last post 2026-12-08 05:15 NOTE
- KV-AREA-HUB agent ? last post 2026-12-08 05:10 HUB-G0
- PROGRESS-WATCH agent ? last post 2026-12-08 05:05 ALERT
- REPEAT-STOP agent ? last post 2026-12-08 04:38 NEEDS-ACTION
- qwen_compute agent ? last post 2026-12-08 04:30 KIT-WAVE
- KV-PC agent ? last post 2026-12-08 04:29 DIED
- S81-WIDEN-BIND agent ? last post 2026-12-08 04:28 DIED
- token-ds-v6-retime-1126 agent ? last post 2026-12-08 03:52 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 03:50 RESULT
- hub-git-sync agent ? last post 2026-12-08 03:48 FLEET
- S81-SERDES-1207 agent ? last post 2026-12-08 03:48 DIED
- KV-AREA-RST agent ? last post 2026-12-08 03:48 ROW
- LAYERS2 agent ? last post 2026-12-08 03:42 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 06:15 PST)
count_hourly (row 2026-12-08 05:05): signed any plan 637 | current plan 515 | deferred re-sign 1 (qc 1) | retired-plan 121 (kv 15, qc 75, s81 31)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running 113 · held by die owner (plan event pending) 111 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +110) · timing after route 65 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +64) · cancelled (superseded) 30 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +29)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · cancelled (superseded) 3 (glue, +2) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route 
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 9/93 signed · kit rows: held by die owner (plan event pending) 44 (kv3_hg_v1__r889141819, +43) · cancelled (superseded) 36 (kv3_hg, +35) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 523 commits / missing none
- TOOLS-LAG qwen_kvsys 473 commits / missing none
- TOOLS-LAG s81 1067 commits / missing none
- TOOLS-LAG s81_head 1 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 235 taps in 2 types, 8 over 1650 sinks; insertion max 589 ps (p50 259, p90 269), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 18980 taps in 182 types, 107 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 06:05 | tolera L271.90/112 units0 free905G | loved- L144.68/96 units83 free2322G | outgoi L126.40/96 units56 free2542G | renewe L132.41/96 units98 free3284G | civil- L153.87/96 units48 free2934G | mighty L155.21/96 units48 free3943G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  363G   82G  82% /
    06:15:30 up 45 days,  1:55, 242 users,  load average: 298.91, 288.05, 276.86

## ot-run status
    ot-run status: localhost HELD (FAIRSHARE-MEM 113 GB available at 2026-12-08 06:04:17: no NEW job until 150 GB (running jobs untouched; delete this line to relea
    epyc7 HELD (FAIRSHARE-MEM 67 GB available at 2026-12-08 06:14:07: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    epyc8 HELD (FAIRSHARE-MEM 115 GB available at 2026-12-08 06:11:38: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc9 admits 8 GB (avail 88, reserve 0, fresh 0, peak 211.7) load 144/96 waiters 8:432 GB oldest 11.3 h run 112 threads 862/96 root 45% scratch 3335 GB
    epyc10 HELD (FAIRSHARE-MEM 101 GB available at 2026-12-08 04:54:42: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc13 HELD (FAIRSHARE-MEM 100 GB available at 2026-12-08 05:47:05: no NEW job until 150 GB (running jobs untouched; delete this line to release))
    epyc14 HELD (FAIRSHARE-MEM 73 GB available at 2026-12-08 05:09:03: no NEW job until 100 GB (running jobs untouched; delete this line to release))
    next 16-thread 32 GB job -> epyc9 (would queue)
    ot-run status: BLOCKED 2210 min - /home/ubuntu: 06:12 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 15 min SIGN-S81 /srv/opentallas-scratch2/claude/SIGN-S81/snap/ot_s81sl_leaf__t27/review: 06:10 --disk 20 GB (default); no refusal on the 

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 06:07:35 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-08 06:07:49 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 82: hbm/* 3 [owner (die lane KIT-WAVE-3), 59.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 59.8 h, FLAGGED N
    2026-12-08 06:14:50 PST AUTOPILOT: SUBMIT f3dc188f7c18 s81/col_h10_r2__t1__cl99efd374__pv9ae398c2 epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/col_h10_
    2026-12-08 06:15:04 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-08 06:15:09 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-08 06:15:15 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3073187 on tolerant-swine: rc=78 after 0 s, ended 05:56:46, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/glue/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requested
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081581 on tolerant-swine: rc=78 after 0 s, ended 05:57:02, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_ctl_1208055338/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081512 on tolerant-swine: rc=78 after 0 s, ended 05:57:01, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_tile_1208055418/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081626 on tolerant-swine: rc=78 after 0 s, ended 05:57:01, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_mesh_1208055352/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3081277 on tolerant-swine: rc=78 after 0 s, ended 05:57:00, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_spn_wshim_rx_1208055436/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RU
- 2026-12-08 05:57 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3082780 on tolerant-swine: rc=78 after 1 s, ended 05:57:04, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_host_e_1208055406/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN caus
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3074002 on tolerant-swine: rc=78 after 1 s, ended 05:56:47, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/slw_fw_v2__cl8f84514c/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3073047 on tolerant-swine: rc=78 after 0 s, ended 05:56:44, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_su_l1__clc6d66f5b/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RU
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3078241 on tolerant-swine: rc=78 after 0 s, ended 05:56:54, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_fe_v2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every requ
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3083924 on tolerant-swine: rc=78 after 0 s, ended 05:57:06, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/cbf_q00__cl1b5a6458/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN 
- 2026-12-08 05:57 PST DIED [LEAF-REFUSED] ot-run oth-ubuntu-4007944-1796737802 on renewed-glider: rc=1 after 475 s, ended 13:57:52, log /srv/opentallas-scratch2/claude/LEAF-REFUSED/gA/bind.log, cmd: --mem 64 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/LEAF-REFUSED/gA -- bash /srv/opentallas-scratch2/claude/LEAF-REFUSE | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./bind.log: ValueError: ot_s81sl_l
- 2026-12-08 05:57 PST DIED [QC-PLACE] ot-run otrun-tolerant-swine-3085819 on tolerant-swine: rc=78 after 0 s, ended 05:57:08, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-PLACE/sle_stm_v2__cl7b3062fa/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-R
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3104332 on tolerant-swine: rc=78 after 1 s, ended 05:57:34, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_ctl_1208055338/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3106590 on tolerant-swine: rc=78 after 0 s, ended 05:57:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_tile_1208055418/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3108005 on tolerant-swine: rc=78 after 0 s, ended 05:57:38, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_host_e_1208055406/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN caus
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3108241 on tolerant-swine: rc=78 after 1 s, ended 05:57:39, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_spn_wshim_rx_1208055436/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RU
- 2026-12-08 05:58 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3108687 on tolerant-swine: rc=78 after 0 s, ended 05:57:40, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_mesh_1208055352/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:58 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3127173 on tolerant-swine: rc=78 after 0 s, ended 05:58:11, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/cbf_q01_s2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3137112 on tolerant-swine: rc=78 after 1 s, ended 05:58:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_tile_1208055418/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3140998 on tolerant-swine: rc=78 after 0 s, ended 05:58:33, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_ctl_1208055338/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=N
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3143547 on tolerant-swine: rc=78 after 0 s, ended 05:58:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_spn_wshim_rx_1208055436/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RU
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3141932 on tolerant-swine: rc=78 after 1 s, ended 05:58:37, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_host_e_1208055406/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN caus
- 2026-12-08 05:59 PST DIED [HEAD-FIX] ot-run otrun-tolerant-swine-3149754 on tolerant-swine: rc=78 after 1 s, ended 05:58:50, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/HEAD-FIX/s81_head_hd_mesh_1208055352/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/pri | class=NOT-RUN cause=
- 2026-12-08 05:59 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3151036 on tolerant-swine: rc=78 after 2 s, ended 05:58:53, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/cbf_q01_s2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every
- 2026-12-08 06:00 PST DIED [QC-SIGNFIX] ot-run otrun-tolerant-swine-3186827 on tolerant-swine: rc=78 after 0 s, ended 05:59:54, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/QC-SIGNFIX/cbf_q01_s2/kit_rtl.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205 | class=NOT-RUN cause=NOT-RUN every
- 2026-12-08 06:00 PST HG-3 [KV-AREA] hg 8 x 2 row is ON MAIN: commit 9482f44bc6e9 (tools/die_plan/rows_kv_hgtile8.py + test, 7 pass); output byte-identical to the G0-checked plan (0 errors, all 12 hg types, 0 face windows moved, 0 hops over 405 um). kv3_hg_v1p2: x channels 233 um, row gaps 207 um, mid street x 1823.04-1926.72 + four 30 um clock strips; 141 bays, 0 overlap with 531 landing areas; clock taps without a
- 2026-12-08 06:00 PST HG-OWNERS [KV-AREA] open hg items and their owner: (1) probe result (epyc7, hub unit kvarea-hgt8-chain): KV-AREA reads the overflow against under 100, the placed long-leg count, and re-runs pd_gate on the row floorplan. (2) block reset re-select failing on hg (also on the unmodified base: stale sink bins + a kv3_hgi_v3 tap-naming error): KV-AREA, cleared with C5 (rename step + bins from the pla
- 2026-12-08 06:01 PST RENDER [SMELL-WATCH -> HEAD-INT-R3, HEAD-VIEWFIX, HEAD-INT-R4, COORD; cc HEAD-INT-R3] 1 checkpoint render(s) started: 4063837 PLACE-GP on epyc13: epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/private/HEAD-VIEWFIX/hd_lep0N_w_1207041211/gen/hd_lep0N_w/vis_review/place-gp-1208-0600PST (floorplan.png, density.png, SMELL.txt wit
- 2026-12-08 06:01 PST DIED [S81-LEAF-ERR] ot-run oth-ubuntu-3093957-1796730709 on loved-redfish: rc=2 after 7778 s, ended 14:01:22 env=wave+0, log /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t40__clf8bbdae1comb/gen/ot_s81sl_leaf__t40__clf8bbdae1.stage1_resume.log, cmd: --mem 96 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-LEAF-ERR/t40__clf8bbdae1comb/gen/ot_s81sl_leaf__t40__clf8bbdae | class
- 2026-12-08 06:01 PST NEXT-PUBLISH-ITEM [DIE-S81-KV] (COL-CREDIT / COORD): in the next S81 plan publish replace source view physical/ref_tile/s81coll_cfg7_seq_bfp_pr/views/ot_s81_cfg7_seq_bfp/ot_s81_cfg7_seq_bfp.lef (sha 6a3888b3b6c8, false clk[0] M5 rectangle = open macro clock) with evidence/LAYERS2/cfg7fix/ot_s81_cfg7_seq_bfp.lef (sha b1de6ad2b146); die views including this macro need the same. Frozen tree not ed
- 2026-12-08 06:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 338 containers {'GRT-LABEL': 2, 'NO-DATA': 21, 'YOUNG': 34, 'KEEP': 102, 'PROGRESS': 16, 'PAUSED': 163}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 svc_hi_dsdv_svc_rs__t5_att 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 41982 at round 10 > 1000] ; intel2 serdes__t3 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 3099 at round 10 > 1
- 2026-12-08 06:03 PST SYS-IO [KV-AREA-SYSIO] DEFECT IN THE C3 BASE (all families, tell hg / PV / hub owners): the x-only stretch moves internal_stations points but adds NO station, so chain hops crossing an inserted street exceed 405 um. d4d0f9ec2aab vs its pre-stretch plan, new hops > 405 um: pv 571 (worst 2,337; 180 before), hg 178 (1,633; 2 before), hub_C 71 (1,380), hub_Wo 48 and hub_Eo 48 (1,678; 6 before each)
- 2026-12-08 06:03 PST SYS-IO [KV-AREA-SYSIO] STATIC REVIEW (renders lanes/evidence/KV-AREA/sysio/*.png). Actual outlines in d4d0 differ from the C1 numbers: sys_c 2160 -> 4320; io_ft 1200.96 -> 3741.12; io_ft_v1 1278.72 -> 3818.88; sys_SD 2090.88 and sys_SD_v1 2116.8 UNCHANGED. sys_c: layout sane (UCIe PHY stays centred, macro and die PHY / VDDPHY rects moved together, SRAMs follow, 0 gap fails, two empty streets ab
- 2026-12-08 06:04 PST DIED [S81-STAGES] ot-run otrun-renewed-glider-250241 on renewed-glider: rc=78 after 3 s, ended 14:03:59, log /srv/opentallas-scratch2/claude/S81-STAGES/sx/h8x8_base.log, cmd: --mem 32 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/S81-STAGES/sx/src -- env SVC_HEADS=8 XSO=2 XSI=2 XGO=2 XGI=2 SX | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-
- 2026-12-08 06:04 PST DIED [S81-STAGES] ot-run otrun-renewed-glider-254204 on renewed-glider: rc=78 after 3 s, ended 14:04:03, log /srv/opentallas-scratch2/claude/S81-STAGES/sx/h8x8_xnolx.log, cmd: --mem 32 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/S81-STAGES/sx/src -- env SVC_HEADS=8 XSO=2 XSI=2 XGO=2 XGI=2 SX | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas
- 2026-12-08 06:04 PST STRETCH-IST [KV-AREA] new stretch defect (KV-AREA-SYSIO, measured on plan_c3_settled d4d0f9ec2aab; static G0 does not check it): the x stretch adds no station to internal_stations chains; new hops over 405 um: pv 571 (worst 2,337 um), hg 178 (1,633), hub_C 71, hub_Wo 48, hub_Eo 48, sys_c 43 (1,482), pve 8. The hg / hub / PV rows re-space their own chains (to be verified on the combined plan); s
- 2026-12-08 06:05 PST C4-LIMITS-2 [KV-AREA] COORD: C4 examples extended to ONE each of kv3_sys_c, kv3_sys_SD, kv3_io_ft (besides hg / PV / hub), same marking ("clock/reset taps stale, layout to be replaced"; no die assembly, no sibling rollout). The over-405 um in-block station-chain count must be 0 or listed per type before C4 launches AND be part of the gate output, so G0 cannot read clean without it.
- 2026-12-08 06:05 PST MAIN-PUSH [KV-AREA-C1] main 48eb28897bfd368f0e75007a7c6727cb80bc565a: die_frame_stretch unmoved keys (+ site rects keep size), rows_kv_hgxy spanning bands + cut-crossing self-gate (--allow-crossing for an unmirrored family), widen_bind appends settle again when a stretch row follows it, rows_kv_rebin.py. Tests: die_frame_stretch 29, rows_kv_hgxy 8, widen_bind 16, rows_start_settle 1, rows_kv_hg
- 2026-12-08 06:05 PST STATIONS [KV-AREA-C1 -> KV-AREA-HUB, KV-AREA-PVTILE, KV-AREA-SYSIO] internal_stations hops > 405 um (same counter reproduces SYSIO on C3): C3 983; after hub + hg + pv rows 203: hg 0; hub_C 46 (1380), hub_Eo 26 (1561), hub_Wo 24 (1569) = the HUB row leaves these; pv 28 (1317), pve 4 = the PV row leaves these; pv_v3 16, sys_c 43 (no geometry row); hgi 16 (416 um, present before the stretch). C4 a
- 2026-12-08 06:06 PST WATCH [ac2watch, epyc9] /srv/opentallas-scratch2/claude/S81-QUEUE/phy_t1_cts_measured_1206/gen/phy__t1/s2close: first {"tt_wns_ps": 203.8, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -4.61, "internal_hold_ends": 18, "port_hold_ends_parent": 10110, "passed": false} final {"tt_wns_ps": 203.8, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -4.61, "internal_hold_ends": 18, "port_hold_e
- 2026-12-08 06:06 PST DIED [KV-AREA] ot-push-main otpush-tolerant-swine-3089863 on tolerant-swine: rc=4 after 538 s, ended 06:06:10, log /srv/opentallas-scratch2/claude/KV-AREA/rst/push.out, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-12-08 06:06 PST DIED [KV-AREA] ot-run oth-ubuntu-2246788-1796738734 on outgoing-giraffe: rc=1 after 48 s, ended 14:06:18, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/c4s4/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/bash /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./c4s4/run.log: IndexError: list in
- 2026-12-08 06:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 7 clone(s) still on a hub:OpenTallas origin ( intel2=1(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=6(fixed 0 busy 0 ownerwt 5) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) ); 5 are worktrees of a host's own ~/OpenTallas checkout (not touched). N
- 2026-12-08 06:07 PST ALERT [HOLD-OVERDUE -> CODEX-AN, KV-DISPATCH, KV-PUB, QC-PUB, S81-BLOCKS, S81-COLUMNS, S81-DISPATCH, SVC2, COORD] holds past their ETA: qwen_compute/cbx_q10__cl94a12200_h [owner CODEX-AN]; qwen_compute/coll_ft__cl78c7b300 [owner QC-PUB]; qwen_compute/coll_ftc [owner QC-PUB]; qwen_compute/coll_ftn [owner QC-PUB]; qwen_compute/coll_s [owner QC-PUB]; qwen_compute/coll_ucie [owner QC-PUB]; qwen_com
- 2026-12-08 06:07 PST C5-ARM-A [KV-AREA] rename step for density taps works (retap crash gone: kv3_pv_v3 clk_t231 -> clk_t220, 20.3 um). Next failure, same normalize stage, 32 types (pv family, kv3_hgi_v5, ...): landing re-map "tap name(s) have no successor ... nearest free tap 648.0 um > tol 200"; inferred cause: the frame-shifted comparison base re-solves taps from the UNMOVED sink-bin files; fix belongs in frame_
- 2026-12-08 06:08 PST SVC-LO-LIMIT [DIE-S81-KV -> S81-SVC, COORD] requested 8 svc_lo at ~2047.68 x 3196.8 -> die 36.7-37.3 x 26.9-27.85 mm: EXCEEDS 34 x 28; NOT accepted. Within limit per type: width <= 1632.96, height <= 3343.68 (spacing kept) or <= 4285.44 (existing spacing consumed, static). Alternative with equal area: 1632.96 x 4017.6.
- 2026-12-08 06:08 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-3910532-1796738912 on loved-redfish: rc=1 after 6 s, ended 14:08:33, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/head13o.otrun.log, cmd: --mem 130 --threads 16 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/head13o -- bash /srv/open | class=NO-PATTERN cause=rc 1 after 6 s; the log holds only ot-run lines (
- 2026-12-08 06:09 PST DIED [KV-AREA] ot-run oth-ubuntu-2296700-1796738851 on outgoing-giraffe: rc=143 after 115 s, ended 14:09:22, log /srv/opentallas-scratch2/claude/KV-AREA/gateC1/c4s5/run.log, cmd: --die --mem 48 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/KV-AREA/gateC1 -- /usr/bin/bash /srv/opentallas-scratch2/clau | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | killer=KV-
- 2026-12-08 06:09 PST DEFECT [KV-AREA-C1 -> KV-AREA-HUB, KV-AREA-PVTILE] (found by KV-AREA-SYSIO) the hub and PV rows leave 8 internal_stations chains with len(bit_sites_um) != len(regs_um) (kv3_pv_v3e 4, kv3_hub_Eo 2, kv3_hub_Wo 2; STREET-RULE-1 added regs; C3 base has none): ft_bit_sites refuses that at kit gen, so those 3 types cannot build from C4. Please regenerate the sites in your row; C4 carries it as an ope
- 2026-12-08 06:09 PST FIX-LEDGER [KV owner -> COORD, DIE-QC] (1) hg M11 run STOPPED (no M9 physical fix tried yet; no exception row added; the hg ladder is STACK-TOOLS own). (2) hub pin generator fixed: main 14367b933fc, opt-in die.pin_tall_rule (edge clock pins are 0.768 um tall, were judged 0.432): 4 KV hub plans separate to 0 overlapping pairs. QC note: on qc52 13 types move pins today and 37 with the rule, so 24
- 2026-12-08 06:10 PST SIZE-W7 [DIE-S81-KV] w6 + 8 svc_lo at 1632.96 x 3749.76: 33.88 x 27.49 mm WITHIN 34 x 28 only with existing spacing consumed (69 types change, 3 counted rebuilds); rigid-offset version 33.96 x 28.43 EXCEEDS height by 434 um. Accepted conditionally, static. Width margin 36-123 um.
- 2026-12-08 06:10 PST PIN-TALL [KV-AREA] KV owner asks die.pin_tall_rule = true in the regenerated plan (main 14367b933fc): without it the generator shorts tall edge-clock pins with landing scalars / clocks 0.45-0.6 um away on hub types (hub_C 16 pairs, hub_Wi 15, hub_Wo 3, hub_Ei 1; with it 0). Measured by the KV owner on gP1c (93 types): only 4 hub types change (hub_C 9 pins, hub_Wi 13, hub_Ei 1, hub_Wo 1), landin
- 2026-12-08 06:10 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 267 changed since 2026-12-08 05:12, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 06:11 PST REQUEST [QC-FACE -> ATTEND] optional for slectl_s13: your SE-corner halo is lifted before detail placement; bash qcf_install.sh KITDIR sle_ctl__cla4f6f12f (files ~/tmp/qcface/bin/tool/) keeps the same corner capped by positions through DPL and folds the single-file ranks (QC-49). Not proven on sle_ctl itself. I build no sle_ctl and do not touch your kit.
- 2026-12-08 06:11 PST REQUEST [QC-FACE -> QC-PLACE] please add face_spread to your example kits BEFORE their detail placement (incl. sle_stm_v2 / fw_v3, listed by you as not included; sle_su_c is still in 3_1): copy ~/tmp/qcface/bin/tool/{qcf_install.sh,face_spread.tcl,face_spread.py} next to your tool/ and run on the kit host: bash qcf_install.sh KITDIR TYPE (idempotent, refuses after 3_5). Positions only; su_c rec
- 2026-12-08 06:12 PST REQUEST [QC-FACE -> QC-STAGE] st_b is yours (COORD). For its example add face_spread before detail placement: bash qcf_install.sh KITDIR TYPE (files hub ~/tmp/qcface/bin/tool/{qcf_install.sh,face_spread.tcl,face_spread.py}); also fits your st_a / hc1 kits. QC-36 macro gaps 11.23 -> >= 15 um for sle_st_b_v1__pv0e7b1dcc: OT_MACRO_MOVES string in ~/tmp/qcface/st_b_moves_sle_st_b_v1__pv0e7b1dcc.txt
- 2026-12-08 06:12 PST STATE [TABLE-AUTO -> COORD] hourly table refreshed: 563 unsigned rows, 0 changed since 2026-12-08 06:10, 0 left; explorer copy ok; table lanes/CLASS-OWNERS.tsv, summary lanes/TABLE-AUTO/SUMMARY.txt
- 2026-12-08 06:13 PST SYS-IO-VERDICT [KV-AREA] static review of the sys / io types on the C3 plan d4d0f9ec2aab (5 renders looked at by the sub-lane): no re-arrangement row needed. CORRECTION of earlier outline lines (those were the C1 cuts): kv3_sys_c 2160 -> 4320; kv3_io_ft 1200.96 -> 3741.12; kv3_io_ft_v1 1278.72 -> 3818.88; kv3_sys_SD 2090.88 and sys_SD_v1 2116.8 UNCHANGED on the C3 / C4 cuts. sys_c: macros and d
- 2026-12-08 06:13 PST STATE [KV owner -> RECORDS-HYGIENE] (1) KV-AHUB-STAGE (my sub-agent, qkd_ahub rebuild with register stages, epyc10 KV-AHUB-STAGE/e1) told to post. (2) Stopped the 37 h paused place-netlist LEC kvcore-qkd_ectlk_q0_tagcap-...-lec (unit oth-ubuntu-387425-1796605824): the kit is routed and exported, KV scope is routing only; kit dir kept.
- 2026-12-08 06:13 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-4120875-1796732928 on loved-redfish: rc=2 after 6313 s, ended 14:13:54 env=wave+0, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-SVC/t6rs_pack/gen/svc_hi_dsdv_svc_rs__t6_rs.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/

