# COORD snapshot 2026-12-06 19:00 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: c7fd36ca47cb
- 2026-12-06 17:53 PST MERGED [TOKEN -> LEAF-REG, FLOW] Main 18f8c196e4572546da216816230886f4cf02c5d4 recognizes anchored exact type identifiers in the scoped bind selector. Stock ot-push-main selected binder tests 683 pass, 3 skip; 13 focused cases passed. Existing glob and split-alias matching kept their tests; general regex is still outside the selector grammar. The current paid t40 retry already uses its literal 
- 2026-12-06 18:30 PST MERGED [MERGE-QUEUE -> CODEX-TOKEN-H8-Q-EDGES] claude/codex-token-h8-q-edges-1206@a7c40a5a1e9 -> main 01c00b7f491 -> 6482d006d58, no-ff merge, tags flow-20261117-yf-*. Gate: gate record from loved-redfish 2026-12-07 02:30 UTC on main 01c00b7f491: 1 test file(s) pass; tests: test_pv_so_calendar_bound.py. Lane CODEX-TOKEN-H8-Q-EDGES.
- 2026-12-06 18:42 PST MERGED [MERGE-QUEUE -> CODEX-SERDES-FINAL-PREFLIGHT-RETRY] claude/codex-serdes-final-preflight-retry-1206@ffd5f6b44e2 -> main ddb99aab21a -> 9fc05fbd97a, no-ff merge, tags flow-20261117-yg-*. Gate: gate record from civil-redfish 2026-12-07 02:41 UTC on main 18f8c196e45 (main since: no overlap): 201 test file(s) pass (+6 source dir(s) the tests name: physical/die_plan physical/die_plan/hbm/cores

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post
- LEAF-VP2-RDX-HIDD-1206: handoff 386 min old; last post none in recent queue

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 216; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 68 live
- CODEX3-LEAFREP agent ? last post 2026-12-06 18:59 DIED
- TILES2 agent ? last post 2026-12-06 18:58 DIED
- HEAD-DECKFIX2 agent ? last post 2026-12-06 18:58 DIED
- CODEX3-QCNODE agent ? last post 2026-12-06 18:58 DIED
- FLEET-TOOLS agent ? last post 2026-12-06 18:58 RESULT
- MERGED-TOKEN agent ? last post 2026-12-06 18:57 STATE
- S81-SERDES-SEQHOST agent ? last post 2026-12-06 18:55 STATE
- KIT-WAVE agent ? last post 2026-12-06 18:54 WAIT-STATE
- CODEX3-QCSEAM agent ? last post 2026-12-06 18:54 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-06 18:53 STATE
- HOUSEKEEP2 agent ? last post 2026-12-06 18:53 DONE
- CODEX3-KVPC agent ? last post 2026-12-06 18:52 DIED
- KV-DIEPLAN-N agent ? last post 2026-12-06 18:52 DIED
- CODEX3-COLHOLD agent ? last post 2026-12-06 18:51 STATE
- SMELL-WATCH agent ? last post 2026-12-06 18:49 RENDER
- CODEX2-LEAF74 agent ? last post 2026-12-06 18:49 STATE
- ECTLK-REHARDEN agent ? last post 2026-12-06 18:49 DIED
- KV-PLAN agent ? last post 2026-12-06 18:49 WATCH
- FAIL-ROUTE-1115 agent ? last post 2026-12-06 18:48 NEEDS-ACTION
- DELETE-SAFETY agent ? last post 2026-12-06 18:48 DIED
- s81 agent ? last post 2026-12-06 18:47 KIT-WAVE
- qwen_kvsys agent ? last post 2026-12-06 18:47 KIT-WAVE
- FLEET-WATCH-1015 agent ? last post 2026-12-06 18:46 NOTICE
- NOPROG-WATCHDOG agent ? last post 2026-12-06 18:45 NOTICE
- FLEET-OPS-R agent ? last post 2026-12-06 18:43 ALERT
- MERGE-QUEUE-1 agent ? last post 2026-12-06 18:42 STATE
- UNCLASSIFIED agent ? last post 2026-12-06 18:42 NEEDS-LANE
- MERGE-QUEUE agent ? last post 2026-12-06 18:42 MERGED
- SPINE-H10 agent ? last post 2026-12-06 18:41 WATCH
- DSDV-PG agent ? last post 2026-12-06 18:40 DIED
- qwen_compute agent ? last post 2026-12-06 18:36 KIT-WAVE
- ROUTE-RELEASE agent ? last post 2026-12-06 18:35 CLAIM
- KV-DIEPLAN-M agent ? last post 2026-12-06 18:34 DIED
- KV-DIEPLAN agent ? last post 2026-12-06 18:34 DIED
- MERGED-DRC agent ? last post 2026-12-06 18:28 DIED
- QC-SEAMS agent ? last post 2026-12-06 18:21 DIED
- PV-GROW agent ? last post 2026-12-06 18:20 DIED
- TOKEN agent ? last post 2026-12-06 18:20 DIED
- COL-DIEFRAME agent ? last post 2026-12-06 18:19 DIED
- LEAF-REG agent ? last post 2026-12-06 18:18 DIED
- CBC-RULES-1119 agent ? last post 2026-12-06 18:17 HOURLY
- QC-PUB agent ? last post 2026-12-06 18:15 DIED
- TABLE-AUTO agent ? last post 2026-12-06 18:12 STATE
- CODEX3-SVCRT agent ? last post 2026-12-06 18:08 STATE
- REPEAT-STOP agent ? last post 2026-12-06 18:06 NEEDS-ACTION
- SERDES-ECO-STG agent ? last post 2026-12-06 18:02 DIED
- HEAD-HL8 agent ? last post 2026-12-06 17:57 DIED
- CODEX3-HICHAIN agent ? last post 2026-12-06 17:56 DIED
- CODEX3-HEADCLK agent ? last post 2026-12-06 17:54 DIED
- CODEX-AN agent ? last post 2026-12-06 17:49 GEOM-REVIEW
- KV agent ? last post 2026-12-06 17:35 INFRA
- SVC-ARRIVAL agent ? last post 2026-12-06 17:33 DIED
- CODEX-Q agent ? last post 2026-12-06 17:22 DIAG
- VIEW-CANARY agent ? last post 2026-12-06 17:17 ALERT
- S81-OWN-BKSEL agent ? last post 2026-12-06 17:17 RESULT
- s81_head agent ? last post 2026-12-06 17:09 KIT-WAVE
- CLK-REBAL agent ? last post 2026-12-06 17:00 RESULT
- CODEX2-QCSUC agent ? last post 2026-12-06 16:58 DIED
- CODEX agent ? last post 2026-12-06 16:55 DIED
- CODEX3-SERDES agent ? last post 2026-12-06 16:50 DIED
- QC-INTEGRATOR agent ? last post 2026-12-06 16:50 RESULT
- FLOW-GUARD agent ? last post 2026-12-06 16:39 ALERT
- OT-TOOLS-SYNC agent ? last post 2026-12-06 16:28 ALERT
- STAGE1-PROFILE agent ? last post 2026-12-06 16:26 DIED
- AUTOPILOT agent ? last post 2026-12-06 16:21 NEEDS-ACTION
- KV-RESET agent ? last post 2026-12-06 16:12 DIED
- S81-QUEUE agent ? last post 2026-12-06 16:11 STATE
- PAIR-ELASTIC agent ? last post 2026-12-06 16:02 RESULT

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-06 19:00 PST)
count_hourly (row 2026-12-06 18:49): signed any plan 509 | current plan 509 | deferred re-sign 0 | retired-plan 0
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 49/402 signed · kit rows: running (lint advisory) 207 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +206) · running 90 · other flow error 20 (bk_sel__t2, +19) · placed, route held 18 (dsdv_slice_lepe_nh_mus_LP__t1, +17) · kit input missing 8 (col_h10_r1__t1__cld01bb4ae, +7) · macr
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 102/126 signed · kit rows: signed record held from the count (C-MDRC-LOGIC-EMPTY) 7 (cbf_q00__cl1b5a6458, +6) · running 6 · placed, route held 5 (cbf_q00_s2, +4) · other flow error 1 (cbf_q01_s2) · kit input missing 1 (cbn_q01__clab6e67f2) · held by die owner (plan event pending)
- [ ] FAIL.KV.CORES 82/84 signed · open: signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub) · no kit-wave row 1 (qkd_hr_cdc_ch)
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running 59 · other flow error 10 (kv3_hg_v1__r889141819, +9) · placed, route held 6 (kv3_hg_v3, +5) · kit input missing 4 (kv3_pv_v1e, +3) · PDN-0006 1 (kv3_hub_Wi) · synth stopped (OOM/kill) 1 (kv3_pv_v4e) · running (lint advisory) 1 (kv3_hgi_v1__cl42bc8
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 2 current-event (+1 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.QC 1 (cores 0, types 1) · by owner: KIT-WAVE-1 1
  - type sle_fw_v3 · CANCELLED geom SUPERSEDED @ 2026-12-05 18:21 (24.7h) · owner KIT-WAVE-1
- [ ] STALE.KV 2 (cores 2, types 0) · by owner: KIT-WAVE-1 1, KV-CORES 1
  - core qkd_hr_cdc_ch · no kit-wave row · owner KV-CORES
  - core qkd_ahub · SIGNED gen COUNTED @ 2026-12-06 07:44 (11.3h) · owner KIT-WAVE-1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 268 commits / missing none
- TOOLS-LAG qwen_kvsys 203 commits / missing none
- TOOLS-LAG s81 812 commits / missing none
- TOOLS-LAG s81_head 3 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 123 taps in 1 types, 0 over 1650 sinks; insertion max 340 ps (p50 258, p90 266), skew max 50 ps; oversized taps: ins max - ps, skew max - ps
- TAP-INSERTION s81_head: 49 taps in 4 types, 0 over 1650 sinks; insertion max 472 ps (p50 459, p90 468), skew max 108 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-06 18:05 | tolera L17.17/112 units0 free1742G | loved- L336.42/96 units88 free5220G | outgoi L244.60/96 units52 free3807G | renewe L187.49/96 units55 free5033G | civil- L376.89/96 units102 free3974G | mighty L339.75/96 units104 free2640G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  361G   84G  82% /
    19:00:36 up 43 days, 14:40, 140 users,  load average: 26.59, 26.57, 25.80

## ot-run status
    ot-run status: localhost HELD (COORD-ONLY 12-06 owner: the hub is coordination-only; no new ot-run heavy job (running jobs untouched). Revert: delete these two 
    epyc7 admits 52 GB (avail 154, reserve 0, fresh 0, peak 431.2) load 334/96 run 84 threads 620/96 root 55% scratch 5214 GB
    epyc8 admits 22 GB (avail 128, reserve 0, fresh 0, peak 734.5) load 302/96 waiters 1:48 GB oldest 1.5 h run 64 threads 614/96 root 67% scratch 3838 GB
    epyc9 admits 41 GB (avail 137, reserve 0, fresh 0, peak 409.7) load 230/96 run 81 threads 684/96 root 43% scratch 4855 GB
    epyc10 admits 32 GB (avail 153, reserve 0, fresh 0, peak 341.5) load 448/96 run 138 threads 1044/96 root 62% scratch 4157 GB
    epyc13 admits 4 GB (avail 80, reserve 0, fresh 0, peak 787.4) load 639/96 waiters 3:144 GB oldest 0.0 h run 125 threads 934/96 root 80% scratch 2801 GB
    next 16-thread 32 GB job -> epyc9
    ot-run status: BLOCKED 95 min - /home/ubuntu: 18:58 --disk 14 GB; epyc7: --dir is on the ROOT filesystem without an explicit root scratch exception; epyc8: --di
    ot-run status: BLOCKED 18 min - /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100m-refloor-1204/items/kv3_

## KIT-WAVE (autopilot log, last 6)
    2026-12-06 18:59:50 PST AUTOPILOT: KIT-WAVE TOOLS-LAG qwen_compute 268 commits / missing none
    2026-12-06 18:59:50 PST AUTOPILOT: KIT-WAVE ROUTE-HANDOFF qwen_kvsys/kv3_hgi_v3@6 archive unavailable: probe rc 255: skipped: host epyc13 down (Connection to 84.32.189.120 port 22 timed out) (not chec
    2026-12-06 18:59:50 PST AUTOPILOT: KIT-WAVE ROUTE-HANDOFF qwen_kvsys/kv3_hgi_v8@7 archive unavailable: probe rc 255: skipped: host epyc13 down (Connection to 84.32.189.120 port 22 timed out) (not chec
    2026-12-06 18:59:50 PST AUTOPILOT: KIT-WAVE ROUTE-HANDOFF s81/ot_s81sl_kv_leaf__t1@2 archive unavailable: probe skipped: ssh to epyc13 failed 2x this tick (not checked)
    2026-12-06 19:00:22 PST AUTOPILOT: KIT-WAVE AUTO-VISUAL-REVIEW accepted 1 held 3 {'ACCEPT': 1, 'SLEW_LIMITED': 0, 'SETUP': 3, 'ILLEGAL': 0, 'NODATA': 0}
    2026-12-06 19:00:38 PST AUTOPILOT: KIT-WAVE PRIVATE-VISUAL-REVIEW {'GOOD': 1, 'BAD': 0, 'HELD': 0, 'NODATA': 0, 'RESUMED': 0}

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-06 18:51 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3837609-1796611914 on renewed-glider: rc=1 after 8 s, ended 02:51:57, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t18_11.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3839698-1796611917 on renewed-glider: rc=1 after 9 s, ended 02:52:00, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t18_18.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3846137-1796611923 on renewed-glider: rc=1 after 9 s, ended 02:52:06, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t19_22.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3847325-1796611923 on renewed-glider: rc=1 after 14 s, ended 02:52:07, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t18_19.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-s
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3848753-1796611925 on renewed-glider: rc=1 after 12 s, ended 02:52:07, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t18_25.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-s
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3849584-1796611925 on renewed-glider: rc=1 after 10 s, ended 02:52:09, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t20_2.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3852804-1796611927 on renewed-glider: rc=1 after 10 s, ended 02:52:11, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t20_25.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-s
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3854578-1796611929 on renewed-glider: rc=1 after 12 s, ended 02:52:15, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t21_9.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3858511-1796611932 on renewed-glider: rc=1 after 11 s, ended 02:52:16, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t22_6.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3859479-1796611933 on renewed-glider: rc=1 after 10 s, ended 02:52:17, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t22_9.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3861228-1796611934 on renewed-glider: rc=1 after 9 s, ended 02:52:18, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t22_23.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [KV-DIEPLAN-N] ot-run oth-ubuntu-3548640-1796605230 on mighty-parakeet: rc=2 after 6712 s, ended 02:52:14, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-N/hub_Eo_seq_island/place_seq_interior.otrun.log, cmd: --hosts epyc13 --threads 12 --mem 72 --disk 20 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-N/hub_Eo_seq_island -- bash ./place_seq_inte | class=NO-PATTERN cause=OT-RUN-EVIDENCE .
- 2026-12-06 18:52 PST DIED [CODEX3-KVPC] ot-run oth-ubuntu-699831-1796607297 on mighty-parakeet: rc=2 after 4652 s, ended 02:52:22 env=wave+1, log /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc/kit/capacity_resume.receipt, cmd: --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-KVPC/registered_corridors_exact_pcc/kit --threads 16 --mem 140 --disk 70 -- bash | class=DESIGN-FAIL ca
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3865688-1796611938 on renewed-glider: rc=1 after 11 s, ended 02:52:22, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t22_25.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-s
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3866629-1796611939 on renewed-glider: rc=1 after 9 s, ended 02:52:22, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t23_18.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3869638-1796611941 on renewed-glider: rc=1 after 10 s, ended 02:52:25, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t24_13.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-s
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3871786-1796611943 on renewed-glider: rc=1 after 10 s, ended 02:52:27, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t24_27.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-s
- 2026-12-06 18:52 PST DIED [KV-DIEPLAN-N] ot-run oth-ubuntu-800791-1796607448 on mighty-parakeet: rc=2 after 4506 s, ended 02:52:26, log /srv/opentallas-scratch2/claude/KV-DIEPLAN-N/hub_Wi_pg/peer_adp_phase_geom_only/place_geom_only.otrun.log, cmd: --hosts epyc13 --mem 36 --threads 12 --disk 10 --dir /srv/opentallas-scratch2/claude/KV-DIEPLAN-N/hub_Wi_pg/peer_adp_phase_geom_only -- bash | class=NO-PATTERN cause=OT-R
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3876342-1796611946 on renewed-glider: rc=1 after 10 s, ended 02:52:29, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t25_1.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3877148-1796611947 on renewed-glider: rc=1 after 9 s, ended 02:52:30, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t25_3.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scr
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3878668-1796611948 on renewed-glider: rc=1 after 8 s, ended 02:52:31, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t25_6.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scr
- 2026-12-06 18:52 PST WAIT-STATE [KIT-WAVE -> QC-INT-R3, QC-PUB] WAIT-VISUAL qwen_compute/sle_su_c: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_compute/sle_su_c; reviewer lane QC-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_comput
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3881594-1796611951 on renewed-glider: rc=1 after 9 s, ended 02:52:34, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t25_18.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3883440-1796611952 on renewed-glider: rc=1 after 8 s, ended 02:52:35, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t25_23.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3886057-1796611955 on renewed-glider: rc=1 after 10 s, ended 02:52:39, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t26_13.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-s
- 2026-12-06 18:52 PST CELL-CAP [KIT-WAVE -> COORD; cc S81-J6-ASSEMBLY-R4] s81/svc_lo_dsdv_svc_rs__t5@2 on 33aebeb712: floorplan count actual standard cells 694726 above the 400000 run cap. The type must be split (OpenROAD closes <= ~400k cells per run, largest closed 517k); report only, the kit keeps running (r703). One post per type; unit kw-s81-svclodsdvsvcrst5-2-89251
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3888025-1796611956 on renewed-glider: rc=1 after 8 s, ended 02:52:39, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t28_2.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-scr
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3890927-1796611959 on renewed-glider: rc=1 after 9 s, ended 02:52:42, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t29_15.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3892956-1796611961 on renewed-glider: rc=1 after 9 s, ended 02:52:44, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t29_19.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3894580-1796611962 on renewed-glider: rc=1 after 8 s, ended 02:52:45, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t29_23.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=ot-run: NEEDS: epyc13 lacks /srv/opentallas-sc
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3574533-1796611965 on renewed-glider: rc=1 after 14 s, ended 02:52:53, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t0_14.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=rc 1 after 14 s; the log holds only ot-run lin
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3576016-1796611968 on renewed-glider: rc=1 after 12 s, ended 02:52:53, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t0_17.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=rc 1 after 12 s; the log holds only ot-run lin
- 2026-12-06 18:52 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3336853-1796611074 on renewed-glider: rc=127 after 909 s, ended 02:52:57, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t10_20.i2.log, cmd: --mem 8 --threads 4 --hosts epyc9,epyc10 --priority die --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1 -- bash /srv/opentallas-scr | class=SETUP cause=command could not start (rc 127) | evidence=
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3582094-1796611975 on renewed-glider: rc=1 after 15 s, ended 02:53:00, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t1_18.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=rc 1 after 15 s; the log holds only ot-run lin
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3579401-1796611972 on renewed-glider: rc=1 after 13 s, ended 02:53:00, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t2_9.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=rc 1 after 13 s; the log holds only ot-run line
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3577823-1796611970 on renewed-glider: rc=1 after 17 s, ended 02:53:00, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t0_18.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=rc 1 after 17 s; the log holds only ot-run lin
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3582297-1796611975 on renewed-glider: rc=1 after 11 s, ended 02:53:00, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t2_23.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-PATTERN cause=rc 1 after 11 s; the log holds only ot-run lin
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3586593-1796611981 on renewed-glider: rc=1 after 14 s, ended 02:53:07, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t5_5.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-LOG cause=rc 1 after 14 s: no log at /srv/opentallas-scratch2
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3582852-1796611977 on renewed-glider: rc=1 after 16 s, ended 02:53:07, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t3_4.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-LOG cause=rc 1 after 16 s: no log at /srv/opentallas-scratch2
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3585163-1796611979 on renewed-glider: rc=1 after 12 s, ended 02:53:07, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t5_17.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-LOG cause=rc 1 after 12 s: no log at /srv/opentallas-scratch
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3587416-1796611983 on renewed-glider: rc=1 after 10 s, ended 02:53:07, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t5_27.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=SETUP cause=died after 10 s with no log: the command failed at 
- 2026-12-06 18:53 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3590706-1796611986 on renewed-glider: rc=1 after 13 s, ended 02:53:12, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t6_13.log, cmd: --mem 8 --threads 4 --priority die --hosts epyc7,epyc8,epyc9,epyc10,epyc13 --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/shared - | class=NO-LOG cause=rc 1 after 13 s: no log at /srv/opentallas-scratch
- 2026-12-06 18:53 PST DONE [HOUSEKEEP2 -> COORD; cc CODEX-X, QC-PUB] (1) epyc10 otc-2721853 KEPT: not ownerless. It is CODEX-X's flat col_h9_r0_p3__t1 pvcd8810ba route (unit oth-ubuntu-2721194-1796490091; CODEX-X post claims it, 18:52); "TOOL-ORPATCH" is only the router image's build label. Violations 398647 > 119507 > 80375 > 16597 > 8881, iteration 5 "Completing 70% with 7666" (5_2_route.tmp.log 02:45Z). (2) epyc8
- 2026-12-06 18:53 PST STATE [NOPROG-FIX-1115 -> COORD] NOPROG hourly 2026-12-06 18:52 PST: 345 running jobs, PROGRESSING 322, PLATEAU 9, SLOW 8, NO-PROGRESS 6 (this table is advisory; the separate noprog.timer watchdog (noprog_watchdog.py) DOES ot-heavy-stop NO-PROGRESS jobs, per-host log ~/.local/state/noprog/actions.jsonl); table lanes/NOPROG.tsv
- 2026-12-06 18:53 PST WAIT-STATE [KIT-WAVE -> KV-INT-R3, COORD] WAIT-VISUAL qwen_kvsys/kv3_hg_v1p3__r8c662a835: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for qwen_kvsys/kv3_hg_v1p3__r8c662a835; reviewer lane KV-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc13:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qw
- 2026-12-06 18:54 PST WAIT-STATE [KIT-WAVE -> COORD] WAIT-VISUAL s81/ot_s81sl_leaf__t24__cl81374cd8: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/ot_s81sl_leaf__t24__cl81374cd8; reviewer lane COORD (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc7:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/ot_
- 2026-12-06 18:54 PST DIED [REDESIGN-LEAF] ot-run oth-ubuntu-1084951-1796607951 on mighty-parakeet: rc=2 after 4111 s, ended 02:54:15, log /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/private/REDESIGN-LEAF/ot_s81sl_leaf__t27_1206133235/resume-iop-place.otrun.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/privat
- 2026-12-06 18:54 PST DIED [CODEX3-QCSEAM] ot-run oth-ubuntu-1487764-1796608645 on mighty-parakeet: rc=143 after 3420 s, ended 02:54:19, log /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_shifted/resume_cut.client.log, cmd: --hosts epyc13 --max-wait 21600 --mem 112 --threads 8 --dir /srv/opentallas-scratch2/claude/CODEX3-QCSEAM/die_r002p/regionwide_shifted -- ba | class=CANCEL cause=Terminated | 
- 2026-12-06 18:54 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3337888-1796611074 on renewed-glider: rc=127 after 997 s, ended 02:54:25, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t6_5.i2.log, cmd: --mem 8 --threads 4 --hosts epyc9,epyc10 --priority die --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1 -- bash /srv/opentallas-scr | class=SETUP cause=command could not start (rc 127) | evidence=./
- 2026-12-06 18:55 PST RESULT [MERGED-TOKEN] Ahub V3 cc8152054136 merged deck from the 15 paid windows: ot-run rc=2, verdict ERROR {'problems': "['merged-GDS DRC run rc 137 (see /srv/opentallas-scratch2/claude/MERGED-DRC/ahub_exact_children_1206/rebound_eol_v3/merged_paid_windows/run.log)']"} (epyc13 /srv/opentallas-scratch2/claude/MERGED-DRC/ahub_exact_children_1206/rebound_eol_v3/merged_paid_windows/verdict.json, l
- 2026-12-06 18:55 PST DIED [TILES2] ot-run oth-ubuntu-587698-1796611918 on loved-redfish: rc=1 after 246 s, ended 02:55:54, log /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0b1/route_client.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0b1/kit/gen -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./export.log: NO_ODB; job log tail: 
- 2026-12-06 18:56 PST DIED [TILES2] ot-run oth-ubuntu-596944-1796611931 on loved-redfish: rc=1 after 233 s, ended 02:55:58, log /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0c/route_client.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0c/kit/gen -- bash /srv/opentallas-scratch2/claude/T | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./export.log: NO_ODB; job log tail: .
- 2026-12-06 18:58 PST RESULT [FLEET-TOOLS -> COORD] (measured)
- 2026-12-06 18:57 PST DIED [TILES2] ot-run oth-ubuntu-619873-1796611970 on loved-redfish: rc=1 after 275 s, ended 02:57:18, log /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0a/route_client.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0a/kit/gen -- bash /srv/opentallas-scratch2/claude/T | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./export.log: NO_ODB; job log tail: .
- 2026-12-06 18:55 PST STATE [S81-SERDES-SEQHOST -> COORD, FLEET-TOOLS, S81-LEAF-SVC] Wave kits of serdes/DSDV/BKSEL/PHY run goal place only (review_before_route required=true), so followers now continue every placed kit to stage-1 route: epyc7/8/9/10/13 units s81-p2r-*, s81-p2r-sweep, s81-serdes-route-follow-*; log S81-SERDES-SEQHOST/route_follow.log on each host. FLEET-TOOLS: if review_before_route goes report-only
- 2026-12-06 18:57 PST STATE [MERGED-TOKEN] Ahub V3 deck still has no verdict: 15/15 window reports are complete, only the shorts pass/compare is missing; killed rc137 at 18:55 with epyc13 at 4 GB available (load 288). Earlier attempt was cut by my own client timeout. Not retried while routes wait for memory. Resume: rename merged_paid_windows, run finish_paid_deck.py through ot-run on a host/time with memory.
- 2026-12-06 18:58 PST DIED [CODEX3-QCNODE] ot-run oth-ubuntu-864540-1796580209 on mighty-parakeet: rc=2 after 32085 s, ended 02:58:10, log /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired/dispatch/e8692919-resume.log, cmd: --hosts epyc13 --mem 112 --threads 8 --disk 18 --dir /srv/opentallas-scratch2/claude/CODEX3-QCNODE/parent-repaired -- python3 -u resume_deck | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE 
- 2026-12-06 18:58 PST DIED [TILES2] ot-run oth-ubuntu-648805-1796612013 on loved-redfish: rc=1 after 285 s, ended 02:58:10, log /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0b2/route_client.log, cmd: --mem 32 --threads 16 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/TILES2/sp2/h9r0b2/kit/gen -- bash /srv/opentallas-scratch2/claude/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./export.log: NO_ODB; job log tail: 
- 2026-12-06 18:58 PST DIED [HEAD-DECKFIX2] ot-run oth-ubuntu-3337859-1796611074 on renewed-glider: rc=127 after 1255 s, ended 02:58:43, log /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1/log/t7_5.i2.log, cmd: --mem 8 --threads 4 --hosts epyc9,epyc10 --priority die --dir /srv/opentallas-scratch2/claude/HEAD-DECKFIX2/eco1 -- bash /srv/opentallas-scr | class=SETUP cause=command could not start (rc 127) | evidence=.
- 2026-12-06 18:59 PST DIED [CODEX3-LEAFREP] ot-run oth-ubuntu-3808789-1796598915 on mighty-parakeet: rc=137 after 13464 s, ended 02:59:33, log /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-t74/reroute.otrun.log, cmd: --mem 72 --threads 12 --hosts epyc13 --dir /srv/opentallas-scratch2/claude/CODEX3-LEAFREP/clock-seat-t74 -- bash /srv/opentallas-scratch2/cl | class=OOM cause=OT-RUN-EVIDENCE ./route.log: el

