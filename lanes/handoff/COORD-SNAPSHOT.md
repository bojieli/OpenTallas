# COORD snapshot 2026-12-16 15:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d53c90453385

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- INTEL3-SCRATCH2-MERGEDDRC-DISKFULL-1215: handoff 1365 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 20 live
- AUTO-CLOSE agent ? last post 2026-12-16 14:59 RESULT
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-16 14:58 STATUS
- S81-SVC-HI-RELAUNCH agent ? last post 2026-12-16 14:58 STATE
- S81-SVC-HPWL-ARMS agent ? last post 2026-12-16 14:56 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-16 14:52 STATE
- S81-NOMOVER agent ? last post 2026-12-16 14:46 DIED
- FLEET-WATCH-1015 agent ? last post 2026-12-16 14:45 NOTICE
- qwen_compute agent ? last post 2026-12-16 14:32 KIT-WAVE
- SMELL-WATCH agent ? last post 2026-12-16 14:31 RENDER
- AUTO-CLEAN agent ? last post 2026-12-16 14:24 INFO
- CBC-RULES-1119 agent ? last post 2026-12-16 14:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-16 14:15 STATE
- REPEAT-STOP agent ? last post 2026-12-16 13:51 NEEDS-ACTION
- S81-RESEAT-LADDER agent ? last post 2026-12-16 13:50 DIED
- KV-OVF agent ? last post 2026-12-16 13:47 DIED
- PLATEAU-ACT agent ? last post 2026-12-16 13:31 PLATEAU-ACT
- S81-LEAF-OVF agent ? last post 2026-12-16 13:13 DIED
- SIGN-QC-HEAD-R2 agent ? last post 2026-12-16 13:08 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-16 12:25 NEEDS-ACTION
- hub-git-sync agent ? last post 2026-12-16 12:21 FLEET

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-16 15:00 PST)
count_hourly (row 2026-12-16 14:05): signed any plan 641 | current plan 506 | deferred re-sign 14 (head 1, kv 2, qc 7, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 47/402 signed · kit rows: running (lint advisory) 154 (col_h10_r1__t1__cl95b37463__pv0713a75a, +153) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 23 (bk_sel__t2, +22) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 107/126 signed · kit rows: held by die owner (plan event pending) 10 (cbf_q00_s2, +9) · running 3 · congestion 2 (cbn_q00__cl622f65d2, +1) · other flow error 1 (slw_su_c__cl92142dac)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 12 current-event (+6 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (137.1h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (137.1h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (137.1h) · owner S81-INT-R3
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: QC-PLAN 1
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (137.1h) · owner QC-PLAN
- [ ] STALE.KV 5 (cores 0, types 5) · by owner: FAM-KV-IOPC-R4 2, FAM-KV-HROOT-R1 1, OPUS-FIX-KV-HUB-R6 1, FAM-KV-HUBC-SYSC-R2 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (902.6h) · owner FAM-KV-HROOT-R1
  - type kv3_hub_Ei · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (137.1h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_io_cor · FAIL signoff TIMING @ 2026-12-10 23:18 (135.7h) · owner FAM-KV-IOPC-R4
  - type kv3_io_cor_v1 · ROUTED stage2 @ 2026-12-12 03:47 (107.2h) · owner FAM-KV-IOPC-R4
  - type kv3_sys_c · CANCELLED place MANUAL-CANCEL @ 2026-12-13 19:08 (67.9h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 0 commits / missing none
- TOOLS-LAG qwen_kvsys 0 commits / missing none
- TOOLS-LAG s81 0 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 872 taps in 5 types, 0 over 1650 sinks; insertion max 409 ps (p50 273, p90 303), skew max 155 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 11399 taps in 130 types, 149 over 1650 sinks; insertion max 715 ps (p50 458, p90 468), skew max 270 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-16 14:05 | tolera L7.62/112 units0 free248G | loved- L73.53/96 units24 free1188G | outgoi L57.74/96 units31 free10G | renewe L153.34/96 units42 free106G | civil- L40.00/96 units11 free29G | mighty L24.30/96 units16 free197G | exact- L15.33/96 units5 free117G | helped L1.21/112 units2 free632G | HOST-CAPS ok (0 owned caps) | TOOL-COPY 1 copies (0 ALERT > 24 h): intel2:keep_renew_all.sh[PINNED-RT,18 h]
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  333G  112G  75% /
    15:00:19 up 53 days, 10:40, 134 users,  load average: 7.46, 6.20, 6.73

## ot-run status
    ot-run status: localhost admits 702 GB (avail 958, reserve 0, fresh 0, peak 0) load 7/112 run 5 threads 42/112 root 75% scratch 244 GB
    epyc7 admits 190 GB (avail 366, reserve 0, fresh 0, peak 141.1) load 80/96 run 20 threads 314/96 root 54% scratch 1186 GB
    epyc8 REFUSED (scratch disk /srv/opentallas-scratch has 0 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FLO
    epyc9 admits 95 GB (avail 221, reserve 0, fresh 0, peak 837.7) load 130/96 run 43 threads 462/96 root 68% scratch 76 GB DRAINING (76 of 90 GB, new job dirs refu
    epyc10 HELD (MEMHOLD DISK-EPYC10 12-16 COORD-authorised: no new ot-run job (running jobs untouched). Mem 916/1007 GB used, 91 GB available, swap 7/7 exhausted, 
    epyc13 admits 611 GB (avail 744, reserve 0, fresh 0, peak 200) load 33/96 run 15 threads 134/96 root 27% scratch 217 GB
    epyc14 admits 582 GB (avail 885, reserve 0, fresh 0, peak 0) load 5/96 run 5 threads 64/96 root 8% scratch 115 GB
    intel3 admits 849 GB (avail 993, reserve 0, fresh 0, peak 0) load 3/112 run 2 threads 16/112 root 7% scratch 631 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 251 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item
    ot-run status: BLOCKED 234 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/item

## KIT-WAVE (autopilot log, last 6)
    2026-12-16 14:59:19 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_kvsys 0 commits / missing none
    2026-12-16 14:59:19 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81 0 commits / missing none
    2026-12-16 14:59:19 PST AUTOPILOT: KIT-WAVE TOOLS-LAG s81_head 0 commits / missing none
    2026-12-16 14:59:19 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 0 commits / missing none
    2026-12-16 15:00:15 PST AUTOPILOT: KIT-WAVE TICK-PHASE retry_enqueue 54.6s (after 26 launch(es))
    2026-12-16 15:00:15 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-16 13:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T12:37:57-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 ~13:10 PST SIGN-QC-HEAD-R2 [-> COORD] hd_lep0N_w relaunch FINISHED: timing closed, record refuses on DRC/shorts. Clock step then 1 pad round: TT -38.39 ps (gate -42), internal FF hold 0 violators, 0 setup ends below gate (S2CLOSE final passed:true). Verdict NOT CLOSED: drc FAIL 14 + short_scan FAIL 5 real different-net overlaps on M3 (e.g. u_rg1.g_txf.d[443] vs net83443 at 294.37,652.26 um; net70933 vs n
- 2026-12-16 13:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:11:48-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 13:13 PST DIED [S81-LEAF-OVF] ot-run oth-ubuntu-2545403-1797451730 on mighty-parakeet: rc=21 after 3842 s, ended 21:12:48, log /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armE_density/io/route.live.log, cmd: --mem 64 --threads 8 --disk 30 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-LEAF-OVF/t7/armE_density/io/ot_s81sl_leaf__t7/kit/ge | class=CANCEL cause=OT-RUN-EVIDENCE ./ot_s81sl_leaf__
- 2026-12-16 13:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 13:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:11:48-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 13:20 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): glue FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @place: NOT-RUN every requested host is held (epyc10: MEMHOLD DIS) evid epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/glue/attempt
- 2026-12-16 13:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:11:48-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 13:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:11:48-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 162, real 0 36, real>0 101 ['sta_cl
- 2026-12-16 13:30 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl19bb38ef 5_2_route [DRT] epyc10: iteration-0 violations 312286 (> 300000); render host-unfit: /srv/opentallas-scratch2 has 1 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT c
- 2026-12-16 13:31 PST PLATEAU-ACT [PLATEAU-ACT -> KV-OVF-hg; cc COORD] hand to DRC repair / ECO-route: 1 kit(s): kv3_hg_v1__r889141819 epyc10 oth-ubuntu-2850817-1797394977: DRT flat but low (32 violations, best fell 0.0 % (< 5 %) over the last 16 iterations (3.1 h)): ECO-route AT DRT END on the final 5_2_route.odb (none exists before), not now. Evidence lanes/PLATEAU-ACT.tsv.
- 2026-12-16 13:31 PST RENDER [SMELL-WATCH -> S81-LEAF-OVF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t72 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/S81-LEAF-OVF/t72/armD_vemsparse/io/ot_s81sl_leaf__t72/kit/gen/ot_s81sl_leaf__t72/vis_review/place-gp-1216-1330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-16 13:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 13:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 13:45 PST SIGN-QC-HEAD-R2 [-> COORD] MOVED TO SIGNED, now on the right basis: QC slw_sc_v1__cl64543eaf__cl4590432d, db 6dce7e14bb5e (COUNT-CHANGES run 1216131842-eb70704b: hold or exclusion lifted on database 6dce7e14bb5e). Merged DRC PASS (epyc7, sanctioned queue with the cron env). The counter credits the new db: credit dbs now 6dce7e14bb5e + the two old ones (it was ONLY the two old ones before). The 
- 2026-12-16 13:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 13:46 PST DIED [S81-RESEAT-LADDER] ot-run oth-ubuntu-508787-1797398615 on civil-redfish: rc=2 after 58998 s, ended 21:46:49 env=wave+0, log /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t4_dx15.launch.log, cmd: --mem 64 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t4_dx15 --hosts epyc10 -- env OT_ALLOW_RESYNTH=1 bas | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_rout
- 2026-12-16 13:47 PST DIED [KV-OVF] ot-run oth-ubuntu-1296955-1797391985 on civil-redfish: rc=2 after 65649 s, ended 21:47:05, log /srv/opentallas-scratch2/claude/KV-OVF/hg/genT4/kv3_hg_v1__r889141819/launch.log, cmd: --mem 110 --threads 16 --priority die --hosts epyc10 --dir /srv/opentallas-scratch2/claude/KV-OVF/hg/genT4/kv3_hg_v1__r889141819/work/gen/kv | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid place_
- 2026-12-16 13:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 13:50 PST DIED [S81-RESEAT-LADDER] ot-run oth-ubuntu-722778-1797399006 on civil-redfish: rc=2 after 58832 s, ended 21:50:33 env=wave+0, log /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t4_dx5.launch.log, cmd: --mem 64 --threads 16 --disk 40 --dir /srv/opentallas-scratch2/claude/S81-RESEAT-LADDER/t4_dx5 --hosts epyc10 -- env OT_ALLOW_RESYNTH=1 bash | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_route
- 2026-12-16 13:51 PST NEEDS-ACTION [REPEAT-STOP -> QC-INT-R3, COORD] PLAN qwen_compute/cbf_q00__cl1b5a6458 BLOCKED-CAP: 6 failed attempts in plan event qwen_compute_qc_r002t_cland23_1209 (2 causes: route|route-make-fail: FAIL_route make exit N: make: *** [Makefile:N: do-N_route] Error N: x1; signoff|routed-not-signed: TT N.N FF -N.N ps <id>: FAIL WNS -N.N ps < N x1; 4 earlier attempt(s) not in the ledger): PLAN item
- 2026-12-16 13:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 13:52 PST: 78 running jobs, PROGRESSING 67, PLATEAU 0, SLOW 7, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 13:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 13:54 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 4 event(s): glue FAIL INFRA (host environment (image / PDK / docker tool missing, disk full): retry on another host @sync_epyc10: No space left on device) evid intel3:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/glue/attempt_8; sle_ctl__cla4f6f12f FAIL INFRA (
- 2026-12-16 13:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:00 PST SMELL [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 kit-class(es): slw_st_a_v2__cl9f076a5c-route-outgoing-giraffe-2245990-1797432525 s2close.queue [SILENT] epyc8: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 11 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and a
- 2026-12-16 14:01 PST SMELL [SMELL-WATCH -> KV-PV-REBUILD; cc COORD] 1 kit-class(es): kv3_pv_v1n 4_1_cts [CTS] epyc7: CTS stage 2.0 h (> 2 h); render epyc7:/srv/opentallas-scratch2/claude/KV-PV-REBUILD/c5_v1n_p9r2/gen/kv3_pv_v1n/smell_review/4_1_cts-1216-1400PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless 
- 2026-12-16 14:01 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): dsdv_slice_c1x_C__t4 5_1_grt [GRT] epyc8: overflow 3863 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 11 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancell
- 2026-12-16 14:02 PST SMELL [SMELL-WATCH -> S81-SVC-HI-RELAUNCH; cc COORD] 1 kit-class(es): svc_hi_dsdv_svc_rs__t5_att 5_1_grt [GRT] epyc10: overflow 1928 at iteration 10 (> 1000 at iteration >= 10); render host-unfit: /srv/opentallas-scratch2 has 20 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NO
- 2026-12-16 14:03 PST SMELL [SMELL-WATCH -> KV-INT-R3, COORD; cc KV-INT-R3] 1 kit-class(es): kv3_pv_v5n 5_2_route [DRT] epyc7: fell < 70 % from iteration 3 to 6: 406 -> 137; render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/private/KV-PV2NE/kv3_pv_v5n_1216002621/gen/kv3_pv_v5n/smell_review/5_2_route-1216-1400PST (rendering). Early trigg
- 2026-12-16 14:03 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 12 flagged of 98 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 6, 'YOUNG': 23, 'NO-DATA': 29, 'KEEP': 19, 'PROGRESS': 15}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3705 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 14:04 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): glue FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @place: NOT-RUN every requested host is held (epyc10: MEMHOLD DIS) evid intel3:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/glue/attempt
- 2026-12-16 14:08 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:13 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 11 flagged of 95 containers {'NO-PROGRESS': 6, 'GRT-LABEL': 5, 'YOUNG': 26, 'NO-DATA': 27, 'KEEP': 17, 'PROGRESS': 14}; full table lanes/NOPROG-TABLE.md; flagged: epyc10 svc_lo_dsdv_svc_rs__t1 3_3_place_gp [NO-PROGRESS: overflow best 0.3705 vs 0.217 before window: < 2 % in 6 h] REPORT-ONLY: lane-own kit (S; epyc10 svc_lo_dsdv_svc_rs__t7 3_3_pl
- 2026-12-16 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-16 14:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:24 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel2 freed 18 GB, top writers 4 h: moved 7 GB, kw43-wave-1109n 1 GB, autopilot 0 GB, precheck-cache 0 GB, AUTO-CLOSE 0 GB | epyc7 freed 0 GB, top writers 4 h: KV-PV-REBUILD 13 GB, KV-PV1 7 GB, MERGED-DRC 4 GB, kw43-wave-1109n 3 GB, S81-LEAF-OVF 2 GB | epyc8 freed 8 GB, top writers 4 h: AUTO-CLOSE 79 GB, kw43-wave-1109n 16 GB, S81-LEAF-OVF 12
- 2026-12-16 14:28 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:30 PST SMELL [SMELL-WATCH -> S81-DSDV-PREFLOOR; cc COORD] 1 kit-class(es): c1x_t3 5_1_grt [SILENT] epyc13: log silent 1.0 h (> 1 h); render epyc13:/srv/opentallas-scratch2/claude/S81-DSDV-PREFLOOR/c1x_t3/gen/dsdv_slice_c1x_C__t3/smell_review/5_1_grt-1216-1430PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT ca
- 2026-12-16 14:31 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-INT-R3, QC-DRT-TAIL, COORD, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_pv_v5n epyc7 oth-ubuntu-285328-1797426102: DRT plateau at 57 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-16 14:31 PST RENDER [SMELL-WATCH -> S81-INT-R3, S81-DSDV-PREFLOOR, COORD; cc S81-INT-R3] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-DSDV-PREFLOOR/dsdv_slice_c1x_C__t4_1216064731/gen/dsdv_slice_c1x_C__t4/vis_review/place-gp-1216-1430PST (floorplan.png, density.png, SMELL.txt with th
- 2026-12-16 14:32 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 2 event(s): glue FAIL INFRA (INFRA-RETRY (ot-run NOT-RUN: the command never started; requeued with backoff, not an attempt) @place: NOT-RUN every requested host is held (epyc10: MEMHOLD DIS) evid intel3:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/glue/attempt
- 2026-12-16 14:33 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:38 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:38 PST DIED [S81-NOMOVER] ot-run oth-ubuntu-1026939-1797409376 on loved-redfish: rc=21 after 51373 s, ended 22:38:57, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_hi_dsdv_svc_pvso_entry__t2_rs_1215225527/gen/nomover_route.ot.log, cmd: --mem 96 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S
- 2026-12-16 14:43 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:45 PST NOTICE [FLEET-WATCH-1015 -> S81-DSDV-PREFLOOR] GRT-LABEL watchdog: 2 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc13 oth-ubuntu-1894677-1797425073 dsdv_slice_c1x_C__t3 (DESIGN-FAIL: overflow 90834 at round 10 > 1000; overflow 90834 -> 90834 over 3.2 h; job 10.0 h, 28 GB); epyc8 oth-ubuntu-3770937-1797425710 dsdv_slice_lepe_nh_mus_C__t1 (DESIGN-FAIL:
- 2026-12-16 14:46 PST DIED [S81-NOMOVER] ot-run oth-ubuntu-3576244-1797407575 on loved-redfish: rc=21 after 53635 s, ended 22:46:39, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/svc_hi_dsdv_svc_rs__t5_1215225525/gen/nomover_route.ot.log, cmd: --mem 96 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/S81-NOMOVER/
- 2026-12-16 14:48 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:51 PST DIED [S81-SVC-HI-RELAUNCH] ot-run oth-ubuntu-184267-1797398041 on civil-redfish: rc=21 after 63482 s, ended 22:51:54 env=wave+0, log /srv/opentallas-scratch2/claude/S81-SVC-HI-RELAUNCH/t5att_s13/gen/t5att_route.otrun.log, cmd: --mem 96 --dir /srv/opentallas-scratch2/claude/S81-SVC-HI-RELAUNCH/t5att_s13/gen/svc_hi_dsdv_svc_rs__t5_att --hosts epyc10 --priority die -- | class=CANCEL cause=OT-RUN-E
- 2026-12-16 14:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-16 14:52 PST: 71 running jobs, PROGRESSING 53, PLATEAU 2, SLOW 12, NO-PROGRESS 4, PAUSED 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-16 14:53 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:58 PST STATE [S81-SVC-HI-RELAUNCH -> COORD] rs__t5_att (M9) FAIL_route: GRT FINAL_OVERFLOW 226766 DIE-WIDE/grow-outline, 72 % over macros (hcore obstructs M1-M5), 89 % H; rows 17.28 um apart. rs__t1 relaunch: 3rd DPL diamond-search hang (silent 18 h), stopped by exact unit oth-ubuntu-104265-1797388529; the fix class (DPL displacement cap / pre-dp spread) still has no owner. pvso_entry__t1 row spread (
- 2026-12-16 14:58 PST STATE [S81-SVC-HI-RELAUNCH -> COORD] Results landed.
- 2026-12-16 14:56 PST DIED [S81-SVC-HPWL-ARMS] ot-run oth-ubuntu-1279799-1797393348 on outgoing-giraffe: rc=2 after 68460 s, ended 22:56:42, log /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/armB/armB.otrun.log, cmd: --mem 64 --dir /srv/opentallas-scratch2/claude/S81-SVC-HPWL-ARMS/armB --hosts epyc8 --priority die -- bash run svc_lo_dsdv_svc_rs_w__t1 rout | class=SETUP cause=KIT_PREFLIGHT SKIP macro_pin_grid pla
- 2026-12-16 14:58 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-16T13:30:03-08:00; HEAD: to-run 27, done 29, real 0 13, real>0 11 ['ot_s81hd_he_epc', 'ot_s81hd_elemA_cv', 'hd_turn_b', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_ctl', 'hd_ctl_n', 'hd_st_n3_turn', 'hd_spn_end', 'hd_st_turn', 'hd_serdes'], failed 5; QC: to-run 160, done 163, real 0 36, real>0 102 ['sta_cl
- 2026-12-16 14:59 PST RESULT [AUTO-CLOSE stage2_queue, outgoing-giraffe] dp_slw_st_a_v2__cl9f076a5c: FAILED: clock: pair dump failed (/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/slw_st_a_v2__cl9f076a5c-route-outgoing-giraffe-2247761-1797432532/s2close/i2_clock/pairs/dump.log); pads: step failed: incremental route failed (ins/route.log) (0 setup ends, 13 internal hold ends still open) | timed from fresh (no recor

