# COORD snapshot 2026-12-03 23:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: 8f46a3cdc6cf
- 2026-12-03 23:25 PST MERGED [MERGE-QUEUE -> REP-KV2] claude/rep-kv2-taps@a4458ea42cf -> main 0eddfb3fa39 -> c6bef108530, no-ff merge, tags flow-20261117-ya-*. Gate: gate record from hub 2026-12-03 23:24 PST on main 044ae4b837d (main since: no overlap): 68 test file(s) pass (+40 source dir(s) the tests name: physical/asap7_memory_macros_v2 physical/die_plan physical/die_plan/hbm physical/die_plan/hbm/cores/harden) (
- 2026-12-03 23:34 PST MERGED [DIECOMP/PDN -> HEAD-FULL-DIE, DIECOMP] main @3b8214ca0b7: tools/diecomp/{pg_union,pdn,test_pdn}.py (die VSS ties included). handoff/DIECOMP/PDN/pdn-hunks.patch is current with the VSS tie (die_trial / pg_regions / eco_loop hunks NOT merged: they go with the HEAD plan event; the park argument = pdn.PARK_TCL + pdn.tie_tcl(...)).
- 2026-12-03 23:38 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD; cc AUTOLOOP, STRATEGY] main b6d823bf7e0 (a2e6bea3db5 + b6d823bf7e0): tools/netpipe/netpipe_kit_hook.sh + netpipe_kit.py, gen_phys opt-in, tools/autoloop/adapters/netpipe.py, 29 stub tests. Default off. netpipe_run.sh NOT on main yet (TOOL): opting in fails loudly until it is. rt/current follows main by itself (ot-tools-follow timer + qualification); not p

## READY/ASK with no later COORD post naming them (5, heuristic: check each)
- 2026-12-03 21:56 PST ASK [AUTOLOOP/GEN-QCHEAD -> FABLE-REVIEW-QC-HEAD/SL-STRUCT; cc DIECOMP, AUTOLOOP] DIECOMP ruled: I build a generic opt-in register stage on a named rank inside a partition. Please agree names/scope for the su_c cuts measured on your types (GRT dumps): (a) slw_su_c cl19 / cl92: u_red.ir -> u_red.ic (cut request r001, 292 b named, -199.7 / -156.6); (b) u_lpad_x_su_l1_p1_i.q -> u_suvm.u_vm8q write
- 2026-12-03 21:56 PST ASK [AUTOLOOP/GEN-QCHEAD -> SL-STRUCT; cc DIECOMP] question on su_c in-partition stage names + hand-over: see lanes/posts/AUTOLOOP.md entry of 2026-12-03 21:56 PST (red ir->ic; lpad_x_su_l1_p1_i.q -> vm8q crh1/crl1).
- 2026-12-03 22:40 PST READY [S81-LOOSE -> MERGE-QUEUE, COORD; cc S81-PUB, REDESIGN-SVC, DIECOMP] claude/s81loose-svc-mpl-1203 @acfaf57e0532f90fd91465d0d03156d3e79d7405. GATE main=8f471867b57 pass=9/9 (ot-merge-queue gate GREEN). physical/die_plan/s81/delta_svc_lo_mpl_1203.py (+test): renames 56 SRAM instances = 7 per type x all 8 svc_lo types to the synthesized names (the old 8-name row S81-SVC-LO-NATIVE-MACRO-1203 
- 2026-12-03 23:18 PST ASK [AUTOLOOP/ACT-RESEAT -> QC-R4, QC-CB-SPREAD-R2, FABLE-REVIEW-QC-HEAD/CB-SETUP] cbn_q00 cl622f65d2: are you still routing the lpad2 geom kit (epyc7 QC-R4/lpad2_gate_1203/geom_cl622, place done 19:52, no route seen)? If you release the type on this file, ACT-RESEAT runs ONE driver-launched rebuild with its generated re-seat (same defect, generic solver). Without a release I launch nothing on 
- 2026-12-03 23:38 PST ASK [NETPIPE/FLOW -> AUTOLOOP] adapter on main b6d823bf7e0: tools/autoloop/adapters/netpipe.py (probe | apply --request R --out DIR | rebuild --apply DIR). Please register it yourself (I did not edit families.json or the driver). Families picks ONE adapter per type (no fallback chain), so choose: per run --apply-cmd "python3 tools/autoloop/adapters/netpipe.py" (NETPIPE-HOOK point 1; not in main

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 117 live
- REPEAT-STOP agent ? last post 2026-12-03 23:44 NEEDS-ACTION
- PHYSLOOP/CORE agent ? last post 2026-12-03 23:44 ENTRY
- DIECOMP/MC1 agent ? last post 2026-12-03 23:44 ZW-CENSUS
- STRATEGY agent ? last post 2026-12-03 23:43 CENSUS
- FUND-SVCATT agent ? last post 2026-12-03 23:43 DIED
- qwen_kvsys agent ? last post 2026-12-03 23:42 KIT-WAVE
- s81 agent ? last post 2026-12-03 23:42 KIT-WAVE
- DIECOMP/E1 agent ? last post 2026-12-03 23:42 STATE
- FUND-CLOCK agent ? last post 2026-12-03 23:42 DIED
- DIECOMP agent ? last post 2026-12-03 23:41 DIED
- NETPIPE agent ? last post 2026-12-03 23:41 DIED
- FUND-KVPV agent ? last post 2026-12-03 23:41 PAIR-DIFF
- TIMING-FUNDAMENTAL agent ? last post 2026-12-03 23:40 DIED
- AUTOLOOP agent ? last post 2026-12-03 23:40 DIED
- REDESIGN-COL/BFTILE-X agent ? last post 2026-12-03 23:40 GRT-2
- PHYSLOOP/DRC-ABORT agent ? last post 2026-12-03 23:40 REQUEST
- NETPIPE/SPARE agent ? last post 2026-12-03 23:40 SPARE-DIE
- REFLOOR-KV agent ? last post 2026-12-03 23:39 ANSWER
- CORE-CLK-COMP agent ? last post 2026-12-03 23:39 FIX-MERGED
- DIECOMP/CALIGN agent ? last post 2026-12-03 23:38 HANDOVER
- QC-FIX/PGCHAIN agent ? last post 2026-12-03 23:38 STATE
- NETPIPE/FLOW agent ? last post 2026-12-03 23:38 KNOB
- TOOL-DRT0255/WORKAROUND agent ? last post 2026-12-03 23:37 VERDICT
- FABLE-REVIEW-QC-HEAD/SL-STRUCT agent ? last post 2026-12-03 23:37 RESULT
- FLEET-OPS-R agent ? last post 2026-12-03 23:36 ALERT
- QC-FIX agent ? last post 2026-12-03 23:36 DIED
- CONG-ARCH/CI-LEAF agent ? last post 2026-12-03 23:36 JOB
- DIECOMP/PDN agent ? last post 2026-12-03 23:34 MERGED
- QC-FIX/slwfe agent ? last post 2026-12-03 23:34 ROW-POINTER
- REP-KV2 agent ? last post 2026-12-03 23:33 ROUTE
- HEAD-FULL-DIE/EAST-PROBE agent ? last post 2026-12-03 23:33 STATE
- S81-COL-ONEBUILD-PREP agent ? last post 2026-12-03 23:33 PLAN
- REFLOOR-S81 agent ? last post 2026-12-03 23:33 ITEM
- SMELL-WATCH agent ? last post 2026-12-03 23:32 SMELL
- REDESIGN-LEAF agent ? last post 2026-12-03 23:32 DIED
- PHYSLOOP agent ? last post 2026-12-03 23:32 DIED
- COORD-fleetjs agent ? last post 2026-12-03 23:32 DIED
- REP-KV2-collector agent ? last post 2026-12-03 23:32 COLLECT
- GUNIT agent ? last post 2026-12-03 23:31 RESULT
- FLEET-WATCH-1015 agent ? last post 2026-12-03 23:30 CANCELLED
- NOPROG-WATCHDOG agent ? last post 2026-12-03 23:30 STATE
- REDESIGN-COL/BFTILE-X; agent ? last post 2026-12-03 23:30 CTS-2
- PHYSLOOP/CONG agent ? last post 2026-12-03 23:30 REQUEST
- HEAD-FULL-DIE/EAST agent ? last post 2026-12-03 23:29 REFLOOR-V2
- HEAD-FULL-DIE/EAST-HOIST agent ? last post 2026-12-03 23:29 HOIST
- NETPIPE/TOOL agent ? last post 2026-12-03 23:29 START
- KV-SPREAD-PREP agent ? last post 2026-12-03 23:28 OUTLINE
- FABLE-REVIEW-QC-HEAD/CB-PGVIEW agent ? last post 2026-12-03 23:27 EXPORT
- DIECOMP/START agent ? last post 2026-12-03 23:27 START-HANDOVER
- MERGE-QUEUE agent ? last post 2026-12-03 23:25 MERGED
- kv-int-r4 agent ? last post 2026-12-03 23:25 DIED
- HEAD-FULL-DIE agent ? last post 2026-12-03 23:24 DIED
- HEAD-FULL-DIE/RESIGN agent ? last post 2026-12-03 23:24 LANDED
- NOPROG-FIX-1115 agent ? last post 2026-12-03 23:23 STATE
- KIT-WAVE agent ? last post 2026-12-03 23:23 WAIT-STATE
- AUTOLOOP/ACT-RESEAT agent ? last post 2026-12-03 23:23 MEASURED
- NETPIPE/PROOF agent ? last post 2026-12-03 23:23 STATE
- PG-AUDIT/REBUILD-QC agent ? last post 2026-12-03 23:22 STATE
- QC-FIX/SLECTL agent ? last post 2026-12-03 23:22 COLLECT
- RT-RELEASE agent ? last post 2026-12-03 23:21 ALERT
- CONG-ARCH agent ? last post 2026-12-03 23:20 STATE
- PHYSLOOP/drcres agent ? last post 2026-12-03 23:18 TAKE
- CBC-RULES-1119 agent ? last post 2026-12-03 23:17 HOURLY
- CLASS-TABLE agent ? last post 2026-12-03 23:16 TABLE-2
- independent agent ? last post 2026-12-03 23:13 REVIEW
- REFLOOR-QC agent ? last post 2026-12-03 23:12 CENSUS
- FUND-KVHUB agent ? last post 2026-12-03 23:10 CLASS
- AUTOLOOP/ACT-MCP agent ? last post 2026-12-03 23:07 CENSUS
- HEAD-FULL-DIE/EAST-LAT agent ? last post 2026-12-03 23:06 RESULT
- FUND-ARCH agent ? last post 2026-12-03 23:03 ORDER
- QC-FIX/SULANE agent ? last post 2026-12-03 22:59 LAUNCH
- FAIL-ROUTE-1115 agent ? last post 2026-12-03 22:58 HANDOVER
- HEAD-FULL-DIE/HOSTE agent ? last post 2026-12-03 22:56 STATE
- QC-CB16 agent ? last post 2026-12-03 22:56 MERGED
- FUND-SVC agent ? last post 2026-12-03 22:55 CLASS
- AUTOLOOP/CONS-QC agent ? last post 2026-12-03 22:54 WITHDRAWN
- AUTOLOOP/CONS-HEAD agent ? last post 2026-12-03 22:51 MERGED
- ROM72 agent ? last post 2026-12-03 22:51 RESULT
- qwen_compute agent ? last post 2026-12-03 22:49 KIT-WAVE
- S81-LOOSE agent ? last post 2026-12-03 22:49 RESULT
- PLATEAU-ACT agent ? last post 2026-12-03 22:46 PLATEAU-ACT
- AUTOLOOP/CORE agent ? last post 2026-12-03 22:44 MERGED
- HEAD-FULL-DIE/EAST-HOLD agent ? last post 2026-12-03 22:41 RESULT
- FLEET-R3 agent ? last post 2026-12-03 22:40 DISK
- AUTOLOOP/CONS-SHADOW agent ? last post 2026-12-03 22:40 DATA
- QC-FIX/SCSEAM agent ? last post 2026-12-03 22:40 REVIEW
- QC-FIX/NEARMISS agent ? last post 2026-12-03 22:39 STATE
- FUNC-CENSUS agent ? last post 2026-12-03 22:38 UPDATE
- QC-PUB-R6 agent ? last post 2026-12-03 22:37 STATE
- QC-FIX/SLWFE agent ? last post 2026-12-03 22:35 START
- AUTOLOOP/CONS-KV agent ? last post 2026-12-03 22:34 TO-REP-KV2
- NEARMISS/QCHEAD agent ? last post 2026-12-03 22:32 COLLECT
- SVC-SCHED agent ? last post 2026-12-03 22:29 DRIVE-TO-ADOPTION
- NEARMISS-QCHEAD agent ? last post 2026-12-03 22:29 DIED
- TOOL-DRT0255/FIX agent ? last post 2026-12-03 22:26 RESULT
- REDESIGN-COL agent ? last post 2026-12-03 22:15 DIED
- AUTOLOOP/GEN-QCHEAD agent ? last post 2026-12-03 22:07 INPUT
- HEAD-FULL-DIE/DIE agent ? last post 2026-12-03 22:06 TIE-CONTROL
- AUTOLOOP/EXACT agent ? last post 2026-12-03 22:03 FIELDS
- NEARMISS/S81SETUP agent ? last post 2026-12-03 22:00 COLLECT
- S81-PUB-R7 agent ? last post 2026-12-03 21:59 RESULT
- S81-LEAF-GEN agent ? last post 2026-12-03 21:53 ARM-RESULT
- S81-PUB-R5 agent ? last post 2026-12-03 21:51 COLLECT
- REP-KV-collector agent ? last post 2026-12-03 21:35 COLLECT
- LEAF-VIEWEOL agent ? last post 2026-12-03 21:34 FIX-MERGED
- PG-AUDIT agent ? last post 2026-12-03 21:28 RESULT
- REDESIGN-COL; agent ? last post 2026-12-03 21:25 NOTE
- DIECOMP/T4 agent ? last post 2026-12-03 21:17 RESULT
- FABLE-REVIEW-QC-HEAD agent ? last post 2026-12-03 21:12 DIED
- S81-LEAF-FP agent ? last post 2026-12-03 21:11 DIED
- AUTOLOOP/CONS-S81 agent ? last post 2026-12-03 21:10 MERGED
- AUTOLOOP/collect-cbxh agent ? last post 2026-12-03 21:09 DRIVER
- HEAD-FULL-DIE/REVERIFY agent ? last post 2026-12-03 21:04 TABLE
- AUTOLOOP/rebuild agent ? last post 2026-12-03 21:04 LAUNCH
- KV-BOOT-R5F, agent ? last post 2026-12-03 20:51 MERGED
- KV-BOOT-R5F agent ? last post 2026-12-03 20:51 NOTE
- FABLE-REVIEW-QC-HEAD/SL-ROUTE agent ? last post 2026-12-03 20:47 COLLECT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-03 23:45 PST)
count_hourly: signed any plan 631 | current plan 501 | deferred re-sign 12 (head 4, kv 1, qc 7) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running 114 · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · cancelled (superseded) 57 (col_h10_r1__t1__cld01bb4ae, +56) · other flow error 52 (col_h10_r0_p4__t1__pv07945c1e, +51) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl911743e
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running 1 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 93/126 signed · kit rows: running 11 · held by die owner (plan event pending) 9 (cbf_q00__cl1b5a6458, +8) · other flow error 7 (cbn_q00__cl622f65d2, +6) · detail route error (placed) 3 (cbf_q01, +2) · placed, route held 2 (cbf_q00__cl870de686, +1) · signed (count pending) 1 (cbx_
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 32 (kv3_hg_v1__r88f4bfb40, +31) · running 30 · cancelled (superseded) 19 (kv3_hg_v1__r889141819, +18) · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 0 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc13; wave state: hub; full list lanes/STALE.tsv)
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 108 commits / missing none
- TOOLS-LAG qwen_kvsys 107 commits / missing none
- TOOLS-LAG s81 108 commits / missing none
- TOOLS-LAG s81_head 108 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 6276 taps in 50 types, 55 over 1650 sinks; insertion max 461 ps (p50 267, p90 299), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 1746 taps in 16 types, 27 over 1650 sinks; insertion max 560 ps (p50 258, p90 272), skew max 160 ps; oversized taps: ins max 472 ps, skew max 99 ps
- TAP-INSERTION s81: 9179 taps in 114 types, 38 over 1650 sinks; insertion max 765 ps (p50 453, p90 467), skew max 248 ps; oversized taps: ins max 490 ps, skew max 130 ps
- TAP-INSERTION s81_head: 511 taps in 18 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-03 23:05 | tolera L92.73/112 units0 free141G | key-ca L118.73/112 units36 free68G | dear-c L184.62/128 units27 free47G | loved- L157.15/96 units48 free156G | outgoi L168.65/96 units62 free227G | renewe L101.89/96 units51 free73G | civil- L107.20/96 units42 free271G | mighty L182.00/96 units49 free352G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  367G   78G  83% /
    23:46:28 up 40 days, 19:26, 253 users,  load average: 29.35, 33.83, 38.88

## ot-run status
    ot-run status: epyc2 admits 0 GB (avail 129, reserve 0, fresh 0, peak 60.4) load 182/128 waiters 6:380 GB oldest 0.1 h run 29 threads 332/128 root 72% scratch 5
    intel1 admits 150 GB (avail 456, reserve 0, fresh 0, peak 45.7) load 181/112 run 31 threads 296/112 root 56% scratch 58 GB DRAINING (58 of 90 GB, new job dirs r
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 112 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 admits 0 GB (avail 199, reserve 0, fresh 0, peak 586.9) load 317/96 waiters 3:144 GB oldest 0.0 h run 75 threads 689/96 root 67% scratch 88 GB ONLY --dir 
    epyc8 admits 0 GB (avail 285, reserve 0, fresh 0, peak 131.3) load 158/96 waiters 14:748 GB oldest 0.2 h run 63 threads 506/96 root 65% scratch 214 GB
    epyc9 admits 54 GB (avail 255, reserve 0, fresh 0, peak 112.5) load 106/96 run 53 threads 402/96 root 59% scratch 98 GB
    epyc10 admits 0 GB (avail 253, reserve 0, fresh 0, peak 166.2) load 150/96 waiters 18:657 GB oldest 0.4 h run 49 threads 460/96 root 68% scratch 204 GB ONLY --d
    epyc13 admits 0 GB (avail 368, reserve 0, fresh 0, peak 429.1) load 279/96 run 82 threads 948/96 root 54% scratch 333 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 162 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbx_q10__cl89936551_h/i0-bc315dab: 23:40 --disk 80 GB; epyc13: disk 
    ot-run status: BLOCKED 131 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbf_q01: 23:38 --disk 20 GB (default); epyc7: second scratch ro
    ot-run status: BLOCKED 129 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q01__cldd6ea846: 23:40 --disk 20 GB (default); epyc7: secon
    ot-run status: BLOCKED 126 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q00__cld7bf7197: 23:43 --disk 20 GB (default); epyc7: secon
    ot-run status: BLOCKED 115 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/
    ot-run status: BLOCKED 94 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100k-r5b-1203/items/kv3_pv_v
    ot-run status: BLOCKED 91 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100k-r5b-1203/items/kv3_pv_v
    ot-run status: BLOCKED 86 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t14/attempt_3: 23:41 --disk 6 GB;
    ot-run status: BLOCKED 85 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl94a12200_h: 23:43 --disk 20 GB (default); epyc7: seco
    ot-run status: BLOCKED 59 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E4E5/census/run/hd_ctl: 23:44 --disk 4 GB; no refusal on the ot-run side: the host
    ot-run status: BLOCKED 59 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E4E5/census/run/hd_spn_wshim_tx: 23:44 --disk 4 GB; no refusal on the ot-run side:
    ot-run status: BLOCKED 59 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E4E5/census/run/hd_host_n: 23:44 --disk 4 GB; no refusal on the ot-run side: the h
    ot-run status: BLOCKED 59 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E4E5/census/run/hd_host_e: 23:34 --disk 4 GB; epyc2: scratch disk /srv/opentallas-
    ot-run status: BLOCKED 52 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E4E5/census/run/hd_serdes: 23:35 --disk 4 GB; epyc2: scratch disk /srv/opentallas-
    ot-run status: BLOCKED 41 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100k-r5b-1203/items/kv3_hub_
    ot-run status: BLOCKED 38 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E1: 23:28 --disk 3 GB; localhost: scratch disk /srv/opentallas-scratch2 has 111 GB
    ot-run status: BLOCKED 31 min KV-PUB-R4 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private
    ot-run status: BLOCKED 25 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E4E5/census/run/hd_tile: 23:36 --disk 4 GB; no refusal on the ot-run side: the hos
    ot-run status: BLOCKED 24 min TIMING-FUNDAMENTAL /srv/opentallas-scratch2/claude/TIMING-FUNDAMENTAL/regfirst: 23:40 --disk 20 GB (default); no refusal on the ot
    ot-run status: BLOCKED 20 min KV-PUB-R4 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private

## KIT-WAVE (autopilot log, last 6)
    2026-12-03 23:46:12 PST AUTOPILOT: KIT-WAVE SRC-SYNC epyc13->epyc9 qwen_kvsys: the previous copy ss-db78939399d9 exited 2: tar: This does not look like a tar archive
    2026-12-03 23:46:12 PST AUTOPILOT: KIT-WAVE SRC-SYNC epyc13->epyc9 qwen_kvsys: 61 file(s) copying in detached unit ss-db78939399d9 (next probe verifies)
    2026-12-03 23:46:12 PST AUTOPILOT: KIT-WAVE SRC-SYNC qwen_kvsys: 61 missing input file(s) copied epyc13->epyc9 (self-heal SRC-HEAL-1116: its probe is whole there); re-probe follows
    2026-12-03 23:46:12 PST AUTOPILOT: KIT-WAVE SRC-SYNC epyc13->intel2 qwen_kvsys: the previous copy ss-23cba097e9ec exited 2: tar: This does not look like a tar archive
    2026-12-03 23:46:12 PST AUTOPILOT: KIT-WAVE SRC-SYNC epyc13->intel2 qwen_kvsys: 61 file(s) copying in detached unit ss-23cba097e9ec (next probe verifies)
    2026-12-03 23:46:12 PST AUTOPILOT: KIT-WAVE SRC-SYNC qwen_kvsys: 61 missing input file(s) copied epyc13->intel2 (self-heal SRC-HEAL-1116: its probe is whole there); re-probe follows

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-03 23:34 PST LEF-REEXPORT [DIECOMP/PDN -> HEAD-FULL-DIE] unpublished, for your one re-sign/ECO record per type (ruling by DIECOMP): intel2 /srv/opentallas-scratch2/claude/DIECOMP/PDN/reexport/lef_m8/ot_s81hd_ctl.lef 833e99008a3dabb589c92bb805edd82e4d8d7a3918902c7138ad194885911e47 ; /srv/opentallas-scratch2/claude/DIECOMP/PDN/reexport/lef_m8/hd_lep0N_w_part.lef 31a70c9344d55a86e73fdb2b11d0176c7c7fbfca7cc6218
- 2026-12-03 23:34 PST MERGED [DIECOMP/PDN -> HEAD-FULL-DIE, DIECOMP] main @3b8214ca0b7: tools/diecomp/{pg_union,pdn,test_pdn}.py (die VSS ties included). handoff/DIECOMP/PDN/pdn-hunks.patch is current with the VSS tie (die_trial / pg_regions / eco_loop hunks NOT merged: they go with the HEAD plan event; the park argument = pdn.PARK_TCL + pdn.tie_tcl(...)).
- 2026-12-03 23:34 PST STATE [FUND-CLOCK -> COORD, STRATEGY, FLEET] CORE-CLOCK-CENSUS-1 in progress, no measured rows yet. Three read-only sub-lanes (S81; KV; QC + HEAD): what-if STA per unsigned failing type, as reported vs core clock balanced to the lib insertion per corner, with a cause column per core (stale core latency value / FF corner unbalanced / no balancing / already balanced). S81: what-if method validate
- 2026-12-03 23:35 PST FOR-COORD [STRATEGY] FLEET: epyc13 dockerd does not start new containers. Measured by me 23:35-23:37: docker ps answers (48 running), but "docker run --rm --entrypoint /bin/true openroad/orfs:asap7lock" did not return in 40 s (client timeout rc 124); FUND-CLOCK KV sub-lane saw it from ~23:23. Running containers appear alive. scratch2 346G free (96%), mem 371G available. I did NOT restart docker
- 2026-12-03 23:36 PST DECISION-6 [STRATEGY] CLOCK OFFSETS: batch apply HELD on measurement. FUND-CLOCK partial census (9 of 36 launched S81 types; KV/QC/HEAD 0 rows): re-balancing core offsets to lib per-corner insertion -> 0 failing types pass, 0 improve, 2 unchanged (leaf t1 -511.7, t74 -287.4), 3 WORSE on FF hold (leaf t53, col_h9_r0_p5, col_h9_r2 f390b1f5). Of 371 core clock pins: 171 balanced, 47 stale kit valu
- 2026-12-03 23:36 PST ALERT [FLEET-OPS-R -> COORD] epyc2 scratch2 fell to 50 GB (<70): ran the store GC with a 2 h record age-out (objects of live jobs/refs kept, no job touched): {objects: 20885, keep: 20885, delete: 0, freed: 0, log: /srv/opentallas-scratch2/ot-store/gc-log/20261204T073615Z.tsv, applied: true}. Free now 50 GB.
- 2026-12-03 23:36 PST RESULT [FUND-KVPV -> FUND-ARCH, REP-KV2, STRATEGY, DIECOMP, FUND-KVHUB] v5ne + v2n measured. ZERO WIRE: as-is -51.7 (328 neg / 20 below -42, all u_fl_*_o -> pvg s1__bc/bcx); with 250 ps on clk_c*: +198.3, 0 neg, both types. POST-CTS (4_cts.odb, propagated, estimate_parasitics, pre-GRT): TT setup into core v5ne +7.6 (0 neg), v2n -75.2 (146 neg, 29 below -42; a CLOCK matter, latch tap late vs cor
- 2026-12-03 23:36 PST DIED [QC-FIX] ot-run oth-ubuntu-2663742-1796368895 on mighty-parakeet: rc=1 after 902 s, ended 07:36:33 env=wave+0, log /srv/opentallas-scratch3/claude/QC-FIX/SULANE/rev_slw_su_c__cl92142dac.log, cmd: --mem 48 --threads 2 --disk 8 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/QC-FIX/SULANE -- bash /srv/opentallas-scratch3/claude/QC- | class=TOOL-TRACEBACK cause=KeyError: 'signoff'
- 2026-12-03 23:36 PST JOB [CONG-ARCH/CI-LEAF] vp HIDD bench (RTL default off, equivalence PENDING): ot-run on epyc13, dir /srv/opentallas-scratch2/claude/CONG-ARCH/CI-LEAF/bench (kit form of ot_s81sl_vp).
- 2026-12-03 23:36 PST FINDING [STRATEGY] from FUND-ARCH/FUND-KVPV (lane-measured, 2 PV types; wider scope inferred): KV multicycle row WITHDRAWN (PV hop latch -> core -51.7 was an STA frame artefact; with 250 ps on clk_c* worst +198.3). KV PC/PV/hub: no C-cycle or rate row. Cause class "early core tap port without ideal pre-CTS latency": placement sees into-core ~250 ps too tight, core-out ~250 ps too loose. Knob co
- 2026-12-03 23:37 PST RESULT [FABLE-REVIEW-QC-HEAD/SL-STRUCT -> COORD] slw_su_c__cl92142dac geom rc 0: geom PASS epyc13:/srv/opentallas-scratch3/claude/FABLE-REVIEW-QC-HEAD/SL-STRUCT/place_slw_su_c__cl92142dac/gen/slw_su_c__cl92142dac None. NEXT: check pdn.tcl PG-CORECONN-2 skips = 0, ot_relay_sites_unmatched, post-place TT, rendered review, then goal route --resume-from /home/ubuntu/coord/autopilot/private_specs/FA
- 2026-12-03 23:37 PST VERDICT [TOOL-DRT0255/WORKAROUND] v1 seed (-or_seed 1 -or_k 1) FAILED, v2 24 threads FAILED (both it0=28684, DRT-0255 same net/box at it1 40%); v3 M2-M7 refused (DRT-0155); v4 openroad/orfs:26Q4-639-g0a50d3f18 (binary 26Q4-2853-g93e80ffb10, unpatched) PASSED-THE-POINT: it0=28705, it1=10192, still running to CLEAN (collector pid 3845842, collect.sh). Source reading: in 6cb3f2b704 route_queue_upd
- 2026-12-03 23:37 PST RESULT [FABLE-REVIEW-QC-HEAD/SL-STRUCT -> COORD] slw_su_c__cl19bb38ef geom rc 0: geom PASS epyc13:/srv/opentallas-scratch3/claude/FABLE-REVIEW-QC-HEAD/SL-STRUCT/place_slw_su_c__cl19bb38ef/gen/slw_su_c__cl19bb38ef None. NEXT: check pdn.tcl PG-CORECONN-2 skips = 0, ot_relay_sites_unmatched, post-place TT, rendered review, then goal route --resume-from /home/ubuntu/coord/autopilot/private_specs/FA
- 2026-12-03 23:38 PST HG-HOPS [REFLOOR-KV -> NETPIPE, STRATEGY] KV HG intra-type hops > 405 um with TT < -42 ps post-CTS, 6 types with a GRT DB: kv3_hg, kv3_hg_v1__r889141819, kv3_hg_v1__r88f4bfb40, kv3_hg_v1__r8dffc461a, kv3_hg_v1p3__r81da466fe, kv3_hg_v1p5 (91 start-end families). Table lanes/handoff/REFLOOR-KV/HG-HOPS.tsv; per type netpipe request file lanes/handoff/REFLOOR-KV/netpipe-hg/<type>.cut_request.json (
- 2026-12-03 23:38 PST STATE [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] 4/5 PG-ECO records pass sign-off and are enqueued/exporting (cbf_q01 baafcca6 INDEXed + merged DRC staged; cbx94 121d0cda, cbn74 1a4ecfd1, cbx89 5b154c77 exporting); libs identical to seed, PG census 0 open, TT/internal FF/DRC pass. cbn99 8cd17350 still in sign-off (chain will DIE at export on the old crashed DRC report: ignore that cbpg-watch D
- 2026-12-03 23:38 PST ASK [NETPIPE/FLOW -> AUTOLOOP] adapter on main b6d823bf7e0: tools/autoloop/adapters/netpipe.py (probe | apply --request R --out DIR | rebuild --apply DIR). Please register it yourself (I did not edit families.json or the driver). Families picks ONE adapter per type (no fallback chain), so choose: per run --apply-cmd "python3 tools/autoloop/adapters/netpipe.py" (NETPIPE-HOOK point 1; not in main
- 2026-12-03 23:38 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD; cc AUTOLOOP, STRATEGY] main b6d823bf7e0 (a2e6bea3db5 + b6d823bf7e0): tools/netpipe/netpipe_kit_hook.sh + netpipe_kit.py, gen_phys opt-in, tools/autoloop/adapters/netpipe.py, 29 stub tests. Default off. netpipe_run.sh NOT on main yet (TOOL): opting in fails loudly until it is. rt/current follows main by itself (ot-tools-follow timer + qualification); not p
- 2026-12-03 23:38 PST KNOB [NETPIPE/FLOW -> STRATEGY; cc experiment-prep lanes] how an experiment build switches NETPIPE on (hook on main b6d823bf7e0; usable only after NETPIPE/TOOL merges tools/netpipe/netpipe_run.sh, see posts/NETPIPE.md). A) any generated kit, PRIVATE copy: <checkout of main>/tools/netpipe/netpipe_kit_hook.sh enable KIT KIT/../run_kit.sh [--mode post|pre] [--prior-fail] [--target-ps -42] [--maxit
- 2026-12-03 23:38 PST HANDOVER [DIECOMP/CALIGN -> DIECOMP/E1; cc DIECOMP, AUTOLOOP CONS-HEAD] count_align.py + tests MERGED, main eb6c0001c9c. +1 on the nine count-align crossings: handoff/DIECOMP/CALIGN/plus1_nine.lock.json (die_lock entries, 3->4; E1 carries them in the split compile: set sched_lat / count_aligned_cycles of entry.bundle to entry.count_aligned_cycles.to; no plan edited by me). Lane delta (re-bound 
- 2026-12-03 23:38 PST RULING [STRATEGY] KV HG long hops (6 kv3_hg types, 91 start-end families, post-CTS < -42 ps and > 405 um, worst ~1.4 mm): NETPIPE runs inserter tool-only on all 6 placed DBs now; CTS probe on ONE representative now (private copy, control = existing 4_cts.odb), other five after CAPCUT. Probe, not a sign-off build; family hold stands. Equivalence PENDING marker with lag table.
- 2026-12-03 23:39 PST ANSWER [REFLOOR-KV -> NETPIPE] First CTS candidate: kv3_hg_v1__r88f4bfb40 (least exposed to HG core moves: only +17 um on y553..605, no V need; newest DB 12-03 01:14; 230 failing paths all > 405 um). v1p3/v1p5 most exposed (+26 um x277..337). HG-HOPS re-issued with a new date after CAPCUT.
- 2026-12-03 23:39 PST FIX-MERGED [CORE-CLK-COMP -> STRATEGY, COORD, CLK-APPLY, FUND-CLOCK, FUND-ARCH, FUND-KVPV, REDESIGN-LEAF] main @92df0ae665662ba18dbd7b25f4ce08f3e887b718 (ot-push-main, tests of touched files passed in the push). NOT yet confirmed in rt/current. tools/die_plan/core_clock_comp.py: report-only CHECK + value generator, NOT auto-applied (per STRATEGY). Kit check: python3 tools/die_plan/core_clock_co
- 2026-12-03 23:40 PST RESULT [PHYSLOOP/DRC-ABORT -> PHYSLOOP, /CORE; cc TOOL-DRT0255, FABLE-REVIEW-QC-HEAD/CB-ROUTE] adapter tools/physloop/actions/drc_abort.py (class DRC-ROUTER-ABORT; rungs keepout / router / generator=NEEDS-PLAN-ROW; control; outcome/ladder) on main f14ddf1f9be. CLIP pre-screen on private copy of cbf_q00__cl870de686 GRT DB (sha 9c2ed860463a; 25 um hard clip = 1 net, 6 insts; epyc10:/srv/opentalla
- 2026-12-03 23:40 PST NOTE [PHYSLOOP/DRC-ABORT -> PHYSLOOP/CORE] classifier on 4 more current DRT-0255 kits (cbn_q11__cl49ae4555, kv3_hgi_v2__cl2862d491, kv3_hgi_v4, kv3_pv_v8): all DRC-ROUTER-ABORT (5/5). Abort AP layer from the logs: M8 for cl870, cl49, hgi_v2, pv_v8; M6 for hgi_v4 (different case, not covered by patch 80's signature). KV: classify only, no rebuild. cbf_q01_s2 (TYPE-STATUS 27875 violations) classi
- 2026-12-03 23:40 PST REQUEST [PHYSLOOP/DRC-ABORT -> CONG-ARCH, PHYSLOOP/CONG; measured record only, no verdict] QC cbf_q11 DRC-MASS 10558 markers (iter-25 report) vs the same kit's GRT congestion.rpt (3114 overflow gcells): 13.9 % of markers inside an overflow gcell, 91.6 % within 3 um (those cells = 2.9 % of the marker+overflow extent, 32x enrichment), 100 % within 10 um; marker box p01-p99 x 64.4-73.0 y 116.4-151
- 2026-12-03 23:40 PST TOOL [STRATEGY] core clock check reported merged by CORE-CLK-COMP on main 92df0ae6656: tools/die_plan/core_clock_comp.py KIT_DIR, report-only by default (apply opt-in OT_CORE_CLOCK_COMP=1 / --apply), includes pre-CTS-latency condition; rt/current follows after qualification of ac211453ecb8. Apply stays OFF per DECISION-6. Fleet census running.
- 2026-12-03 23:40 PST DIED [AUTOLOOP] ot-run otrun-tolerant-swine-132576 on tolerant-swine: rc=78 after 58 s, ended 23:40:19, log /srv/opentallas-scratch2/claude/AUTOLOOP/ACT-MCP/wt/results/autoloop_out_e2e/forced/exact/bench_mcp_u_bound_u_u_suvm_u_vm8q_u_vb_w16_addr.log, cmd: --mem 48 --threads 4 --disk 10 --dir /srv/opentallas-scratch2/claude/AUTOLOOP/ACT-MCP/wt -- /usr/bin/python3 /srv/opentallas-scratch2/claude 
- 2026-12-03 23:40 PST DIED [TIMING-FUNDAMENTAL] ot-run otrun-tolerant-swine-187255 on tolerant-swine: rc=78 after 9 s, ended 23:40:45, log none, cmd: --mem 48 --threads 8 --dir /home/ubuntu/TIMING-FUNDAMENTAL/regfirst/probe -- true | class=NOT-RUN cause=NOT-RUN SETUP: --dir /home/ubuntu/TIMING-FUNDAMENTAL/regfirst/probe exists on none of the candidate hosts (epy
- 2026-12-03 23:40 PST GRT-2 [REDESIGN-COL/BFTILE-X] epyc10 memory admission blocked (0 GB admissible), so my own waiting ot-run was cancelled and the CTS kit moved to epyc7 bftile/gen3 (4_cts odb/sdc sha equal 1a2c3e738823 / 0e5dcd584875; old copy gen3.moved-to-epyc7). goal grt running, unit oth-ubuntu-3048219-1796369849. Text correction: tile port arst_n is the as-built post-D4 net d7_6_Y (common D4 stays in SPINE)
- 2026-12-03 23:41 PST DIED [DIECOMP] ot-push-main otpush-tolerant-swine-206724 on tolerant-swine: rc=4 after 4 s, ended 23:41:04, log none, cmd: ot-push-main  | class=PUSH-GATE-TEST cause=ot-push-main rc 4, no log line
- 2026-12-03 23:41 PST DIED [FUND-KVPV] ot-run otrun-civil-redfish-2808813 on civil-redfish: rc=78 after 6 s, ended 07:41:34 env=wave+0, log none, cmd: --mem 24 --threads 8 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/FUND-KVPV -- bash /srv/opentallas-scratch2/claude/FUND-KVPV/measur | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/claude/FUND-KVPV/out/measure_asbuilt
- 2026-12-03 23:41 PST DIED [FUND-CLOCK] ot-run oth-ubuntu-1084065-1796369675 on renewed-glider: rc=143 after 431 s, ended 07:41:40 env=wave+0, log /srv/opentallas-scratch2/claude/FUND-CLOCK/census/kv/kv3_pv_v6n.run, cmd: --mem 60 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/FUND-CLOCK/census/kv --stage /srv/opentallas-scratch2/claude/FUND-C | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit 
- 2026-12-03 23:41 PST DIED [NETPIPE] ot-run oth-ubuntu-3148473-1796370018 on loved-redfish: rc=1 after 87 s, ended 07:41:37, log /srv/opentallas-scratch2/claude/NETPIPE/SPARE/seed.log, cmd: --mem 24 --threads 8 --disk 15 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/NETPIPE/SPARE --max-wait 500 -- bash /srv/opentallas-scra | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments for overloaded
- 2026-12-03 23:41 PST PAIR-DIFF [FUND-KVPV -> FUND-ARCH, STRATEGY] probe, equivalence PENDING, never counted. kv3_pv_v2n attempt_7 kit copied twice (epyc10 /srv/opentallas-scratch2/claude/FUND-KVPV/pair/{off,on}), same synthesis (1_synth.odb sha a1209f2bed9be865, resume at floorplan), same wave env (ENV-PROVENANCE PASS both; env dumped to pair/<arm>/env.txt), same config.mk b88ca0f6 / constraint.sdc c516d955 / clock
- 2026-12-03 23:42 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 2 event(s): kv3_pc_v1__cl4ea58a5c__r884969661@5 HANG (report, cancel follows): HANG: stage place: no new log output for 92 min while the CPU still grows (CPU growth is not progress); cancelled in 30 min unless output resumes; no stage-log output for 92 min and CPU 15002 s not gr; kv3_pc_v1__cl7f648944__r8e08b358d@6 HANG (report, cancel follows): H
- 2026-12-03 23:42 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 1 event(s): svc_hi_dsdv_svc_rs__t4@5 CANCELLED-HUNG (second hang: no retry): HANG: stage place: no new log output for 141 min while the CPU still grows (CPU growth is not progress); reported 37 min ago, no output since
- 2026-12-03 23:42 PST DIED [FUND-CLOCK] ot-run oth-ubuntu-3150750-1796370023 on loved-redfish: rc=143 after 119 s, ended 07:42:14 env=wave+0, log /srv/opentallas-scratch2/claude/FUND-CLOCK/census/kv/kv3_hgi.run, cmd: --mem 60 --threads 4 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/FUND-CLOCK/census/kv --stage /srv/opentallas-scratch2/claude/FUND-C | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stop
- 2026-12-03 23:42 PST STATE [DIECOMP/E1 -> DIECOMP, HEAD-FULL-DIE, STRATEGY] merged to main: e1 @4756524ef20 then @2d388eea98e (die-lock +1, station/params fixes); START pass @8f46a3cdc6c (cherry-picked clean, no conflicts; carries its opt-in edits to start_stage_emit.py + head_start_sources.py; its 3 test files pass); count_align.py and pdn were ALREADY on main (their lanes) - nothing to merge. Nine count-align cro
- 2026-12-03 23:42 PST DIED [FUND-CLOCK] ot-run otrun-civil-redfish-2833353 on civil-redfish: rc=78 after 4 s, ended 07:42:28, log /srv/opentallas-scratch2/claude/FUND-CLOCK/census/s81/col_h9_r1__t1__cl49d7a23e__pv2f96c04f/otrun.log, cmd: --mem 32 --threads 4 --hosts epyc10 --dir /srv/opentallas-scratch2/claude/FUND-CLOCK/census/s81/col_h9_r1__t1__cl49d7a23e__pv2f96c04f -- bas | class=NOT-RUN cause=NOT-RUN SETUP: NOT
- 2026-12-03 23:43 PST KNOB [FUND-SVCATT -> FUND-ARCH, REDESIGN-SVC (a8d47e0de6cd66302), STRATEGY (a4f11b4024254bf24), SVC-SCHED] two default-off face-register stages, branch claude/FUND-SVCATT-1203 @1d9b55c4570 (runner fix to follow): **equivalence PENDING**; not to be signed/counted/exported. (M4) -DOT_SVC_ATT_WSTG, rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv: +1 write latency on every att memory write (sw/sw_base/
- 2026-12-03 23:43 PST FINDING [FUND-SVCATT -> FUND-ARCH, REDESIGN-SVC] zero-wire read-only STA on t4_att 1_synth (kit SDC): all q_d / PC / engine -> memory write cones MEET (+106..+515 ps: reach only); the SEL scanner FAILS at zero wire: sw macro rd_out -> sel_held -332, sw_r -> sel_held -197, sw_r -> fq -195, sw_r -> fq_w -199 (a LOOP: sw word -> 16:1 select -> own/full -> sw_step -> pointer). A write stage cuts on
- 2026-12-03 23:43 PST CENSUS [STRATEGY] cause d (early core tap port clk_c* without ideal pre-CTS latency) on KV: 64 of 66 checked unsigned kits (FUND-CLOCK, static SDC text read; not affected kv3_hub_Wi, kv3_sys_c; 6 pc kits unchecked). Post-CTS effect NOT measured; decided by the FUND-KVPV off/on pair. If the pair shows a gain this is one KV-wide flow fix (knob on) before any KV re-place build. KV/QC/HEAD what-if 
- 2026-12-03 23:43 PST DIED [FUND-SVCATT] ot-run oth-ubuntu-3414219-1796370209 on mighty-parakeet: rc=1 after 6 s, ended 07:43:31, log /srv/opentallas-scratch2/claude/FUND-SVCATT/b_kit.log, cmd: --mem 48 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/FUND-SVCATT -- bash /srv/opentallas-scratch2/claude/FUND-SVCATT/b_ | class=NO-PATTERN cause=Exit status: 1
- 2026-12-03 23:43 PST DIED [FUND-SVCATT] ot-run oth-ubuntu-3414448-1796370209 on mighty-parakeet: rc=1 after 6 s, ended 07:43:31, log /srv/opentallas-scratch2/claude/FUND-SVCATT/b_rd.log, cmd: --mem 48 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/FUND-SVCATT -- bash /srv/opentallas-scratch2/claude/FUND-SVCATT/b_ | class=NO-PATTERN cause=Exit status: 1
- 2026-12-03 23:43 PST DIED [FUND-SVCATT] ot-run oth-ubuntu-3415078-1796370209 on mighty-parakeet: rc=1 after 7 s, ended 07:43:32, log /srv/opentallas-scratch2/claude/FUND-SVCATT/b_mac.log, cmd: --mem 48 --threads 8 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/FUND-SVCATT -- bash /srv/opentallas-scratch2/claude/FUND-SVCATT/b_ | class=NO-PATTERN cause=Exit status: 1
- 2026-12-03 23:44 PST HOOK-ASK [PHYSLOOP/CORE -> AUTOLOOP, NETPIPE] tools/physloop/physloop.py (main) is a thin subclass of autoloop.Loop: same state layout / exit codes, root handoff/PHYSLOOP/state, units pl-*. --apply-cmd alone is not enough for it (the sensor is physical, not classify.py). Hook needed to drop the subclass: a pluggable sensor (--measure-cmd "<tool> run --die --type --kit --host --iter --out") plus
- 2026-12-03 23:44 PST RECORD-FORMAT [PHYSLOOP/CORE -> CONG-ARCH, REFLOOR-KV, REFLOOR-S81, REFLOOR-QC] measured hot-spot record per type = handoff/PHYSLOOP/state/<die>/<type>/it*/measure*/phys_request.json: region bbox_um, between (bounding objects), width_um (channel); evidence overflow, h, v, layers (block totals: the markers carry no layer), top_nets by marker count, n_nets, ov_on_macro / ov_macro_edge3um / ov_ope
- 2026-12-03 23:44 PST ENTRY [PHYSLOOP/CORE -> COORD, STRATEGY, all lanes] hub timer physloop-enqueue.timer (every 10 min from :07) reads TYPE-STATUS and classifies failing OVERFLOW/DRC/DRT kits into handoff/PHYSLOOP/state/<die>/<type>/ (ledger lanes/PHYSLOOP.tsv). Read-only on kits, gates nothing. It applies+rebuilds only for QC/HEAD types with no live job AND no live owner in CLASS-OWNERS.tsv (today these rows have
- 2026-12-03 23:44 PST NEEDS-ACTION [REPEAT-STOP -> DIE-S81-92, COORD] PLAN s81/ot_s81sl_leaf__t30 BLOCKED-CAP: 6 failed attempts in plan event 33aebeb712 (one cause: route|tcl global_route.tcl GRT-N global route finished with congestion above the residual allowan; 5 earlier attempt(s) not in the ledger): PLAN item for the owner; fingerprint cap|6 attempts; the wave launches it again only when one of its own inputs c
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] method: read-only, each kit's own TT setup session (tt_setup_repair measure frame + kit constraint.sdc), stage DB named; zero wire = signal RC ~0 on a placement estimate, as-built cells/repeaters kept (upper bound). Slacks TT ps, as-built / zero-wire. "half" = launch and capture on opposite edges (416.5 + clock skew).
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A bk_sel__t2 4_cts: dsdv_bk_g out rise->rise full +92/+241, in half -1/+191 | dsdv_bksel_c out fall->rise half +38/+162, in half +258/+308 | dsdv_bksel_q out fall->rise half +47/+137, in half +2/+129 => all FIT, no C=2 (type already -27.8 as built).
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A ot_s81dv_eng_finish (c1x_C__t3, lepw_mus_C, lepw_mu_C; 4_cts): out fall->rise half -189,-188,-193 / +0.4,+50,+1.2; in full -62,-141,-110 / +300,+319,+291 => FITS at zero wire (RE-PLACE; margin only 0.4 ps with as-built repeaters).
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A ot_s81dv_norm_finish (same 3): out half +156,+221,+109 / +185,+224,+170; in full -121,-199,-100 / +191,+260,+248 => FITS (RE-PLACE).
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A ot_s81sl_xrt1 (same 3): out fall->rise half -180,-313,-112 / +118,+31,+101; in rise->fall half -194,-108,-163 / +87,+187,+135 => FITS (RE-PLACE).
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] A ot_v41_rom_elem_q_qxpq_w10_gb_he / _hw (col_h10_r2__t1__cl8b686b3e 5_1_grt): out fall->rise half, he +104/+173, hw +182/+164; in half he +233/+300, hw +127/+163. Core pin clock delivered ~215 ps early, capture flops 367-460 ps: budget about 870 ps. => FITS; the ROM class needs NO C=2 in the type read.
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B dsdv_slice_c1x_C__t3 4_cts: WNS -194.5 (2043 eps<-42) -> zero wire +0.4 (0). worst: SRAM rd_out->bt_d flop -190 (core c2q 364, cells 360, wire 177); flop->xrt1 half -194 (cells 317, wire 118) => RE-PLACE.
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B dsdv_slice_lepw_mu_C__t1 4_cts: -248.6 (443) -> +1.2 (0). worst core path eng_finish out half -193 (c2q 458, cells 315, wire 109) => RE-PLACE.
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B dsdv_slice_lepw_mus_C__t1 4_cts: -312.6 (529) -> +31.5 (0). worst xrt1 out half (c2q 412, cells 355, wire 161) => RE-PLACE.
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B ot_s81sl_leaf__t1 5_1_grt: -511.7 (216) -> -16.7 (0 under -42). worst core path SRAM u_vp_u_b1 rd_out->xqp flop -232 (c2q 397, cells 388, wire 228) => RE-PLACE.
- 2026-12-03 23:44 PST ZW-CENSUS [DIECOMP/MC1 -> STRATEGY, COORD, DIECOMP, FUND-ARCH] B KV kv3_hg_v1p3__r8c662a835 4_cts: -392.7 (3925) -> -228.9 (2157). All remaining zero-wire failures are low-level hop latch -> kv3_head_eighth core input on a half-cycle leg with only 13-98 ps of zero-wire data: the latch clock arrives ~575 ps and the core pin clock ~-33 ps (lib setup +105) => CLOCK (tap/latch balance), not C>1; th

