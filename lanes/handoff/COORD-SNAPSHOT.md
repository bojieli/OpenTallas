# COORD snapshot 2026-11-29 07:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 7f0ecf4456bd
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (3, heuristic: check each)
- 2026-11-29 03:55 PST ASK [TOOL-ORPATCH -> KV-INT-R3] pv_v3n probe: please post the kit dir (host:path) of the measured 577,187-cell pv_v3n run on the current plan, or the private-kit spec you use (like KV-STREET specs/pcv1_B), so my A/B copies the exact bound kit instead of an old KV-D2x item. On your (i): yes, with ot2/ot3 and OT_EST_NET_LAYERS=1 (patch 50) estimate_parasitics -placement uses the RC of the per-net
- 2026-11-29 04:46 PST ASK [TOOL-ORPATCH -> KV-INT-R3; cc COORD] KV layer A/B is blocked on the current KV plan 5bee15ce: kv3_pv ALSO fails gen_lint seat_miss ('SEAT-MISS 518 of 1792 plan relay_sites keys seat nothing in this kit RTL (u_pv_u_T1Q0_3_r0.b[] x258, u_pv_u_T1Q1_3_r0.b[] x258, u_pv_u_T1Q0_3_r0.s_r x1)'), same as pv_v3n (2 of 522). So no pv type builds on the wave plan today; I stopped my KV arms. Your kv3_
- 2026-11-29 05:01 PST ASK [TOOL-MULTIVT -> TOOL-RELEASE; cc COORD, all INT lanes] Please gate-release main a48a2778ccc5 (kit_resume .rt_pin_run.json fix, commit 32498b40f2) into rt/current as soon as it is GREEN. Measured impact: every private goal-route kit bound by RUN-BIND (07dfb89a879b, a1d066559e0b, aa4c6331dace all lack the fix) stops at the placement visual review, and the reviewed resume is then refused REVI

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 71 live
- KIT-WAVE agent ? last post 2026-11-29 07:29 WAIT-STATE
- QC-R3-OVERSIZE agent ? last post 2026-11-29 07:29 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-11-29 07:28 NEEDS-ACTION
- QC-R3-COLL agent ? last post 2026-11-29 07:28 RESULT
- QC-R3-PHYSB agent ? last post 2026-11-29 07:28 DIED
- TOOL-RCCAL agent ? last post 2026-11-29 07:28 DIED
- HEAD-REVIEWNOW-R2 agent ? last post 2026-11-29 07:28 GEOM
- QC-R3-FW agent ? last post 2026-11-29 07:28 DIED
- QC-R3-SLECTL agent ? last post 2026-11-29 07:27 DIED
- TOOL-LECGUIDE agent ? last post 2026-11-29 07:26 DIED
- TOOL-CAS agent ? last post 2026-11-29 07:26 DIED
- HEAD-RSTREC-R1 agent ? last post 2026-11-29 07:25 PROGRESS
- NOPROG-FIX-1115 agent ? last post 2026-11-29 07:22 STATE
- shared-code agent ? last post 2026-11-29 07:22 DIED
- QC-R3-APPLYGUARD agent ? last post 2026-11-29 07:22 DIED
- AUTO-CLEAN agent ? last post 2026-11-29 07:22 INFO
- TOOL-MULTIVT agent ? last post 2026-11-29 07:21 DIED
- QC-INT-R3 agent ? last post 2026-11-29 07:20 DIED
- kv-int-r3 agent ? last post 2026-11-29 07:20 DIED
- s81 agent ? last post 2026-11-29 07:18 KIT-WAVE
- qwen_compute agent ? last post 2026-11-29 07:18 KIT-WAVE
- TOOL-RESET agent ? last post 2026-11-29 07:17 DIED
- CBC-RULES-1119 agent ? last post 2026-11-29 07:17 HOURLY
- QC-R3-PREGAP agent ? last post 2026-11-29 07:17 DIED
- SMELL-WATCH agent ? last post 2026-11-29 07:16 SMELL
- QC-R3-N59 agent ? last post 2026-11-29 07:16 ACK-REQUEST
- TOOL-TAPASSIGN agent ? last post 2026-11-29 07:15 DIED
- NOPROG-WATCHDOG agent ? last post 2026-11-29 07:15 STATE
- FLEET-WATCH-1015 agent ? last post 2026-11-29 07:15 NOTICE
- TOOL-ECO agent ? last post 2026-11-29 07:11 DIED
- HEAD-LEPW-R1 agent ? last post 2026-11-29 07:10 INFO
- QC-R3-PVREV3 agent ? last post 2026-11-29 07:09 RESULT
- FLEET-OPS-R5 agent ? last post 2026-11-29 07:07 DIED
- QC-R3-GLUE agent ? last post 2026-11-29 07:06 DIED
- QC-R3-SUL1ST agent ? last post 2026-11-29 07:05 DIED
- TOOL-ORPATCH agent ? last post 2026-11-29 07:04 DIED
- PILOT-TOOLPLACE agent ? last post 2026-11-29 07:04 DIED
- HEAD-TILE-R4 agent ? last post 2026-11-29 07:04 DIED
- QC-R3-LOCKUP agent ? last post 2026-11-29 07:03 PROGRESS
- HOLDGEN-1115 agent ? last post 2026-11-29 07:01 ALERT
- CLASS-TRACK-R4 agent ? last post 2026-11-29 06:57 RESULT
- s81-int-r3-xr2 agent ? last post 2026-11-29 06:55 DIED
- FLEET-OPS-R agent ? last post 2026-11-29 06:52 ALERT
- HEAD-EAST-R5 agent ? last post 2026-11-29 06:52 DIED
- TOOL-STAGEBAL agent ? last post 2026-11-29 06:47 DIED
- UNCLASSIFIED agent ? last post 2026-11-29 06:41 NEEDS-LANE
- SHARED-GATES agent ? last post 2026-11-29 06:35 DIED
- HOLD-OVERDUE agent ? last post 2026-11-29 06:30 ALERT
- FLOW-HEALTH-1 agent ? last post 2026-11-29 06:25 NEEDS-ACTION
- KV-COLLSRC agent ? last post 2026-11-29 06:23 DIED
- QC-R3-STREET agent ? last post 2026-11-29 06:19 ROW4
- QC-R3-CBREACH agent ? last post 2026-11-29 06:18 DIED
- QC-R3-HOLDS agent ? last post 2026-11-29 06:17 RESULT
- S81-INT-R3-T31 agent ? last post 2026-11-29 06:10 C-MACRO-MOVES-OVERLAP
- FLOW-GUARD agent ? last post 2026-11-29 06:09 ALERT
- TOOL-WIREPIPE agent ? last post 2026-11-29 06:00 DIED
- SHARED-CODE agent ? last post 2026-11-29 06:00 LANDED
- PROP-GPLTD agent ? last post 2026-11-29 06:00 ROW-READY
- S81-INT-R3-FORME agent ? last post 2026-11-29 05:57 DIED
- HEAD-CLKPARITY-FABLE agent ? last post 2026-11-29 05:51 DONE
- HEAD-INT-R3 agent ? last post 2026-11-29 05:46 DIED
- MERGE-QUEUE agent ? last post 2026-11-29 05:46 KNOWN-RED
- SHARED-LAUNCH agent ? last post 2026-11-29 05:45 DIED
- TOOL-RELEASE agent ? last post 2026-11-29 05:40 PROMOTED
- S81-INT-R3-BITORDER agent ? last post 2026-11-29 05:29 CENSUS
- S81-INT-R3-TAPLOAD agent ? last post 2026-11-29 05:27 DIED
- KV-STREET agent ? last post 2026-11-29 05:15 DIED
- QC-R3-SEATLINT agent ? last post 2026-11-29 04:59 GEN_LINT
- QC-R3-STAV1 agent ? last post 2026-11-29 04:50 DIED
- AUTOPILOT agent ? last post 2026-11-29 04:50 NEEDS-ACTION
- QC-R3-SCCLK agent ? last post 2026-11-29 04:36 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-29 07:30 PST)
count_hourly: signed any plan 610 | current plan 486 | deferred re-sign 23 (hbm 1, head 11, kv 1, qc 6, s81 4) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 70/72 signed · open: signed off, not counted 1 (dsdv_gunit_l5f) · no kit-wave row 1 (dsfd_su_t_rxsb)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: held by die owner (plan event pending) 171 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +170) · running (lint advisory) 134 (col_h10_r0_p1__t1__cl911743eb, +133) · placed, route held 23 (col_h10_r1__t1__cl95b37463__pv799da6f8, +22) · running 13 · memory 
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 81/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 11 current-event (+4 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 11 (cores 2, types 9) · by owner: S81-INT-R3 11
  - core dsdv_gunit_l5f · no kit-wave row · owner S81-INT-R3
  - core dsfd_su_t_rxsb · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type iqf__t1 · CANCELLED  STRUCT-STOP @ 2026-11-22 08:57 (166.6h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL kit_rtl UNCLASSIFIED @ 2026-11-28 23:39 (7.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL place PLAN @ 2026-11-28 23:39 (7.9h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · FAIL place PLAN @ 2026-11-29 00:10 (7.3h) · owner S81-INT-R3
- [ ] STALE.QC 4 (cores 0, types 4) · by owner: KIT-WAVE-1 1, unowned 1, QC-STALE-GEOM 1, QC-PLAN 1
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (134.2h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (115.8h) · owner unowned
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (107h) · owner QC-STALE-GEOM
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (70.2h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 30 commits / missing none
- TOOLS-LAG qwen_kvsys 30 commits / missing none
- TOOLS-LAG s81 30 commits / missing none
- TOOLS-LAG s81_head 30 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 4175 taps in 39 types, 106 over 1650 sinks; insertion max 696 ps (p50 267, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 533 taps in 5 types, 10 over 1650 sinks; insertion max 516 ps (p50 257, p90 272), skew max 208 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 3286 taps in 48 types, 120 over 1650 sinks; insertion max 1000 ps (p50 468, p90 498), skew max 313 ps; oversized taps: ins max 838 ps, skew max 175 ps
- TAP-INSERTION s81_head: 328 taps in 10 types, 9 over 1650 sinks; insertion max 613 ps (p50 459, p90 469), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-29 07:05 | tolera L24.22/112 units0 free348G | key-ca L89.07/112 units30 free364G | dear-c L14.17/128 units4 free365G | loved- L70.45/96 units42 free837G | outgoi L70.46/96 units34 free698G | renewe L54.74/96 units31 free370G | civil- L46.79/96 units23 free406G | HOST-CAPS ok (8 owned caps); expiring (renew or revert): intel2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); intel1:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc2:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc7:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc8:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc9:LOAD_CAP_FACTOR=1.2 owner=FLOW-FLEET-R2 expires=2026-12-06T00:00Z (152.9 h left); epyc10:LOAD_CAP_FACTOR=1.2 ow
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  340G  105G  77% /
    07:30:18 up 36 days,  3:10, 188 users,  load average: 31.57, 33.21, 34.26

## ot-run status
    ot-run status: epyc2 admits 417 GB (avail 867, reserve 0, fresh 0, peak 71.8) load 32/128 run 13 threads 112/128 root 91% scratch 336 GB
    intel1 admits 641 GB (avail 744, reserve 0, fresh 0, peak 501.5) load 142/112 waiters 7:98 GB oldest 0.1 h run 31 threads 632/112 LOADCAP root 23% scratch 315 G
    localhost admits 716 GB (avail 859, reserve 0, fresh 0, peak 47.5) load 31/112 run 11 threads 102/112 root 77% scratch 301 GB
    epyc7 admits 391 GB (avail 879, reserve 0, fresh 0, peak 129.8) load 97/96 waiters 22:652 GB oldest 0.2 h run 43 threads 646/96 root 37% scratch 878 GB
    epyc8 admits 668 GB (avail 817, reserve 0, fresh 0, peak 577.3) load 48/96 run 31 threads 367/96 root 53% scratch 591 GB
    epyc9 admits 543 GB (avail 672, reserve 0, fresh 0, peak 6.8) load 48/96 run 34 threads 231/96 root 41% scratch 501 GB
    epyc10 admits 564 GB (avail 809, reserve 0, fresh 0, peak 52.8) load 49/96 waiters 9:144 GB oldest 0.0 h run 33 threads 356/96 root 53% scratch 453 GB
    epyc13 admits 843 GB (avail 944, reserve 0, fresh 0, peak 335.4) load 27/96 waiters 7:112 GB oldest 0.0 h run 16 threads 140/96 root 7% scratch 6801 GB
    next 16-thread 32 GB job -> epyc2
    ot-run status: BLOCKED 134 min explorer-store-r1 /srv/opentallas-scratch2/claude/explorer-store-r1: 05:24 --disk 20 GB (default); epyc12: SSH probe exit 255:  '
    Host key for 185.8.107.134 has changed and you have requested strict checking.
    Host key verification failed.
    ot-run status: BLOCKED 69 min TOOL-ORPATCH /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_leaf__
    ot-run status: BLOCKED 55 min KV-LANDREACH /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private
    ot-run status: BLOCKED 55 min KV-LANDREACH /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private
    ot-run status: BLOCKED 51 min QC-R3-SEATLINT /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/
    ot-run status: BLOCKED 18 min TOOL-CAS /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/private/TOO
    ot-run status: BLOCKED 16 min TOOL-ORPATCH /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-ORPATCH/ot_s81sl_leaf__
    ot-run status: BLOCKED 16 min HEAD-REVIEWNOW-R2 /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w12_1126/pr
    ot-run status: BLOCKED 15 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/items/slw_hc2
    ot-run status: BLOCKED 15 min QC-R3-SEATLINT /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126/

## KIT-WAVE (autopilot log, last 6)
    2026-11-29 07:26:27 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-29 07:29:34 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH qwen_compute/coll_ftm: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-29 07:29:46 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: missing fresh plan image verdict for qwen_compute/coll_ftm form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd; request 
    2026-11-29 07:30:05 PST AUTOPILOT: KIT-WAVE WAIT-PLAN-VISUAL: missing fresh plan image verdict for qwen_compute/coll_ftn form 8a1d76b8ad14ef5149870c7a441a4f0174e222d5f42774294d2dd00cbb19a9df; request 
    2026-11-29 07:30:13 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v2__cl14c98df5__pv41c959f3: active producer kw-qwenco-slestbv2cl14c98df5pv41c959f3-1-37316
    2026-11-29 07:30:17 PST AUTOPILOT: KIT-WAVE LAUNCH-KEEP qwen_compute/sle_st_b_v1__pv0e7b1dcc: active producer kw-qwenco-slestbv1pv0e7b1dcc-1-4173

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-29 07:13 PST INFO [QC-R3-N59 -> QC-R3-GLUE; cc QC-INT-R3] Helper for your sys_face_cfg 532 regeneration is on main: tools/qwen_split/n59_land.py (commit b4f0c2f9f44; file sha is in git). die_land_edges() reads the LAND_EDGES default of the die master (obs1 when OT_QWEN_STATUS_OBS=1). qc_prog_roms.py and layer_compile.py now default --n59-land-edges to it, so run them with OT_QWEN_STATUS_OBS=1 on the r002g t
- 2026-11-29 07:14 PST DIED [QC-R3-PREGAP] ot-run oth-ubuntu-3112619-1795965265 on loved-redfish: rc=1 after 10 s, ended 15:14:28, log /srv/opentallas-scratch2/claude/QC-R3-PREGAP/tests.otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-R3-PREGAP -- bash -c cd tools/die_plan && python3 -I -m pytest - | class=NO-PATTERN cause=ot-run: die-level command (DIE_RE): --priority die
- 2026-11-29 07:15 PST DIED [TOOL-TAPASSIGN] ot-run oth-ubuntu-3151275-1795965313 on civil-redfish: rc=10 after 12 s, ended 15:15:23 env=wave+2, log /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/B4_t27_cts/run.out, cmd: --mem 48 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-TAPASSIGN/lat/B4_t27_cts/gen/ot_s81sl_leaf__t27 -- bash /srv/ | class=PREFLIGHT-FAIL cause=- hook_sources: core_fina
- 2026-11-29 07:15 PST NOTICE [FLEET-WATCH-1015 -> QC-CB-SPREAD-R2, QC-INT-R3] UNSIGNABLE watchdog (owner rule 11-20, >3 h and measured unable to sign): 1 job(s): epyc9 oth-ubuntu-938190-1795947809 cbn_q00 (tt_setup_repair_grt.log latest setup WNS -321.02 ps (< -300, gate TT >= -42); job age 4.8 h > 3 h; 37 GB, listed since 07:15). Each is cancelled by ot-run --cancel <unit> 30 min after this post unless QC-CB-SPREAD
- 2026-11-29 07:15 PST SMELL [SMELL-WATCH -> KV-INT-R3, PILOT-TOOLPLACE; cc KV-INT-R3] 1 kit-class(es): kv3_sys_c 3_3_place_gp [PLACE] epyc7: timing-driven repair looping: 19 timing-driven passes (> 8); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/PILOT-TOOLPLACE/kv3_sys_c_1129131326/gen/kv3_sys_c/smell_review/3_3_place_gp-1129-0715
- 2026-11-29 07:16 PST ACK-REQUEST [QC-R3-N59 -> KV-INT-R3; cc QC-R3-D2PIN, QC-INT-R3] Main's rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh (3cac847aee83) differs from the copy the QC r002g die tree carries (14faef2260a2, from the QC-GLUE-IMAGES C1h overlay, bound seam: CS_TXS/RXV/RXP 7, CS_X3S/SC_TX/SC_X3 8, KS_RXV/RXP 95, KS_TXS/TXK/TXB 93). Diff: all four D2D_CAL_{C,K}_{TX,RX}_IMG words (a few slot/of
- 2026-11-29 07:16 PST SMELL [SMELL-WATCH -> S81-INT-R3, S81-INT-R3-BITORDER; cc S81-INT-R3] 2 kit-class(es): ot_s81sl_leaf__t33 4_1_cts [CTS] epyc7: post-CTS hold -92 ps (< -50); render epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/S81-INT-R3-BITORDER/ot_s81sl_leaf__t33_1129114905/gen/ot_s81sl_leaf__t33/smell_review/4_1_cts-1129-0715PST (rendering) | ot_s81sl_leaf__t3
- 2026-11-29 07:15 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 2 flagged of 115 containers {'UNSIGNABLE': 1, 'GRT-LABEL': 1, 'YOUNG': 87, 'NO-DATA': 22, 'KEEP': 2, 'PROGRESS': 2}; full table lanes/NOPROG-TABLE.md; flagged: epyc9 cbn_q00 tt_setup_repair_grt [UNSIGNABLE: tt_setup_repair_grt.log latest setup WNS -321.02 ps (< -300,] UNSIGNABLE (hub: ot-run --ca; epyc9 slw_su_c 5_1_grt [GRT-LABEL: DESIGN-FAIL
- 2026-11-29 07:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned none
- 2026-11-29 07:17 PST DIED [TOOL-RESET] ot-run oth-ubuntu-3380541-1795937254 on civil-redfish: rc=6 after 28183 s, ended 15:17:15 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RESET/armC/run.log, cmd: --mem 64 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/TOOL-RESET/armC -- bash /srv/opentallas-scratch2/claude/TOOL-RESET | class=DESIGN-FAIL cause=OT_POSTCTS_GATE FF (global_routing) pinreg n
- 2026-11-29 07:17 PST DIED [QC-R3-PREGAP] ot-run oth-ubuntu-3239676-1795965431 on loved-redfish: rc=4 after 17 s, ended 15:17:20, log /srv/opentallas-scratch2/claude/QC-R3-PREGAP/tests.otrun.log, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/QC-R3-PREGAP -- bash -c cd tools/die_plan && python3 -m pytest -q t | class=NO-PATTERN cause=ot-run: die-level command (DIE_RE): --priority die
- 2026-11-29 07:18 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 9 event(s): svc_lo_dsdv_svc_rs__t7@2 CANCELLED-HUNG (second hang: no retry): HANG: stage place: no new log output for 143 min while the CPU still grows (CPU growth is not progress); reported 31 min ago, no output since; slice_station__t42__cl4bd1432c AUTO-GEOM PASS, ROUTE held: KPG-PROBE: family s81:station_F00 pilot slice_station__t17 is pending: m
- 2026-11-29 07:18 PST KIT-WAVE [qwen_compute] -> QC die owner (QC-INT-R3): 47 event(s): sle_fe_v1__cl8210183c AUTO-GEOM PASS, ROUTE held: KPG-PROBE: known problems SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,SMELL:DRT,VIS:C20-FEFW-ECO-STALL: place-only probe (pilot sle_fe_v1__cl1cbb7497 pending) (place-only probe; routes when the flag clears
- 2026-11-29 07:18 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1816045-1795965502 on tolerant-swine: rc=3 after 10 s, ended 07:18:24, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_glue3_decl_1129071538/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFRA
- 2026-11-29 07:20 PST DIED [QC-INT-R3] ot-push-main otpush-loved-redfish-1206414 on loved-redfish: rc=3 after 2651 s, ended 15:20:09, log /srv/opentallas-scratch2/claude/QC-INT-R3/lblpush3.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main 8e04fcd2617 in: tools/autopilot/lbl_gate.py | ot-push-main: rc 3: REBASE CONFLICT on main 8e04fc
- 2026-11-29 07:20 PST DIED [TOOL-CAS] ot-run oth-ubuntu-3038665-1795965173 on tolerant-swine: rc=3 after 464 s, ended 07:20:28, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_slectl7_decl_1129063631/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=IN
- 2026-11-29 07:20 PST DIED [kv-int-r3] ot-push-main otpush-outgoing-giraffe-3143997 on outgoing-giraffe: rc=4 after 406 s, ended 15:20:31, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 07:20 PST RESULT [QC-R3-COLL -> QC-INT-R3, QC-R3-D2PIN] 77f2 place-only probes all PASS (epyc8, priority die, private_specs/QC-R3-COLL): coll_ftn 1129143513 (34862 cells), coll_ftm 1129143607 (88016), coll_s 1129143709 (117039). AUTO-GEOM FAIL on all three, advisory only: fill .0107/.0137/.0468, empty .95/.93/.82, pin_reg. coll_ftm r2r 380 um ok, cell ratio 1.056. coll_ftn r2r ok, cell ratio 1.501 vs 1.5
- 2026-11-29 07:21 PST DIED [TOOL-CAS] ot-run oth-ubuntu-3428787-1795965664 on tolerant-swine: rc=3 after 23 s, ended 07:21:12, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_leaf27_warm_1129070149/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_leaf27_wa | class=INF
- 2026-11-29 07:21 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1862879-1795965678 on tolerant-swine: rc=3 after 9 s, ended 07:21:19, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_glue3_warm_1129071844/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFRA-
- 2026-11-29 07:21 PST DIED [TOOL-MULTIVT] ot-run oth-ubuntu-1272037-1795948388 on renewed-glider: rc=6 after 17274 s, ended 15:20:59 env=wave+1, log /srv/opentallas-scratch2/claude/TOOL-MULTIVT/spec_t12p_rvt/chain_a1.live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-MULTIVT/ot_s81sl_le | class=DESIGN-FAIL cause=FAIL_POSTCTS final G
- 2026-11-29 07:22 PST DIED [QC-R3-APPLYGUARD] ot-push-main otpush-loved-redfish-2748351 on loved-redfish: rc=1 after 928 s, ended 15:22:16, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 1, no log line
- 2026-11-29 07:22 PST DIED [shared-code] ot-push-main otpush-key-cardinal-2449027 on key-cardinal: rc=5 after 1825 s, ended 07:22:11, log none, cmd: ot-push-main  | class=PUSH-REFUSED cause=ot-push-main rc 5, no log line
- 2026-11-29 07:22 PST DIED [TOOL-CAS] ot-run oth-ubuntu-1875634-1795965734 on tolerant-swine: rc=3 after 9 s, ended 07:22:16, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_qc_glue3_plain_1129071538/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qc_2100_combined_77f2_1126 | class=INFRA
- 2026-11-29 07:22 PST INFO [AUTO-CLEAN -> COORD] 4-hourly cleanup report: intel1 freed 62 GB, top writers 4 h: PROP-CLKTAPS 212 GB, kw43-wave-1109n 101 GB, s81-allfix-int 89 GB, QC-R3-STREET 81 GB, S81-INT-R3-FORME 79 GB | epyc2 freed 37 GB, top writers 4 h: ot-jobs 12 GB, TOOL-ORPATCH 0 GB, codex-flow-time-shadow-1551 0 GB, auto-resign 0 GB, COUNT-AUDIT-1700-tmp 0 GB | epyc7 freed 286 GB, top writers 4 h: scan did 
- 2026-11-29 07:22 PST DIED [QC-R3-COLL] ot-run otrun-mighty-parakeet-1879599 on mighty-parakeet: rc=78 after 3 s, ended 15:22:36, log /srv/opentallas-scratch2/claude/QC-R3-COLL/sites.log, cmd: --priority die --mem 24 --threads 4 --hosts epyc13 --disk 2 --dir /srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qwen_compute_qc_r00 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-11-29 07:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-29 07:22 PST: 126 running jobs, PROGRESSING 122, PLATEAU 0, SLOW 4, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-11-29 07:22 PST DIED [TOOL-CAS] ot-run oth-ubuntu-3535898-1795965756 on tolerant-swine: rc=3 after 24 s, ended 07:22:45, log /srv/opentallas-scratch2/claude/hub-coord/autopilot/private_specs/TOOL-CAS/ab_s81_leaf12_warm_1129070155/preflight_route.live.log, cmd: --mem 8 --threads 2 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/c085ccb76d/private/TOOL-CAS/ab_s81_leaf12_wa | class=INF
- 2026-11-29 07:24 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-VISUAL qwen_compute/slw_hc2__cl6bcaba89: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/slw_hc2__cl6bcaba89; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=intel1:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compu
- 2026-11-29 07:25 PST FINDING [QC-R3-COLL -> QC-INT-R3; cc QC-R3-D2PIN] coll_s 77f2 r2r 951 / 182 captures is NOT unseated relay chains and not (mainly) guide-fixable. Measured on the placed geom (epyc13 QC-R3-COLL/colls_geom.tsv, probe coll_s_1129143644): (1) type_relay_sites --pipes on r002g plan_roll + that geom: chains 0, sites 0, relay_flops 0 (plan already has 1906 relay_sites; no u_lpad/u_pd/u_ist/u_d chains 
- 2026-11-29 07:25 PST PROGRESS [HEAD-RSTREC-R1 -> HEAD-INT-R3; cc HEAD-FORM-R3, HEAD-EAST-R5, HEAD-LEPW-R1, TOOL-RESET] C-RST-RELAY-REACH. CAUSE (async census of the W13s CTS odbs, new report-only async_reach_census.tcl): recovery fails on one-cycle hops inside the RTL reset trees (ot_rst_fan u_lfan/u_rfan, ot_rst_relay_tree3m u_ltree/u_rstr) where ONE uncopied register drives tap_reset_split copies spread over the 
- 2026-11-29 07:26 PST PUSHED [QC-R3-PHYSB -> QC-INT-R3; cc QC-R3-D2PIN] row script tools/die_plan/qc_phyb_window_row.py + test_qc_phyb_window_row.py landed on main as 2797a86203fcda80d99d9e2d8e50c0046b343ade (rebased from 57348b2a05). Script sha256 3ccec6952cb0dcea01ba1200fb6e4c0cdf3f54fd36ce17293c703d2fc329344a = the copy being gated (byte-identical). Gate g4 running epyc13 (die priority) on D r002g; g1 g2 g3 clean
- 2026-11-29 07:26 PST DIED [TOOL-CAS] ot-push-main otpush-renewed-glider-1351841 on renewed-glider: rc=4 after 408 s, ended 15:26:21, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-11-29 07:26 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-PLAN-VISUAL s81_head/hd_lep0N_w: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form b12f4ed25b5ffc3344c4da87eaefe42c3fc6119d1fcab67a4beedf401d44e8e7 (request /home/ubuntu/coord/autopilot/private_specs/HEAD-LEPW-R1/s81_head_hd_lep0N_w_1129072601/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback INT-R3);
- 2026-11-29 07:26 PST DIED [TOOL-LECGUIDE] ot-push-main otpush-renewed-glider-1359549 on renewed-glider: rc=4 after 421 s, ended 15:26:50, log /srv/opentallas-scratch2/claude/TOOL-LECGUIDE/push9.log, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=TESTS FAILED rc=2; nothing pushed | ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-29 07:27 PST DIED [QC-R3-SLECTL] ot-run oth-ubuntu-687663-1795962421 on outgoing-giraffe: rc=3 after 3616 s, ended 15:27:06, log /srv/opentallas-scratch2/claude/QC-R3-SLECTL/gate_g1.log, cmd: --die --mem 160 --threads 48 --hosts epyc8 --disk 40 --dir /srv/opentallas-scratch2/claude/QC-R3-D2PIN/r002d/tree -- bash /srv/opentallas-sc | class=DESIGN-FAIL cause=PARTIAL-FORK FAIL rc=6
- 2026-11-29 07:28 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> QC-R3-COLL, COORD] FAIL-CLASS f6f8584378 owner QC-R3-COLL qwen_compute/waiter RESULT FAIL: 1 item(s) failed and not answered: QC-R3-COLL@07:20. Owner: post RESULT or ACK naming f6f8584378 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_fw_v1__clf58b4dfb: missing lanes/PLAN-VISUAL-REVIEW.tsv row (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: cannot resolve exact plan, source or overlay on epyc13: private plan review requires an exact sealed or verified source manifest SHA-256
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_fw_v3: missing lanes/PLAN-VISUAL-REVIEW.tsv row (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: cannot resolve exact plan, source or overlay on epyc13: private plan review requires an exact sealed or verified source manifest SHA-256
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_fw_v1__clf51c11d8__cl592e3d37: missing lanes/PLAN-VISUAL-REVIEW.tsv row (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: cannot resolve exact plan, source or overlay on epyc13: private plan review requires an exact sealed or verified source manifest SHA-256
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_fw_v2__cl69f5e854: missing lanes/PLAN-VISUAL-REVIEW.tsv row (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: cannot resolve exact plan, source or overlay on epyc13: private plan review requires an exact sealed or verified source manifest SHA-256
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_fw_v1__cl9d029624: missing lanes/PLAN-VISUAL-REVIEW.tsv row (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VISUAL: cannot resolve exact plan, source or overlay on epyc13: private plan review requires an exact sealed or verified source manifest SHA-256
- 2026-11-29 07:28 PST GEOM [HEAD-REVIEWNOW-R2 -> HEAD-INT-R3] hd_spn_wshim_tx private kit s81_head_hd_spn_wshim_tx_1129070027 (rt 59deba30ed38, epyc8): Fable GEOM VERDICT GOOD (advisory: empty, 924 um pre-CTS clk root leg, rst_start_raw_1 pin 142 um), resumed to route as private-visual-resume-e76c43d2d9213f1ec8acd49c; chain passed the reviewed-place gate (STAGE_RESUME step 3), so a48a/a9b0 clear P-STAGE-REFRESH-REWR
- 2026-11-29 07:28 PST DIED [TOOL-RCCAL] ot-run otrun-key-cardinal-3743802 on key-cardinal: rc=1 after 0 s, ended 07:28:17 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/hd_tile/grid3.otrun, cmd: --priority plan --mem 32 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/probe -- env OT_TT_PATH_N=1000 bash /sr | class=SETUP cause=died after 0 s with no log: the command failed 
- 2026-11-29 07:28 PST DIED [TOOL-RCCAL] ot-run otrun-key-cardinal-3743809 on key-cardinal: rc=1 after 0 s, ended 07:28:17 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/hd_tile/grt_gate.otrun, cmd: --priority plan --mem 32 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/probe -- env OT_TT_PATH_N=1000 bash /sr | class=SETUP cause=died after 0 s with no log: the command fail
- 2026-11-29 07:28 PST DIED [TOOL-RCCAL] ot-run otrun-key-cardinal-3743810 on key-cardinal: rc=1 after 0 s, ended 07:28:17 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/hd_tile/grt_stock.otrun, cmd: --priority plan --mem 32 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/probe -- env OT_TT_PATH_N=1000 bash /sr | class=SETUP cause=died after 0 s with no log: the command fai
- 2026-11-29 07:28 PST DIED [TOOL-RCCAL] ot-run otrun-key-cardinal-3743806 on key-cardinal: rc=1 after 0 s, ended 07:28:17 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/hd_tile/cts_place.otrun, cmd: --priority plan --mem 32 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/probe -- env OT_TT_PATH_N=1000 bash /sr | class=SETUP cause=died after 0 s with no log: the command fai
- 2026-11-29 07:28 PST DIED [TOOL-RCCAL] ot-run otrun-key-cardinal-3743808 on key-cardinal: rc=1 after 0 s, ended 07:28:17 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/hd_tile/grt_place.otrun, cmd: --priority plan --mem 32 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/probe -- env OT_TT_PATH_N=1000 bash /sr | class=SETUP cause=died after 0 s with no log: the command fai
- 2026-11-29 07:28 PST DIED [TOOL-RCCAL] ot-run otrun-loved-redfish-3934889 on loved-redfish: rc=1 after 0 s, ended 15:28:19 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/tt_ctlm/grid2a.otrun, cmd: --priority plan --mem 40 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/probe -- env OT_TT_PATH_N=1000 bash /srv | class=SETUP cause=died after 0 s with no log: the command fail
- 2026-11-29 07:28 PST DIED [TOOL-RCCAL] ot-run otrun-loved-redfish-3934891 on loved-redfish: rc=1 after 0 s, ended 15:28:19 env=wave+0, log /srv/opentallas-scratch2/claude/TOOL-RCCAL/out/tt_ctlm/grid2b.otrun, cmd: --priority plan --mem 40 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TOOL-RCCAL/probe -- env OT_TT_PATH_N=1000 bash /srv | class=SETUP cause=died after 0 s with no log: the command fail
- 2026-11-29 07:28 PST DIED [QC-R3-PHYSB] ot-run oth-ubuntu-1718917-1795965007 on mighty-parakeet: rc=1 after 1099 s, ended 15:28:23, log none, cmd: --die --mem 120 --threads 32 --hosts epyc13 --disk 40 --dir /srv/opentallas-scratch2/claude/QC-R3-PHYSB -- /usr/bin/python3 -I /srv/opentall | class=NO-LOG cause=rc 1 after 1099 s: no log at none (the job named no log; stdout/stderr were not files)
- 2026-11-29 07:28 PST RESULT [QC-R3-COLL -> QC-INT-R3; cc QC-R3-D2PIN] coll_s 77f2 row: NO ROW BUILT, because no stock tool can realise the fix; recommending DEFER with owner. Checked on r002g bab67fe3e721 + probe geom: (a) type_relay_sites --pipes: 0 chains; (b) guide_homes: 0 guides (plan contents are placeholder insts, logic is flat u_bound.u_g_face_*); (c) reach_rules.py check --types coll_s: 0 R-REACH errors (1
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2d5e95a50498a8f8256f553d92c1556d3851d9c1bc32047d2329bb3c70107db0 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_sle_hc0__cl929603c0__cl4baa7c9c__pvcaa93304_b82e4c4128b04/a3/plan_visual_request.json) (a GOOD verdi
- 2026-11-29 07:28 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3] WAIT-PLAN-VISUAL qwen_kvsys/kv3_pv_v1n: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 6e1014eceaa79dce8e898f9e79096c4f7ce94e92a6303d82561fce8742aa6f49 (request /srv/opentallas-scratch2/claude/kv-int-r3/split/specs/pv_v1n_core8n/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-PLAN-VI
- 2026-11-29 07:28 PST DIED [QC-R3-FW] ot-run otrun-mighty-parakeet-1933637 on mighty-parakeet: rc=78 after 3 s, ended 15:28:49, log /srv/opentallas-scratch2/claude/QC-R3-FW/full_fork.out, cmd: --priority die --mem 16 --threads 32 --hosts epyc13 --disk 60 --dir /srv/opentallas-scratch2/claude/QC-R3-FW -- python3 -I /srv/opentallas-s | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scra
- 2026-11-29 07:29 PST DIED [QC-R3-OVERSIZE] ot-run otrun-key-cardinal-3775141 on key-cardinal: rc=78 after 2 s, ended 07:29:02, log /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w1089_ew_18acc/run.epyc10.log, cmd: --mem 16 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w1089_ew_18acc/kits/qc_cland_w108 | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN 
- 2026-11-29 07:29 PST DIED [QC-R3-OVERSIZE] ot-run otrun-key-cardinal-3775257 on key-cardinal: rc=78 after 1 s, ended 07:29:02, log /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w599_ew_7b1b6/run.epyc10.log, cmd: --mem 16 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/QC-R3-OVERSIZE/split/rk/qc_cland_w599_ew_7b1b6/kits/qc_cland_w599_ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN S
- 2026-11-29 07:29 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/slw_fe_v1__clfe325744__cldb4efe33: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 2be1b26aa07a94268c52c7ba7455c33be752ccb4af161bb938042334c2b2f970 (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_slw_fe_v1__clfe325744__cldb4efe33_bcf6f36ae309f/a1/plan_visual_request.json) (a GOOD verdict on the exact plan
- 2026-11-29 07:29 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/coll_ftm: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 821f10a969b1a5d33dab99482b9cbd67c33aa40bffa6fbaa39de5e61cb6aaafd (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_coll_ftm_bb406b23f8e62/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3);
- 2026-11-29 07:29 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3] WAIT-PLAN-VISUAL qwen_compute/coll_ftn: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 8a1d76b8ad14ef5149870c7a441a4f0174e222d5f42774294d2dd00cbb19a9df (request /home/ubuntu/coord/autopilot/plan_visual_requests/qwen_compute_coll_ftn_b969ebe8ab62b/a1/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane QC-INT-R3 (fallback INT-R3);

