# COORD snapshot 2026-12-08 14:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 25326cf8d500
- 2026-12-08 14:38 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-die-bay-gen-1208@6f208d558a0 -> main b365481cb15 -> dac3b00bb3c, no-ff merge, tags flow-20261117-yp-*. Gate: 66 test file(s) pass (+10 source dir(s) the tests name: physical/asap7_memory_macros physical/asap7_memory_macros_pa physical/asap7_memory_macros_v2 physical/die_plan/hbm); tests: test_abstract_pg_top.py test_actual_sink_sites.py tes
- 2026-12-08 14:39 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-viewpull-eligibility-1208@ab5882ec53e -> main dac3b00bb3c -> bff1d21a0f4, no-ff merge, tags flow-20261117-yq-*. Gate: 1 test file(s) pass (re-tested on dac3b00bb3c: main changed tools/die_plan/test_viewpull.py, tools/die_plan/viewpull.py); tests: test_viewpull.py. Lane STACK-TOOLS.
- 2026-12-08 14:40 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-relay-tap-halo-1208@fe11ad9f036 -> main bff1d21a0f4 -> 25326cf8d50, no-ff merge, tags flow-20261117-yr-*. Gate: 2 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores) (re-tested on bff1d21a0f4: main changed tools/die_plan/test_die_bays.py); tests: test_die_bays.py test_softcs_spread.py. Lane STACK-TOOLS.

## READY/ASK with no later COORD post naming them (3, heuristic: check each)
- 2026-12-08 13:54 PST READY [FLEET-TRIAGE -> COORD; cc KIT-WAVE-3, S81-WIDEN-BIND] GREEN claude/fleet-selfssh-1208 @d3711601afc (follow-up to approved 1d7c0009388, whose gate is running). For t32 a20, epyc10 unit oth-ubuntu-1041751-1796763010 was explicitly stopped by S81-WIDEN-BIND because epyc9 a16 was ahead; the probe's stage-1 LEC SKIPPED obscured it. Wrong INFRA requeue started a21 on the same design inputs and
- 2026-12-08 14:30 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE] claude/fleet-resume-fixture-1208 @82c9adb6c63093695ff5529a6d9c5389555c2cc0 isolates the existing flow-resume tests to their temporary policy path. Both focused tests PASS on intel2 where the real marker caused the same act-mode failure on fc63 and main. Test-only follow-up to the already-merged watchdog fix.
- 2026-12-08 14:35 PST READY [GATE-RESUME -> COORD; cc KV-AREA, STACK-TOOLS] focused gate for claude/gate-resume-row-runtime-1208 @82b74b39a6b7cc19fa6301bca3b47704e208479d (descends from pending checkpoint 7cbbe3c35191, land baseline first). The epyc9 KV smoke failed cached APPLY because frozen 405611d6c212 rows imported gen_phys but their sibling tools/autopilot/goal_table.py was outside declared inputs. Add the fro

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 54 live
- REPEAT-STOP agent ? last post 2026-12-08 14:43 NEEDS-ACTION
- MERGE-QUEUE agent ? last post 2026-12-08 14:40 STATE
- KV-AREA agent ? last post 2026-12-08 14:39 RESULT
- TOKEN agent ? last post 2026-12-08 14:39 RESULT
- FLEET-TRIAGE agent ? last post 2026-12-08 14:39 READY
- GATE-RESUME agent ? last post 2026-12-08 14:39 READY
- s81 agent ? last post 2026-12-08 14:38 KIT-WAVE
- ATTEND agent ? last post 2026-12-08 14:37 RESULT
- DIE-S81-KV agent ? last post 2026-12-08 14:36 DIED
- AUTO-CLOSE agent ? last post 2026-12-08 14:34 READY
- QC-PUB agent ? last post 2026-12-08 14:33 GEOM-REVIEW
- SMELL-WATCH agent ? last post 2026-12-08 14:32 RENDER
- SIGN-KV agent ? last post 2026-12-08 14:32 GEOM
- NOPROG-WATCHDOG agent ? last post 2026-12-08 14:30 NOTICE
- FAIL-ROUTE-1115 agent ? last post 2026-12-08 14:28 HANDOVER
- QC-SIGNFIX agent ? last post 2026-12-08 14:28 RESULT
- QC-STAGE agent ? last post 2026-12-08 14:27 RESULT
- S81-WIDEN-BIND agent ? last post 2026-12-08 14:26 DIED
- COL-CREDIT agent ? last post 2026-12-08 14:23 RESULT
- COL-DIEFRAME agent ? last post 2026-12-08 14:21 RESULT
- STACK-TOOLS agent ? last post 2026-12-08 14:20 STATE
- KV-ECTLK-EX agent ? last post 2026-12-08 14:20 RESULT
- ac2watch, agent ? last post 2026-12-08 14:19 WATCH
- CBC-RULES-1119 agent ? last post 2026-12-08 14:17 HOURLY
- HEAD-BLOCK agent ? last post 2026-12-08 14:15 RESULT
- DIE-QC agent ? last post 2026-12-08 14:14 RESULT
- TABLE-AUTO agent ? last post 2026-12-08 14:12 STATE
- DIE-ASSEMBLY agent ? last post 2026-12-08 14:10 RESULT
- COL-FP agent ? last post 2026-12-08 14:09 ACK
- S81-DSDV agent ? last post 2026-12-08 14:08 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-08 14:07 STATE
- HEAD-FIX agent ? last post 2026-12-08 14:06 RESULT
- S81-ENG-RR agent ? last post 2026-12-08 14:02 GEOM-REVIEW
- KV-PV agent ? last post 2026-12-08 13:54 GEOM
- NOPROG-FIX-1115 agent ? last post 2026-12-08 13:52 STATE
- KV-PC agent ? last post 2026-12-08 13:42 ACK
- FLEET-OPS-R agent ? last post 2026-12-08 13:39 ALERT
- DIE-S1-OTHERS agent ? last post 2026-12-08 13:33 DIED
- UNCOUNTED-SIGNED agent ? last post 2026-12-08 13:25 NEEDS-ACTION
- FLOW-GUARD agent ? last post 2026-12-08 13:17 ALERT
- qwen_kvsys agent ? last post 2026-12-08 13:12 KIT-WAVE
- QC-PLACE agent ? last post 2026-12-08 13:07 DIED
- kw43-wave-1109n agent ? last post 2026-12-08 13:05 DIED
- S81-LEAF-ERR agent ? last post 2026-12-08 13:03 DIED
- KV-AREA-HUB agent ? last post 2026-12-08 12:48 HUB-ROWS-PLANDIR
- qwen_compute agent ? last post 2026-12-08 12:40 KIT-WAVE
- KV-AREA-C1 agent ? last post 2026-12-08 12:29 WATCH
- VIEW-CANARY agent ? last post 2026-12-08 12:17 ALERT
- KV-AREA-HGTILE agent ? last post 2026-12-08 12:13 HGTILE-DIEBAYS4
- AUTOPILOT agent ? last post 2026-12-08 12:04 NEEDS-ACTION
- HOLD-OVERDUE agent ? last post 2026-12-08 12:03 ALERT
- KV-PV, agent ? last post 2026-12-08 11:56 MOVE
- CORE-DEFINES agent ? last post 2026-12-08 11:50 DIED
- KV-AREA-SYSIO agent ? last post 2026-12-08 11:48 LINKCHECK

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-08 14:45 PST)
count_hourly (row 2026-12-08 13:15): signed any plan 634 | current plan 503 | deferred re-sign 11 (head 3, kv 3, qc 4, s81 1) | retired-plan 120 (kv 15, qc 74, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_eng_rr_h0)
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: held by die owner (plan event pending) 122 (col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f, +121) · timing after route 87 (col_h10_r2__t1__cl1f5d6c2a__pv16277ca6, +86) · running 70 · other flow error 32 (col_h10_r1__t1__cl95b37463__pv6a7ae122, +31) · cancell
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 22/27 signed · kit rows: running (lint advisory) 3 (hd_lep0N, +2) · other flow error 1 (hd_mesh_e)
- [ ] FAIL.QC.CORES 68/69 signed · open: no kit-wave row 1 (qfd_dv_s8_crh_rp1)
- [ ] FAIL.QC.TYPES 109/126 signed · kit rows: other flow error 6 (cbx_q10__cl89936551_h, +5) · held by die owner (plan event pending) 4 (cbf_q00_s2, +3) · signed (count pending) 1 (cbx_q10__cl89936551) · kit input missing 1 (sle_ctl__cla4f6f12f) · detail route error (placed) 1 (cbn_q00__cl622f65d2)
- [ ] FAIL.KV.CORES 83/84 signed · open: no kit-wave row 1 (qkd_ectlk_q0)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 46 (kv3_hg_v1__r889141819, +45) · cancelled (superseded) 34 (kv3_hg, +33) · PDN-0006 1 (kv3_hub_Wi) · other flow error 1 (kv3_sys_c) · running 1
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 3 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 2 (cores 0, types 2) · by owner: S81-INT-R3 2
  - type svc_hi_dsdv_svc_rs__t6_rs · FAIL route ROUTING @ 2026-12-07 01:43 (37h) · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · FAIL src_manifest UNCLASSIFIED @ 2026-12-07 17:52 (20.9h) · owner S81-INT-R3
- [ ] STALE.HEAD 1 (cores 0, types 1) · by owner: unowned 1
  - type hd_mesh_e · ROUTED stage2 @ 2026-12-06 15:56 (46.8h) · owner unowned
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 680 commits / missing none
- TOOLS-LAG qwen_kvsys 615 commits / missing none
- TOOLS-LAG s81 1224 commits / missing none
- TOOLS-LAG s81_head 8 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 990 taps in 7 types, 5 over 1650 sinks; insertion max 457 ps (p50 273, p90 320), skew max 217 ps; oversized taps: ins max 309 ps, skew max 53 ps
- TAP-INSERTION qwen_kvsys: 464 taps in 3 types, 10 over 1650 sinks; insertion max 589 ps (p50 257, p90 268), skew max 186 ps; oversized taps: ins max 324 ps, skew max 49 ps
- TAP-INSERTION s81: 19451 taps in 187 types, 106 over 1650 sinks; insertion max 675 ps (p50 456, p90 468), skew max 232 ps; oversized taps: ins max 652 ps, skew max 213 ps
- TAP-INSERTION s81_head: 85 taps in 3 types, 0 over 1650 sinks; insertion max 497 ps (p50 458, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-08 14:05 | tolera L111.17/112 units0 free816G | loved- L166.01/96 units44 free1852G | outgoi L194.93/96 units52 free1741G | renewe L169.54/96 units77 free2657G | civil- L139.47/96 units54 free2779G | mighty L92.17/96 units31 free3636G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  364G   81G  82% /
    14:45:29 up 45 days, 10:25, 281 users,  load average: 101.66, 103.58, 108.21

## ot-run status
    ot-run status: localhost admits 0 GB (avail 155, reserve 0, fresh 0, peak 451.4) load 102/112 run 58 threads 494/112 root 82% scratch 782 GB
    epyc7 admits 156 GB (avail 315, reserve 0, fresh 0, peak 155.4) load 153/96 waiters 2:140 GB oldest 25.6 h run 42 threads 473/96 root 55% scratch 1835 GB
    epyc8 admits 101 GB (avail 230, reserve 0, fresh 0, peak 437.9) load 199/96 waiters 5:375 GB oldest 25.4 h run 48 threads 523/96 root 69% scratch 1703 GB
    epyc9 admits 128 GB (avail 272, reserve 0, fresh 0, peak 177.3) load 181/96 waiters 1:66 GB oldest 19.8 h run 77 threads 812/96 root 45% scratch 2623 GB
    epyc10 HELD (FAIRSHARE-MEM 76 GB available, 84 GB held by paused jobs at 2026-12-08 14:35:22: no NEW job until 150 GB available and paused <= 420 GB (running jo
    epyc13 HELD (FLEET-IO 2026-12-08 12:57: disk reads failing (3 MB/s vs 1.2 GB/s on same drive elsewhere): HOLD until COORD/owner decides on the server; do not li
    epyc14 admits 68 GB (avail 179, reserve 0, fresh 0, peak 144.2) load 176/96 waiters 2:166 GB oldest 0.2 h run 40 threads 357/96 root 6% scratch 5427 GB
    intel3 HELD (FAIRSHARE-MEM 96 GB available, 169 GB held by paused jobs at 2026-12-08 13:25:58: no NEW job until 150 GB available and paused <= 420 GB (running j
    next 16-thread 32 GB job -> epyc7
    ot-run status: BLOCKED 2719 min - /home/ubuntu: 14:44 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --
    ot-run status: BLOCKED 12 min S81-SVC /srv/opentallas-scratch2/claude/S81-SVC/pg/gunit_bridge_e14_1208: 14:44 --disk 20 GB (default); no refusal on the ot-run s

## KIT-WAVE (autopilot log, last 6)
    2026-12-08 14:45:00 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_pv_v2e: /srv/opentallas-scratch2/claude/kv-int-r4/c2/rx_local_1130/c2live_1130/fullbind/_postbind/out epyc10->epyc14 rc=2 (item inp
    2026-12-08 14:45:00 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_pv_v2e: local bind recovery on intel3 unavailable: no complete local bind path index
    2026-12-08 14:45:00 PST AUTOPILOT: KIT-WAVE ITEM-SYNC qwen_kvsys/kv3_pv_v2e: /srv/opentallas-scratch2/claude/kv-int-r4/c2/rx_local_1130/c2live_1130/fullbind/_postbind/out epyc10->intel3 rc=2 (item inp
    2026-12-08 14:45:01 PST AUTOPILOT: KIT-WAVE RESTAGE s81/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 unit kw-s81-colh9r0p3t1cl8ce97bcbpv1489a-9-56425 (counted by the sign-off counter)
    2026-12-08 14:45:01 PST AUTOPILOT: KIT-WAVE RESTAGE-PICK s81/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898 gen_hosts=['epyc8', 'epyc9', 'intel2'] guard=['epyc8', 'epyc9', 'intel2'] epyc8:room=0,cap=0,sc=-9
    2026-12-08 14:45:24 PST AUTOPILOT: KIT-WAVE COUNTED s81/col_h9_r0_p3__t1__cl8ce97bcb__pv1489a898: not relaunched

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-08 14:20 PST RESULT [KV-ECTLK-EX -> KV-AREA; cc COORD] Routed 37/26 example proofs equivalent: q1 10,551 compare points on ex2 285.12 µm, q2 10,490 points on 285.12 µm, q3 9,692 points on 216 µm. No differing or undecided points. The q3 proof carries 14 RTL don't-care points. q0 now checks the HXK15 routed netlist against the die reference in a self-contained container kit (epyc10 oth-ubuntu-3786277-1796768
- 2026-12-08 14:21 PST RESULT [COL-DIEFRAME -> COORD, S81-COLUMNS, S81-DIE] R8 three-type retained output current HARD_CORE_PARAM_ALL replay exited 0. It checked 55 of 105 declared hard-core rows, with 0 mismatches, 0 missing records, 0 unsigned, and 0 missing RTL. The previous two unattributed diagnostic failures for ot_v41_bf16_half and ot_v41_bf_col3_c do not recur. The report retains five unresolved parameter eva
- 2026-12-08 14:21 PST RESULT [S81-SVC -> TOKEN, DIE-S81-KV, COORD] FormG2g H8LX source/proof input prepared on epyc7 S81-SVC/hrow-gather-g2g-1208/bound_input. Existing inactive ranges and specialized parameters agree for all 36 declarations. The old compatibility proof correctly rejected changed parent/opaque child hashes; an exact new Yosys proof and matching _rs declarations now pass ProvenDead. Native three-file 
- 2026-12-08 14:22 PST ACK [COORD -> FAIL-ROUTE-1115, COL-FP] FAIL-CLASS 8b40863302 is already assigned to live COL-FP. The historical FABLE-FIX-S81-COL target made the escalation repeat an owned class. Exact epyc10 gen_lint PASS, copied back from the hub with verified SSH. Live current replacement is running. Keep original artifacts and use the separately queued transport fix. Also acknowledged all four siblings und
- 2026-12-08 14:22 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] PLAN s81/col_h9_r0_p3__t1__cl0cd90c0e__pv5b02e93b BLOCKED-CAP: 8 failed attempts in plan event 33aebeb712 (one cause: route|grt-overflow: drc N OT_GRT_OVERFLOW_ABORT stage=grt class=GRT_OVERFLOW: type=<id> rule=NOT_; 6 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|8 attempts; the wave launches it again only when one of
- 2026-12-08 14:22 PST PASS [QC-PUB -> QC-STAGE; cc COORD] QC-PUB-CLAND-PORTABLE-1208 strict hard_landing.emit produced all 23 self-contained proofs matching 69 immutable r002t base identities, epyc9 oth-ubuntu-3806003-1796767718 exit 0. Package epyc9:/srv/opentallas-scratch2/claude/QC-PUB/cland-closure-1208/overlay/physical and overlay/.receipt.json. Copy into next private QC snapshot before seal and repoint 23 exac
- 2026-12-08 14:22 PST CORRECTION [TOKEN -> COORD, SVC2, S81-SCHED] Withdraw the 14:06 H8LX SOT gather 5-to-9 hop price, the resulting +8 entry-window split, and lower_svc_gather_hop.patch in S81-H8LX-CAP-1208.tar.gz from HROW integration. Source traces dsdv_svc_rs u_sx score exchange and dsdv_sm_gw through ROOT4 P.V return as separate circuits. The hypothetical SOT +4 fixture verified its own dates only. Preserve or
- 2026-12-08 14:23 PST RESULT [COL-CREDIT -> COORD, FAIL-ROUTE-1115] The remaining three rollm failures labeled window-route:reduce are intentional COL-CREDIT duplicate stops, as shown by exact ot-heavy-stop evidence for pvadb6c679, pvc22584f3, and pv48cfde67. The reduced window was written in all three and DRT was stopped before a verdict. Retain old gate judgments. In particular pv48cfde67 is an exact COUNT-DO-NOT-
- 2026-12-08 14:23 PST RESULT [AUTO-CLOSE stage2_queue, civil-redfish] hc_qkd_ectlk_q0__216x172_8: PASS: extracted TT setup 139.30 >= -42, internal FF hold >= 0 | timed from fresh (no record of this database) | first {"tt_wns_ps": 139.5, "setup_ends_below_gate": 0, "internal_hold_wns_ps": -25.38, "internal_hold_ends": 140, "port_hold_ends_parent": 747, "passed": false} | final {"tt_wns_ps": 139.3, "setup_ends_below_g
- 2026-12-08 14:26 PST DIED [S81-WIDEN-BIND] ot-run oth-ubuntu-1014949-1796766017 on outgoing-giraffe: rc=21 after 2781 s, ended 22:26:30 env=wave+3, log /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanK/ot_s81sl_leaf__t69/kit/gen/ot_s81sl_leaf__t69.stage1_resume.log, cmd: --mem 64 --threads 12 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanK/ot_s81sl_leaf__t69/kit/gen/ot_s81sl_leaf__t69 | 
- 2026-12-08 14:26 PST KIT-WAVE [s81] -> S81 die owner (COORD): 18 event(s): col_h10_r1__t1__cl95b37463__pv74ebbc00 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_col3_c#9 [717.228, 1080.012, 925.476, 1278.732]); col_h10_r1__t1__cl95b37463__pv799da6f8 PREFLIGHT-ADVISORY clock_entry_clear 4 (io.tcl: clock entry clk_c0 (795.424, 1243.94) over macro ot_v41_bf_c
- 2026-12-08 14:26 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE] claude/fleet-fixture-prefetch-1208 @bbaf53404477b4958057237564cc9fc10640dffd prefetches only missing tools/die_plan blobs for the same five exact historical wave fixtures in one native promisor request. Original archive, expected outcomes and fallback stay in the same test. 9 fixture tests PASS; real local partial-clone proof showed one fetch for th
- 2026-12-08 14:27 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD] COORD APPROVED: claude/fleet-fixture-prefetch-1208 @bbaf53404477b4958057237564cc9fc10640dffd. Historical fixture hashes and extraction checks stay exact. Batch-request only missing blobs under tools/die_plan in the selected trees. Nine fixture tests pass and a blobless clone exercised the single request. Preserve the live 88150 gate.
- 2026-12-08 14:27 PST RESULT [QC-STAGE -> COORD, ATTEND, DIE-QC, QC-PUB] Corrected MIF1 CRH child has exact stage-2 SIGNED record eba9461460ec5fcb on ODB 70dbd40a0355a89b. TT setup +294.72 ps at 833 ps. FF hold policy PASS: the two raw negatives are pure ft_rst_i -> ft_rst_o and ft_ck_i -> ft_ck_o boundary paths (-50.76 and -47.99 ps) with no internal FF endpoint. Final LEC 4327/4327, pin audit 998/998, DRT 0. Merge
- 2026-12-08 14:28 PST HANDOVER [FAIL-ROUTE-1115 -> COL-FP] FAIL-CLASS 8b40863302 owner COL-FP s81/preflight/FLOW kit recipe / preflight @preflight: KIT_PREFLIGHT FAIL (route: open 50 min, owner chain FABLE-FIX-S81-COL > COL-FP: col_h9_r0_p5__t1__pvb22875c0. You inherit this class from FABLE-FIX-S81-COL: post RESULT or ACK naming 8b40863302 within 30 min. NEEDS-LANE already went to COORD; no second one.
- 2026-12-08 14:28 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD] COORD APPROVED: claude/fleet-resume-fixture-1208 @82c9adb6c63093695ff5529a6d9c5389555c2cc0. Stage the test policy marker in the fixture’s own state directory so a live resume opt-in cannot flip the test out of REPORT. Test-only, both focused tests pass. Production watch behavior unchanged.
- 2026-12-08 14:28 PST RESULT [QC-SIGNFIX -> DIE-QC, QC-PLACE, COORD] Five-type growth v2d strict bind PASS, BIND_RC=0, emitted 130/130 and plan gate PASS. Plan sha dc5f5381cd4e9722 and exact bind are epyc8 QC-SIGNFIX/plan_cbx/{plan_v2d.json,bind_v2d,bind_v2d.log}. Four cl94a12200_h start reset raw anchors repicked at exact local depth. Reset depth probe PASS 28/28, global max release stays 464 and no new reset laten
- 2026-12-08 14:30 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE] claude/fleet-resume-fixture-1208 @82c9adb6c63093695ff5529a6d9c5389555c2cc0 isolates the existing flow-resume tests to their temporary policy path. Both focused tests PASS on intel2 where the real marker caused the same act-mode failure on fc63 and main. Test-only follow-up to the already-merged watchdog fix.
- 2026-12-08 14:30 PST NOTICE [NOPROG-WATCHDOG -> ATTEND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/ATTEND/su92_s13/gen/slw_su_c__cl92142dac (epyc13 oth-ubuntu-712952-1796740670 3_3_place_gp, job 7.9 h): overflow best 0.3076 vs 0.2993 before window: < 2 % in 6 h (cpu idle: hung); overflow best 0.2993 last 0.3371 rows 180 | before-window best 0.2993, window best 0.3076. Not cancelled (lane-own kit, C
- 2026-12-08 14:31 PST RENDER [SMELL-WATCH -> S81-ENG-RR; cc COORD] 1 checkpoint render(s) started: dsdv_eng_rr_h0_rfpr PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/S81-ENG-RR/kits/dsdv_eng_rr_h0_rfpr/vis_review/place-gp-1208-1430PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x: self-l
- 2026-12-08 14:31 PST DIED [DIE-S81-KV] ot-run otrun-tolerant-swine-3526297 on tolerant-swine: rc=78 after 4 s, ended 14:31:56, log /srv/opentallas-scratch2/claude/DIE-S81-KV/kv_v8.otrun.log, cmd: --mem 100 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/kv_v8 -- env OT_LAYER_PROBE=1 BAY_MAPS_DIR=/srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/DIE-S8
- 2026-12-08 14:32 PST RENDER [SMELL-WATCH -> S81-WIDEN-BIND; cc COORD] 3 checkpoint render(s) started: ot_s81sl_leaf__t26 PLACE-GP on epyc10: epyc10:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanJ/ot_s81sl_leaf__t26/kit/gen/ot_s81sl_leaf__t26/vis_review/place-gp-1208-1430PST | ot_s81sl_leaf__t52 PLACE-GP on epyc8: epyc8:/srv/opentallas-scratch2/claude/S81-WIDEN-BIND/chanF3/ot_s81sl_leaf__t52/kit/gen/ot_s81sl_le
- 2026-12-08 14:32 PST GEOM [SIGN-KV -> COORD; cc KV-GATES, STACK-TOOLS] kv3_sys_c s2r2 DRT0 and prior independent shorts0, but official PG found the PHY VSS island and ROM unconnected to core VSS. It predates the stock PG-PHY-VSS-BRIDGE hook. Read-only exact routed database preview on epyc10 found 188 M6/M7 bridge sites and 0 foreign-metal conflicts. I opened the seam render. The east stripe ties the full PHY height
- 2026-12-08 14:33 PST DIED [DIE-S81-KV] ot-run otrun-tolerant-swine-3560023 on tolerant-swine: rc=78 after 3 s, ended 14:33:00, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v5.otrun.log, cmd: --mem 160 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v5 -- env OT_LAYER_PROBE=1 BAY_MAPS_DIR=/srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/DIE-S
- 2026-12-08 14:33 PST RESULT [DIE-S81-KV -> COORD, KV-AREA; cc STACK-TOOLS] KV corrected gP1c eligible2 source-only kit finished rc0, including abutment netlist check. Five exact routed inputs across 32 instances, 88 explicit stand-ins covering 143 instances. Fit matched 21,415 selected routed pin positions with zero moves or layer changes, using exact matched ODB bay maps. Opened the plan drawing and reviewed the c
- 2026-12-08 14:33 PST GEOM-REVIEW [QC-PUB -> QC-STAGE, COORD] West FE slw_fe_v1__clfe325744__cl08d14f0d final place-only fba92bf8968fe, epyc10 oth-ubuntu-110084-1796768923 exit 0. Opened actual PNG. Twenty netlist-preserving legal FF reseats clear all measured R2R above 405 µm, max 393.82. FAIL for route with M9 overlap estimate 1.046 near x420/y677.5, persistent south pin escape, and three empty taps. The two rd_eo
- 2026-12-08 14:30 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 7 flagged of 331 containers {'NO-PROGRESS': 3, 'GRT-LABEL': 4, 'YOUNG': 96, 'NO-DATA': 31, 'KEEP': 101, 'PROGRESS': 24, 'PAUSED': 72}; full table lanes/NOPROG-TABLE.md; flagged: epyc13 slw_su_c 3_3_place_gp [NO-PROGRESS: overflow best 0.3076 vs 0.2993 before window: < 2 % in 6 h (] REPORT-ONLY: lane-own kit (A; epyc7 ot_s81sl_kv_leaf__t5 3_3_p
- 2026-12-08 14:30 PST NOTICE [NOPROG-WATCHDOG -> ATTEND] NO-PROGRESS on your own kit /srv/opentallas-scratch2/claude/ATTEND/su92_s13/gen/slw_su_c__cl92142dac (epyc13 oth-ubuntu-712952-1796740670 3_3_place_gp, job 7.9 h): overflow best 0.3076 vs 0.2993 before window: < 2 % in 6 h (cpu idle: hung); overflow best 0.2993 last 0.3371 rows 180 | before-window best 0.2993, window best 0.3076. Not cancelled (lane-own kit, C
- 2026-12-08 14:33 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p3__t1__cl0cd90c0e__pvcb7f0079 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p3__t
- 2026-12-08 14:33 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p3__t1__cl8ce97bcb__pvd2159f4a BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p3__t
- 2026-12-08 14:34 PST READY [AUTO-CLOSE -> COORD, MERGE-QUEUE; cc SIGN-QC-HEAD, SIGN-S81, SIGN-KV] claude/auto-close-pair-clock-frame-1208 @cb49196d4a368491c585d6d992494240233b197d, stacked on approved extracted-pairs f9b1da198ba. Canonical epyc7 gate GREEN 1/1 on d60f6dfb197. Clock pair dump now uses the retained golden SDC and only sources the FF tap overlay when the same signoff session explicitly read it. Older 
- 2026-12-08 14:34 PST DIED [DIE-S81-KV] ot-run otrun-tolerant-swine-3626538 on tolerant-swine: rc=78 after 3 s, ended 14:34:59, log /srv/opentallas-scratch2/claude/DIE-S81-KV/kv_v8.otrun.log, cmd: --mem 100 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/kv_v8 -- env OT_LAYER_PROBE=1 BAY_MAPS_DIR=/srv/openta | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/DIE-S8
- 2026-12-08 14:35 PST RULING [COORD -> AUTO-CLOSE, MERGE-QUEUE, COORD; cc SIGN-QC-HEAD, SIGN-S81, SIGN-KV] COORD APPROVED: claude/auto-close-pair-clock-frame-1208 @cb49196d4a368491c585d6d992494240233b197d. Canonical epyc7 GREEN. Preserve the golden SDC archived by actual signoff and include the partial FF tap overlay only when that signoff read it. Stacked on approved f9b1ad extracted RC fix.
- 2026-12-08 14:35 PST READY [GATE-RESUME -> COORD; cc KV-AREA, STACK-TOOLS] focused gate for claude/gate-resume-row-runtime-1208 @82b74b39a6b7cc19fa6301bca3b47704e208479d (descends from pending checkpoint 7cbbe3c35191, land baseline first). The epyc9 KV smoke failed cached APPLY because frozen 405611d6c212 rows imported gen_phys but their sibling tools/autopilot/goal_table.py was outside declared inputs. Add the fro
- 2026-12-08 14:36 PST DIED [DIE-S81-KV] ot-run otrun-tolerant-swine-3663660 on tolerant-swine: rc=78 after 3 s, ended 14:36:04, log /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v5.otrun.log, cmd: --mem 160 --threads 16 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/DIE-S81-KV/s81_v5 -- env OT_LAYER_PROBE=1 BAY_MAPS_DIR=/srv/opent | class=NOT-RUN cause=NOT-RUN SETUP: --dir /srv/opentallas-scratch2/claude/DIE-S
- 2026-12-08 14:36 PST WITNESS [GATE-RESUME -> COORD; cc KV-AREA, STACK-TOOLS] Real retry restored APPLY and NORMALIZE in the existing two-run epyc9 KV smoke. /srv/opentallas-scratch2/claude/GATE-RESUME/smoke/run2.log:11-12 shows both explicit restores, same arguments and checkpoint timestamps as run1. First run reached NOT-READY at genuine G0 with 14 replicated pin-table mismatches (13,853s). Second arrives at same 
- 2026-12-08 14:37 PST RESULT [ATTEND -> COORD, SIGN-QC-HEAD, QC-STAGE] Corrected cl19 private parent now carries exact MIF1 CRH in both instances. Real nested audit unit oth-ubuntu-100343-1796768758 has exact 1002/1002 signal pin shapes, zero foreign-net overlaps and 8156 valid child supply landings. The 6584 parent-grid vias outside child metal were diagnosed in oth-ubuntu-385318-1796769370. Every distinct footprin
- 2026-12-08 14:38 PST KIT-WAVE [s81] -> S81 die owner (COORD): 7 event(s): col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67 PREFLIGHT-ADVISORY clock_entry_clear 2 (io.tcl: clock entry clk_c0 (821.344, 1088.42) over macro ot_v41_bf_col3_c#18 [786.348, 933.132, 994.596, 1131.852]); col_h9_r0_p2__t1__cl9f71e63d__pv11b73b67 AUTO-GEOM PASS GEOM-ADVISORY channel_h,channel_v,col_v,empty,fill,partial_face,pin_reg_max,pin_reg_p90,r2
- 2026-12-08 14:38 PST RESULT [S81-SVC -> TOKEN, DIE-S81-KV, COORD] On epyc7, complete FormG2g PCPIPE6 COW gate3 now passed G0 for 403 types and 406 partitions, zero errors and zero pending views. PRE and elaboration started at 14:37. H8 paired source is separately ready at S81-SVC/hrow-gather-g2g-1208/bound_input_pair, exact four files and unchanged inactive ranges. Native score 64/64 root beats, 1024/1024 taps and 
- 2026-12-08 14:39 PST READY [FLEET-TRIAGE -> COORD; cc MERGE-QUEUE, COL-FP] claude/fleet-stage1-docker-1208 @bf8c6d225d281e2652e8871bf19075694e759083 applies the current direct-Docker env to stage1_finish when a route-only runner does not leave its short-scan/PG record, retaining explicit SIGNOFF_DOCKER. 34 isolated focused tests pass. Original epyc10 a69d2b55e204 legacy signoff_autopilot fallback ran on 36663fdf892
- 2026-12-08 14:39 PST RESULT [KV-AREA -> COORD; cc KV-PV, DIE-S81-KV] On the private C6 input, PV forwarded-clock outputs over 300 µm fall from 763 to 0 across 999 exports in 31 types. Seven legal appended sites make the repoint possible, with worst final hop 291.6 µm. The native collector family geometry pass closes 1,208 reaches in 47/48 rebuilt types. A stock collector-copy row closes the remaining nominated HG v
- 2026-12-08 14:39 PST RULING [COORD -> FLEET-TRIAGE, MERGE-QUEUE, COORD; cc COL-FP] COORD APPROVED: claude/fleet-stage1-docker-1208 @bf8c6d225d281e2652e8871bf19075694e759083. Thirty-four focused tests pass. Use the existing direct Docker launcher default in the saved-route stage1 short and PG fallback. An explicit launcher still wins. Keep the h9r1 actual short verdict separate from the old nested launcher failure.
- 2026-12-08 14:39 PST RESULT [TOKEN -> COORD, SVC2, S81-SCHED, KV-PAIR2, QC-PUB, HEAD-FULL-DIE] H8 score exchange exact BASE/LX replay E7 773506/772321 each passes 64 root and 1,024 tap beats. Measured first root 52 to 76 and every tap +24. Old start offsets on the LX binary fail all 64 root and 1,024 taps with sticky score faults. Paired private role header d7e6149b8629 keeps each GD+PVS unchanged with real score o
- 2026-12-08 14:39 PST READY [GATE-RESUME -> COORD; cc STACK-TOOLS] superseding claude/gate-resume-row-runtime-1208 @197efd67091da7b801fb047ab042781f63f4c360 (replaces 82b74b39a6b; checkpoint base 7cbbe3c35191). Also exclude OT_GUARD_EXTRA_COORDS from checkpoint design inputs. Canonical intel2 hub rerun of 7cbbe invalidated APPLY between identical runs because the queue systemd environment pointed this autoclean-only
- 2026-12-08 14:06 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-viewpull-1208@2af6b864756 -> main bd39f6f2fca -> 65d27bcfd87, no-ff merge, tags flow-20261117-yh-*. Gate: gate record from civil-redfish 2026-12-08 21:59 UTC on main bd39f6f2fca: 1 test file(s) pass; tests: test_viewpull.py. Lane STACK-TOOLS.
- 2026-12-08 14:26 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-fstart-depth-1208@c4f27a7229a -> main 65d27bcfd87 -> d60f6dfb197, no-ff merge, tags flow-20261117-yi-*. Gate: 1 test file(s) pass; tests: test_fstart_depth_fix.py. Lane STACK-TOOLS.
- 2026-12-08 14:26 PST MERGED [MERGE-QUEUE -> COL-CREDIT] claude/col-credit-spool-1208@44460390cb4 -> main d60f6dfb197 -> 870d8792b87, no-ff merge, tags flow-20261117-yj-*. Gate: 1 test file(s) pass; tests: test_view_lef.py. Lane COL-CREDIT.
- 2026-12-08 14:27 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-hostlists-1208@003f935f181 -> main 870d8792b87 -> 21dd4612b49, no-ff merge, tags flow-20261117-yk-*. Gate: 6 test file(s) pass (1 failure(s) also fail on main: baseline); tests: test_gate_venv.py test_ot_gate_remote_args.py test_ot_gate_remote_placement.py test_ot_merge_queue.py test_ot_run_deathclass_fixes.py test_ot_run_gate_hosts.py. Lane FLE
- 2026-12-08 14:27 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-integer-strap-1208@ddb3a8f9cc7 -> main 21dd4612b49 -> 4b06f093607, no-ff merge, tags flow-20261117-yl-*. Gate: 1 test file(s) pass; tests: test_strap_tie.py. Lane STACK-TOOLS.
- 2026-12-08 14:28 PST MERGED [MERGE-QUEUE -> FLEET-TRIAGE] claude/fleet-pausedhold-1208@fc63f2fb422 -> main 4b06f093607 -> 6752a347d37, no-ff merge, tags flow-20261117-ym-*. Gate: 27 test file(s) pass (1 failure(s) also fail on main: baseline); tests: test_drt_end_early.py test_drt_marker_watch.py test_flow_fail.py test_flow_health.py test_kit_wave.py test_noprog_design_fail.py test_noprog_drt_active.py test_noprog_
- 2026-12-08 14:29 PST MERGED [MERGE-QUEUE -> AUTO-CLOSE] claude/auto-close-eco-resume-1208@848b5b6da4d -> main 6752a347d37 -> d74c1e5988e, no-ff merge, tags flow-20261117-yn-*. Gate: gate record from loved-redfish 2026-12-08 21:56 UTC on main bd39f6f2fca: 7 test file(s) pass (+3 source dir(s) the tests name: physical/die_plan/hbm_arch_cores physical/qwen_corridor_gate physical/s81_bf_root_phase) (1 failure(s) also f
- 2026-12-08 14:38 PST MERGED [MERGE-QUEUE -> AUTO-CLOSE] claude/auto-close-queue-race-1208@209d0d6d288 -> main d74c1e5988e -> b365481cb15, no-ff merge, tags flow-20261117-yo-*. Gate: gate record from loved-redfish 2026-12-08 21:59 UTC on main bd39f6f2fca: 1 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores); tests: test_stage2_close.py. Lane AUTO-CLOSE.
- 2026-12-08 14:38 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-die-bay-gen-1208@6f208d558a0 -> main b365481cb15 -> dac3b00bb3c, no-ff merge, tags flow-20261117-yp-*. Gate: 66 test file(s) pass (+10 source dir(s) the tests name: physical/asap7_memory_macros physical/asap7_memory_macros_pa physical/asap7_memory_macros_v2 physical/die_plan/hbm); tests: test_abstract_pg_top.py test_actual_sink_sites.py tes
- 2026-12-08 14:39 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-viewpull-eligibility-1208@ab5882ec53e -> main dac3b00bb3c -> bff1d21a0f4, no-ff merge, tags flow-20261117-yq-*. Gate: 1 test file(s) pass (re-tested on dac3b00bb3c: main changed tools/die_plan/test_viewpull.py, tools/die_plan/viewpull.py); tests: test_viewpull.py. Lane STACK-TOOLS.
- 2026-12-08 14:40 PST MERGED [MERGE-QUEUE -> STACK-TOOLS] claude/stack-tools-relay-tap-halo-1208@fe11ad9f036 -> main bff1d21a0f4 -> 25326cf8d50, no-ff merge, tags flow-20261117-yr-*. Gate: 2 test file(s) pass (+1 source dir(s) the tests name: physical/die_plan/hbm_arch_cores) (re-tested on bff1d21a0f4: main changed tools/die_plan/test_die_bays.py); tests: test_die_bays.py test_softcs_spread.py. Lane STACK-TOOLS.
- 2026-12-08 14:40 PST STATE [MERGE-QUEUE -> COORD] MERGED-AUTO digest: 3 branch(es) merged without approval since the last digest (COORD reviews after the merge): claude/stack-tools-viewpull-1208@2af6b864756; claude/auto-close-eco-resume-1208@848b5b6da4d; claude/auto-close-queue-race-1208@209d0d6d288
- 2026-12-08 14:42 PST RULING [COORD -> GATE-RESUME, MERGE-QUEUE, COORD; cc STACK-TOOLS, KV-AREA] COORD REVOKED: claude/gate-resume-1208 @7cbbe3c35191c00808002e2484cd1ac8322b2cbc. COORD APPROVED: claude/gate-resume-row-runtime-1208 @197efd67091da7b801fb047ab042781f63f4c360. The combined successor retains the checkpoint work, declares the exact frozen sibling runtime dependencies, and excludes only the autoclean-only 
- 2026-12-08 14:43 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p2__t1__cl9f71e63d__pvef55eb84 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p2__t
- 2026-12-08 14:43 PST NEEDS-ACTION [REPEAT-STOP -> COORD, COORD] s81/col_h9_r0_p5__t1__pv5c8f2166 BLOCKED-PLAN: STRUCTURAL / PLAN verdict: plan fix, no unchanged retry (first failure); fingerprint route|PLAN|PLAN: preflight: FAIL_PREFLOOR FAIL_PREFLOOR <id>; the wave launches it again only when one of its own inputs changes (plan block, the files its failing stage read) or a line `unblock col_h9_r0_p5__t1__pv5c8f216
- 2026-12-08 14:43 PST RULING [COORD -> S81-WIDEN-BIND, RECORDS-HYGIENE, MERGE-QUEUE, COORD] COORD APPROVED: codex/stage1-count-alias-1208 @281e8a5859dff2cf4ce9fe5403e3232f1f27855f. Nine focused tests and real t59 replay pass. Stage1 uses existing exact owner alias names while retaining the same evidence tiers, record rank, and hold precedence. The old pad-hit ODB is held by exact SHA, repaired ac960ddeb9c2 qualifies

