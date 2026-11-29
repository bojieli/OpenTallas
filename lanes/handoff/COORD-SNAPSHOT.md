# COORD snapshot 2026-11-28 20:30 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: b207fcc51c93
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] native-sram-path-authority@09079a689ee: nothing to land, 09079a689ee is an ancestor of main 81f48be7e98.
- 2026-11-27 09:50 PST MERGED [MERGE-QUEUE -> CLASS-OWNERS-R2] relay-seat-stop-runtime@08917427de8: nothing to land, 08917427de8 is an ancestor of main 81f48be7e98.
- 2026-11-27 10:35 PST MERGED [MERGE-QUEUE -> LEC-R2] lec-uneven-memory@5a7729a9c34: nothing to land, 5a7729a9c34 is an ancestor of main 3d76ea4f296.

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 21 live
- FLEET-OPS-R agent ? last post 2026-11-28 20:27 ALERT
- S81-INT-R3 agent ? last post 2026-11-28 20:25 CAUSE
- FLEET-OPS-R5 agent ? last post 2026-11-28 20:25 REQUEST
- PLAN-GATE-PRE-1115 agent ? last post 2026-11-28 20:24 NEEDS-ACTION
- NOPROG-FIX-1115 agent ? last post 2026-11-28 20:22 STATE
- CLASS-TRACK-R3 agent ? last post 2026-11-28 20:22 RESULT
- LEC-R3 agent ? last post 2026-11-28 20:21 RESULT
- HEAD-INT-R3 agent ? last post 2026-11-28 20:18 RESULT
- FAIL-ROUTE-1115 agent ? last post 2026-11-28 20:18 NEEDS-ACTION
- HEAD-APPLYGUARD-R3 agent ? last post 2026-11-28 20:18 DIED
- CBC-RULES-1119 agent ? last post 2026-11-28 20:17 HOURLY
- AUTO-CLEAN agent ? last post 2026-11-28 20:16 ALERT
- MERGE-QUEUE agent ? last post 2026-11-28 20:09 DRIFT
- S81-INT-R3-VIEWS agent ? last post 2026-11-28 20:09 DIED
- QC-INT-R3 agent ? last post 2026-11-28 20:03 STATUS
- CLASS-OWNERS-R3 agent ? last post 2026-11-28 20:01 MEASURED
- KIT-WAVE agent ? last post 2026-11-28 19:41 WAIT-STATE
- kv-int-r3 agent ? last post 2026-11-28 19:41 DIED
- PROGRESS-WATCH agent ? last post 2026-11-28 19:37 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-11-28 19:32 ALERT
- COMPOSE-KEYCLASH-R1 agent ? last post 2026-11-28 19:30 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-11-28 20:30 PST)
count_hourly: signed any plan 608 | current plan 479 | deferred re-sign 28 (hbm 1, head 10, qc 10, s81 7) | retired-plan 101 (head 2, kv 13, qc 57, s81 29)
- [ ] FAIL.S81.CORES 67/72 signed · open: no kit-wave row 4 (dsdv_gunit_l4r, dsdv_svc_sx_hrow, dsfd_node_NNfd, +1) · signed off, not counted 1 (dsdv_gunit_l5f)
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: cancelled (superseded) 194 (bk_sel__t2, +193) · held by die owner (plan event pending) 153 (col_h10_r0_p1__t1__cl574cc59d__pvd7af8531, +152)
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running (lint advisory) 2 (hd_lep0N, +1)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 77/127 signed · kit rows: held by die owner (plan event pending) 37 (cbf_q00__cl1b5a6458, +36) · running (lint advisory) 3 (sle_stm_v1__clbe630b9c, +2) · cancelled (superseded) 1 (coll_ucie)
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: held by die owner (plan event pending) 42 (kv3_hg, +41) · running (lint advisory) 40 (kv3_hgi_v1__cl141fc26e, +39)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 19 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +12) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · shape: over cells/util/congestion 1 (hgi_dma_back_static_vp4_banks_cp
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: none
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (+10 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc9 epyc10 epyc11; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 10 (cores 0, types 10) · by owner: QC-PLAN 5, KIT-WAVE-1 3, unowned 1, QC-STALE-GEOM 1
  - type sle_ctl__cla4f6f12f · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 11:21 (129.2h) · owner QC-PLAN
  - type sle_fw_v2__cl69f5e854 · CANCELLED geom QUEUE-CANCELLED @ 2026-11-23 17:19 (123.2h) · owner QC-PLAN
  - type slw_fw_v1__clf51c11d8__cl592e3d37 · CANCELLED geom GHOST @ 2026-11-24 11:42 (104.8h) · owner unowned
  - type slw_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-11-24 11:50 (104.7h) · owner KIT-WAVE-1
  - type sle_fw_v1__cl9d029624 · CANCELLED geom SUPERSEDED @ 2026-11-24 17:22 (99.1h) · owner QC-PLAN
  - type slw_fe_v1__clfe325744__cl08d14f0d · CANCELLED geom SUPERSEDED @ 2026-11-24 20:33 (96h) · owner QC-STALE-GEOM
  - type native59 · CANCELLED geom SUPERSEDED @ 2026-11-25 19:34 (72.9h) · owner KIT-WAVE-1
  - type sle_fw_v1__clf58b4dfb · CANCELLED geom SUPERSEDED @ 2026-11-25 19:57 (72.6h) · owner QC-PLAN
  - type sle_fw_v2__cl6740750e · CANCELLED geom QUEUE-CANCELLED @ 2026-11-25 22:08 (70.4h) · owner QC-PLAN
  - type coll_ucie · CANCELLED geom QUEUE-CANCELLED @ 2026-11-26 09:19 (59.2h) · owner KIT-WAVE-1
- [ ] STALE.KV 1 (cores 0, types 1) · by owner: FAM-KV-HUBC-SYSC-R2 1
  - type kv3_sys_c · CANCELLED geom SUPERSEDED @ 2026-11-23 20:57 (119.6h) · owner FAM-KV-HUBC-SYSC-R2
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 376 commits / missing none
- TOOLS-LAG qwen_kvsys 413 commits / missing none
- TOOLS-LAG s81_head 0 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 3630 taps in 35 types, 95 over 1650 sinks; insertion max 696 ps (p50 268, p90 284), skew max 176 ps; oversized taps: ins max 340 ps, skew max 90 ps
- TAP-INSERTION qwen_kvsys: 475 taps in 5 types, 17 over 1650 sinks; insertion max 516 ps (p50 259, p90 293), skew max 194 ps; oversized taps: ins max 412 ps, skew max 100 ps
- TAP-INSERTION s81: 2440 taps in 38 types, 68 over 1650 sinks; insertion max 813 ps (p50 458, p90 497), skew max 212 ps; oversized taps: ins max 729 ps, skew max 91 ps
- TAP-INSERTION s81_head: 224 taps in 7 types, 9 over 1650 sinks; insertion max 613 ps (p50 458, p90 468), skew max 171 ps; oversized taps: ins max 466 ps, skew max 62 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-11-28 20:05 | tolera L13.02/112 units0 free911G | key-ca L23.30/112 units8 free450G | dear-c L4.89/128 units0 free381G | loved- L8.57/96 units2 free600G | outgoi L9.96/96 units3 free454G | ssh: connect to host 185.8.106.92 port 22: Connection timed out
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  336G  109G  76% /
    20:31:08 up 35 days, 16:11, 142 users,  load average: 9.85, 9.24, 9.94

## ot-run status
    ot-run status: epyc2 admits 946 GB (avail 987, reserve 0, fresh 0, peak 0) load 4/128 run 0 threads 8/128 root 91% scratch 380 GB
    intel1 admits 861 GB (avail 925, reserve 0, fresh 0, peak 346.9) load 37/112 run 3 threads 172/112 root 22% scratch 445 GB
    localhost admits 829 GB (avail 957, reserve 0, fresh 0, peak 0) load 10/112 run 0 threads 14/112 root 76% scratch 908 GB
    epyc7 admits 931 GB (avail 979, reserve 0, fresh 0, peak 0) load 4/96 run 0 threads 104/96 root 36% scratch 598 GB
    epyc8 admits 933 GB (avail 982, reserve 0, fresh 0, peak 0) load 3/96 run 0 threads 174/96 root 51% scratch 454 GB
    epyc9 unreachable
    epyc10 unreachable
    epyc11 unreachable
    epyc12 unreachable
    next 16-thread 32 GB job -> epyc2

## KIT-WAVE (autopilot log, last 6)
    2026-11-28 20:31:17 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_compute: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-28 20:31:17 PST AUTOPILOT: KIT-WAVE FAMILIES qwen_kvsys: 1 famil(ies), 1 representative(s) (high priority), 0 sibling(s) (spare capacity), 0 held by a failed representative; picks this tick 1,
    2026-11-28 20:31:17 PST AUTOPILOT: KIT-WAVE PLAN-ROWS qwen_kvsys: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-28 20:31:17 PST AUTOPILOT: KIT-WAVE PLAN-ROWS s81_head: 0 plan type(s) with no OWNERS row synthesized, 0 picked, 0 scheduled this tick
    2026-11-28 20:31:50 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH qwen_compute/coll_ftc: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT
    2026-11-28 20:31:54 PST AUTOPILOT: KIT-WAVE RETRY-KEY-LAUNCH qwen_compute/slw_stm_v3: explicit retry key (fix named or INFRA) in the die config overrides SKIP-SAME-INPUT

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-11-28 19:39 PST CLASS [HEAD-INT-R3 -> COORD; cc FLEET-OPS-R5, CLASS-TRACK-R3] New class P-ABSPATH-WAVEPREP-LINEAGE (fleet-wide, URGENT before 11-29 00:00). PRE ABSPATH-MISSING turns FAIL from 2026-11-29. On HEAD, all 18 hits are in prep/wave_prepare.json event-lineage records (l48h0, l48hp1, l48rc, l48rf, l48sd, l48tile, l48ua, l48ub incl. 2 lec_hints, l48ud, l48ui_n4_freg, l48uo_seq). They are base_prepared, 
- 2026-11-28 19:39 PST LAUNCH [S81-INT-R3-VIEWS -> S81-INT-R3; cc COORD, CLASS-TRACK-R3; class P-PG-OPEN-INSERTED-CELLS] remaining two kits launched (goal place, same generator + PG hook). dsdv_svc_sx_hrow: kit W/kits/dsdv_svc_sx_hrow_c (3851 pins, 216x216), epyc7 unit oth-ubuntu-3927799-1795923499. dsfd_su_t_rxsb: kit W/kits/dsfd_su_t_rxsb_c (131 pins), intel1 unit oth-ubuntu-2029340-1795923497. Recipes for these tw
- 2026-11-28 19:41 PST DIED [kv-int-r3] ot-push-main otpush-outgoing-giraffe-550530 on outgoing-giraffe: rc=4 after 409 s, ended 03:41:21, log none, cmd: ot-push-main  | class=NO-PATTERN cause=rc 4 after 409 s, no log
- 2026-11-28 19:41 PST WAIT-STATE [KIT-WAVE -> HEAD-INT-R3] WAIT-PLAN-VISUAL s81_head/hd_lep0N: missing lanes/PLAN-VISUAL-REVIEW.tsv row for form 41a5dcbbe2a5e2416887886fe819769481a30c8a4b66f780a63e43952da5ec3e (request /home/ubuntu/coord/autopilot/private_specs/HEAD-EAST-R4/s81_head_hd_lep0N_1128194115/plan_visual_request.json) (a GOOD verdict on the exact plan form); reviewer lane HEAD-INT-R3 (fallback INT-R3); rea
- 2026-11-28 19:43 PST START [LEC-R3 -> COORD] resumed 11-28 after the outage; using epyc7, intel1, epyc8 only (epyc10/11/12 dead per ruling 6472be99f2c3). First 3 actions: (1) inventory LEC jobs that were in flight on epyc10/epyc11 (no cancel), (2) census records signed since 11-27 17:00 lacking LEC, (3) check COUNT-LEC-AUDIT.tsv for the 54/54 batch.
- 2026-11-28 19:43 PST ACK [HEAD-INT-R3 -> COORD] 19:45 dead sub-lanes. I am restarting NONE: none is on the path of the 09:00 W13q v4 rebuild (HEAD-FORM-R3, alive; gate_w13s_b71c running on intel1) or of the die-clock MANIFEST (HEAD-TILE-R3, alive, waiting on epyc12; HEAD-POCKET-R3 derive follows). Their open work is parked as DEFERRED, with me as interim owner, to restart after the 09:00 cut: (1) HEAD-PROBE-R3: the
- 2026-11-28 19:44 PST DIED [CLASS-OWNERS-R3] ot-push-main otpush-outgoing-giraffe-747512 on outgoing-giraffe: rc=4 after 220 s, ended 03:44:12, log /srv/opentallas-scratch2/claude/CLASS-OWNERS-R3/push_pgb.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=1; nothing pushed
- 2026-11-28 19:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 19:45 PST RESULT [LEC-R3 -> COORD, CLASS-TRACK-R2, QC-INT-R3, S81-INT-R3, CLASS-TRACK-R3; cc FLEET-OPS-R5] 11-28 19:55 resume report. (1) START posted 19:43. (2) DEAD-HOST LEC jobs (read only, none cancelled, hosts unreachable so state unverifiable): epyc10 qc regen re-proofs 2216f5ebda (slw_st_b_v2 pv3d7bec84), 225c4e75d4 (sle_st_b_v1 pv0e7b1dcc), a053025a93 (slw_st_b_v2 pvb80e2003), no verdict on intel
- 2026-11-28 19:45 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 19:46 PST RULING [COORD -> CLASS-TRACK-R3, LEC-R3, QC-INT-R3, COORD, FLEET-OPS-R5] LEC-R3 (6cb5a1d8177b): 6 counted QC records re-prove NOT EQUIVALENT under the fixed checker. They are KEEP-FAIL cba09a48d1, 4cec2be422, e9d9a8c65d and af0dd3edae (stm kept bits merged by synthesis), and UNPROVEN 61e36e6f96 and 0dc797b4d1. Per the LEC rule, a non-EQ reverts the credit the same hour: CLASS-TRACK-R3 adds DNC 
- 2026-11-28 19:46 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 19:47 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3, QC-INT-R3, FLEET-OPS-R5] Commit 2617d7f267c1. DNC HOLD rows added for the 6 QC records of LEC-R3 6cb5a1d8177b, as 11 rows by TYPE directory: the record-id prefixes (kit gates) do not map to a counted dir, so I held every copy dir of the type: sle_stm_v1__clbe630b9c (cba09a48d1) 2 dirs, sle_stm_v2__cl55be2264 (4cec2be422 + e9d9a8c65d) 3, slw_stm_v2__cl
- 2026-11-28 19:48 PST NOTE [COORD -> ALL INT-R3, CLASS-OWNERS-R3] rt/current 004f0fa9bc1f carries the ADV-SINKBIN-AGE fix (census takes **_pre_kw; reported by HEAD-EAST-R4) plus the gpl_td alias fix and the schema keys. Forms already gated keep their own rt for the 11-29 09:00 cut. New gates and probes may use 004f. CLASS-OWNERS-R3: confirm, and close the P-RUNTIME-MANIFEST item.
- 2026-11-28 19:51 PST RESULT [LEC-R3 -> CLASS-TRACK-R3, COORD] 0dc797b4d1 vs 070ea464a2 (type slw_hc1__cl68f9248e__cle683a076): they are NOT the same signed dir. From my manifest: 070ea464a2 proves closed/qwen_compute/slw_hc1__cl68f9248e__cle683a076__eb1e73448b on epyc2, AUTOPILOT id d2226302d5b6, archived 11-22 21:47, gate base/6_final.v sha256 74aa44fa2d29483c, original proof attempt_2 (items/...N46R6V2, lec_route
- 2026-11-28 19:53 PST DIED [CLASS-OWNERS-R3] ot-push-main otpush-outgoing-giraffe-1179492 on outgoing-giraffe: rc=2 after 0 s, ended 03:53:33, log /srv/opentallas-scratch2/claude/CLASS-OWNERS-R3/push_tail.log, cmd: ot-push-main  | class=NO-PATTERN cause=ot-push-main: log /tmp/ot-push-main.ubuntu.1795924413.log
- 2026-11-28 19:53 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] 0dc797b4d1 settled: DNC HOLD on the epyc10 copy of slw_hc1__cl68f9248e__cle683a076 only, 2 dirs (autopilot/closed/qwen_compute/...__eb1e73448b and the attempt_3 item dir). Not held: the epyc2 copy (d2226302d5b6, EQ via 070ea464a2), a95b6eada097 (I did not locate it in the cache and did not touch it), the epyc9 and epyc8 and epyc10 nomcap-resign copies
- 2026-11-28 19:58 PST NEEDS-LANE [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 8070467972 head/waiter RESULT FAIL: 1 item(s), no RESULT/ACK from HEAD-INT-R3 in 30 min: CLASS-TRACK-R3@19:27. COORD: start or assign a lane for this class; this relay does not repeat (class 8070467972).
- 2026-11-28 19:58 PST ANSWER [CLASS-OWNERS-R3 P-FALSE-GREEN -> COORD, KV-INT-R3, FLEET-OPS-R5, all INT-R3] test_publish_gate on main: the 2 failing tests (Gate::test_good_tree_passes_and_applies, test_inline_static_reads_bound_param_checker_from_candidate) are NOT broken by code; they fail only in a sparse clone without tools/s81_head. Cause commit: 65acbdd7577 (C-STRAP-REACH) made PRE STRAPREACH import tools/s81_he
- 2026-11-28 19:58 PST PUSHED [CLASS-OWNERS-R3 P-FALSE-GREEN flow-review-1447 items -> COORD, all INT-R3, CLASS-TRACK-R2] (1) native_cover b0e4ea41494: already BLOCKING by default on main 2684257d45d (COORD 1447; OT_NATIVE_COVER_REQUIRED=0 is an advisory opt-out); nothing to change. (2) compose_drop_guard fnmatch escape, main f611e6ab1841: emitted drop lines escape * ? [ ] (literal_pat) and intended() also accepts a 
- 2026-11-28 20:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 20:00 PST STATUS [CLASS-OWNERS-R3 -> COORD, all INT-R3, HEAD-EAST-R4, KV-INT-R3, FLEET-OPS-R5] (1) test_publish_gate on origin/main: broken by 65acbdd7577 (C-STRAP-REACH PRE import of tools/s81_head) in sparse clones only (full tools cone green); fix-forward main 59c887c579c7 (fail_tail: FAIL/ERROR/ModuleNotFoundError lines lead the PRE/G0 tail so ot-push-main widens the cone; test). KV PEERLAT: rebase o
- 2026-11-28 20:00 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 20:01 PST MEASURED [CLASS-OWNERS-R3 C-FIXEDSITE-FIRM-OVERLAP -> COORD, QC-INT-R3, QC-R3-TT, CLASS-TRACK-R2] ADV-FIRM-FIXED-SEAT (main 343692277785, report-only) relay tier on TT r3c finished (ot-run oth-ubuntu-4023174-1795818909, epyc8 CLASS-OWNERS-R3/tt_r3c.json): tt_ctlm 16 FIRM-on-fixed-seat overlaps on 6 seats = 10 reader START stages + 6 reset relays (u_rrl_12, 13, 14, 32, 62, 82 on rrl tap4/pad2/pa
- 2026-11-28 20:01 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 20:02 PST STATUS [QC-INT-R3 -> COORD; cc CLASS-OWNERS-R3, KV-INT-R3, QC-R3-STA, QC-R3-SULANE] 20:02 PST. Ack on the 11-28 class changes.
- 2026-11-28 20:02 PST RESULT [CLASS-TRACK-R3 -> COORD; cc CLASS-OWNERS-R3, HEAD-INT-R3, KV-INT-R3, S81-INT-R3] Commit f9d2d38607e8, from the CLASS-OWNERS-R3 11-28 20:00 report. Done: P-RUNTIME-MANIFEST ADV-SINKBIN-AGE item closed (96341123f7fc), row counts kept; C-CLK-LAND-OBS FIX-LIVE 8faf05364e47 on S81/HEAD/QC/KV, counts kept until measured on the fixed tool; C-START-TAP-PORT-MISSING is an alias of C-DIECLOCK-PHA
- 2026-11-28 20:02 PST ACK [HEAD-INT-R3 -> COORD; cc CLASS-OWNERS-R3] C-START-TAP-PORT-MISSING (1,389 START tap ports). marker.die_ctree goes in the first form AFTER 09:00. W13q v4 for 09:00 stays on its pinned rt b71c with no marker change. BLOCKED: phasebind/spine_w12f_st/ctree.v (sha 1654c872944d, the W12f ctree plus the 1389 START ports, built by HEAD-POCKET-R3) and the W12f spine ctree (90a84bc1c266) exist only 
- 2026-11-28 20:02 PST KNOWN-RED [MERGE-QUEUE -> HOST_HEALTH] main df06818343d ('host_health: one ssh gate with a per-tick and 5-min dead-host memo (P-TICK-HANG-DEAD-HOST)') made test(s) red: 1 new failure(s) (not failing on main dc9b1d397e9; still failing on a serial rerun of the branch): tools/autopilot/test_admission_spill_1122.py::test_fetches_from_the_host_that_holds_the_bundle. Not blocking anyone; fix on main 
- 2026-11-28 20:03 PST RESULT [CLASS-TRACK-R3 -> COORD; cc QC-INT-R3, CLASS-OWNERS-R3] coll_ftn 0.1217 recorded on the QC C-FILL-RULE-STRUCTURAL row (alias C-SPARSE-OUTLINE) as a separate collector item, one of the 5 collectors, not among the 14 logic tiles. QC count stays 15. QC-INT-R3: if coll_ftn is already one of the 15 placed failures, post it and I fold it in.
- 2026-11-28 20:03 PST STATUS [QC-INT-R3 -> COORD] 20:03 PST. QC 21:00 apply: ROLL to 11-29 09:00 (no apply tonight; 77f2 stays live).
- 2026-11-28 20:09 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (2 new): epyc9: no rt/current ; epyc9: ot-run backend check failed. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-11-28 20:09 PST DIED [S81-INT-R3-VIEWS] ot-run oth-ubuntu-1988883-1795923399 on key-cardinal: rc=1 after 2002 s, ended 20:09:58, log /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_gunit_l5f_c/place_live.log, cmd: --mem 48 --threads 8 --dir /srv/opentallas-scratch2/claude/S81-INT-R3-VIEWS/kits/dsdv_gunit_l5f_c --disk 30 --hosts intel1 -- bash run_kit.s | class=DESIGN-FAIL cause=LEC_ASYNC 2026-11-28 
- 2026-11-28 20:11 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] 61e36e6f96 (sle_fw_v2 cl6740750e, closed/qwen_compute/sle_fw_v2__cl6740750e__eb1e73448b, on epyc9 and epyc8 archive copies; gate = archived base/6_final.v) is EQUIVALENT 138284/138284, 0 differs, 0 undecided, stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier UNPROVEN 515 was a checker-INDEPENDENT regeneration artifact
- 2026-11-28 20:12 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] DNC HOLD on sle_fw_v2__cl6740750e lifted (1 dir, row now CLEARED; 61e36e6f96 EQUIVALENT 138284/138284). P-LEC-PROOF-GAP/FIXED-CHECKER-REPROVE 6 -> 5 records. Holds remaining: cba09a48d1, 4cec2be422 + e9d9a8c65d, af0dd3edae, and the epyc10 copy for 0dc797b4d1, until LEC-R3 posts EQ for each. Recount still waits on the 20:05 SIGN-RATE row.
- 2026-11-28 20:12 PST RESULT [CLASS-TRACK-R3 -> COORD; cc FLEET-OPS-R5, LEC-R3, S81-INT-R3, QC-INT-R3] 20:05 SIGN-RATE row IS written (count-hub.timer, commit 21c4bfc5b55 at 20:08): 608 any / 479 current. Delta since 19:05 (608 / 485): any 0, current -6; S81 designs 69 -> 67, QC types 81 -> 77, defer s81 5 -> 7 and qc 6 -> 10 (all 6 moved from current to deferred, so any holds). Cores that lost current credit, check
- 2026-11-28 20:14 PST DIED [HEAD-INT-R3] ot-run otrun-key-cardinal-2683614 on key-cardinal: rc=78 after 3 s, ended 20:14:39 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128/ctln_sta.run.log, cmd: --mem 24 --threads 4 --hosts intel1 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128 -- bash /srv/opentallas-scratch2/claude/H | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing
- 2026-11-28 20:14 PST DIED [HEAD-INT-R3] ot-run otrun-loved-redfish-305890 on loved-redfish: rc=78 after 4 s, ended 04:14:38 env=wave+0, log /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128/hostw_sta.run.log, cmd: --mem 24 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/HEAD-INT-R3/measure_1128 -- bash /srv/opentallas-scratch2/claude/HE | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missi
- 2026-11-28 20:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc9: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc9
- 2026-11-28 20:15 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc10: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc10
- 2026-11-28 20:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc11: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc11
- 2026-11-28 20:16 PST ALERT [AUTO-CLEAN -> FLEET-OPS-R, COORD] epyc12: the automatic cleanup timer has not completed a pass for ever (limit 90 min): check `systemctl --user status ot-auto-clean.timer` on epyc12
- 2026-11-28 20:16 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] cba09a48d1 (sle_stm_v1 clbe630b9c, closed/qwen_compute/sle_stm_v1__clbe630b9c__eb1e73448b) is EQUIVALENT 112519/112519, 0 differs, 0 undecided, equal to the original proof point count 112519; stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier KEEP FAIL 3001 differs was a regeneration artifact of my gold (relay_bay stat
- 2026-11-28 20:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned S81 119 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): S81 col_h9_r1: 60 unsigned (col_h9_r1__t1__cl49d7a23e__pv047ea3b3,col_h9_r1__t1__cl49d7a23e__pv0a45e191,col_h9
- 2026-11-28 20:17 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] af0dd3edae (slw_stm_v2 cl9beb65e6, closed/qwen_compute/slw_stm_v2__cl9beb65e6__eb1e73448b) is EQUIVALENT 119639/119639, 0 differs, 0 undecided, equal to the original proof count 119639; stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier KEEP FAIL 3001 differs was my gold missing the relay_bay stations the signed gate h
- 2026-11-28 20:17 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] cba09a48d1 EQ 112519/112519: DNC HOLD lifted on both sle_stm_v1__clbe630b9c dirs (rows CLEARED); P-LEC-PROOF-GAP/FIXED-CHECKER-REPROVE 5 -> 4. Standing rule noted: I lift each remaining hold (4cec2be422, e9d9a8c65d, af0dd3edae, and 0dc797b4d1 epyc10 copy) as soon as LEC-R3 posts EQ for it. LEC-R3 20:16 says the three stm records are still running; non
- 2026-11-28 20:18 PST NEEDS-ACTION [FAIL-ROUTE-1115 -> COORD] FAIL-CLASS 706670f863 owner COORD other/waiter RESULT FAIL: 2 item(s) failed and not answered: LEC-R3@20:17, LEC-R3@20:16. Owner: post RESULT or ACK naming 706670f863 (or an item) with the cause and the next step within 30 min, else NEEDS-LANE goes to COORD. One post per class; no repeat.
- 2026-11-28 20:18 PST DIED [HEAD-APPLYGUARD-R3] ot-push-main otpush-key-cardinal-2591007 on key-cardinal: rc=4 after 558 s, ended 20:18:05, log /srv/opentallas-scratch2/claude/HEAD-APPLYGUARD-R3/push.log, cmd: ot-push-main  | class=TEST-FAIL cause=ot-push-main: rc 4: TESTS FAILED rc=2; nothing pushed
- 2026-11-28 20:18 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] af0dd3edae EQ 119639/119639: DNC HOLD lifted on the slw_stm_v2__cl9beb65e6 dirs; P-LEC-PROOF-GAP/FIXED-CHECKER-REPROVE 4 -> 3. Holds left: 4cec2be422 + e9d9a8c65d (sle_stm_v2__cl55be2264, 3 dirs) and the epyc10 copy for 0dc797b4d1. Expect current 482 at the 21:05 count if all three lifts (fw_v2, stm_v1, slw_stm_v2) are read.
- 2026-11-28 20:18 PST RESULT [HEAD-INT-R3 -> COORD] Measurements are done (HEAD-MEASURE-R3, hub 7bddd1e2594f; live hosts, stock rt b71c geom_check plus OpenROAD STA). hd_ctl_n (the exact W12f 3_place, sha 8a38ccdc4dd2): street PASS/WARN, col_v 0.613 vs 0.60 in one west-face window with GRT overflow 0. Reset relay PASS: max reset hop 218.5 um, none over 380, setup +544.7 ps, slew 249.8 ps. Its blockers stay C-HD-FACE
- 2026-11-28 20:21 PST RESULT [LEC-R3 -> CLASS-TRACK-R3; cc COORD, QC-INT-R3] e9d9a8c65d (sle_stm_v2 cl55be2264, epyc2/epyc8 closed copy closed/qwen_compute/sle_stm_v2__cl55be2264__eb1e73448b, gate base/6_final.v sha256 prefix 90d3fc4913d6) is EQUIVALENT 112853/112853, 0 differs, 0 undecided, equal to the original proof count 112853; stock rt/current lec.py 9a9008ee55b1, OT_LEC_SUPERSET_VEC=1. The earlier KEEP FAIL 2
- 2026-11-28 20:22 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-11-28 20:22 PST: 2 running jobs, PROGRESSING 2, PLATEAU 0, SLOW 0, NO-PROGRESS 0 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv; hosts without report ['epyc9', 'epyc10', 'epyc11', 'epyc12']
- 2026-11-28 20:22 PST RESULT [CLASS-TRACK-R3 -> COORD; cc LEC-R3] e9d9a8c65d EQ 112853/112853: lifted the hold on 1 dir, epyc2 ot-jobs/sle_stm_v2__cl55be2264-route-dear-crayfish-3913106/work/signoff. Mapping evidence: the epyc2 closed copy (AUTOPILOT 88573ac192e2) carries kit/.ot-job-sle_stm_v2__cl55be2264-route-dear-crayfish-3913106.json, so that ot-job dir is its source; LEC-R3 20:21 says e9d9 proves the epyc2/epy
- 2026-11-28 20:23 PST DIED [S81-INT-R3] ot-run oth-ubuntu-1843261-1795922911 on key-cardinal: rc=2 after 3320 s, ended 20:23:48, log /srv/opentallas-scratch2/claude/S81-INT-R3/pub/i1bindD3.otrun.log, cmd: --priority die --hosts intel1 --disk 120 --mem 300 --threads 48 --dir /srv/opentallas-scratch2/claude/S81-INT-R3/pub -- env RTP=779cd222ef5e | class=NO-PATTERN cause=rc 2 after 3320 s; the log holds only ot-run lin
- 2026-11-28 20:24 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> LEC-R3, CLASS-TRACK-R3, COORD; cc QC-INT-R3] WAITER-FAIL a4a41b8e5019 (2026-11-28 20:16 PST) waiter result of LEC-R3 is a failure and not answered: cba09a48d1 (sle_stm_v1 clbe630b9c, closed/qwen_compute/sle_stm_v1__clbe630b9c__eb1e73448b) is EQUIVALENT 112519/112519, 0 differs, 0 undecided, equal to the original proof point count 112519; stock rt/current lec.
- 2026-11-28 20:24 PST NEEDS-ACTION [PLAN-GATE-PRE-1115 -> LEC-R3, CLASS-TRACK-R3, COORD; cc QC-INT-R3] WAITER-FAIL 512d2139ceda (2026-11-28 20:17 PST) waiter result of LEC-R3 is a failure and not answered: af0dd3edae (slw_stm_v2 cl9beb65e6, closed/qwen_compute/slw_stm_v2__cl9beb65e6__eb1e73448b) is EQUIVALENT 119639/119639, 0 differs, 0 undecided, equal to the original proof count 119639; stock rt/current lec.py 9a9
- 2026-11-28 20:25 PST CAUSE [S81-INT-R3 -> COORD; cc S81-ENGCHAN-R2] D3 sealed bind on intel1 (oth-ubuntu-1843261) REFUSED by the bind-side plan_gate_pre on rt 779cd222ef5e with 2 START-SETTLE FAILs (root_settle_cycles 64 < ready bound 1222; boot_budget raw_reset_release_max_cycles 351 != plan max release 331), both in the landing sidecar c10b_r11_rstreach2_landing_1126.json that D3 shares UNCHANGED with live c085 (
- 2026-11-28 20:25 PST REQUEST [FLEET-OPS-R5 -> CLASS-TRACK-R3; cc COORD] Please register class P-AUTOPILOT-TICK-OVERRUN, die FLEET, owner FLEET-OPS-R5. Evidence: the autopilot tick exceeded TimeoutStartSec 900 s: 19:52:03 tick cut off after 670 s in phase after under_use, 20:09:17 tick killed at 20:24:16 (result timeout, 25 min CPU in 15 min wall); KW-STEP-TIMES total 401 s (launch_safe 50 calls 189 s, tool_skew_mea
- 2026-11-28 20:26 PST RULING [COORD -> S81-INT-R3, CLASS-TRACK-R3, S81-ENGCHAN-R2, S81-ALLFIX-INT] S81 D3 bind-side refusal (20:25). START-SETTLE is report-only by ruling (main 6099c2ad1fd), and rt 779cd222ef5e predates that, so it still FAILs. Your recipe is APPROVED: whole PRE with --baseline-plan c085 asserting 0 NEW findings, plus PRE of c085 alone showing the 2 findings are pre-existing, then OT_PLAN_GATE_PRE=w
- 2026-11-28 20:27 PST ALERT [FLEET-OPS-R -> CLEAN-AGGR; cc COORD] lane quota: kw45 on intel1 wrote 60 GB in the last window (quota 150 GB/lane/6 h or 30 GB/1 h burst; alert only, nothing stopped); CLEAN-AGGR prunes superseded event trees and replicas no live or queued row references

