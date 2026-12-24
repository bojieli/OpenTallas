# COORD snapshot 2026-12-23 19:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: d35ef12bef96

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 38 live
- kw43-wave-1109n agent ? last post 2026-12-23 19:39 DIED
- PR-REVIEW agent ? last post 2026-12-23 19:36 DIED
- FLEET-FIX agent ? last post 2026-12-23 19:32 FLEET-FIX
- HEAD-REBUILD agent ? last post 2026-12-23 19:32 DIED
- SMELL-WATCH agent ? last post 2026-12-23 19:31 SMELL
- SIGN-QC-SLE agent ? last post 2026-12-23 19:30 DIED
- private agent ? last post 2026-12-23 19:25 DIED
- KV-WIDE agent ? last post 2026-12-23 19:23 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-23 19:20 ALERT
- FLEET-OPS-R agent ? last post 2026-12-23 19:20 ALERT
- QC-REBUILD agent ? last post 2026-12-23 19:19 DIED
- CBC-RULES-1119 agent ? last post 2026-12-23 19:17 HOURLY
- SVC-LO-RTL-QC agent ? last post 2026-12-23 19:15 DIED
- KIT-WAVE agent ? last post 2026-12-23 19:12 WAIT-STATE
- QC-IDLE-5 agent ? last post 2026-12-23 19:07 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-23 19:07 STATE
- RESULT-WATCH-1 agent ? last post 2026-12-23 19:07 RESULT-WATCH
- DIE-QC2 agent ? last post 2026-12-23 19:06 DIED
- S81-DSDV-DEAD agent ? last post 2026-12-23 19:01 DIED
- S81-SERDES2 agent ? last post 2026-12-23 19:00 WATCH
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-23 18:59 STATUS
- PHY-BRIDGE agent ? last post 2026-12-23 18:57 DIED
- WS-DISK agent ? last post 2026-12-23 18:55 FLEET-FIX
- NOPROG-FIX-1115 agent ? last post 2026-12-23 18:52 STATE
- S81-COL-STAGE2 agent ? last post 2026-12-23 18:46 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-23 18:44 DIED
- DIE-HEAD agent ? last post 2026-12-23 18:37 DIED
- QC-DRC-CLASS agent ? last post 2026-12-23 18:27 DIED
- VIEW-CANARY agent ? last post 2026-12-23 18:17 ALERT
- QC-PIPE-RTL agent ? last post 2026-12-23 18:15 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-23 18:15 STATE
- SEAM-REVIEW agent ? last post 2026-12-23 18:11 DIED
- HEAD-LEP0N agent ? last post 2026-12-23 18:05 DIED
- AUTO-CLOSE agent ? last post 2026-12-23 18:04 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-23 17:25 NEEDS-ACTION
- M11-SVC-HI agent ? last post 2026-12-23 16:55 DIED
- QC-REBUILD-2 agent ? last post 2026-12-23 16:48 DIED
- SIGN-QC-REST agent ? last post 2026-12-23 16:47 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
(unavailable: Command '['/usr/bin/python3', '-I', '/home/ubuntu/coord/tools/failure_breakdown.py']' timed out after 180 seconds)

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-23 19:05 | tolera L68.95/112 units0 free127G | loved- L125.46/96 units20 free134G | outgoi L182.17/96 units37 free109G | renewe L102.03/96 units45 free295G | civil- L75.77/96 units20 free525G | mighty L5.95/96 units5 free76G | exact- L103.01/96 units34 free315G | helped L170.60/112 units31 free145G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  432G   13G  98% /
    19:48:03 up 60 days, 15:28, 287 users,  load average: 163.76, 166.60, 148.47

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 143 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 161 GB (avail 322, reserve 0, fresh 0, peak 161.6) load 86/96 run 22 threads 348/96 root 59% scratch 59 GB DRAINING (59 of 90 GB, new job dirs refu
    epyc8 admits 140 GB (avail 290, reserve 0, fresh 0, peak 168.3) load 108/96 waiters 8:422 GB oldest 0.1 h run 31 threads 803/96 root 72% scratch 88 GB DRAINING 
    epyc9 admits 66 GB (avail 176, reserve 0, fresh 0, peak 208.6) load 91/96 run 42 threads 885/96 root 63% scratch 229 GB
    epyc10 admits 46 GB (avail 225, reserve 0, fresh 0, peak 218.9) load 92/96 waiters 14:903 GB oldest 11.0 h run 24 threads 510/96 root 67% scratch 438 GB
    epyc13 admits 744 GB (avail 809, reserve 0, fresh 0, peak 91.4) load 13/96 run 10 threads 185/96 root 60% scratch 542 GB
    epyc14 unreachable
    intel3 admits 138 GB (avail 288, reserve 0, fresh 0, peak 129.4) load 160/112 run 32 threads 707/112 root 65% scratch 109 GB
    next 16-thread 32 GB job -> epyc13
    ot-run status: BLOCKED 38 min PR-REVIEW-4-1223e14 /srv/opentallas-scratch2/claude/PR-REVIEW-4-1223e14: 19:31 --disk 20 GB (default); no refusal on the ot-run si
    ot-run status: BLOCKED 38 min QC-KRUN /srv/opentallas-scratch2/claude/QC-KRUN/mdrc_m_cl76m8_eco1: 19:44 --disk 20 GB (default); epyc14: Command '['ssh', '-o', '
    ot-run status: BLOCKED 37 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/fw2trim_so14: 19:44 --disk 20 GB (default); epyc14: Command '['ssh', '-o',
    ot-run status: BLOCKED 31 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/slw_fe_v1__clfe325744__cl08d14f0d_620f686c0d7c: 19:28 --disk 20 GB (default);
    ot-run status: BLOCKED 29 min QC-START /srv/opentallas-scratch2/claude/QC-START/nr/slw_fe_v2__cle312294d_f58740381199: 19:30 --disk 20 GB (default); no refusal 
    ot-run status: BLOCKED 19 min PR-REVIEW-4-1223e /srv/opentallas-scratch2/claude/PR-REVIEW-4-1223e/k995: 19:40 --disk 20 GB (default); no refusal on the ot-run s
    ot-run status: BLOCKED 12 min SIGN-QC-SLE /srv/opentallas-scratch2/claude/SIGN-QC-SLE/pindump_sle_st_a_v2__pv4242de79: 19:49 --disk 20 GB (default); epyc14: SSH
    Connection to 88.216.197.85 port 22 timed out

## KIT-WAVE (autopilot log, last 6)
    2026-12-23 19:47:10 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-23 19:47:10 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-23 19:47:14 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-23 19:47:29 PST AUTOPILOT: KIT-WAVE ORPHAN epyc14 not checked: rc 255 skipped: host epyc14 down (Timeout, server 88.216.197.85 not responding.) (not checked: rc 255)
    2026-12-23 19:49:06 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-23 19:49:06 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-23 18:59 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-23T18:05:25-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 58, real>0 90 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-23 19:00 PST DIED [private] ot-run oth-ubuntu-459660-1798079649 on loved-redfish: rc=2 after 1573 s, ended 03:00:10, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out/verdict_rerun.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbx_q10__cl89936551_h/out --mem 24 --threads 8 -- env OT_AUTO_ | class=TOOL-TRACEBACK cause=no cause li
- 2026-12-23 19:00 PST WATCH [S81-SERDES2 timer] padeco2-t2 unit=inactive |padeco2-t12 unit=inactive |t3-route |t14-pmagap 0 |t14-stg 0 |t15a212-record 0 0 |t3-redo unit=inactive stage= fail=0 ||
- 2026-12-23 19:00 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-S81PHY] kw43-wave-1109n/runs/s81/kit-wave/s81/7073a6b4a59/items/phy__t1/attempt_8 on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:01 PST DIED [S81-DSDV-DEAD] ot-run oth-ubuntu-646384-1798053811 on civil-redfish: rc=2 after 27468 s, ended 03:01:07 env=wave+5, log /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/armb_t10B/route.launch.log, cmd: --mem 48 --threads 12 --hosts civil-redfish --strict-host --priority die --no-spill --dir /srv/opentallas-scratch2/claude/S81-DSDV-DEAD/b5/a | class=TOOL-TRACEBACK cause=Error: resize.tcl, 
- 2026-12-23 19:01 PST DIED [private] ot-run oth-ubuntu-456203-1798079644 on loved-redfish: rc=2 after 1636 s, ended 03:01:05, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out/verdict_rerun.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out --mem 24 --threads 8 -- env OT_AUTO_EX | class=TOOL-TRACEBACK cause=no cause line
- 2026-12-23 19:01 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-S81PHY] tl-s81phy-a2 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:01 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-S81PHY] tl-s81phy-x2b-r on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:02 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-SLC3XT1] kw43-wave-1109n/runs/s81/kit-wave/s81/7073a6b4a59/items/dsdv_slice_c3x_C__t1/attempt_29 on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:02 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-COLH9R1] type-colh9r1/h1 on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:02 PST DIED [private] ot-run oth-ubuntu-657586-1798081327 on tolerant-swine: rc=1 after 28 s, ended 19:02:32, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a/dt.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/o | class=SETUP cause=OT-RUN-EVIDENCE ./dt.log: FileNotFoundError: [Errno 2] No 
- 2026-12-23 19:02 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-COLH9R1] type-colh9r1/g2 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:03 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81-MISC] type-s81-t29/r16 on epyc7: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:03 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/formB10 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:04 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1170142-1798080835 on loved-redfish: rc=2 after 624 s, ended 03:04:12, log /srv/opentallas-scratch2/claude/QC-REBUILD/fe2k/bind3.log, cmd: --plan-job bind --mem 24 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/trees/rt_tools_launch/cc_fork3@477b07f781f5 -- env O | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refused rc 2; the 
- 2026-12-23 19:04 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/t44f10 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:04 PST FLEET-FIX [FLEET-FIX -> COORD] 03:04Z epyc9 scratch2 free 294.9 GB (+30.0 GB/h since watch start); epyc8 scratch2 free 108 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 19:04 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/t25af10 on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:05 PST RESULT-WATCH [RESULT-WATCH-1 -> TYPE-S81LEAF29] type-s81leaf29/t25bf on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:05 PST DIED [HEAD-REBUILD] ot-run otrun-tolerant-swine-882270 on tolerant-swine: rc=78 after 2 s, ended 19:05:39, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/dt330/rb/rb.log, cmd: --mem 64 --threads 8 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/dt330/rb -- python3 -I ../so327/rt_eco/tools/die_p | class=NOT-RUN cause=NOT-RUN SETUP: script /srv/opentallas-scratch2/claude/HE
- 2026-12-23 19:05 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P5] type-s81-col-h9-r0-p5/fa_ee6f8140 on epyc9: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:06 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P5] type-s81-col-h9-r0-p5/fm_8995e794 on epyc9: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:06 PST DIED [private] ot-run otrun-tolerant-swine-911019 on tolerant-swine: rc=78 after 9 s, ended 19:06:16, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14/dt.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/dt8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/
- 2026-12-23 19:06 PST DIED [private] ot-run otrun-tolerant-swine-911021 on tolerant-swine: rc=78 after 13 s, ended 19:06:21, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14/check.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/cla
- 2026-12-23 19:06 PST DIED [DIE-QC2] ot-run oth-ubuntu-700965-1798080065 on outgoing-giraffe: rc=2 after 1525 s, ended 03:06:24, log /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4/bind_att6_gspr250.log, cmd: --plan-job bind --mem 150 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-QC2/bind_s4 -- env OT_PLAN_ROOT=/srv/opentallas-scratch2/c | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./bind_att6_gspr250.log: bin
- 2026-12-23 19:06 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P5] type-s81-col-h9-r0-p5/fm_ee6f8140 on epyc9: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:06 PST RESULT-WATCH [RESULT-WATCH-1 -> TL-COLH9R0P6] tl-colh9r0p6/fc on epyc10: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-23 19:07 PST DIED [QC-IDLE-5] ot-run oth-ubuntu-530131-1798081180 on tolerant-swine: rc=3 after 492 s, ended 19:07:48, log /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_sle_ctl_hy/rb.log, cmd: --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-IDLE-5/hub_sle_ctl__cla4f6f12f --mem 64 --threads 8 -- python3 -I /srv/opentallas-sc | class=NO-PATTERN cause=ROUTE_BIND REFUSED oom e27a4a4b9636 re-check needs 
- 2026-12-23 19:07 PST RESULT-WATCH [RESULT-WATCH-1 -> S81-CORES-2] s81-cores-2/bksel_nsesc/bksel_vC9nsesc on epyc8: process gone (no signoff.json/result.json) [no kit dir]
- 2026-12-23 19:08 PST DIED [private] ot-run oth-ubuntu-496490-1798081147 on tolerant-swine: rc=3 after 570 s, ended 19:08:34, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a/check.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/o | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./check.log: ROUTE_BIND REFUSED o
- 2026-12-23 19:09 PST DIED [private] ot-run oth-ubuntu-1009826-1798080547 on loved-redfish: rc=1 after 1210 s, ended 03:09:02, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out/verdict_rerun2.log, cmd: --hosts epyc7 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/mdrc/cbn_q01__cld9ff4c40/out --mem 24 --threads 8 -- env OT_AUTO_EX | class=RUNTIME-INPUT-MISSING cause=OT-R
- 2026-12-23 19:11 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-23 19:12 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-23 19:13 PST DIED [KV-WIDE] ot-run oth-ubuntu-1740741-1798081984 on loved-redfish: rc=127 after 13 s, ended 03:13:08, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5 -- ./bind_q5.sh | class=SETUP cause=/usr/local/lib/ot-heavy/ot-heavy-exit: line 20: ./bind_q5.sh: No such f
- 2026-12-23 19:14 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1083): oth-ubuntu-100512-1798033403 oth-ubuntu-101211-1798051756 oth-ubuntu-1015363-1798017403 oth-ubuntu-1020820-1797940702 oth-ubuntu-1022957-1798044678 oth-ubuntu-1023489-1797932854 oth-ubuntu-1031064-1798080683 oth-ubuntu-1034068-1798032253 oth-ubuntu-1036052-1797957919 oth-ubuntu-1047144-1798043228 oth-ubuntu-104714
- 2026-12-23 19:15 PST SMELL [SMELL-WATCH -> S81-DSDV-DEAD; cc COORD] 1 kit-class(es): armb_t10X sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 19:15 PST DIED [SVC-LO-RTL-QC] ot-run oth-ubuntu-2989109-1798078117 on renewed-glider: rc=143 after 4044 s, ended 03:15:58, log /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/fm/fm.log, cmd: --mem 16 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SVC-LO-RTL-QC/fm -- bash run.sh | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./fm.log: AW=4 DW=4 LS=6 MUT=1 bmc rc=1 ERROR: C
- 2026-12-23 19:16 PST DIED [private] ot-run oth-ubuntu-582374-1798079796 on outgoing-giraffe: rc=1 after 2404 s, ended 03:16:34, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q11__cl5cc92dfe/so8.log, cmd: --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/ts/cbn_q11__cl5cc92dfe --mem 72 --threads 16 -- env OT_NOMCAP=0 OT_ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so8.log: - 
- 2026-12-23 19:16 PST SMELL [SMELL-WATCH -> S81-DSDV-LIVE; cc COORD] 1 kit-class(es): armb_lepwM2 sdc_lint [SILENT] epyc14: log silent 1.1 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 19:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 5 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 3 unsigned (slw_su_l0__cl1a1c1f8f,slw_su_l0__cl1e5219ea,slw_su_l0__cl76fb247e), events efdb36e864/7
- 2026-12-23 19:17 PST PLATEAU-REPAIR [SMELL-WATCH -> KV-HGI-WIDE, QC-DRT-TAIL, QC-PUB; cc COORD] 1 kit(s), report-only: kv3_hgi_v1 epyc7 oth-ubuntu-3170666-1798067782: DRT plateau at 3 violations (5 iterations < 2 % change): DRC-repair / ECO-route candidate
- 2026-12-23 19:17 PST RENDER [SMELL-WATCH -> CLOSURE-SVC-LO; cc COORD] 1 checkpoint render(s) started: svc_lo_dsdv_svc_rs__t6 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/arm_M-T6g2/kit/gen/svc_lo_dsdv_svc_rs__t6/vis_review/place-gp-1223-1915PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fab
- 2026-12-23 19:18 PST DIED [KV-WIDE] ot-run oth-ubuntu-1810231-1798082096 on loved-redfish: rc=1 after 204 s, ended 03:18:04, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5 -- /srv/opentallas-scrat | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc7
- 2026-12-23 19:19 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1891556-1798082259 on loved-redfish: rc=1 after 104 s, ended 03:19:18, log /srv/opentallas-scratch2/claude/QC-REBUILD/kl2/cl1am8/setup94/run.log, cmd: --hosts localhost --dir /srv/opentallas-scratch2/claude/QC-REBUILD/kl2/cl1am8/setup94 --mem 48 --threads 8 -- docker run --rm --network none | class=TOOL-TRACEBACK cause=Error: session5.tcl, 95 error renaming "
- 2026-12-23 19:20 PST ALERT [FLEET-OPS-R -> COORD] intel2 root 14808 MB free (< 15 GB); skyhum-work 223 GB (owner job, untouched). cron root_watch.sh
- 2026-12-23 19:20 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 5221 min, rt/current 392eba430074: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-23 19:22 PST DIED [KV-WIDE] ot-run oth-ubuntu-2034264-1798082553 on loved-redfish: rc=1 after 17 s, ended 03:22:36, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q7.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q7 -- /srv/opentallas-scrat | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc7:
- 2026-12-23 19:23 PST DIED [KV-WIDE] ot-run oth-ubuntu-1882253-1798082241 on loved-redfish: rc=1 after 354 s, ended 03:22:58, log /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5.ot-run.log, cmd: --strict-host --no-spill --mem 120 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/KV-WIDE/bind_q5 -- /srv/opentallas-scrat | class=BIND-FAIL cause=OT-RUN-EVIDENCE ./r8.log: LIST ELAB-PORT-WIDTH checked 74 m
- 2026-12-23 19:24 PST FLEET-FIX [FLEET-FIX -> COORD] WAITER TABLE 03:24Z [intel2 back above 100 GB: new folders allowed, heavy routes still do not belong there (COORD); hosts under 50 GB scratch2 do not admit], waiting >15 min only, unfinished HEAD/QC first by age (epyc13 excluded as a target; epyc9 keeps 100 GB for HEAD; epyc7, epyc10, epyc14, intel2 open to all lanes (COORD 12-23); epyc10: no new job over 32 GB):
- 2026-12-23 19:25 PST FLEET-FIX [FLEET-FIX -> COORD] 03:25Z epyc9 scratch2 free 259.7 GB (+24.9 GB/h since watch start); epyc8 scratch2 free 109 GB; epyc9 root 167 GB free; OVFSTOP-10 compress job: files/GB orig/GB zst = 82 56.0042 6.40693; last manifest line: DONE 2026-12-23T18:1
- 2026-12-23 19:25 PST DIED [private] ot-run oth-ubuntu-186297-1798082235 on tolerant-swine: rc=3 after 1123 s, ended 19:25:40, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14/check.log, cmd: --hosts epyc14 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/rb8a_e14 --mem 40 --threads 8 -- env OT_AUTO_EXPORT=0 TMPDIR=/srv/ | class=DESIGN-FAIL cause=ot-run: BLOCKED 10 min: --disk 20 GB (defau
- 2026-12-23 19:30 PST DIED [SIGN-QC-SLE] ot-run oth-ubuntu-1839457-1798082158 on loved-redfish: rc=1 after 849 s, ended 03:29:58 env=wave+4, log /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_eco7/wi_grp.log, cmd: --mem 50 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGN-QC-SLE/suc_eco7 --max-wait 21600 -- /tmp/wi_grp7.sh grp /srv/o | class=TOOL-TRACEBACK cause=Error: wi_grp_grp.tcl, 158 invalid
- 2026-12-23 19:30 PST SMELL [SMELL-WATCH -> QC-KRUN; cc COORD] 1 kit-class(es): out deck_pin [SILENT] epyc8: log silent 1.2 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-23 19:31 PST SMELL [SMELL-WATCH -> S81-INT-R3, M11-SVC-HI, COORD; cc S81-INT-R3] 1 kit-class(es): nr34_t5atta 5_1_grt [SILENT] intel3: log silent 1.1 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 117 GB free (< 150 GB scratch floor: draining). Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also m
- 2026-12-23 19:32 PST DIED [HEAD-REBUILD] ot-run oth-ubuntu-854823-1798083133 on civil-redfish: rc=127 after 7 s, ended 03:32:17, log /srv/opentallas-scratch2/claude/HEAD-REBUILD/rb10/pd/run.log, cmd: --mem 12 --threads 2 --hosts localhost --dir /srv/opentallas-scratch2/claude/HEAD-REBUILD/rb10/pd -- sudo docker run --rm --user 1000:1000 - | class=SETUP cause=OT-RUN-EVIDENCE ./run.log: docker: Error response from da
- 2026-12-23 19:32 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 03:32Z: MemAvailable 214 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-23 19:36 PST DIED [PR-REVIEW] ot-run oth-ubuntu-2354152-1798083370 on tolerant-swine: rc=143 after 53 s, ended 19:36:59, log /srv/opentallas-scratch2/claude/PR-REVIEW/r997g/otA.out, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PR-REVIEW/r997g -- bash /tmp/sweepA.sh | class=CANCEL cause=Terminated for x in 0 1 2 3 4 5 6 7 8 63 64 100 167 168 169 170 255 256 257 340 341 342 3
- 2026-12-23 19:36 PST DIED [PR-REVIEW] ot-run oth-ubuntu-2355438-1798083371 on tolerant-swine: rc=143 after 53 s, ended 19:36:59, log /srv/opentallas-scratch2/claude/PR-REVIEW/r997g/otB.out, cmd: --mem 8 --threads 6 --hosts intel2 --dir /srv/opentallas-scratch2/claude/PR-REVIEW/r997g -- bash /tmp/sweepB.sh | class=CANCEL cause=Terminated seq 0 511 | xargs -P 6 -I{} bash /tmp/g4.sh 2 {} >> sweepB.out 2>&1
- 2026-12-23 19:39 PST DIED [kw43-wave-1109n] ot-run oth-ubuntu-3191549-1798081612 on mighty-parakeet: rc=1 after 1962 s, ended 03:39:30 env=wave+2, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/private/QC-REBUILD-2/slw_stm_v1__cle34a73c3_1223142954/gen/slw_stm_v1__cle34a73c3/drc_truth_e13.log, cmd: --mem 64 --threads 8 --hosts epyc13 --

