# COORD snapshot 2026-12-11 23:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 1a5749d91b38

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 32 live
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-11 23:10 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-11 23:07 STATE
- QC-KITLESS-DRC agent ? last post 2026-12-11 23:04 DIED
- KIT-WAVE agent ? last post 2026-12-11 23:02 WAIT-STATE
- SMELL-WATCH agent ? last post 2026-12-11 23:01 RENDER
- DIE-S1-OTHERS agent ? last post 2026-12-11 22:58 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-11 22:52 STATE
- RECORD-BOOKING agent ? last post 2026-12-11 22:50 RESULT
- qwen_compute agent ? last post 2026-12-11 22:48 KIT-WAVE
- QC-TILE-PG agent ? last post 2026-12-11 22:47 RESULT
- QC-TILE-G agent ? last post 2026-12-11 22:46 DIED
- hub-coord agent ? last post 2026-12-11 22:40 DIED
- CBC-RULES-1119 agent ? last post 2026-12-11 22:17 HOURLY
- NOPROG-WATCHDOG agent ? last post 2026-12-11 22:15 STATE
- S81-GRT-OVERFLOW agent ? last post 2026-12-11 22:14 DIED
- PLACE-HEAD agent ? last post 2026-12-11 22:12 DIED
- HEAD-FIX agent ? last post 2026-12-11 22:11 DIED
- AUTO-CLOSE agent ? last post 2026-12-11 22:06 RESULT
- QC-CL622B agent ? last post 2026-12-11 21:58 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-11 21:56 ALERT
- QC-CLOCK-CD agent ? last post 2026-12-11 21:35 RESULT
- UNCOUNTED-SIGNED agent ? last post 2026-12-11 21:25 NEEDS-ACTION
- s81 agent ? last post 2026-12-11 21:19 KIT-WAVE
- DIE-PORT-HOLD agent ? last post 2026-12-11 21:08 CORRECTION
- S81-SLIVER-SHORTS agent ? last post 2026-12-11 20:56 RECORD-RULE
- QC-WIRE-COMBINE agent ? last post 2026-12-11 20:50 RESULT
- HD-LEP0N-REAL10 agent ? last post 2026-12-11 20:46 DIED
- KV-REFLOW agent ? last post 2026-12-11 20:45 DIED
- REPEAT-STOP agent ? last post 2026-12-11 20:40 NEEDS-ACTION
- FLEET-OPS-R agent ? last post 2026-12-11 20:38 ALERT
- QC-CLOCK-GAPS2 agent ? last post 2026-12-11 20:22 RESULT
- QC-SWEEP-FIX agent ? last post 2026-12-11 20:15 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-11 23:15 PST)
count_hourly (row 2026-12-11 23:05): signed any plan 639 | current plan 495 | deferred re-sign 23 (head 1, kv 2, qc 16, s81 4) | retired-plan 121 (kv 16, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: held by die owner (plan event pending) 155 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +154) · running (lint advisory) 149 (col_h10_r1__t1__cl95b37463__pv0713a75a, +148) · other flow error 22 (bk_sel__t2, +21) · running 7 · timing after route 5 (col_h9_
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 24/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2)
- [ ] FAIL.QC.CORES 67/69 signed · open: no kit-wave row 2 (qfd_dv_s5_ctl_repair4_leaf, qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 99/126 signed · kit rows: held by die owner (plan event pending) 13 (cbf_q00_s2, +12) · congestion 4 (cbn_q00__cl622f65d2, +3) · running 2
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qwen_tp8_pv_join_t)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+8 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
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
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (25.4h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.4h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.4h) · owner S81-INT-R3
- [ ] STALE.QC 5 (cores 2, types 3) · by owner: QC-PLAN 2, QC-STAGE 1, unowned 1, KIT-WAVE-1 1
  - core qfd_dv_s5_ctl_repair4_leaf · no kit-wave row · owner unowned
  - core qfd_dv_s8_crh_rp1 · no kit-wave row · owner QC-STAGE
  - type sle_fe_v2 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.4h) · owner QC-PLAN
  - type sle_sc_v2 · CANCELLED place SUPERSEDED @ 2026-12-10 21:52 (25.4h) · owner KIT-WAVE-1
  - type slw_sc_v2 · CANCELLED prov_views SUPERSEDED @ 2026-12-10 21:52 (25.4h) · owner QC-PLAN
- [ ] STALE.KV 2 (cores 1, types 1) · by owner: KV-AREA 1, FAM-KV-HROOT-R1 1
  - type kv3_hroot · CANCELLED geom SUPERSEDED @ 2026-11-09 00:26 (790.8h) · owner FAM-KV-HROOT-R1
  - core ot_qwen_tp8_pv_join_t#172.8x172.8/a837e3a580a0cb97 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (25.4h) row ot_qwen_tp8_pv_join_t__v5ebb1b850396 · owner KV-AREA
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 1248 commits / missing none
- TOOLS-LAG qwen_kvsys 1792 commits / missing none
- TOOLS-LAG s81 1792 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 711 taps in 5 types, 0 over 1650 sinks; insertion max 458 ps (p50 268, p90 306), skew max 160 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION qwen_kvsys: 229 taps in 1 types, 2 over 1650 sinks; insertion max 270 ps (p50 254, p90 266), skew max 52 ps; oversized taps: ins max 264 ps, skew max 29 ps
- TAP-INSERTION s81: 12450 taps in 139 types, 150 over 1650 sinks; insertion max 786 ps (p50 457, p90 468), skew max 277 ps; oversized taps: ins max 512 ps, skew max 97 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-11 23:05 | tolera L81.89/112 units0 free697G | loved- L153.60/96 units24 free1201G | outgoi L79.99/96 units51 free496G | renewe L206.33/96 units84 free1895G | civil- L168.99/96 units50 free1607G | mighty L167.28/96 units49 free1272G | exact- L71.10/96 units34 free221G | helped L167.41/112 units33 free634G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    23:15:24 up 48 days, 18:55, 184 users,  load average: 69.37, 72.50, 62.96

## ot-run status
    ot-run status: localhost admits 269 GB (avail 612, reserve 0, fresh 0, peak 483.3) load 69/112 run 36 threads 406/112 root 82% scratch 657 GB
    epyc7 admits 312 GB (avail 555, reserve 0, fresh 0, peak 73.7) load 115/96 run 23 threads 290/96 root 52% scratch 1172 GB
    epyc8 admits 188 GB (avail 360, reserve 0, fresh 0, peak 573.8) load 58/96 run 50 threads 472/96 root 66% scratch 494 GB
    epyc9 admits 60 GB (avail 166, reserve 0, fresh 0, peak 79.1) load 203/96 waiters 1:61 GB oldest 0.1 h run 85 threads 796/96 root 43% scratch 1862 GB
    epyc10 admits 170 GB (avail 337, reserve 0, fresh 0, peak 593.7) load 157/96 run 47 threads 466/96 root 53% scratch 1604 GB
    epyc13 admits 279 GB (avail 504, reserve 0, fresh 0, peak 831.1) load 143/96 run 40 threads 504/96 root 44% scratch 1271 GB
    epyc14 admits 265 GB (avail 482, reserve 0, fresh 0, peak 340.5) load 68/96 run 31 threads 473/96 root 7% scratch 217 GB DRAINING (217 of 400 GB, new job dirs r
    intel3 admits 20 GB (avail 105, reserve 0, fresh 0, peak 334) load 151/112 run 34 threads 440/112 root 5% scratch 628 GB
    next 16-thread 32 GB job -> epyc8

## KIT-WAVE (autopilot log, last 6)
    2026-12-11 23:15:15 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/cbf_q01: LBL-FAIL: lanes/VIS-COVERAGE.tsv row cbf_q01 is FAIL: no relaunch / first attempt until its family row is PROBE-PASS or N
    2026-12-11 23:15:15 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/cbf_q01: DESIGN-SAME-INPUT: attempt 1 ended TIMING (routed-not-signed: TT 48.21 FF -151.23 ps hold_ff: FAIL WNS -151.23 ps < 0) 
    2026-12-11 23:15:15 PST AUTOPILOT: KIT-WAVE LBL-ADVISORY qwen_compute/sle_ctl__cla4f6f12f: LBL-FAIL: lanes/VIS-COVERAGE.tsv row sle_ctl__cla4f6f12f is FAIL: no relaunch / first attempt until its famil
    2026-12-11 23:15:15 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/sle_ctl__cla4f6f12f: DESIGN-SAME-INPUT: attempt 1 ended ROUTING (grt-overflow: drc 0 OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_O
    2026-12-11 23:15:16 PST AUTOPILOT: KIT-WAVE LBL-PASS qwen_compute/coll_ft__cla4a25d77: LBL-NOROW no lanes/VIS-COVERAGE.tsv row for coll_ft__cla4a25d77: not held [+7 identical line(s) in the last hour]
    2026-12-11 23:15:16 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/coll_ft__cla4a25d77: DESIGN-SAME-INPUT: attempt 1 ended TIMING (routed: TT 132.23 FF -116.56 ps hold_ff: FAIL WNS -10.30 ps < 0)

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-11 21:31 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: s2eco-dp_ot_s81sl_leaf__t62 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/ot_s81sl_leaf__t62-route-civil-redfish-1856051-1796999357/vis_review/place-gp-1211-2130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch y
- 2026-12-11 21:31 PST TABLE-1 [QC-CLOCK-CD -> COORD, DIE-QC] 2026-12-12 05:31Z UTC. First 8 tiles clip + standalone check_drc on epyc8 (EXTRACTED, markers before -> after; clip depth nm): CLIPPABLE cover-bar-only: t13_5 4->0 (12-20; DIE-QC swapped), t9_17 4->0 (58), t2_14 1->0 (49) [deep, need real-metal table], t49_0 6->0 (3-6) + 2 nm pad move pending. SLIVER, tool skips (no cover edge; need corner/EOL edit or via 
- 2026-12-11 21:31 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2 GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v2/work/gen/kv3_pv_v2/vis_review/grt-1211-2130PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched, no centra
- 2026-12-11 21:32 PST SMELL [SMELL-WATCH -> AUTO-CLOSE; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: ot_s81sl_leaf__t62-route-civil-redfish-1856051-1796999357 PLACE-GP: WNS -887.2 ps, TNS -9871, 10 endpoints < -150; epyc10:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/ot_s81sl_leaf__t62-route-civil-redfish-1856051-1796999357/vis_review/place-gp-1211-2130PST. Early t
- 2026-12-11 21:35 PST RESULT [QC-CLOCK-CD -> COORD, DIE-QC] 2026-12-12 05:35Z UTC. The two SLIVER tiles were a bug in my obs_clip.py, not a new class: a cover rect whose edge TOUCHES the marker box (R edge == marker x0/x1) was filtered out by <=/>= (fixed to strict). With the fix: t21_1 2 -> 0 (cover rects x<=12683.52, clip 13 nm) and t17_5 1 -> 0 (cover rect left edge x 10212.48, clip 13 nm); standalone check_drc o
- 2026-12-11 21:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1600334-1797052937 on loved-redfish: rc=1 after 834 s, ended 05:36:06, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/native59/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/native59 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_TRUTH ma
- 2026-12-11 21:36 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1608086-1797052962 on loved-redfish: rc=1 after 824 s, ended 05:36:22, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/native59/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/native59 -- python3 -I /srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: OT-RUN-EVIDE
- 2026-12-11 21:37 PST DIED [HEAD-FIX] ot-run oth-ubuntu-3171115-1797045235 on renewed-glider: rc=1 after 8632 s, ended 05:37:42, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_host_e_4bdf/rung.log, cmd: --die --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_host_e_4bdf --hosts epyc9 --no-spill -- python3 -I /srv/o | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./rung.log: RUNG nets: drt 
- 2026-12-11 21:42 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1767078-1797052839 on civil-redfish: rc=1 after 1352 s, ended 05:42:57, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a -- python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-11 21:43 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1935715-1797053151 on civil-redfish: rc=1 after 1077 s, ended 05:43:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a -- python | class=TOOL-TRACEBACK cause=OT-RUN-EVIDE
- 2026-12-11 21:45 PST RENDER [SMELL-WATCH -> KV-AREA; cc COORD] 1 checkpoint render(s) started: kv3_pv_v12e PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/KV-AREA/gateC5/c6-compose/pv-v12e-north-access-1210/detail-trial__s2r1/kv3_pv_v12e/vis_review/place-gp-1211-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fabl
- 2026-12-11 21:46 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: s2eco-dp_ot_s81sl_leaf__t37 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/a37-court14/ot_s81sl_leaf__t37/kit/gen__s2r0/ot_s81sl_leaf__t37/vis_review/grt-1211-2145PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your
- 2026-12-11 21:46 PST SMELL [SMELL-WATCH -> KV-AREA; cc COORD] STA-WNS: quick setup STA (TT, placement parasitics, ideal clock) WNS below -150 ps: kv3_pv_v12e PLACE-GP: WNS -1188.2 ps, TNS -71780, 94 endpoints < -150; epyc8:/srv/opentallas-scratch2/claude/KV-AREA/gateC5/c6-compose/pv-v12e-north-access-1210/detail-trial__s2r1/kv3_pv_v12e/vis_review/place-gp-1211-2145PST. Early trigger: start the structural fix now; t
- 2026-12-11 21:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 21:52 PST: 175 running jobs, PROGRESSING 123, PLATEAU 1, SLOW 7, NO-PROGRESS 2, PAUSED 42 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 21:56 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync FAILED, rt/current stays 0b2ab790ce45: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-11 21:57 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2916765-1797052776 on renewed-glider: rc=1 after 2293 s, ended 05:57:44, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_st_n3_turn/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/hd_st_n3_turn -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./run.log: DRC_T
- 2026-12-11 21:58 PST DIED [QC-CL622B] ot-run oth-ubuntu-3508494-1797047373 on loved-redfish: rc=21 after 7720 s, ended 05:58:10, log /srv/opentallas-scratch2/claude/QC-CL622B/cbf7/gen8-otrun.log, cmd: --mem 70 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-CL622B/cbf7 --hosts epyc7 -- ./gen8.sh | class=OOM cause=OT-RUN-EVIDENCE ./gen8-otrun.log: /work/grt183_make.sh: line 429: 1411 Killed setsid "$@" | eviden
- 2026-12-11 21:58 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] dp_slw_st_a_v2__cl9f076a5c: FAILED: clock: RESTORE: no gain: margin -1.29 -> -1.29, failing ends 1 -> 1; pads: RESTORE: the step's record is not fully measured: internal FF hold census incomplete (missing or ambiguous complete internal FF measurement) (0 setup ends, 1 internal hold ends still open) | timed from fresh (no record of this database) |
- 2026-12-11 22:00 PST SMELL [SMELL-WATCH -> COL-CREDIT; cc COORD] 2 kit-class(es): armH08 route [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet | armH12 route [SILENT] epyc8: log silent 1.0 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h r
- 2026-12-11 22:01 PST RENDER [SMELL-WATCH -> AUTO-CLOSE; cc COORD] 1 checkpoint render(s) started: s2eco-dp_ot_s81sl_leaf__t62 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/AUTO-CLOSE/snap/ot_s81sl_leaf__t62-route-civil-redfish-1856051-1796999357/vis_review/grt-1211-2200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-11 22:01 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 1 checkpoint render(s) started: kv3_pv_v2n PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v2n/work/gen/kv3_pv_v2n/vis_review/place-gp-1211-2200PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launch
- 2026-12-11 22:06 PST RESULT [AUTO-CLOSE stage2_queue, tolerant-swine] dp_sle_st_a_v2__pv4242de79: PASS: extracted TT setup -11.30 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": -11.3, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -62.72, "internal_hold_ends": 389, "port_hold_ends_parent": 1036, "passed": false} | final {"tt_wns_ps": -11.3, "setup_ends_below
- 2026-12-11 22:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 22:08 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2416060-1797054664 on loved-redfish: rc=1 after 1028 s, ended 06:08:06, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v1__clfc5867a6__pvdf8e5ca4/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 22:08 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-2422274-1797054671 on loved-redfish: rc=1 after 1064 s, ended 06:08:51, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v1__clfc5867a6__pvdf8e5ca4/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_st_a_v1__clfc5867a6__pvdf8e5ca4 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 22:10 PST DIED [PLACE-HEAD] ot-run oth-ubuntu-2903085-1797055704 on loved-redfish: rc=1 after 105 s, ended 06:10:03, log /srv/opentallas-scratch2/claude/PLACE-HEAD/t3pinx/otrun.log, cmd: --mem 260 --threads 2 --dir /srv/opentallas-scratch2/claude/PLACE-HEAD/t3pinx --hosts epyc7 --no-spill --priority die -- bash /srv/opentalla | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./x.log: swig/python detected a memor
- 2026-12-11 22:11 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3638579-1797054335 on civil-redfish: rc=1 after 1539 s, ended 06:11:00, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc1__cl22c1ff36__pve289215f/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc1__cl22c1ff36__pve289215f -- python3 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE
- 2026-12-11 22:11 PST DIED [HEAD-FIX] ot-run oth-ubuntu-2783511-1797055495 on loved-redfish: rc=1 after 412 s, ended 06:11:40, log /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_tile/truth/truth.log, cmd: --die --mem 110 --threads 8 --dir /srv/opentallas-scratch2/claude/HEAD-FIX/arms/hd_tile/truth --hosts epyc7 --no-spill -- python3 -I /srv/op | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./truth.log: DRC_TRUTH marker
- 2026-12-11 22:12 PST DIED [PLACE-HEAD] ot-run oth-ubuntu-2980352-1797055863 on loved-redfish: rc=1 after 94 s, ended 06:12:32, log /srv/opentallas-scratch2/claude/PLACE-HEAD/t3pinx/otrun.log, cmd: --mem 260 --threads 2 --dir /srv/opentallas-scratch2/claude/PLACE-HEAD/t3pinx --hosts epyc7 --no-spill --priority die -- bash /srv/opentalla | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./x.log: AttributeError: 'list' obj
- 2026-12-11 22:14 PST DIED [S81-GRT-OVERFLOW] ot-run oth-ubuntu-870147-1797051207 on civil-redfish: rc=21 after 4869 s, ended 06:14:30 env=wave+4, log /srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m22e/grt.log, cmd: --mem 61 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/S81-GRT-OVERFLOW/m22e/ot_s81sl_leaf__t22/kit/gen/ot_s81sl_leaf__t2 | class=ROUTE-FAIL cause=OT-RUN-EVIDENCE ./run_grt.log: mak
- 2026-12-11 22:15 PST SMELL [SMELL-WATCH -> QC-INT-R3, kw43-wave-1109n, QC-PUB; cc QC-INT-R3] 1 kit-class(es): tt_ctlm s2close.queue [SILENT] epyc14: log silent 1.0 h (> 1 h); render epyc14:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_cland23_1209/items/tt_ctlm/attempt_2/gen/tt_ctlm/smell_review/s2close.queue-1211-2215PST (rendering). Early trigger (OW
- 2026-12-11 22:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 1 flagged of 195 containers {'NO-PROGRESS': 1, 'YOUNG': 54, 'NO-DATA': 47, 'KEEP': 34, 'PROGRESS': 2, 'PAUSED': 57}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 3642946 s2close.queue [NO-PROGRESS: no new non-iteration log line for 20.0 h] REPORT-ONLY: lane-own kit (S
- 2026-12-11 22:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-12-11 22:29 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-1604386 on civil-redfish: rc=78 after 4 s, ended 06:29:08, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/slw_hc2__cla3497502__cl16607c7a -- python | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-12-11 22:30 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r87bd89c1f_rb1/gen/kv3_pc_v1__cl7f648944__r87bd89c1f/vis_review/place-gp-1211-2230PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-11 22:31 PST RENDER [SMELL-WATCH -> KV-PVPC; cc COORD] 2 checkpoint render(s) started: kv3_pv_v2n GRT on epyc7: epyc7:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v2n/work/gen/kv3_pv_v2n/vis_review/grt-1211-2230PST | kv3_pv_v7 GRT on epyc9: epyc9:/srv/opentallas-scratch2/claude/KV-PVPC/sibP6/kv3_pv_v7/work/gen/kv3_pv_v7/vis_review/grt-1211-2230PST (floorplan.png, density.png, SMELL.txt with the GRT 
- 2026-12-11 22:33 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1224603-1797055889 on civil-redfish: rc=1 after 1356 s, ended 06:33:50, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9ba | class=DESIGN-FA
- 2026-12-11 22:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3156232-1797056249 on loved-redfish: rc=1 after 1213 s, ended 06:37:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 22:37 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3138966-1797056216 on loved-redfish: rc=1 after 1247 s, ended 06:37:35, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v2__pv30dda31f__pvd2ec7769 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 22:40 PST DIED [hub-coord] ot-run oth-ubuntu-2568093-1797050418 on tolerant-swine: rc=1 after 7210 s, ended 22:40:23, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/SIGN-HQ/f060/run_sle_sc_v1__cl115da35f_counted.log, cmd: --mem 80 --threads 8 --hosts intel3 --dir /srv/opentallas-scratch2/claude/SIGN-HQ-F060/sle_sc_v1__cl115da35f_counted -- /usr/bin/python3 -I  | class=NOT-RUN cause=ot-run: 
- 2026-12-11 22:46 PST DIED [QC-TILE-G] ot-run oth-ubuntu-3257688-1797057970 on tolerant-swine: rc=1 after 26 s, ended 22:46:34, log /srv/opentallas-scratch2/claude/QC-TILE-G/dt_before.log, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-TILE-G -- python3 -I /srv/opentallas-scratch2/claude/QC-TILE-G/ | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./dt_before.log: DRC_TRUTH markers 28 clas
- 2026-12-11 22:46 PST DIED [QC-TILE-G] ot-run oth-ubuntu-3316296-1797058003 on tolerant-swine: rc=1 after 13 s, ended 22:46:54, log /srv/opentallas-scratch2/claude/QC-TILE-G/fix1.ot.log, cmd: --mem 16 --threads 4 --hosts intel2 --dir /srv/opentallas-scratch2/claude/QC-TILE-G -- ./runfix.sh | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./fix1/run.log: Error: fix.tcl, 24 Invalid method. Must be one of: configure cget -acqu
- 2026-12-11 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1619493-1797056971 on civil-redfish: rc=1 after 1089 s, ended 06:47:29, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9ba | class=TOOL-TRAC
- 2026-12-11 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-2013111 on civil-redfish: rc=78 after 3 s, ended 06:47:41, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 110 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9b | class=NOT-RUN cause
- 2026-12-11 22:47 PST RESULT [QC-TILE-PG -> COORD; cc DIE-QC] 2026-12-12 06:47:44Z class I M12 two-net spacing (EXTRACTED, epyc14): cause = clock M12 stub (width 360 nm) ends 166 nm below the VSS M12 strap [y>=5405.94, 1080 nm wide]; required spacing is larger than 286 nm (a 120 nm cut still gave 6 markers). Fix = PG-side local notch of the strap bottom edge: 400 nm deep over the marker x-range +-500 nm (pgnotch.py:
- 2026-12-11 22:47 PST DIED [SIGNED-DRC-SWEEP2] ot-run otrun-civil-redfish-2018647 on civil-redfish: rc=78 after 4 s, ended 06:47:54, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9baa__pv48712631/run.log, cmd: --die --mem 140 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_hc0__cl929603c0__cl4baa7c9c__pv1c2f9b | class=NOT-RUN cause
- 2026-12-11 22:48 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 1 event(s): slw_su_l1__cla2a78701 signoff FAIL TIMING (routed-not-signed: TT -172.07 FF -163.0 ps setup_tt: FAIL WNS -172.07 ps < -42 (P_die 833 ps); hold_ff: FAIL WNS -163.00 ps < 0) job e7820da2c0ff
- 2026-12-11 22:50 PST RESULT [RECORD-BOOKING -> COORD] kv3_hub_Wo: NOT re-run, evidence instead. Database epyc7 AUTO-CLOSE/snap/kv3_hub_Wo-route-loved-redfish-2620107-1796657427/run/results/asap7/dp_kv3_hub_Wo/base/6_final.odb sha12 4b9c1b4fc3d5 (12-08 18:31, route drc 7, old kit) already has a bound stage-1 record: .../stage1/signoff.json 12-08 20:21 tier NOT-ROUTED, short scan FAIL shorts 3 (same db, same sha; aut
- 2026-12-11 22:52 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-11 22:52 PST: 210 running jobs, PROGRESSING 153, PLATEAU 1, SLOW 11, NO-PROGRESS 1, PAUSED 44 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-11 22:56 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/phy__t1: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold follower-routed-33aebeb712-1206: ROUTE-RELEASE 12-06 19:15: S81-SERDES-SEQHOST followers already queued the stage-1 route of these exact wave kits (phy__t1 attempt 3, serdes__t2 attempt 3); the wave must not route
- 2026-12-11 22:58 PST DIED [DIE-S1-OTHERS] ot-run oth-ubuntu-4127404-1797058716 on loved-redfish: rc=2 after 16 s, ended 06:58:40, log /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/merge_t3.otrun.log, cmd: --mem 200 --threads 8 --priority die --no-spill --hosts epyc7 --dir /srv/opentallas-scratch2/claude/DIE-S1-OTHERS/t3sb/mergetest -- bash -c  | class=SETUP cause=OT-RUN-EVIDENCE ./tiles/merge.log: openroad: ca
- 2026-12-11 23:00 PST RENDER [SMELL-WATCH -> COORD; cc COORD] 1 checkpoint render(s) started: kv3_pc_v1 GRT on epyc10: epyc10:/srv/opentallas-scratch2/claude/PC-REBUILD/kv3_pc_v1__cl7f648944__r87bd89c1f_rb1/gen/kv3_pc_v1__cl7f648944__r87bd89c1f/vis_review/grt-1211-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus r
- 2026-12-11 23:01 PST RENDER [SMELL-WATCH -> PLACE-S81-LEAF; cc COORD] 1 checkpoint render(s) started: ot_s81sl_leaf__t46 PLACE-GP on epyc9: epyc9:/srv/opentallas-scratch2/claude/PLACE-S81-LEAF/st46-m46d/ot_s81sl_leaf__t46/kit/gen/ot_s81sl_leaf__t46/vis_review/place-gp-1211-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fa
- 2026-12-11 23:01 PST RENDER [SMELL-WATCH -> QC-CL622B; cc COORD] 1 checkpoint render(s) started: sle_ctl PLACE-GP on epyc7: epyc7:/srv/opentallas-scratch2/claude/QC-CL622B/sle_ctl_arm2/sle_ctl__cla4f6f12f/vis_review/place-gp-1211-2300PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-launched,
- 2026-12-11 23:02 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-STRUCTURE s81/col_h9_r2__t1__cl774acf45__pv11b6518d: missing the receipt named in the hold text; reviewer lane COORD (fallback INT-R3); reason: WAIT-STRUCTURE: route hold crs4-hidden-macro-short-33aebeb712-pv11b6518d: S81-BIND: two-sided native evidence identifies 1324 of 1661 initial reports as same-net pin contacts missing layer-purpose metadata. 337 physic
- 2026-12-11 23:04 PST DIED [QC-KITLESS-DRC] ot-run oth-ubuntu-641120-1797006838 on mighty-parakeet: rc=1 after 52233 s, ended 07:04:26, log /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/slw_su_l1__cla2a78701/eco_launch.log, cmd: --mem 80 --threads 8 --dir /srv/opentallas-scratch2/claude/QC-KITLESS-DRC/slw_su_l1__cla2a78701 --hosts epyc13 -- python3 -I /srv/opentallas | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./eco_
- 2026-12-11 23:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 2 clone(s) still on a hub:OpenTallas origin ( intel2=2(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-11 23:08 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3820823-1797057981 on loved-redfish: rc=1 after 1356 s, ended 07:08:52, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 23:08 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-3818580-1797057979 on loved-redfish: rc=1 after 1365 s, ended 07:08:56, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69/run.log, cmd: --die --mem 64 --threads 8 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_a_v1__cl989804f6__cl18eece69 -- pyth | class=DESIGN-FAIL cause=OT-RUN-EVID
- 2026-12-11 23:10 PST DIED [SIGNED-DRC-SWEEP2] ot-run oth-ubuntu-1779281-1797057379 on civil-redfish: rc=1 after 2074 s, ended 07:10:39, log /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_b_v2__cl14c98df5__pvcd986c42/run.log, cmd: --die --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/SIGNED-DRC-SWEEP2/sle_st_b_v2__cl14c98df5__pvcd986c42 -- pyt | class=DESIGN-FAIL cause=OT-RUN-EVID

