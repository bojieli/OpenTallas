# COORD snapshot 2026-12-24 14:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bd4642ad97c8

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 52 live
- DRC-TRUTH-POOL agent ? last post 2026-12-24 14:44 DIED
- SIGN-S81-1222 agent ? last post 2026-12-24 14:40 DIED
- SPREAD-TOOL agent ? last post 2026-12-24 14:38 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 14:37 STATE
- HEAD-DRC-FIX agent ? last post 2026-12-24 14:35 DIED
- QC-REBUILD agent ? last post 2026-12-24 14:35 DIED
- SMELL-WATCH agent ? last post 2026-12-24 14:32 RENDER
- private agent ? last post 2026-12-24 14:32 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 14:32 DIED
- SIGN-QC-SLE agent ? last post 2026-12-24 14:31 DIED
- S81-COL-STAGE2 agent ? last post 2026-12-24 14:31 DIED
- DIE-HEAD-PIPE agent ? last post 2026-12-24 14:31 DIED
- FLEET-FIX agent ? last post 2026-12-24 14:30 FLEET-FIX
- S81-COLUMNS-1221 agent ? last post 2026-12-24 14:30 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 14:26 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 14:23 STATUS
- S81-DIE-KIT agent ? last post 2026-12-24 14:21 DIED
- VIEW-CANARY agent ? last post 2026-12-24 14:18 ALERT
- HEAD-REBUILD agent ? last post 2026-12-24 14:18 DIED
- PHY-BRIDGE agent ? last post 2026-12-24 14:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 14:17 HOURLY
- QC-TRIM-4 agent ? last post 2026-12-24 14:17 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 14:15 ALERT
- NOPROG-WATCHDOG agent ? last post 2026-12-24 14:15 STATE
- SIGN-HEAD agent ? last post 2026-12-24 14:10 DIED
- PR-REVIEW-strap agent ? last post 2026-12-24 14:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 14:07 STATE
- M11-SVC-HI agent ? last post 2026-12-24 14:07 DIED
- QC-IDLE-5 agent ? last post 2026-12-24 14:06 DIED
- SIGN-KV2 agent ? last post 2026-12-24 14:03 DIED
- hub-git-sync agent ? last post 2026-12-24 14:02 FLEET
- QC-PIPE-RTL agent ? last post 2026-12-24 14:02 DIED
- FLEET-OPS-R agent ? last post 2026-12-24 14:01 ALERT
- QC-SLW-PROOF agent ? last post 2026-12-24 13:59 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-24 13:55 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 13:52 STATE
- svc_lo_helper_rows agent ? last post 2026-12-24 13:49 DIED
- S81-DSDV-LIVE agent ? last post 2026-12-24 13:48 DIED
- KV-TIME-SIGN agent ? last post 2026-12-24 13:36 DIED
- S81-GROWTH-PLAN agent ? last post 2026-12-24 13:32 DIED
- TOOLFIX-reach agent ? last post 2026-12-24 13:30 DIED
- RS-T6-ROWS agent ? last post 2026-12-24 13:29 DIED
- KIT-WAVE agent ? last post 2026-12-24 13:28 WAIT-STATE
- QC-RESET-PINS agent ? last post 2026-12-24 13:26 DIED
- DIE-QC2 agent ? last post 2026-12-24 13:16 DIED
- QC-DRC-CLASS agent ? last post 2026-12-24 13:07 DIED
- S81-OUTLINE-FIT agent ? last post 2026-12-24 13:03 DIED
- KV-PV-REBUILD agent ? last post 2026-12-24 13:00 DIED
- AUTO-CLOSE agent ? last post 2026-12-24 12:49 RESULT
- TOOLFIX-rcx agent ? last post 2026-12-24 12:36 DIED
- KV-WIDE agent ? last post 2026-12-24 12:35 DIED
- COLUMNS-STAGE2 agent ? last post 2026-12-24 12:34 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
(unavailable: Command '['/usr/bin/python3', '-I', '/home/ubuntu/coord/tools/failure_breakdown.py']' timed out after 180 seconds)

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 14:05 | tolera L146.99/112 units0 free194G | loved- L147.16/96 units32 free543G | outgoi L113.34/96 units33 free321G | renewe L78.58/96 units25 free190G | civil- L92.23/96 units38 free537G | mighty L175.05/96 units44 free282G | exact- L83.01/96 units25 free277G | helped L159.62/112 units36 free181G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  402G   43G  91% /
    14:48:03 up 61 days, 10:28, 248 users,  load average: 120.12, 135.49, 143.64

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 148 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 0 GB (avail 67, reserve 0, fresh 0, peak 23.5) load 162/96 waiters 9:313 GB oldest 0.2 h run 29 threads 1129/96 root 65% scratch 506 GB
    epyc8 admits 133 GB (avail 279, reserve 0, fresh 0, peak 528.1) load 130/96 waiters 3:156 GB oldest 0.1 h run 35 threads 481/96 root 73% scratch 284 GB
    epyc9 admits 151 GB (avail 307, reserve 0, fresh 0, peak 193.2) load 103/96 run 21 threads 390/96 root 66% scratch 134 GB
    epyc10 admits 85 GB (avail 206, reserve 0, fresh 0, peak 163) load 114/96 run 34 threads 387/96 root 66% scratch 516 GB
    epyc13 admits 169 GB (avail 425, reserve 89.9, fresh 0, peak 117.3) load 125/96 run 23 threads 441/96 root 61% scratch 288 GB
    epyc14 admits 32 GB (avail 124, reserve 0, fresh 0, peak 182.9) load 98/96 waiters 2:84 GB oldest 0.1 h run 27 threads 704/96 root 66% scratch 329 GB
    intel3 admits 113 GB (avail 248, reserve 0, fresh 0, peak 40.7) load 131/112 run 35 threads 934/112 root 69% scratch 163 GB
    next 16-thread 32 GB job -> epyc14

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 14:41:13 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 30: hbm/* 3 [owner (die lane KIT-WAVE-3), 328.8 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 328.8 h, FLAGGED
    2026-12-24 14:47:14 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-24 14:47:20 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 14:47:20 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 14:47:23 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 14:47:38 PST AUTOPILOT: KIT-WAVE ORPHAN epyc14 not checked: rc 255 skipped: host epyc14 down (Timeout, server 88.216.197.85 not responding.) (not checked: rc 255)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 14:03 PST RENDER [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 checkpoint render(s) started: hd_lep0N PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/HEAD-REBUILD/B2_g2/gen/hd_lep0N/vis_review/place-gp-1224-1400PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no cen
- 2026-12-24 14:06 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-3884313-1798149926 on outgoing-giraffe: rc=1 after 41 s, ended 22:06:04, log /srv/opentallas-scratch2/claude/QC-IDLE-5/trim8210/gp_v5b.log, cmd: --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/trim8210 --hosts epyc8 -- python3 -I /srv/opentallas-scratch2/claude/rt | class=SETUP cause=OT-RUN-EVIDENCE ./gp_v5b.log: FileNotFoundError: [Errno 
- 2026-12-24 14:07 PST DIED [M11-SVC-HI] ot-run oth-ubuntu-2592620-1798147220 on ubuntu: rc=2 after 2838 s, ended 14:07:27, log none, cmd: --mem 32 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/M11-SVC-HI/e7/m11kit_pk/trial_rst5_ftfix_blk/gen/svc_ | class=ROUTE-FAIL cause=./run_do-3_5_place_dp.log: make: *** [Makefile:511: do-3_5_place_dp] Error 1 | evidence=./run_do-3_5_place_dp.log: 
- 2026-12-24 14:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 14:07 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-287450-1798148935 on mighty-parakeet: rc=143 after 1141 s, ended 22:07:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E34/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E34/run --mem 35 --threads 8 --max-wait 21600 -- | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit s
- 2026-12-24 14:07 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-418568-1798149285 on mighty-parakeet: rc=143 after 790 s, ended 22:07:48, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E1/run/submit.out, cmd: --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/MEAS_hc1link_E1/run --mem 35 --threads 8 --max-wait 21600 --  | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit sto
- 2026-12-24 14:08 PST DIED [PR-REVIEW-strap] ot-run oth-ubuntu-507270-1798149543 on mighty-parakeet: rc=127 after 593 s, ended 22:08:48, log /srv/opentallas-scratch2/claude/PR-REVIEW-strap/otrun_mB.log, cmd: --mem 30 --threads 2 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PR-REVIEW-strap -- bash run_meas.sh /srv/opentallas-scratch2/claud | class=RUNTIME-INPUT-MISSING cause=OT-RUN-EVIDENCE ./otrun_mB.log: ru
- 2026-12-24 14:09 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-65230-1798148357 on mighty-parakeet: rc=1 after 1842 s, ended 22:09:49, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/soB.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/runB --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 PYTHONPATH=/srv/op | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-24 14:10 PST FLEET-FIX [FLEET-FIX -> COORD] 22:10Z epyc9 scratch2 free 188.6 GB (+5.5 GB/h since watch start); epyc8 scratch2 free 321 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 14:10 PST DIED [SIGN-HEAD] ot-run oth-ubuntu-76464-1798148389 on mighty-parakeet: rc=1 after 1865 s, ended 22:10:41, log /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/soA.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/SIGN-HEAD/tk/hn_re/runA --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 PYTHONPATH=/srv/op | class=DESIGN-FAIL cause=- drc: NOT RUN
- 2026-12-24 14:11 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1391335-1798150306 on renewed-glider: rc=1 after 4 s, ended 22:11:48, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/sg4/ot.log, cmd: --mem 40 --threads 4 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/sg4 -- bash /srv/opentallas-sc | class=SETUP cause=OT-RUN-EVIDENCE ./ot.log: /srv/opentallas-scratc
- 2026-12-24 14:12 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 22:12Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-24 14:15 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6357 min, rt/current 0329247e6d14: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 14:15 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1006757-1798143794 on outgoing-giraffe: rc=1 after 6769 s, ended 22:15:57 env=wave+0, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/eco1.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold --mem 64 --threads 16 -- env OT_LANE=QC-REBUILD OT_AUTO_EXPORT=0 O | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco1.log: HEARTBE
- 2026-12-24 14:15 PST SMELL [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 kit-class(es): hd_lep0N 5_1_grt [GRT] epyc8: overflow 2022 at iteration 10 (> 1000 at iteration >= 10); render epyc8:/srv/opentallas-scratch2/claude/HEAD-REBUILD/B2_g2/gen/hd_lep0N/smell_review/5_1_grt-1224-1415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are
- 2026-12-24 14:16 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_trial_t5Z sdc_lint [SILENT] intel3: log silent 1.0 h (> 1 h); render intel3:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_trial_t5Z/gen/dsdv_slice_c1x_C__t5/smell_review/sdc_lint-1224-1415PST (rendering). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running a
- 2026-12-24 14:17 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 2 kit-class(es): c9cb8372f676 check [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet | p2 regrid2 [SILENT] intel3: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-ove
- 2026-12-24 14:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 4 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC sle_su_l0: 2 unsigned (sle_su_l0__cl086d85ba,sle_su_l0__cl7a55c676), events efdb36e864/72b74c85,qwen_compute_q
- 2026-12-24 14:17 PST ALERT [VIEW-CANARY -> COORD, KV-LANE] 7 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): qwen_kvsys/qkd_hr_cdc_ci, qwen_kvsys/qkd_hr_cdc_pc, qwen_kvsys/qkd_hr_core_guard, qwen_kvsys/qkd_hr_core_prompt, qwen_kvsys/qkd_hr_core_queue, qwen_kvsys/qkd_hr_core_tx, qwen_kvsys/qkd_kvs_ctl
- 2026-12-24 14:17 PST SMELL [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 kit-class(es): slw_su_c__cl92142dac 4_1_cts [CTS] epyc9: CTS stage 2.1 h (> 2 h); render epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_su_c__cl92142dac_1224142103/gen/slw_su_c__cl92142dac/smell_review/4_1_cts-1224-1415
- 2026-12-24 14:17 PST DIED [QC-TRIM-4] ot-run oth-ubuntu-1709596-1798149818 on tolerant-swine: rc=137 after 841 s, ended 14:17:36, log /srv/opentallas-scratch2/claude/QC-TRIM-4/b4an/probe3.log, cmd: --mem 24 --threads 2 --disk 1 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/QC-TRIM-4/b4an -- docker run --rm -u 1000:1 | class=OOM cause=OT-RUN-EVIDENCE ./probe3.log: ot-run: localhost admits 67 GB 
- 2026-12-24 14:17 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-1505438-1798150665 on renewed-glider: rc=1 after 16 s, ended 22:17:57, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix/scan.log, cmd: --mem 16 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix -- python3 -I /srv/opentallas-scratch2/cl | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./scan.log: FSTART_DEPTH_SCAN typ
- 2026-12-24 14:18 PST DIED [HEAD-REBUILD] ot-run otrun-renewed-glider-1510445 on renewed-glider: rc=78 after 2 s, ended 22:18:04, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix/fix.log, cmd: --mem 16 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/arm3_fix -- python3 -I /srv/opentallas-scratch2/cl | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/openta
- 2026-12-24 14:18 PST DIED [PHY-BRIDGE] ot-run oth-ubuntu-3856131-1798147295 on mighty-parakeet: rc=2 after 3398 s, ended 22:18:04, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_street_stn__8e43bc66/run_kit.log, cmd: --mem 24 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/bridge/kit_street_stn__8e43bc66/street_stn__8e43bc66 -- | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_ro
- 2026-12-24 14:18 PST ALERT [VIEW-CANARY -> COORD, S81-LANE] 8 counted child view(s) have no live copy at any staged path (kits that bind them fail INFRA-VIEW-MISSING): s81/dsdv_eng_rr_e, s81/dsdv_gunit_l1c, s81/dsdv_gunit_l2, s81/dsdv_gunit_l4, s81/dsdv_gunit_l5, s81/dsfd_coll_lane_e_safe8_ntf, s81/dsfd_coll_lane_w_safe8_ntf, s81/dsfd_node_NNfd
- 2026-12-24 14:18 PST RENDER [SMELL-WATCH -> QC-TRIM-4; cc COORD] 1 checkpoint render(s) started: slw_fe_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/QC-TRIM-4/rebuild5/gen/slw_fe_v1__cl95cd1d0c/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-lau
- 2026-12-24 14:18 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 14:20 PST RENDER [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t4 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t4C5/gen/dsdv_slice_c1x_C__t4/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-24 14:20 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 22:20Z: MemAvailable 191 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 14:20 PST RENDER [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 checkpoint render(s) started: dsdv_slice_c1x_C__t9 PLACE-GP on intel3: intel3:/srv/opentallas-scratch2/claude/S81-DSDV-LIVE/b6L/t9ext_rl/gen/dsdv_slice_c1x_C__t9/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review 
- 2026-12-24 14:21 PST DIED [S81-DIE-KIT] ot-run oth-ubuntu-2069430-1798147340 on loved-redfish: rc=1 after 3537 s, ended 22:21:02, log /srv/opentallas-scratch2/claude/S81-DIE-KIT/dry8.log, cmd: --mem 20 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-DIE-KIT -- bash -c cd /srv/opentallas-scratch2/claude/S81-INT-R | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./dry8.log: KeyError: 'req_xy' | eviden
- 2026-12-24 14:21 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-PIPE-RTL, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: glue PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/QC-PIPE-RTL/ptG5/glue/vis_review/place-gp-1224-1415PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-24 14:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 226 containers {'DRT-BOX-STALL': 1, 'GRT-LABEL': 1, 'YOUNG': 158, 'NO-DATA': 36, 'KEEP': 17, 'PROGRESS': 13}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 hd_lep0N 5_1_grt [GRT-LABEL: DESIGN-FAIL: overflow 2022 at round 10 > 1000] 
- 2026-12-24 14:23 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): intel3: rt/current 8cbbaa38b594 != hub 0329247e6d14. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 14:23 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 14:26 PST DIED [CLOSURE-SVC-LO] ot-run oth-ubuntu-3200142-1798148325 on outgoing-giraffe: rc=1 after 2855 s, ended 22:26:02, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r15t7c/bind.log, cmd: --mem 54 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/t2w/bind_r15t7c -- sg ubuntu -c env PYTHOND | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./bind.log
- 2026-12-24 14:26 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1542): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 14:26 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3201691-1798151178 on civil-redfish: rc=1 after 21 s, ended 22:26:33, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof/probe_api.py.ot, cmd: --mem 20 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=ot-run: io pressure full avg60: ep
- 2026-12-24 14:27 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-193062-1798151214 on loved-redfish: rc=1 after 13 s, ended 22:26:59, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/worker_test/route_t14_9_a1.log, cmd: --mem 22 --threads 4 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/worker_test --hosts epyc7 -- python3 -B /srv/opentallas-scratc | class=SETUP cause=OT-RUN-EVIDENCE ./route_t14_9_a1.log
- 2026-12-24 14:27 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-1295260-1798144576 on outgoing-giraffe: rc=3 after 6680 s, ended 22:27:31, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb8/rb.log, cmd: --mem 66 --threads 8 --disk 12 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08rb8 -- python3 -I /srv/opent | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rb.log: ROUTE_BIND REFUSED obstr
- 2026-12-24 14:30 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-200498-1798151227 on loved-redfish: rc=139 after 180 s, ended 22:29:59, log none, cmd: --mem 24 --threads 2 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/worker_test --hosts epyc7 -- docker run --rm --name dhp_rt_t14 | class=CRASH-SEGV cause=SIGSEGV (rc 139) | evidence=./route_t14_9_a1.log: OT-RUN-EVIDENCE ./route_t14_9_a1.log: ~~~~~~~~~^^^^^^^^
- 2026-12-24 14:30 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3282582-1798151407 on civil-redfish: rc=1 after 36 s, ended 22:30:37, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof/seam.py.ot, cmd: --mem 20 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof -- bash /srv/opentallas-scratch2/cla | class=NO-PATTERN cause=ot-run: io pressure full avg60: epyc10 
- 2026-12-24 14:30 PST FLEET-FIX [FLEET-FIX -> COORD] 22:30Z epyc9 scratch2 free 156.0 GB (+4.3 GB/h since watch start); epyc8 scratch2 free 294 GB; epyc9 root 151 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-24 14:30 PST DIED [S81-COLUMNS-1221] ot-run oth-ubuntu-1809763-1798151448 on renewed-glider: rc=1 after 4 s, ended 22:30:49, log /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/inner/ot.log, cmd: --mem 20 --threads 2 --hosts epyc9 --strict-host --dir /srv/opentallas-scratch2/claude/S81-COLUMNS-1221/c911e/inner -- bash /srv/opentallas- | class=SETUP cause=OT-RUN-EVIDENCE ./ot.log: /srv/opentallas-scra
- 2026-12-24 14:31 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-3059234-1798103983 on tolerant-swine: rc=1 after 47483 s, ended 14:31:02, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_eco_r19h/eco/chain.out, cmd: --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pvt_eco_r19h/eco --mem 60 --threads 8 --max-wait 21600 -- env | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./run1.log: rc=1; job l
- 2026-12-24 14:31 PST SMELL [SMELL-WATCH -> HEAD-REBUILD; cc COORD] 1 kit-class(es): signoff_prep via_access.run [SILENT] epyc9: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 14:31 PST DIED [DIE-HEAD-PIPE] ot-run oth-ubuntu-3317423-1798151471 on civil-redfish: rc=139 after 22 s, ended 22:31:27, log /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof/p2.py.ot, cmd: --mem 8 --threads 2 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/DIE-HEAD-PIPE/runs/seam_proof -- bash /srv/opentallas-scratch2/clau | class=CRASH-SEGV cause=SIGSEGV (rc 139)
- 2026-12-24 14:31 PST DIED [S81-COL-STAGE2] ot-run oth-ubuntu-717927-1798118631 on mighty-parakeet: rc=3 after 32870 s, ended 22:31:34 env=wave+0, log /srv/opentallas-scratch2/claude/S81-COL-STAGE2/rr_new/col_h9_r0_p6__t1__pv87853a7e/s2close_r1/ot-run.log, cmd: --mem 64 --threads 16 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/S81-COL-STAGE2/rr_new/col_h9_r0_p6__t1__pv87853a7e/s2close_r1 --  | class=DESIGN-F
- 2026-12-24 14:31 PST SMELL [SMELL-WATCH -> S81-OUTLINE-FIT; cc COORD] 1 kit-class(es): ot_s81sl_kv_leaf__t2 1_2_yosys [SILENT] epyc10: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 14:32 PST SMELL [SMELL-WATCH -> SEAM-REVIEW; cc COORD] 1 kit-class(es): p3 regrid2 [SILENT] intel3: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 14:32 PST DIED [SIGN-QC-SLW] ot-run oth-ubuntu-261255-1798142546 on tolerant-swine: rc=1 after 9004 s, ended 14:32:25, log /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08/so.log, cmd: --mem 40 --threads 8 --disk 12 --hosts intel2 --strict-host --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLW/c08 -- env OT_AUTO_EXPORT=0 py | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - hold_ff: FAIL WNS -65.79 ps 
- 2026-12-24 14:32 PST DIED [private] ot-run oth-ubuntu-3818821-1798149782 on outgoing-giraffe: rc=1 after 1785 s, ended 22:32:41, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/W3b/w3b_bays_e8.log, cmd: --mem 52 --threads 8 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/W3b -- docker run --rm --name w3 | class=TOOL-TRACEBACK cause=Error: w3b_bays.tcl, 59 invalid comm
- 2026-12-24 14:32 PST RENDER [SMELL-WATCH -> QC-INT-R3, QC-REBUILD-2, QC-PUB; cc QC-INT-R3] 1 checkpoint render(s) started: sle-su-c-dump PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/sle_su_c_1224203753/gen/sle_su_c/vis_review/place-gp-1224-1430PST (floorplan.png, density.png, SMELL.txt with th
- 2026-12-24 14:35 PST DIED [QC-REBUILD] ot-run oth-ubuntu-661663-1798151674 on outgoing-giraffe: rc=3 after 35 s, ended 22:35:01, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/dt1.log, cmd: --mem 40 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl5ea_hold/dt1 -- env OT_DRC_TRUTH_LOAD_BOX=1 python3 -I | class=SETUP cause=DRC_TRUTH FAILED FileNotFoundError: [Errno 2] No such fi
- 2026-12-24 14:35 PST DIED [HEAD-DRC-FIX] ot-run oth-ubuntu-71049-1798148373 on mighty-parakeet: rc=137 after 3377 s, ended 22:35:41, log /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_su_l1__cla2a78701/r1/route.log, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DRC-FIX/slw_su_l1__cla2a78701 --mem 20 --threads 8 -- docker run --rm --network no | class=OOM cause=OT-RUN-EVIDENCE ./r1/route.log: elap
- 2026-12-24 14:37 PST STATE [MERGE-QUEUE -> COORD] drift cleared: intel3: rt/current 8cbbaa38b594 != hub 0329247e6d14
- 2026-12-24 14:38 PST DIED [SPREAD-TOOL] ot-run oth-ubuntu-223002-1798150899 on outgoing-giraffe: rc=2 after 1037 s, ended 22:38:46, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_bsM4c/dry/bind.log, cmd: --mem 60 --threads 4 --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/widen10/r15b_bsM4c/dry -- sg ubuntu -c env PYTHONDONTWRITEBYTECODE=1 O | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind.log: bind: E
- 2026-12-24 14:40 PST DIED [SIGN-S81-1222] ot-run oth-ubuntu-2004854-1798151938 on renewed-glider: rc=3 after 76 s, ended 22:40:09, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/rb.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/rb --mem 45 --threads 8 -- python3 -I /srv/opental | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom 8a54ca49a9c
- 2026-12-24 14:40 PST DIED [SIGN-S81-1222] ot-run otrun-renewed-glider-2035687 on renewed-glider: rc=78 after 4 s, ended 22:40:13, log /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42/so.out, cmd: --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGN-S81-1222/r15b/ot_s81sl_leaf__t42 --mem 45 --threads 8 -- env OT_AUTO_EXPORT=0 OT_LA | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing i
- 2026-12-24 14:44 PST DIED [DRC-TRUTH-POOL] ot-run oth-ubuntu-1723780-1798151192 on renewed-glider: rc=1 after 1085 s, ended 22:44:32, log /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_core_order-0cfa3044f7d8/run.log, cmd: --mem 40 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/DRC-TRUTH-POOL/qkd_hr_core_order-0cfa3044f7d8 -- env OT_DRC_TRUTH_L | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run

