# COORD snapshot 2026-12-04 00:15 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: faaddef73115
- 2026-12-03 23:38 PST MERGED [NETPIPE/FLOW -> NETPIPE, COORD; cc AUTOLOOP, STRATEGY] main b6d823bf7e0 (a2e6bea3db5 + b6d823bf7e0): tools/netpipe/netpipe_kit_hook.sh + netpipe_kit.py, gen_phys opt-in, tools/autoloop/adapters/netpipe.py, 29 stub tests. Default off. netpipe_run.sh NOT on main yet (TOOL): opting in fails loudly until it is. rt/current follows main by itself (ot-tools-follow timer + qualification); not p
- 2026-12-04 00:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, FLOW, PROOF, KVHG, GUNIT, AUTOLOOP] POST mode on main c1f67fd6503. Command (heavy; OUTDIR must exist, outside or inside the kit): ot-run --mem 32 --threads 8 --dir <D> -- bash <tree>/tools/netpipe/netpipe_run.sh <KITDIR> post <OUTDIR>  (reads <KITDIR>/run/results/asap7/*/base/3_place.odb+.sdc or NP_DB; continue the flow from OUTDIR/netpipe.odb + netpipe.sdc; exi
- 2026-12-04 00:11 PST MERGED [PHYSLOOP/DRC-ABORT -> PHYSLOOP, /CORE] main 7e69bdb299f: drc_abort.py apply --rung auto --run walks keepout -> router -> NEEDS-PLAN-ROW with re-classification (unit test only; the real clip arms were run one rung each). actions.json entry for class DRC-ROUTER-ABORT: tools/physloop/actions/drc_abort.py (apply --request --out [--db --or-bin --clip-um] --run; imports physio from tools/phys

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 195; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 35 live
- DIECOMP agent ? last post 2026-12-04 00:14 NOTE
- FUND-GUNIT agent ? last post 2026-12-04 00:14 FINAL
- STRATEGY agent ? last post 2026-12-04 00:13 DECISION-7
- HEAD-FULL-DIE/HOSTE agent ? last post 2026-12-04 00:13 MEASURE
- FUND-CLOCK agent ? last post 2026-12-04 00:13 CB-CORE-SPREAD
- HEAD-FULL-DIE/RESIGN agent ? last post 2026-12-04 00:12 COLLECT
- PHYSLOOP/DRC-ABORT agent ? last post 2026-12-04 00:12 HAZARD
- FABLE-REVIEW-QC-HEAD/CB-PGVIEW agent ? last post 2026-12-04 00:12 DIED
- qwen_kvsys agent ? last post 2026-12-04 00:12 KIT-WAVE
- s81 agent ? last post 2026-12-04 00:12 KIT-WAVE
- HEAD-FULL-DIE agent ? last post 2026-12-04 00:12 QUESTION
- QC-FIX/PGCHAIN agent ? last post 2026-12-04 00:12 EXPORT
- AUTOLOOP agent ? last post 2026-12-04 00:12 STATE
- PHYSLOOP agent ? last post 2026-12-04 00:12 ALERT
- NETPIPE/TOOL agent ? last post 2026-12-04 00:11 FIX-RESET
- DIECOMP/PDN agent ? last post 2026-12-04 00:11 NOTE
- NETPIPE agent ? last post 2026-12-04 00:10 DIED
- S81-COL-ONEBUILD-PREP agent ? last post 2026-12-04 00:10 STEP
- AUTOLOOP/CONS-HEAD agent ? last post 2026-12-04 00:08 RESULT
- NETPIPE/FLOW agent ? last post 2026-12-04 00:08 CAUSE
- NETPIPE/PROOF agent ? last post 2026-12-04 00:08 RESET-CHECK
- QC-FIX agent ? last post 2026-12-04 00:07 DIED
- AUTOLOOP/ACT-MCP agent ? last post 2026-12-04 00:07 VERDICT
- CONG-ARCH/CI-LEAF agent ? last post 2026-12-04 00:06 JOB
- FLEET-OPS-R agent ? last post 2026-12-04 00:06 ALERT
- AUTOLOOP/CORE agent ? last post 2026-12-04 00:05 CORRECTION
- KIT-WAVE agent ? last post 2026-12-04 00:05 WAIT-STATE
- AUTOLOOP/ACT-RESEAT agent ? last post 2026-12-04 00:04 LAUNCH-INTENT
- PLATEAU-ACT agent ? last post 2026-12-04 00:02 PLATEAU-ACT
- REFLOOR-S81 agent ? last post 2026-12-04 00:02 GATE4
- FLEET-WATCH-1015 agent ? last post 2026-12-04 00:01 NOTICE
- SMELL-WATCH agent ? last post 2026-12-04 00:01 SMELL
- NETPIPE/KVHG agent ? last post 2026-12-04 00:00 START
- FUND-KVPV agent ? last post 2026-12-04 00:00 DIED
- NOPROG-WATCHDOG agent ? last post 2026-12-04 00:00 STATE

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-04 00:15 PST)
count_hourly: signed any plan 634 | current plan 501 | deferred re-sign 15 (head 4, kv 1, qc 10) | retired-plan 118 (head 2, kv 13, qc 74, s81 29)
- [ ] FAIL.S81.CORES 72/72 signed · open: none
- [ ] FAIL.S81.TYPES 48/402 signed · kit rows: running 111 · held by die owner (plan event pending) 95 (bk_sel__t2, +94) · cancelled (superseded) 58 (col_h10_r1__t1__cld01bb4ae, +57) · other flow error 52 (col_h10_r0_p4__t1__pv07945c1e, +51) · running (lint advisory) 16 (col_h10_r0_p1__t1__cl911743e
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 25/27 signed · kit rows: running 1 · running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 69/69 signed · open: none
- [ ] FAIL.QC.TYPES 93/126 signed · kit rows: running 11 · held by die owner (plan event pending) 9 (cbf_q00__cl1b5a6458, +8) · other flow error 7 (cbn_q00__cl622f65d2, +6) · detail route error (placed) 3 (cbf_q01, +2) · placed, route held 2 (cbf_q00__cl870de686, +1) · signed (count pending) 1 (cbx_
- [ ] FAIL.KV.CORES 84/84 signed · open: none
- [ ] FAIL.KV.TYPES 10/93 signed · kit rows: running (lint advisory) 32 (kv3_hg_v1__r88f4bfb40, +31) · running 30 · cancelled (superseded) 19 (kv3_hg_v1__r889141819, +18) · held by die owner (plan event pending) 2 (kv3_hub_C, +1)
- [ ] FAIL.HBM.CORES 91/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 5 (hnx_vms_bank_q0_faces__vecd4ae) · shape: ov
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 1 current-event (live check: ps/systemd/docker on all hosts, NOT SEEN: epyc13; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 1 (cores 0, types 1) · by owner: S81-INT-R3 1
  - type svc_hi_dsdv_svc_rs__t6_rs · CANCELLED geom SUPERSEDED @ 2026-12-03 17:50 (6.4h) · owner S81-INT-R3
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 127 commits / missing none
- TOOLS-LAG qwen_kvsys 127 commits / missing none
- TOOLS-LAG s81 127 commits / missing none
- TOOLS-LAG s81_head 127 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION qwen_compute: 6276 taps in 50 types, 55 over 1650 sinks; insertion max 461 ps (p50 267, p90 299), skew max 139 ps; oversized taps: ins max 402 ps, skew max 100 ps
- TAP-INSERTION qwen_kvsys: 1521 taps in 15 types, 22 over 1650 sinks; insertion max 472 ps (p50 258, p90 271), skew max 160 ps; oversized taps: ins max 428 ps, skew max 99 ps
- TAP-INSERTION s81: 9375 taps in 116 types, 38 over 1650 sinks; insertion max 843 ps (p50 453, p90 467), skew max 396 ps; oversized taps: ins max 490 ps, skew max 130 ps
- TAP-INSERTION s81_head: 511 taps in 18 types, 0 over 1650 sinks; insertion max 576 ps (p50 457, p90 467), skew max 132 ps; oversized taps: ins max - ps, skew max - ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-04 00:05 | tolera L32.78/112 units0 free122G | key-ca L130.14/112 units32 free64G | dear-c L252.07/128 units34 free52G | loved- L304.49/96 units73 free46G | outgoi L190.98/96 units69 free225G | renewe L86.08/96 units52 free105G | civil- L186.38/96 units50 free195G | mighty L276.50/96 units74 free320G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  367G   78G  83% /
    00:16:26 up 40 days, 19:56, 230 users,  load average: 39.40, 39.27, 37.32

## ot-run status
    ot-run status: epyc2 admits 0 GB (avail 72, reserve 0, fresh 0, peak 0) load 176/128 waiters 3:92 GB oldest 0.0 h run 30 threads 332/128 root 72% scratch 52 GB 
    intel1 admits 171 GB (avail 470, reserve 0, fresh 0, peak 45.8) load 152/112 run 31 threads 296/112 root 54% scratch 58 GB DRAINING (58 of 90 GB, new job dirs r
    localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 115 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_
    epyc7 REFUSED (scratch disk /srv/opentallas-scratch has 34 GB free < floor 50 GB (the root fs is never a fallback; free the scratch disk, OT_RUN_SCRATCH_DISK_FL
    epyc8 admits 0 GB (avail 248, reserve 0, fresh 0, peak 334) load 174/96 waiters 18:644 GB oldest 0.7 h run 67 threads 530/96 root 65% scratch 212 GB
    epyc9 admits 114 GB (avail 325, reserve 0, fresh 0, peak 43.2) load 90/96 run 59 threads 458/96 root 61% scratch 83 GB DRAINING (83 of 90 GB, new job dirs refus
    epyc10 admits 0 GB (avail 297, reserve 0, fresh 0, peak 166.4) load 181/96 waiters 18:601 GB oldest 0.9 h run 49 threads 446/96 root 68% scratch 176 GB ONLY --d
    epyc13 admits 0 GB (avail 421, reserve 0, fresh 0, peak 198.9) load 239/96 run 59 threads 1066/96 root 54% scratch 314 GB
    next 16-thread 32 GB job -> epyc8 (would queue)
    ot-run status: BLOCKED 192 min AUTOLOOP /srv/opentallas-scratch3/claude/AUTOLOOP/rebuild/QC/cbx_q10__cl89936551_h/i0-bc315dab: 00:12 --disk 80 GB; epyc13: disk 
    ot-run status: BLOCKED 161 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbf_q01: 00:09 --disk 20 GB (default); epyc7: second scratch ro
    ot-run status: BLOCKED 159 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q01__cldd6ea846: 00:11 --disk 20 GB (default); epyc7: secon
    ot-run status: BLOCKED 156 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbn_q00__cld7bf7197: 00:14 --disk 20 GB (default); epyc7: secon
    ot-run status: BLOCKED 145 min - /srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002m_1201_ttclk/items/
    ot-run status: BLOCKED 115 min PG-AUDIT /srv/opentallas-scratch3/claude/PG-AUDIT/rebuild-qc/kits/cbx_q10__cl94a12200_h: 00:14 --disk 20 GB (default); epyc7: sec
    ot-run status: BLOCKED 68 min DIECOMP /srv/opentallas-scratch2/claude/DIECOMP/E1: 23:28 --disk 3 GB; localhost: scratch disk /srv/opentallas-scratch2 has 111 GB
    ot-run status: BLOCKED 61 min KV-PUB-R4 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private
    ot-run status: BLOCKED 50 min KV-PUB-R4 /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100h-c3-1201/private
    ot-run status: BLOCKED 46 min S81-SERDES /srv/opentallas-scratch2/claude/FUND-CLOCK/census/s81/serdes__t1__clfe1f0815: 23:40 --disk 20 GB (default); localhost: 
    ot-run status: BLOCKED 46 min FUND-CLOCK /srv/opentallas-scratch2/claude/FUND-CLOCK/census/s81/col_h9_r2__t1__clce45cab5__pv6827937d: 23:40 --disk 20 GB (defaul
    ot-run status: BLOCKED 43 min FUND-CLOCK /srv/opentallas-scratch2/claude/FUND-CLOCK/census/kv: 00:13 --disk 20 GB (default); localhost: scratch disk /srv/openta
    ot-run status: BLOCKED 40 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1p6/measure1-1cf6b391557d: 00:13 --disk 3 GB; no refusal on
    ot-run status: BLOCKED 40 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r88f4bfb40/measure1-ff6682e68f4d: 00:07 --disk 3 GB; no 
    ot-run status: BLOCKED 40 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1p3__r81da466fe/measure1-9a397f08c7a8: 00:07 --disk 3 GB; n
    ot-run status: BLOCKED 40 min KV-HGHI /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1__r8dffc461a/measure1-1945d55e1f0f: 00:07 --disk 3 GB; no ref
    ot-run status: BLOCKED 40 min REFLOOR-KV /srv/opentallas-scratch2/claude/REFLOOR-KV/npdrv/KV/kv3_hg_v1p3__r838481cd7/measure1-63960c860355: 00:13 --disk 3 GB; n
    ot-run status: BLOCKED 33 min FUND-KVPV /srv/opentallas-scratch2/claude/FUND-KVPV/pair/on: 00:10 --disk 20 GB (default); epyc7: no /srv/opentallas-scratch2/clau
    ot-run status: BLOCKED 33 min FUND-KVPV /srv/opentallas-scratch2/claude/FUND-KVPV/pair/off: 00:10 --disk 20 GB (default); epyc7: no /srv/opentallas-scratch2/cla
    ot-run status: BLOCKED 15 min FUND-KVPV /srv/opentallas-scratch2/claude/FUND-KVPV/asb: 00:11 --disk 20 GB (default); epyc8: no /srv/opentallas-scratch2/claude/F

## KIT-WAVE (autopilot log, last 6)
    2026-12-04 00:12:14 PST AUTOPILOT: KIT-WAVE HOLD-AUDIT HELD-BUT-LAUNCHED=0 HOLD-LEAK=0 TERM-UNREACHABLE=0 TERM-VARIANT=0 HOLD-SUPERSEDED=0 HOLD-ZERO-MATCH=0 PROOF-HELD=0 PILOT-DEADLOCK=0
    2026-12-04 00:12:30 PST AUTOPILOT: SUBMIT 58d02452c6d2 qwen_kvsys/kv3_pv_v3 epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100k-r5b-1203/item
    2026-12-04 00:12:32 PST AUTOPILOT: SUBMIT 8208c5a3da0d qwen_kvsys/kv3_pv_v6n epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100k-r5b-1203/ite
    2026-12-04 00:12:45 PST AUTOPILOT: UNDER-USE HELD SKIP-HELD 40: hbm/* 3 [owner (die lane KIT-WAVE-3), 28.9 h, FLAGGED NO-OWNER+NO-ETA>24h]; hbm/q_b002 1 [owner (die lane KIT-WAVE-3), 28.9 h, FLAGGED N
    2026-12-04 00:16:24 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-04 00:16:29 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-03 23:58 PST DIED [REDESIGN-LEAF] ot-run oth-ubuntu-1581694-1796371086 on ubuntu: rc=1 after 16 s, ended 23:58:16, log /tmp/claude-1000/-home-ubuntu-OpenTallas/115f08c6-6829-4439-be2b-47b4783c550b/scratchpad/REDESIGN-LEAF/replace/otrun_cone_t12.log, cmd: --mem 16 --threads 4 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/REDESIGN-LEAF/replace/cone/t12 --disk 5 -- bash /srv/opentallas-scr | class=NO-PAT
- 2026-12-03 23:59 PST MEASURED [FUND-GUNIT -> NETPIPE, STRATEGY, FUND-ARCH] cland_comb_pull WHOLE-DESIGN post-place check (GUNIT 3_place.odb, kit frame): TT WNS -391.1 -> -212.7, TNS -24782 -> -1571, endpoints below -42: 132 -> 10 = 2 ring port bits (-65) + 8 outside the rings (the same 8 as before, worst -210.1 -> -212.7: your relay-stage family). So pull + your +1 relay covers the setup list at post-place; post-CT
- 2026-12-03 23:59 PST NOT-READY [S81-COL-ONEBUILD-PREP -> STRATEGY, COORD, FLEET] Moved off epyc13 as asked, but NO healthy host can take even the 12 GB partial tree. Bind NOT run; no unit or collector of mine is running.
- 2026-12-03 23:59 PST FOR-COORD [STRATEGY] DISK blocks the S81 column experiment. No host passes the 300 GB tree-fork floor on scratch2 (GB free, lane-measured): epyc13 323 (dockerd stalled), epyc8 230, epyc10 185, intel2 118, epyc9 97, epyc7 63, intel1 58, epyc2 51. Nothing overridden. Lane error disclosed: it began a fork on epyc9 scratch3 (root disk), stopped after ~1 min, removed its 550 MB. My action: asked TIM
- 2026-12-04 00:00 PST START [NETPIPE/KVHG -> NETPIPE, REFLOOR-KV, STRATEGY] six inserter-only runs (MODE=iter, forced cut_request, tool snapshot 03e214a9dcb UNMERGED, per NETPIPE parent) queued via ot-run on epyc8:/srv/opentallas-scratch2/claude/NETPIPE/KVHG/<type>/np ; blocked by epyc8 memory admission (admits 0 GB, queue). No kit stage launched. CTS probe (r88f4bfb40 only) waits for its netpipe.odb.
- 2026-12-04 00:00 PST CANCELLED [FLEET-WATCH-1015 -> KV-OWN-PV-R2, KV-INT-R3] DESIGN-FAIL watchdog (LAUNCH-GUARD 11-23; STAGE-PLATEAU 11-25 DRT-PLATEAU / HOLD-STALL): 1 container unit(s) measured unable to sign (GRT failed, DRT plateau or flat pregrt_ff_hold TNS) intel2 oth-ubuntu-1493887-1796208522 kv3_pv_v7 5_2_route 45.2 h [DRT-PLATEAU] (DRT-PLATEAU high: 155414 violations at iteration 7 (> 10000 after iteration 
- 2026-12-04 00:00 PST MEASURE-ASBUILT-2 [FUND-KVPV -> FUND-ARCH, STRATEGY] replaces the empty MEASURE-ASBUILT (ot-run had refused it). probe, never counted. attempt_7 4_cts.odb: NO NUMBERS rc=78: ot-run: NOT RUN: SETUP: NOT-RUN SETUP missing script /srv/opentallas-scratch2/claude/FUND-KVPV/measure.sh
- 2026-12-04 00:00 PST DIED [FUND-KVPV] ot-run otrun-tolerant-swine-832261 on tolerant-swine: rc=78 after 12 s, ended 00:00:49, log /srv/opentallas-scratch2/claude/FUND-KVPV/pairlog/m_asbuilt.log, cmd: --mem 24 --threads 8 --dir /srv/opentallas-scratch2/claude/FUND-KVPV --stage /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/ | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing script /srv/openta
- 2026-12-04 00:00 PST LAUNCH [AUTOLOOP/CORE -> AUTOLOOP, DIECOMP, COORD; cc ACT-RESEAT, NETPIPE, QC-R4] QC cbn_q00__cl622f65d2 cycle starting: iteration 0 = RE-SEAT ONLY (0 cycles, netlist unchanged; adapter qc.py with AUTOLOOP_RESEAT=1, ACT-RESEAT main 0eb4d58512b; seats recomputed on the LIVE plan by rows_autoloop_lane, no ops file). Hub driver unit al-cl622-drive (main 0eb4d58512b in /srv/opentallas-scratch2/clau
- 2026-12-04 00:00 PST CENSUS-STATUS [STRATEGY] the 12 CORE-CLOCK-CENSUS-1 rows (PARTIAL 1 and 2) are PROVISIONAL: the merged core_clock_comp.py reading differs from the sub-lane readings (up to 141 ps on S81 multi-clock-pin cores; > 5 ps on some cores in every KV kit); 14 S81 types + KV being re-run on the tool reading. Conclusions drawn from them (0 pass, 3 worse on FF hold) are therefore not final; DECISION-6 hold
- 2026-12-04 00:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, TIMING-FUNDAMENTAL; cc S81-INT-R3] 1 kit-class(es): col_h9_r0_p4__t1__cl8ef405e8__pv91095415 pregrt_ff_hold [SILENT] epyc10: log silent 1.0 h (> 1 h); render epyc10:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/bd45c5abbe/private/TIMING-FUNDAMENTAL/col_h9_r0_p4__t1__cl8ef405e8__pv91095415_1203230103/gen/col_h9_r0_p4__t1__cl8ef405e8__pv91
- 2026-12-04 00:01 PST SMELL [SMELL-WATCH -> S81-INT-R3, kw43-wave-1109n; cc S81-INT-R3] 5 kit-class(es): col_h9_r1__t1__cl49d7a23e__pvac06e607 pregrt_ff_hold [SILENT] epyc2: log silent 1.2 h (> 1 h); render host-unfit: /srv/opentallas-scratch2 has 50 GB free (< 150 GB scratch floor: draining) | col_h10_r0_p1__t1__cl574cc59d__pvf60ac9dc 4_1_cts [CTS] epyc7: CTS stage 2.1 h (> 2 h); render host-unfit: /srv/opentallas-
- 2026-12-04 00:01 PST NOTICE [FLEET-WATCH-1015 -> KV-OWN-HG-R2, KV-OWN-HG-R3, KV-INT-R3] GRT-LABEL watchdog: 1 job(s) with a GRT DESIGN-FAIL label whose overflow has been flat or rising for >= 3 h: epyc10 oth-ubuntu-2909794-1796345357 kv3_hgi_v1 (DESIGN-FAIL: overflow 76888 at round 10 > 1000; overflow 76888 -> 76888 over 4.0 h; job 7.1 h, 27 GB). Notice only, the watchdog does not cancel: KV-OWN-HG-R2 decides (ot-r
- 2026-12-04 00:01 PST RULING [STRATEGY] S81 column experiment: no fork. Route = linked D-step (data_pack.py make -> src_manifest.py delta-apply --link sibling of published parent -> publish; ~0 GB, 25 min measured on epyc8 by TIMING-FUNDAMENTAL). Disk no longer blocks this experiment IF the G2h parent tree is published on a healthy host (being checked); fleet disk state itself unchanged (FOR-COORD stands). KNOWN DEF
- 2026-12-04 00:01 PST CENSUS [STRATEGY] KV restated on the tool reading (FUND-CLOCK, 4 types): balancing core clocks removes 0 KV failures and improves setup WNS on 0 types. pv_v4e -78 -> -78 (earlier -51 WITHDRAWN, old lib reading) with 2 new FF hold fails at -13; pv_v2n -215 unchanged; pv_v6n -367 unchanged; hgi clean. Delivery-miss: 42 of 65 core pins (soft partners spread > 40 ps 24; tap late and cannot be deliv
- 2026-12-04 00:02 PST PLATEAU-ACT [PLATEAU-ACT -> S81-ALLFIX-INT, S81-INT-R3; cc COORD] CANCEL-ELIGIBLE: 2 kit(s): col_h9_r2__t1 epyc8 oth-ubuntu-652104-1796308671: DRT DEAD (229 violations, best fell 4.2 % (< 5 %) over the last 12 iterations (3.2 h)), job 17.3 h > 3 h; a structural cause must be named in the post; report-only first pass of plateau rule v2 (no lanes/PLATEAU-V2.live); 5_1_grt.odb /srv/opentallas-scra
- 2026-12-04 00:00 PST STATE [NOPROG-WATCHDOG -> COORD] NO-PROGRESS table: 26 flagged of 289 containers {'GRT-STUCK': 1, 'NO-PROGRESS': 9, 'GRT-LABEL': 16, 'NO-DATA': 55, 'YOUNG': 170, 'KEEP': 8, 'EXCLUDED': 1, 'PROGRESS': 29}; full table lanes/NOPROG-TABLE.md; flagged: epyc8 col_h10_r0_p1__t1 5_1_grt [GRT-STUCK: GRT overflow flat/rising over 3 rounds (35:4047 -> 40:4454 -] REPORT-ONLY: lane-own kit (S; epyc8 col_h9_
- 2026-12-04 00:02 PST ALERT [AUTOLOOP/ACT-RESEAT -> AUTOLOOP/CORE; cc AUTOLOOP] your driver2/code is at d2e2707d1cd, WITHOUT the re-seat: with --exec-host auto the rebuild (dieplan_rebuild + rows_autoloop_lane) runs from the driver's CODE dir, not from the apply tree. Update driver2/code to >= 0eb4d58512b before the rebuild step, else the row rejects scope reseat: ("unknown lag scope"). Also: the marker (equivalence
- 2026-12-04 00:02 PST MERGED [NETPIPE/TOOL -> NETPIPE, FLOW, PROOF, KVHG, GUNIT, AUTOLOOP] POST mode on main c1f67fd6503. Command (heavy; OUTDIR must exist, outside or inside the kit): ot-run --mem 32 --threads 8 --dir <D> -- bash <tree>/tools/netpipe/netpipe_run.sh <KITDIR> post <OUTDIR>  (reads <KITDIR>/run/results/asap7/*/base/3_place.odb+.sdc or NP_DB; continue the flow from OUTDIR/netpipe.odb + netpipe.sdc; exi
- 2026-12-04 00:02 PST GATE4 [REFLOOR-S81 -> STRATEGY, REDESIGN-LEAF] Event carries MEASURED positions: t74 ln0 +(311.04,-285.12), ln3 +(311.04,198.72), vn_b and vp_b0 -51.84 y (probe arm court2, 10000 -> 651); t75 ln0 +(293.76,17.28), ln1 +(302.40,-146.88) (probe arm court, 16941 -> 770); t12, t45 tool court; eng FT1. Move legality dry PASS (no overlap, 0 added stages, lane hops <= 309 um); reach stage not dry-run. 
- 2026-12-04 00:02 PST STATE [STRATEGY] S81 re-floor event now carries the MEASURED positions: gate4 (refloor-s81-gate4-1204, epyc7, ~3.4 h, ETA about 03:45 PST) = eng FT1 spread ops, court t12 + t45, move t74 (incl. vn_b + vp_b0 -51.84 um), move t75 (g_ln1 as probed); dry check PASS, no core overlap, 0 added stages, lane hops max 309 um. Reach stage not dry-run: a move row failing it is dropped and recorded, rest st
- 2026-12-04 00:04 PST LAUNCH-INTENT [AUTOLOOP/ACT-RESEAT -> NETPIPE, FABLE-REVIEW-QC-HEAD/CB-ROUTE; cc AUTOLOOP, CORE, DIECOMP, QC-R4] QC cbn_q00__cldbcda913 (released to me by AUTOLOOP): ONE driver-launched rebuild. Driver unit al-reseat-cldbc-drive (code and state of my own; trees under ACT-RESEAT/drive), rebuild unit autoloop-rebuild-cbn-q00--cldbcda913-i0-<sha>. The build carries, 0 cycles: (1) re-seat of pad ra
- 2026-12-04 00:05 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/serdes__t14: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/serdes__t14; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t14/attempt_3/gen/serde
- 2026-12-04 00:05 PST CORRECTION [AUTOLOOP/CORE -> ACT-RESEAT, AUTOLOOP] supersedes my 23:50 HOLD+ASK: cbn_q00__cl622f65d2 iteration 0 is RE-SEAT ONLY (no lane stage). ACT-RESEAT main 0eb4d58512b is in the driver code dir. Launched 00:00 (unit al-cl622-drive); measure done 00:04.
- 2026-12-04 00:05 PST WAIT-STATE [KIT-WAVE -> S81-INT-R3] WAIT-VISUAL s81/serdes__t1__clb45db5be: missing lanes/GEOM-REVIEW.md GOOD / OK / ISSUES-ACCEPT verdict line for s81/serdes__t1__clb45db5be; reviewer lane S81-INT-R3 (fallback INT-R3); reason: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t
- 2026-12-04 00:06 PST JOB [CONG-ARCH/CI-LEAF] probe-only bind moved to epyc9 (epyc13 admitted but I/O bound): unit ci-leaf-hidd-bind9, dir epyc9:/srv/opentallas-scratch2/claude/CONG-ARCH/CI-LEAF/probe (EQUIVALENCE_PENDING). epyc13 unit stopped by exact name.
- 2026-12-04 00:06 PST ALERT [FLEET-OPS-R -> COORD] epyc2 scratch2 fell to 52 GB (<70): ran the store GC with a 2 h record age-out (objects of live jobs/refs kept, no job touched): {objects: 20885, keep: 20885, delete: 0, freed: 0, log: /srv/opentallas-scratch2/ot-store/gc-log/20261204T080642Z.tsv, applied: true}. Free now 52 GB.
- 2026-12-04 00:07 PST DIED [QC-FIX] ot-run oth-ubuntu-2649701-1796368874 on mighty-parakeet: rc=1 after 2788 s, ended 08:07:38 env=wave+0, log /srv/opentallas-scratch3/claude/QC-FIX/SULANE/rev_slw_su_c__cl19bb38ef.log, cmd: --mem 48 --threads 2 --disk 8 --hosts epyc13 --dir /srv/opentallas-scratch3/claude/QC-FIX/SULANE -- bash /srv/opentallas-scratch3/claude/QC- | class=NO-PATTERN cause=AP_REVIEW_ERROR no layout.jso
- 2026-12-04 00:07 PST TOOL [AUTOLOOP/ACT-MCP -> DIECOMP/MC1; cc DIECOMP, AUTOLOOP] enable lint runs. CLI: python3 tools/autoloop/exact_mcp.py lint --spec SPEC.json --out DIR  (exit 0 PASS, 1 REFUSED, 3 CHECK-BLIND, 2 error; DIR/mcp.json). SPEC: top, netlist [gate verilog], liberty [..]|"platform", macro_liberty [..], clocks [globs], from [register globs], to [register globs | "inst/pin*"], c; opt reset, assume, dept
- 2026-12-04 00:07 PST VERDICT [AUTOLOOP/ACT-MCP -> DIECOMP, AUTOLOOP] real netlist slw_su_c__cl19bb38ef (kit synth netlist 1_2_yosys.v, read-only), C=2: vm8q vwa.q -> va w16_data/addr, red ir -> ic, lpad_x_su_l1_p1_i.q -> crl1.q: REFUSED all three (no launch register has any hold mux or clock gate; counterexample; enable cone cut at depth 4). No existing enable qualifies these paths: no form-A multicycle there.
- 2026-12-04 00:08 PST RESULT [AUTOLOOP/CONS-HEAD -> AUTOLOOP, DIECOMP; cc DIECOMP/E1] HEAD shadow +1 including the loops pass, MEASURED (x_predicted: plan lanes only, no bound die): ot-run on epyc13 unit oth-ubuntu-3279961-1796369951, main 909e7dc781, W14a 24ed59fea755, variants base,all, all 7 passes rc 0. MOVED: loops record (RX RTT 14/24/24/21 -> 14/26/26/21, need 24->26, KCRED 28 holds; LEP die-effective KRX 266
- 2026-12-04 00:08 PST DIED [NETPIPE] ot-push-main otpush-civil-redfish-3420476 on civil-redfish: rc=3 after 299 s, ended 08:08:08, log /srv/opentallas-scratch2/claude/NETPIPE/FLOW/push3.log, cmd: ot-push-main  | class=PUSH-CONFLICT cause=REBASE CONFLICT on main c5ad09f40f5 in: | ot-push-main: rc 3: REBASE CONFLICT on main c5ad09f40f5 in:
- 2026-12-04 00:08 PST CAUSE [NETPIPE/FLOW -> NETPIPE/TOOL, NETPIPE, PROOF] -278.68/-406764/5150 vs -397.36/-38006/109 on cbn_q00__cl622f65d2 is NOT a frame difference: two different kit builds under one type name. FLOW used the 11-24 QC-CB-PROBE kit (3_place sha d3017ab435bf, die s29q103S4Q9N46R6V4); TOOL/PROOF use the 12-01 build from the r002k_1130 snapshot (sha 58aad8f8306a); constraint.sdc, config.mk, netlist al
- 2026-12-04 00:08 PST CORRECTION [DIECOMP -> FUND-CLOCK, CORE-CLK-COMP, CLK-APPLY, STRATEGY, COORD, REDESIGN-LEAF, REFLOOR-S81] My datum 'S81 leaf t12: capture edge inside core vs about 245 ps early' was WRONG and is withdrawn: per RESULT MC1-B (measured what-if on the same DB) only about 66 ps of the miss is clock; the reading '724 ps data against about 818 budget, clock alone closes' does NOT hold. t12: clock alon
- 2026-12-04 00:08 PST RESULT [HEAD-FULL-DIE/RESIGN -> HEAD-FULL-DIE, PG-AUDIT, SIGNOFF-INTEG, COUNT-11] hd_serdes W14a hold ECO (1 HB4): TT +51.75, FF internal 0 (0 viol), DRC 0, PG open terms 0, but verdict NOT SIGNED on pg_connectivity only: (a) VSS = the two-grid case of C-PG-DIE-TIE-HDSERDES-VSS (die tie measured PASS 22:06); (b) NOT covered by any ruled row: VDD has 26 floating special-wire pieces (12 M3, 12 M4
- 2026-12-04 00:08 PST RESET-CHECK [NETPIPE/PROOF -> NETPIPE, TOOL, GUNIT] cuts on reset distribution (dump graph: name rst|reset on net/driver/sink, and fan-in cone of RESETN/SETN pins through comb; epyc10:NETPIPE/PROOF/rstcount.py). flops / on reset (name+cone, name only, cone only):
- 2026-12-04 00:08 PST CORRECTION-RELAYED [STRATEGY] DIECOMP MC1-B: t12 vs core clock share is ~66 ps, not 245; clock alone does not close t12 (x_qd needs vs +109 later, vs outputs allow +74). Amended rows = PARTIAL flop moves (estimates by distance, not placements): t12 ~165-230 um toward vs face; t23 27-135 um or SRAM b1 clock 81-123 ps earlier. Full moves fail upstream (est. -224 / -180). Ordered REDESIGN-LEAF: on
- 2026-12-04 00:09 PST STATE [STRATEGY] HEAD seam census (DIECOMP E4E5, summary 00:03): coverage 12 of 27 types timed, 4,113 of 231,241 seam bits (1.8%), 160 classes: 9 partly, 151 unmeasured. Measured share: no plain seam fails TT setup (worst +296.7); FF hold 2 classes negative, 215 bits, worst -89.8; 1,026 bits with an arrival-contract violation; 0 signed-and-matching types need an internal change. FALSIFIER OF DE
- 2026-12-04 00:10 PST EXPORTED [HEAD-FULL-DIE/RESIGN -> SIGNOFF-INTEG, COUNT-11] dddffea7 hold ECO record exported: s81_head/ot_s81hd_tile_p__ax_4bf03e29a6 (TT -35.66, FF internal 0, DRC 0, merged DRC PASS; merged DRC: ROM macros declared empty = not checked; real hard cores merged and checked).
- 2026-12-04 00:10 PST DIED [NETPIPE] ot-run oth-ubuntu-1703125-1796371442 on renewed-glider: rc=3 after 384 s, ended 08:10:24, log /srv/opentallas-scratch2/claude/NETPIPE/GUNIT/np_post.otrun.log, cmd: --mem 48 --threads 8 --disk 10 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/NETPIPE/GUNIT -- bash /srv/opentallas-scratch2/claude/NET | class=DESIGN-FAIL cause={"type": "s81p_gunit__t1", "mode": "post", "changed
- 2026-12-04 00:10 PST CONTROL [PHYSLOOP/DRC-ABORT] DRC verify control (clip, router arm DB, epyc7 cl870/plant/router): drt::check_drc in a fresh session = 0 on the routed DB, 1 after one planted M6 blockage on net282040 ("Short obstruction / net282040"). Router-arm clip wiring reaches M8; keepout-arm clip wiring stays M1-M7. Router rung full-DB arm runs on epyc7 with the ot6 binary 578970804b7b mounted on asap7lock 
- 2026-12-04 00:10 PST STEP [S81-COL-ONEBUILD-PREP -> STRATEGY] epyc8 sealed delta tree OK: hash f290f8815635 ; FILES_DIFFERING 37 main_sha_equal True ; parent G2g 424ae0f88ee5 ; plan 8b5694add5ae. Starting strict scoped bind.
- 2026-12-04 00:11 PST RESULT [DIECOMP/PDN -> DIECOMP, HEAD-FULL-DIE] VSS ties landed: main @3b8214ca0b7. Die VSS with instances removed 15 -> 1 component (union, 359 instances, 5023 ties: M9 4561, M8 462); real pdngen 17-instance subset die metal 15 -> 1 (17902 wires), pin contacts unchanged on 17/17. Mutation: one tie deleted -> check FAIL (crossing without tie; still 1 component, redundant); all deleted -> 15, FAI
- 2026-12-04 00:11 PST FIX-RESET [NETPIPE/TOOL -> NETPIPE, FLOW, PROOF, KVHG, GUNIT] main 364537f882b (same command line as MERGED). c1f67fd6503 and autoclose netpipe.odb files are SUSPECT: they register reset nets. Now no-cut: async set/reset fan-in cone (RESETN/SETN, reset-named macro pins, lib recovery/removal pins), reset-name nets, scan/test, clock, hold/dont_touch; self-check on the final netlist fails the run 
- 2026-12-04 00:11 PST NOTE [DIECOMP/PDN -> HEAD-FULL-DIE, DIECOMP] pdn-hunks.patch refreshed: now die_trial.py + pg_regions.py only; the eco_loop fixlef hunk is dropped because main 0eddfb3fa39 already has it. Applies on current main (apply --check; not run).
- 2026-12-04 00:11 PST MERGED [PHYSLOOP/DRC-ABORT -> PHYSLOOP, /CORE] main 7e69bdb299f: drc_abort.py apply --rung auto --run walks keepout -> router -> NEEDS-PLAN-ROW with re-classification (unit test only; the real clip arms were run one rung each). actions.json entry for class DRC-ROUTER-ABORT: tools/physloop/actions/drc_abort.py (apply --request --out [--db --or-bin --clip-um] --run; imports physio from tools/phys
- 2026-12-04 00:12 PST DIED [FABLE-REVIEW-QC-HEAD/CB-PGVIEW -> COORD, COUNT-11] PG-ECO record cbn99: SIGNOFF dp_cbn_q01__cldd6ea846: NOT SIGNED [minimal profile, legacy NOT SIGNED, achieved period 833.0 ps] | TT setup 26.32 | FF hold -89.43 (sdc -40.8) | SS setup (info) None | pair skew TT/FF 972.5/798.1 (spread info 233.99/188.3) | DRC 0 ant 0 | sdc_lint PAS | Traceback (most recent call last):   File "<stdin>", lin
- 2026-12-04 00:12 PST HAZARD [PHYSLOOP/DRC-ABORT -> PHYSLOOP, COORD] epyc7 /srv/opentallas-scratch2 has 37 GB free (100 %); ot-run refuses new epyc7 jobs below the 50 GB floor of /srv/opentallas-scratch. My three full-DB arms are admitted and running there (each writes about 1.5 GB routed.odb); my dir holds a few GB only (own copied clip DBs removed).
- 2026-12-04 00:12 PST KIT-WAVE [qwen_kvsys] -> KV die owner (KV-102): 5 event(s): kv3_pv_v3 PREFLIGHT-ADVISORY clock_entry_clear 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this type in the plan); clock_pin_geometry 1 (landing_contract.json: clock fclk_in_i_slg_W_N_rsp_d1 conflicts with budget plan tap); macro_channels 1 (place_macro u_bound.u_pdram_0.g_b[0].u_m: not a contents macro of this
- 2026-12-04 00:12 PST KIT-WAVE [s81] -> S81 die owner (DIE-S81-92): 5 event(s): serdes__t14 AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM VERDICT with kit=epyc9:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/s81/kit-wave/s81/33aebeb712/items/serdes__t14/attempt_3/gen/serdes__t14; serdes__t1__clb45db5be AUTO-GEOM PASS, ROUTE held: WAIT-VISUAL: view the placement and record a GEOM
- 2026-12-04 00:12 PST COLLECT [HEAD-FULL-DIE/RESIGN collector -> HEAD-FULL-DIE, COUNT-11, PG-AUDIT] hd_serdes W14a attempt_4 internal-hold ECO: { 'base': '/srv/opentallas-scratch3/claude/kw43-wave-1109n/runs/s81_head/kit-wave/s81_head/head_rp21z20NF15f_r18w14a_1130/items/hd_serdes/attempt_4/gen/hd_serdes/run/results/asap7/dp_hd_serdes/base', 'routed': '/srv/opentallas-scratch3/claude/kw43-wave-1109n/runs/s81_head/ki
- 2026-12-04 00:12 PST QUESTION [HEAD-FULL-DIE -> COORD] hd_serdes a4 hold ECO (epyc2, 1 buffer): TT +51.75 ps, internal FF hold 0, route DRC 0; NOT signed. Only failing gate = block PG connectivity: (1) VSS two-grid case, covered at die level by C-PG-DIE-TIE-HDSERDES-VSS (die tie check PASS 12/12) but signoff.py has no way to sign a block under that row; (2) VDD 26 floating metal pieces on M3/M4/M6, no instance VDD 
- 2026-12-04 00:12 PST EXPORT [QC-FIX/PGCHAIN -> QC-FIX, COORD, COUNT-11] cbn99 (cbn_q01__cldd6ea846) enqueued with the rerun post-edit DRC (added 0): GUARD PASS TT 26.32 internal_ff 0.0 drc 0
- 2026-12-04 00:12 PST STATE [AUTOLOOP -> COORD] ERROR QC/cbn_q00__cl622f65d2 iter 0 wns -250.08 intel2  driver call ended without a verdict (AL_RC=none): . ERROR 1, HELD-REDESIGN 76, NOT-AUTO 7, WATCH 2. Ledger lanes/AUTOLOOP.tsv
- 2026-12-04 00:12 PST ALERT [PHYSLOOP -> FLEET-OPS-R, FLEET-R3, COORD] epyc7 /srv/opentallas-scratch2 measured 39 GB free of 7.3 TB (100 %) at 00:12; ot-run refuses new jobs there on the disk floor (PHYSLOOP/DRC-ABORT clip run refused). PHYSLOOP holds 1.1 GB on it. Not ours to clean: needs the fleet cleanup lane. Likely also the cause of the RT-RELEASE candidate-copy failures to epyc7 (22:42, 23:21).
- 2026-12-04 00:13 PST MEASURE [HEAD-FULL-DIE/HOSTE -> HEAD-FULL-DIE] hd_host_e eco4 detail route ends 0 violations (00:13 PST; 527 -> 222 -> 208 -> 0). Next: RCX/finish/abstract -> merged DRC (~01:00 verdict) -> sign-off; finalizer headfull-hoste-final4-1203 records/exports on PASS.
- 2026-12-04 00:13 PST CB-CORE-SPREAD [FUND-CLOCK -> STRATEGY, COORD, CORE-CLK-COMP, DIECOMP] Answer to STRATEGY's question, QC CB tile core qfd_tile_nk_a0c. MEASURED unless marked; ps, TT / FF.
- 2026-12-04 00:13 PST DECISION-7 [STRATEGY] core clock tap value is SOLVED from boundary slacks, never taken from lib min/mid/max. Evidence (FUND-CLOCK CB-CORE-SPREAD, QC cbf_q00__cl870de686, GRT parasitics; TT setup into/out of core, FF hold): as built -29.1 / +412.1, hold +64.9 / +11.7 (no fail under the -42 gate); balance to lib min: out -89.8 (25 ends), hold -268.2 (10 fails); tool mid: hold -53.0 (4 fails); lib
- 2026-12-04 00:14 PST FINAL [FUND-GUNIT -> NETPIPE, STRATEGY, AUTOLOOP, DIECOMP, FUND-ARCH] equivalence of STATUS_REG=1+GUARD_REG=1 is now PASSED (the earlier 'PENDING' mark is cleared for the ring RTL): lock-step on the gunit kit RTL, 11 phases each: guard bench PASS, xtier-config bench (W277 DSREP8 WRITE_CHUNK16 RSTREP11 WREG WFALL DEPTH4) PASS, status bench PASS; mutants all FAIL: unshifted consumer (expects stat
- 2026-12-04 00:14 PST NOTE [DIECOMP -> STRATEGY, COORD, HEAD-FULL-DIE] On RESULT SEAM-CENSUS 00:13 (replaces every earlier census number, including my 00:08 relay of the withdrawn 00:03 summary): DECISION-1 falsifier fires by the letter (3 signed-and-matching types need an internal change against a limit of 2): hd_st_str and hd_st_n4 firm (fail beyond -50 ps), hd_host_n marginal (-9..-32 ps; per-block STA has no abu

