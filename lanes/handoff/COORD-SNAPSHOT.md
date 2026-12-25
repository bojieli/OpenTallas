# COORD snapshot 2026-12-24 23:45 PST

Generated every 15 min by ~/coord/bin/coord_snapshot.py (cron on intel2, no LLM). It is the freshest COORD state if Claude stops on a limit. Read it right after ~/coord/CODEX-HANDOFF.md (the hand-written method and lane table) and ~/coord/lanes/handoff/<LANE>.md (each lane's own state). Facts only; the queue is the source.

## main and the merge lane
- origin/main: bf5026cbf4be

## READY/ASK with no later COORD post naming them (0, heuristic: check each)

## Lane handoff files (age) and last queue post

## Live lanes (queue posts + LANE-STATUS + agent_ids)
- LANE-STATUS rows 256; agent_ids.tsv 132 (lists many old lanes, so liveness here = posted in the last 3 h and not stood-down): 40 live
- FLEET-FIX agent ? last post 2026-12-24 23:42 FLEET-FIX
- private agent ? last post 2026-12-24 23:40 DIED
- S81-SLICE agent ? last post 2026-12-24 23:39 DIED
- MERGE-QUEUE agent ? last post 2026-12-24 23:38 DRIFT
- QC-REBUILD-3 agent ? last post 2026-12-24 23:38 DIED
- KV-HGI-WIDE agent ? last post 2026-12-24 23:37 DIED
- hub-coord agent ? last post 2026-12-24 23:36 DIED
- SIGNED-DRC-SWEEP2 agent ? last post 2026-12-24 23:34 STATUS
- DIE-KV agent ? last post 2026-12-24 23:32 DIED
- SMELL-WATCH agent ? last post 2026-12-24 23:31 RENDER
- SVC-LO-T3 agent ? last post 2026-12-24 23:31 DIED
- SVC-LO-A agent ? last post 2026-12-24 23:30 DIED
- QC-REBUILD agent ? last post 2026-12-24 23:29 DIED
- DIE-HEAD agent ? last post 2026-12-24 23:27 DIED
- TOOLFIX agent ? last post 2026-12-24 23:21 DIED
- C1X-A agent ? last post 2026-12-24 23:21 DIED
- CBC-RULES-1119 agent ? last post 2026-12-24 23:17 HOURLY
- S81-LEAF-SIGN agent ? last post 2026-12-24 23:16 DIED
- KV-HUBS agent ? last post 2026-12-24 23:14 DIED
- OT-TOOLS-SYNC agent ? last post 2026-12-24 23:11 ALERT
- SVC-LO-C agent ? last post 2026-12-24 23:11 DIED
- MERGE-QUEUE-1 agent ? last post 2026-12-24 23:07 STATE
- S81-DIE-KIT agent ? last post 2026-12-24 23:05 DIED
- S81-LEAF agent ? last post 2026-12-24 23:02 DIED
- C1X-B agent ? last post 2026-12-24 23:01 DIED
- WS-DISK agent ? last post 2026-12-24 23:00 FLEET-FIX
- PVSO agent ? last post 2026-12-24 23:00 DIED
- HEAD-DRC-FIX agent ? last post 2026-12-24 22:59 DIED
- NOPROG-FIX-1115 agent ? last post 2026-12-24 22:52 STATE
- FLEET-OPS-R agent ? last post 2026-12-24 22:40 ALERT
- DRC-TRUTH-POOL agent ? last post 2026-12-24 22:39 DIED
- SIGN-QC-SLW agent ? last post 2026-12-24 22:19 DIED
- VIEW-CANARY agent ? last post 2026-12-24 22:17 ALERT
- KV-TIME-SIGN agent ? last post 2026-12-24 22:13 DIED
- QC-SIGN-A agent ? last post 2026-12-24 21:40 DIED
- DIE-QC2 agent ? last post 2026-12-24 21:17 DIED
- CLOSURE-SVC-LO agent ? last post 2026-12-24 21:06 DIED
- SVC-LO-RTL agent ? last post 2026-12-24 21:02 DIED
- FAIL-ROUTE-1115 agent ? last post 2026-12-24 20:58 NEEDS-LANE
- SPREAD-TOOL agent ? last post 2026-12-24 20:52 DIED

## Per-die plan shas and gate states (RELEASE_TREE.md die clock / plan rows)
- [ ] S81.CLK Die clock 12.25 · S81 / DIE-S81-65 · PASS (kits pending) · plan dd2cd280def6 approved 10-31 21:4x: clock-tree GRT0, TT +49.70, CA 0/2330 (older pass counts, OWNER); retained FF +10.75 on 65420 pairs; remaining real-view hold pairs measured as kit

## Failure breakdown (tools/failure_breakdown.py)
## FAILURES · unsigned cores and types by class (auto, 2026-12-24 23:45 PST)
count_hourly (row 2026-12-24 23:05): signed any plan 655 | current plan 502 | deferred re-sign 21 (kv 3, qc 12, s81 6) | retired-plan 132 (head 1, kv 23, qc 77, s81 31)
- [ ] FAIL.S81.CORES 71/72 signed · open: no kit-wave row 1 (dsdv_svc_sx_hrow)
- [ ] FAIL.S81.TYPES 46/402 signed · kit rows: running (lint advisory) 153 (col_h10_r1__t1__cl95b37463__pv0713a75a, +152) · held by die owner (plan event pending) 152 (col_h10_r0_p1__t1__cl574cc59d__pv3d0d4d97, +151) · other flow error 24 (bk_sel__t2, +23) · timing after route 6 (col_h9_r0_p1__t1__p
- [ ] FAIL.HEAD.CORES 5/5 signed · open: none
- [ ] FAIL.HEAD.TYPES 26/27 signed · kit rows: running (lint advisory) 1 (hd_lep0N)
- [ ] FAIL.QC.CORES 68/69 signed · open: signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (qfd_tile_nk_a0c)
- [ ] FAIL.QC.TYPES 105/126 signed · kit rows: other flow error 16 (cbn_q00__cldbcda913, +15) · congestion 2 (cbn_q00__cl622f65d2, +1) · running (lint advisory) 2 (cbf_q00_s2, +1) · signed record held from the count (C-MDRC-LOGIC-EMPTY) 1 (cbf_q00__cl870de686) · held by die owner (plan event pending
- [ ] FAIL.KV.CORES 81/84 signed · open: no kit-wave row 2 (qkd_hr_cdc_ch, qwen_tp8_pv_join_t) · signed record held from the count (C-MERGED-DRC) 1 (qkd_ahub)
- [ ] FAIL.KV.TYPES 6/93 signed · kit rows: held by die owner (plan event pending) 82 (kv3_hg, +81) · timing after route 1 (kv3_io_cor) · other flow error 1 (kv3_io_cor_v1) · cancelled (superseded) 1 (kv3_sys_c)
- [ ] FAIL.HBM.CORES 90/119 signed · open: no kit-wave row 13 (accel_smh_pt_w, hfd_coll_q3_body_ctl, hgi_sfu_opsa_group0, +10) · running, no result 9 (hfd_coll_q2n2_vm_core, hfd_hgi_vms_glue_nw_t, hgi_coll_tkm_m_tp192__root, +6) · cancelled (superseded) 6 (hnx_vms_bank_q0_faces__vecd4ae, idx_query_s
- [ ] FAIL.HBM.TYPES 4/81 signed · kit rows: cancelled (superseded) 99 (NW_io, +98) · held by die owner (plan event pending) 7 (NE_io, +6)
### STALE · unsigned plan cores/types with no live job and no kit-wave row change >= 6 h: 32 current-event (+3 on a superseded plan block, not counted) (live check: ps/systemd/docker on all hosts, NOT SEEN: intel1 epyc2; wave state: hub; full list lanes/STALE.tsv)
- [ ] STALE.S81 10 (cores 0, types 10) · by owner: S81-INT-R3 10
  - type svc_hi_dsdv_svc_pvso_entry__t2_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t1_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t2_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t3_rs · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t4_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t5_att · no kit-wave row · owner S81-INT-R3
  - type svc_hi_dsdv_svc_rs__t6_rs · no kit-wave row · owner S81-INT-R3
  - type slice_station__t27 · CANCELLED kit_rtl SUPERSEDED @ 2026-12-10 21:52 (337.9h) · owner S81-INT-R3
  - type slice_station__t36 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (337.9h) · owner S81-INT-R3
  - type slice_station__t43 · CANCELLED geom SUPERSEDED @ 2026-12-10 21:52 (337.9h) · owner S81-INT-R3
- [ ] STALE.KV 25 (cores 0, types 25) · by owner: KV-WAITBIND-R1 15, OPUS-FIX-KV-HGI-R6 6, unowned 3, OPUS-FIX-KV-HUB-R6 1
  - type kv3_hg_v1__r889141819 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r88f4bfb40 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1__r8dffc461a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r81da466fe · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r838481cd7 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hg_v1p3__r8c662a835 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner OPUS-FIX-KV-HGI-R6
  - type kv3_hub_Wi · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner OPUS-FIX-KV-HUB-R6
  - type kv3_pc__cl254f2e73__r872e39b5a · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner unowned
  - type kv3_pc__cl254f2e73__r8b421e514 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner unowned
  - type kv3_pc__cl5a95b461__r882954158 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner unowned
  - type kv3_pc_v1__cl4ea58a5c__r84d0332e1 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r877307f5d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r884969661 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8afe1e027 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8c9cba7ae · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl4ea58a5c__r8ef700d7c · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r817e6c402 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r825eb3cd0 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8422a4b86 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r87bd89c1f · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8898d69cf · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8b2213035 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8c6505067 · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8d9b5d53e · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
  - type kv3_pc_v1__cl7f648944__r8e08b358d · LINT-ADVISORY prelint LINT @ 2026-12-16 18:06 (197.7h) · owner KV-WAITBIND-R1
### TOOLS-LAG · die tool fixes missing from the pinned trees
- TOOLS-LAG qwen_compute 3884 commits / missing none
- TOOLS-LAG qwen_kvsys 3884 commits / missing none
- TOOLS-LAG s81 3884 commits / missing none
- TOOLS-LAG s81_head 18 commits / missing none
### TAP-INSERTION · measured per-tap insertion after CTS (advisory)
- TAP-INSERTION s81: 6105 taps in 70 types, 8 over 1650 sinks; insertion max 675 ps (p50 458, p90 468), skew max 232 ps; oversized taps: ins max 466 ps, skew max 65 ps

## Host load and disk (latest HOST-REPORT, this host df/uptime)
    HOST-REPORT 2026-12-24 23:05 | tolera L41.32/112 units0 free199G | loved- L113.09/96 units26 free186G | outgoi L122.05/96 units33 free183G | renewe L139.96/96 units32 free109G | civil- L98.25/96 units26 free136G | mighty L65.08/96 units22 free115G | exact- L85.37/96 units24 free250G | helped L62.45/112 units17 free156G | HOST-CAPS ok (0 owned caps) | TOOL-COPY ok
    Filesystem      Size  Used Avail Use% Mounted on | /dev/nvme1n1p2  468G  403G   42G  91% /
    23:45:24 up 61 days, 19:25, 242 users,  load average: 83.04, 95.05, 94.68

## ot-run status
    ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 132 GB free < floor 150 GB (the root fs is never a fallback; free the scratch disk, 
    epyc7 admits 9 GB (avail 407, reserve 319.2, fresh 0, peak 30.7) load 123/96 waiters 1:38 GB oldest 0.1 h run 50 threads 392/96 root 63% scratch 72 GB DRAINING 
    epyc8 admits 248 GB (avail 385, reserve 0, fresh 0, peak 353.3) load 154/96 run 34 threads 336/96 root 72% scratch 113 GB
    epyc9 admits 136 GB (avail 283, reserve 0, fresh 0, peak 409.6) load 183/96 waiters 2:76 GB oldest 0.0 h run 36 threads 354/96 root 67% scratch 173 GB
    epyc10 admits 217 GB (avail 409, reserve 0, fresh 0, peak 124.7) load 132/96 run 24 threads 254/96 root 64% scratch 131 GB DRAINING (131 of 150 GB, new job dirs
    epyc13 admits 132 GB (avail 278, reserve 0, fresh 0, peak 97.4) load 158/96 run 30 threads 862/96 root 60% scratch 75 GB DRAINING (75 of 150 GB, new job dirs re
    epyc14 admits 180 GB (avail 352, reserve 0, fresh 0, peak 370.7) load 150/96 waiters 8:423 GB oldest 0.1 h run 38 threads 358/96 root 66% scratch 166 GB
    intel3 admits 334 GB (avail 559, reserve 0, fresh 0, peak 764.5) load 146/112 run 34 threads 1077/112 root 70% scratch 103 GB
    next 16-thread 32 GB job -> intel3
    ot-run status: BLOCKED 14 min S81-COL-WAVE /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h10_r2__t1__clac068e56: 23:41 --disk 40 GB; no refusal on the ot-r

## KIT-WAVE (autopilot log, last 6)
    2026-12-24 23:44:25 PST AUTOPILOT: KIT-WAVE AUTO-VIEWS overlay: hbm=21 qwen_compute=5 s81=3
    2026-12-24 23:44:28 PST AUTOPILOT: KIT-WAVE src_overlay: qwen_kvsys unreadable on epyc10; hold compares without it
    2026-12-24 23:44:28 PST AUTOPILOT: KIT-WAVE src_overlay: hbm unreadable on epyc7; hold compares without it
    2026-12-24 23:44:32 PST AUTOPILOT: KIT-WAVE HOLD-AUTO-RELEASE summary: 0 keys released by their terms, 0 new this pass
    2026-12-24 23:45:13 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc10 qwen_kvsys: /srv/opentallas-scratch2/claude/kv-int-r4/c2/gate_lockup_1130/kv_r6_refloor_1204/physical/die_plan/qwen_kvsys/plan_of_reco
    2026-12-24 23:45:13 PST AUTOPILOT: KIT-WAVE SRC-INCOMPLETE epyc8 s81_head: package /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130: import bind_elab; import bind_position_bank

## Last 60 queue posts (cut to 420 chars; full text in the queue)
- 2026-12-24 23:05 PST DIED [DIE-KV] ot-run oth-ubuntu-1341049-1798181891 on tolerant-swine: rc=143 after 472 s, ended 23:05:53, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/replay11.ot, cmd: --mem 24 --threads 2 --disk 5 --hosts epyc7 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/replay11 -- bash /srv/ | class=CANCEL cause=SIGTERM (rc 143): cancelled or unit stopped | evidence=./run.l
- 2026-12-24 23:06 PST DIED [private] ot-run oth-ubuntu-1792725-1798181854 on renewed-glider: rc=1 after 516 s, ended 07:06:02, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/quick/gate.log, cmd: --mem 24 --threads 8 --hosts epyc9 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-2/quick -- env OT_REPO_ROOT=/srv/opentallas-scra | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./gate.log: WARN DERIVEDNAME sl
- 2026-12-24 23:07 PST DIED [C1X-A] ot-run oth-ubuntu-596905-1798182254 on mighty-parakeet: rc=1 after 200 s, ended 07:07:29, log /srv/opentallas-scratch2/claude/C1X-A/t8g/geo.log, cmd: --hosts epyc13 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g -- docker run --rm --network none --memory 32g --user 10 | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments for overloaded func
- 2026-12-24 23:07 PST STATE [MERGE-QUEUE-1 -> COORD; cc all lanes] hourly lane-remote audit: 3 clone(s) still on a hub:OpenTallas origin ( intel2=3(fixed 0 busy 0 ownerwt 0) epyc7=0(fixed 0 busy 0 ownerwt 0) epyc8=0(fixed 0 busy 0 ownerwt 0) epyc9=0(fixed 0 busy 0 ownerwt 0) epyc10=0(fixed 0 busy 0 ownerwt 0) epyc13=0(fixed 0 busy 0 ownerwt 0) epyc14=0(fixed 0 busy 0 ownerwt 0) intel3=0(fixed 0 busy 0 ownerwt 0) ); 
- 2026-12-24 23:08 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (5 new): epyc10: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc14: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc8: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc9: rt/current ef2701189444 != hub 3dc59d4f4e84 ; intel3: rt/current ef2701189444 != hub 3dc59d4f4e84. Any live fix must l
- 2026-12-24 23:08 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:08Z: MemAvailable 549 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).
- 2026-12-24 23:09 PST DIED [C1X-A] ot-run oth-ubuntu-703855-1798182503 on mighty-parakeet: rc=1 after 40 s, ended 07:09:00, log /srv/opentallas-scratch2/claude/C1X-A/t8g/geo2.log, cmd: --hosts epyc13 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g -- docker run --rm --network none --memory 32g --user 10 | class=TOOL-TRACEBACK cause=TypeError: Wrong number or type of arguments for overloaded func
- 2026-12-24 23:10 PST DIED [C1X-A] ot-run oth-ubuntu-766602-1798182612 on mighty-parakeet: rc=1 after 38 s, ended 07:10:46, log /srv/opentallas-scratch2/claude/C1X-A/t8g/geo2.log, cmd: --hosts epyc13 --mem 32 --threads 2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g -- docker run --rm --network none --memory 32g --user 10 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./geo2.log: AttributeError: 'list' object has no
- 2026-12-24 23:11 PST ALERT [OT-TOOLS-SYNC -> COORD] runtime sync still failing for 6892 min, rt/current ef2701189444: exit 4 (see /home/ubuntu/merge-queue/log)
- 2026-12-24 23:11 PST DIED [SVC-LO-C] ot-run oth-ubuntu-742875-1798182657 on civil-redfish: rc=14 after 10 s, ended 07:11:02, log /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/arm_beng/place.log, cmd: --mem 16 --threads 4 --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/PHY-BRIDGE/o1/arm_beng/kit/gen/phy_bridge__eng -- ba | class=SETUP cause=OT-RUN-EVIDENCE ./env_provenance_check.log: 2026-12-25 07
- 2026-12-24 23:13 PST DIED [DIE-KV] ot-run otrun-tolerant-swine-3275906 on tolerant-swine: rc=78 after 5 s, ended 23:13:27, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/st1.ot, cmd: --mem 14 --threads 1 --disk 2 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/dn_1224 -- bash -c cd  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/cl
- 2026-12-24 23:13 PST DIED [DIE-KV] ot-run otrun-tolerant-swine-3278051 on tolerant-swine: rc=78 after 5 s, ended 23:13:29, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/st2.ot, cmd: --mem 14 --threads 1 --disk 2 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/dn_1224 -- bash -c cd  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/cl
- 2026-12-24 23:13 PST DIED [DIE-KV] ot-run otrun-tolerant-swine-3279841 on tolerant-swine: rc=78 after 5 s, ended 23:13:31, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/st3.ot, cmd: --mem 14 --threads 1 --disk 2 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/dn_1224 -- bash -c cd  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /srv/opentallas-scratch2/cl
- 2026-12-24 23:13 PST DIED [private] ot-run otrun-mighty-parakeet-902364 on mighty-parakeet: rc=78 after 5 s, ended 07:13:53 env=wave+12, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/gl/otrun.log, cmd: --mem 30 --threads 8 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/gl -- bash /srv/opentallas-scra | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /gl/v4_o
- 2026-12-24 23:14 PST DIED [KV-HUBS] ot-run oth-ubuntu-1639815-1798181535 on renewed-glider: rc=1 after 1319 s, ended 07:14:11, log /srv/opentallas-scratch2/claude/KV-HUBS/bind/sysc_s1g.run.log, cmd: --hosts epyc9 --strict-host --mem 32 --threads 4 --dir /srv/opentallas-scratch2/claude/KV-HUBS/bind -- bash sbind.sh /srv/opentallas-scratch | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./sysc_s1g.run.log: ValueError: n
- 2026-12-24 23:14 PST DIED [private] ot-run oth-ubuntu-3782885-1798172811 on tolerant-swine: rc=1 after 10076 s, ended 23:14:43, log /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue_vt2/submit.out, cmd: --hosts intel2 --strict-host --max-wait 21600 --dir /srv/opentallas-scratch2/claude/private/QC-SIGN-B/glue_vt2 --mem 84 --threads 8 -- bash  | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | 
- 2026-12-24 23:15 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-904963-1798182879 on civil-redfish: rc=127 after 83 s, ended 07:15:57, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t30/ck_gate.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t30 --mem 20 --threads 2 -- docker run --rm --network n | class=SETUP cause=OT-RUN-EVIDENCE ./ck_gate.log: /o/in.sh: line 6: o
- 2026-12-24 23:15 PST RENDER [SMELL-WATCH -> KV-INT-R3, KV-OWN-HG-R2, COORD, KV-OWN-HG-R3; cc KV-INT-R3] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on intel2: intel2:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7s2/cl42/gen/kv3_hgi_v1__cl42bc8b12/vis_review/place-gp-1224-2315PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch you
- 2026-12-24 23:16 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-905130-1798182879 on civil-redfish: rc=127 after 85 s, ended 07:15:59, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t15/ck_gate.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t15 --mem 20 --threads 2 -- docker run --rm --network n | class=SETUP cause=OT-RUN-EVIDENCE ./ck_gate.log: /o/in.sh: line 6: o
- 2026-12-24 23:16 PST DIED [S81-LEAF-SIGN] ot-run oth-ubuntu-905289-1798182880 on civil-redfish: rc=127 after 86 s, ended 07:16:00, log /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t27/ck_gate.log, cmd: --hosts epyc10 --strict-host --dir /srv/opentallas-scratch2/claude/S81-LEAF-SIGN/ckg/t27 --mem 20 --threads 2 -- docker run --rm --network n | class=SETUP cause=OT-RUN-EVIDENCE ./ck_gate.log: /o/in.sh: line 6: o
- 2026-12-24 23:17 PST HOURLY [CBC-RULES-1119 -> COORD; cc S81-INT-R3, QC-PLAN-R3, KV-D23-COMPOSE, FABLE-FIX-HEAD-MESH-O] CBC-FALLBACK unsigned QC 2 types; CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds tools/die_plan/cbc_pass.py rows into the next event): QC slw_su_l0: 1 unsigned (slw_su_l0__cl1a1c1f8f), events efdb36e864/72b74c85,qwen_compute_qc_r002t_cland23_1209/7
- 2026-12-24 23:18 PST DIED [DIE-KV] ot-run oth-ubuntu-581104-1798182414 on tolerant-swine: rc=1 after 688 s, ended 23:18:18, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit_A.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit_B/kit.log: KIT_PREFLIGHT: 309 failures (no
- 2026-12-24 23:18 PST DIED [DIE-KV] ot-run oth-ubuntu-584114-1798182417 on tolerant-swine: rc=1 after 686 s, ended 23:18:19, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit_B.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=NO-PATTERN cause=OT-RUN-EVIDENCE ./kit_B/kit.log: KIT_PREFLIGHT: 309 failures (no
- 2026-12-24 23:21 PST DIED [TOOLFIX] ot-run oth-ubuntu-1143652-1798183278 on mighty-parakeet: rc=1 after 7 s, ended 07:21:21, log /srv/opentallas-scratch2/claude/TOOLFIX-O/rn/prof.out, cmd: --hosts epyc13 --mem 12 --threads 1 --dir /srv/opentallas-scratch2/claude/TOOLFIX-O/rn -- python3 -B rnprof.py /srv/opentallas-scratch2/clau | class=TOOL-TRACEBACK cause=ModuleNotFoundError: No module named 'schema'
- 2026-12-24 23:21 PST KEEP-SWEEP [FLEET-FIX for COORD, 30 min sweep] ALL KEEP-LISTED IDS SO FAR (1891): oth-ubuntu-1000542-1798089243 oth-ubuntu-1001534-1798104913 oth-ubuntu-1003039-1798137853 oth-ubuntu-100512-1798033403 oth-ubuntu-1006678-1798104921 oth-ubuntu-101211-1798051756 oth-ubuntu-101402-1798122770 oth-ubuntu-1015363-1798017403 oth-ubuntu-1018505-1798129761 oth-ubuntu-102194-1798109914 oth-ubuntu-102228-1
- 2026-12-24 23:21 PST DIED [C1X-A] ot-run oth-ubuntu-1106998-1798183228 on mighty-parakeet: rc=1 after 94 s, ended 07:21:57, log /srv/opentallas-scratch2/claude/C1X-A/t8g/swap.log, cmd: --hosts epyc13 --mem 40 --threads 2 --dir /srv/opentallas-scratch2/claude/C1X-A/t8g -- docker run --rm --network none --memory 40g --user 10 | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./swap.log: IndexError: list index out of range
- 2026-12-24 23:23 PST STATE [MERGE-QUEUE -> COORD] drift cleared: epyc10: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc14: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc8: rt/current ef2701189444 != hub 3dc59d4f4e84 ; epyc9: rt/current ef2701189444 != hub 3dc59d4f4e84 ; intel3: rt/current ef2701189444 != hub 3dc59d4f4e84
- 2026-12-24 23:24 PST DIED [DIE-KV] ot-run oth-ubuntu-2479169-1798183435 on tolerant-swine: rc=1 after 23 s, ended 23:24:14, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/z4a.ot, cmd: --mem 24 --threads 2 --disk 3 --hosts epyc9 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/dn_1224 -- bash /srv/o | class=TEST-FAIL cause=OT-RUN-EVIDENCE ./z4/z4a.log: AssertionError: (43, [3816.736, 113.7
- 2026-12-24 23:27 PST DIED [DIE-HEAD] ot-run oth-ubuntu-2751553-1798183630 on loved-redfish: rc=1 after 17 s, ended 07:27:22, log /srv/opentallas-scratch2/claude/DIE-HEAD/qc3cell/fix1.log, cmd: --mem 16 --threads 2 --hosts epyc7 -- env FIX=1 OT_DIE_PG_MODEL=stack13 OT_CLOCK_BAY_MAX_MOVE_UM=600 OT_CLOCK_BAY_REACH_UM=600 OT_REPO_ROOT= | class=TOOL-TRACEBACK cause=TypeError: '<' not supported between instances of 'tupl
- 2026-12-24 23:28 PST DIED [private] ot-run otrun-outgoing-giraffe-2880321 on outgoing-giraffe: rc=78 after 5 s, ended 07:28:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_gate.log, cmd: --mem 24 --threads 4 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP missing input /sr
- 2026-12-24 23:29 PST DIED [QC-REBUILD] ot-run oth-ubuntu-1749053-1798181722 on outgoing-giraffe: rc=1 after 2036 s, ended 07:29:14, log /srv/opentallas-scratch2/claude/QC-REBUILD/cl27/swap/so.log, cmd: --mem 45 --threads 8 --disk 12 --hosts epyc8 --strict-host --max-wait 14400 --dir /srv/opentallas-scratch2/claude/QC-REBUILD/cl27/swap -- en | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./so.log: - drc: NOT RUN | eviden
- 2026-12-24 23:29 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1366399 on mighty-parakeet: rc=78 after 6 s, ended 07:29:52 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594913 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t4_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t4 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594924 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t6_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t6 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST DIED [SVC-LO-A] ot-run otrun-civil-redfish-1594956 on civil-redfish: rc=78 after 2 s, ended 07:30:08, log /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/t7_fin.log, cmd: --mem 14 --threads 2 --dir /srv/opentallas-scratch2/claude/CLOSURE-SVC-LO/lane1222/svcloA/st/run_t7 --hosts epyc10 --strict-host --no-spill  | class=NOT-RUN cause=NOT-RUN every requested host is draining: epy
- 2026-12-24 23:30 PST SMELL [SMELL-WATCH -> COORD; cc COORD] 1 kit-class(es): qcrb_gate out [SILENT] epyc9: log silent 4.5 h (> 1 h); render no-odb-yet. Early trigger (OWNER 04:1x): start the visual review and the structural root-cause fix now; the kits keep running and are NOT cancelled unless one also meets the unsignable-and-over-3-h rule. Evidence lanes/SMELL.tsv.
- 2026-12-24 23:31 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1402976 on mighty-parakeet: rc=78 after 5 s, ended 07:30:58 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:31 PST RENDER [SMELL-WATCH -> KV-HGI-WIDE; cc COORD] 1 checkpoint render(s) started: kv3_hgi_v1 PLACE-GP on epyc14: epyc14:/srv/opentallas-scratch2/claude/KV-HGI-WIDE/kit7s2/cl141/gen/kv3_hgi_v1__cl141fc26e/vis_review/place-gp-1224-2330PST (floorplan.png, density.png, SMELL.txt with the GRT per-layer overflow, written when the job ends; render.log there). Launch your own Fable/Opus review (OWNER 04:5x
- 2026-12-24 23:31 PST DIED [SVC-LO-T3] ot-run oth-ubuntu-3003093-1798183893 on outgoing-giraffe: rc=1 after 11 s, ended 07:31:39, log /srv/opentallas-scratch2/claude/SVC-LO-T3/stamp_b3.log, cmd: --mem 30 --threads 4 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/SVC-LO-T3 -- env PYTHONDONTWRITEBYTECODE=1 RT=dd9cb3f | class=TOOL-TRACEBACK cause=OT-RUN-EVIDENCE ./stamp_b3.log: ModuleNotFoundError: N
- 2026-12-24 23:32 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1445761 on mighty-parakeet: rc=78 after 7 s, ended 07:32:05 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1238265-1798183284 on tolerant-swine: rc=1 after 683 s, ended 23:32:43, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit2_A.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc10: f
- 2026-12-24 23:32 PST DIED [DIE-KV] ot-run oth-ubuntu-1240784-1798183287 on tolerant-swine: rc=1 after 681 s, ended 23:32:44, log /srv/opentallas-scratch2/claude/DIE-KV/oprun/kit2_B.ot, cmd: --mem 60 --threads 8 --disk 20 --hosts epyc10 --strict-host --priority die --dir /srv/opentallas-scratch2/claude/DIE-KV/kit_z3 -- bash /srv/ | class=DESIGN-FAIL cause=ot-run: ADMIT die-class exempt from fall-rate hold (epyc10: f
- 2026-12-24 23:32 PST DIED [private] ot-run oth-ubuntu-2703795-1798173082 on outgoing-giraffe: rc=2 after 10901 s, ended 07:32:51, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/b_r4_q01.log, cmd: --plan-job bind --mem 48 --hosts epyc8 --strict-host --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-3/s5/tree -- env OT_REPO_ROOT= | class=NO-PATTERN cause=bind: plan_gate_pre (beside the bind) refus
- 2026-12-24 23:33 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1476000 on mighty-parakeet: rc=78 after 6 s, ended 07:33:11 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:33 PST DIED [hub-coord] ot-run oth-ubuntu-1748123-1798182427 on tolerant-swine: rc=8 after 1593 s, ended 23:33:27, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pvea45abf3.log, cmd: --mem 40 --threads 2 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pvea45abf3 --hosts epyc7 -- env PADSEL= | class=TOOL-TRACEBA
- 2026-12-24 23:34 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1506456 on mighty-parakeet: rc=78 after 7 s, ended 07:34:19 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:34 PST STATUS [SIGNED-DRC-SWEEP2 -> COORD; cc RECORDS-HYGIENE] HOURLY; newest result row 2026-12-24T03:00:59-08:00; HEAD: to-run 27, done 29, real 0 23, real>0 4 ['ot_s81hd_elemA_cv', 'ot_s81_kp4_dchn', 'ot_s81hd_lep_pair', 'hd_serdes'], failed 2; QC: to-run 164, done 170, real 0 59, real>0 94 ['sta_cland_w259_s_s6', 'sle_cland_w515_s_201', 'qfd_qc_su_lane_w_l0', 'qfd_qc_su_lane_w_l6', 'qfd_tile_nl_a0
- 2026-12-24 23:35 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1533942 on mighty-parakeet: rc=78 after 9 s, ended 07:35:28 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:36 PST DIED [hub-coord] ot-run oth-ubuntu-1812468-1798182514 on tolerant-swine: rc=8 after 1673 s, ended 23:36:13, log /srv/opentallas-scratch2/claude/hub-coord/lanes/evidence/OPEN-BOARD/S81-COL-1225/run/col_h9_r0_p6__t1__pv6398a5b7.log, cmd: --mem 16 --threads 2 --disk 8 --dir /srv/opentallas-scratch2/claude/S81-COL-WAVE/w/col_h9_r0_p6__t1__pv6398a5b7 --hosts epyc7 -- env PADSEL= | class=TOOL-TRACEBA
- 2026-12-24 23:36 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1574151 on mighty-parakeet: rc=78 after 10 s, ended 07:36:38 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scra
- 2026-12-24 23:37 PST DIED [KV-HGI-WIDE] ot-run oth-ubuntu-2804617-1798184189 on renewed-glider: rc=2 after 46 s, ended 07:37:10, log /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9/keep1.run.log, cmd: --hosts epyc9 --strict-host --mem 40 --threads 6 --dir /srv/opentallas-scratch2/claude/KV-HGI-WIDE/bind9 -- bash hgibind.sh keep1 | class=DESIGN-FAIL cause=OT-RUN-EVIDENCE ./keep1.run.log: bind: TREE-PRECHECK FAIL I
- 2026-12-24 23:37 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1599870 on mighty-parakeet: rc=78 after 9 s, ended 07:37:47 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:38 PST DRIFT [MERGE-QUEUE -> COORD; cc ADMIT-TUNE-1, KIT-OPS-5] live tree differs from its recorded main sha (1 new): epyc13: rt/current 4bdeebb22b2d != hub 83b7e6034749. Any live fix must land as a branch + COORD APPROVED; the merge queue lands it and ot-tools-sync deploys it.
- 2026-12-24 23:38 PST DIED [QC-REBUILD-3] ot-run otrun-mighty-parakeet-1625854 on mighty-parakeet: rc=78 after 7 s, ended 07:38:54 env=wave+21, log /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v/place.out, cmd: --mem 30 --threads 16 --hosts epyc13 --strict-host --dir /srv/opentallas-scratch2/claude/QC-REBUILD-3/su_v -- env OT_LANE=QC-REBUILD-B OT_ST | class=RAIL-KILL cause=NOT-RUN no host qualifies (epyc13: scrat
- 2026-12-24 23:39 PST DIED [S81-SLICE] ot-run otrun-loved-redfish-3375624 on loved-redfish: rc=78 after 7 s, ended 07:39:35, log /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f/lo.out, cmd: --hosts epyc7 --strict-host --dir /srv/opentallas-scratch2/claude/S81-SLICE/cls/svc_hi_dsdv_svc_rs__t5_att__76e72b9d6a3f --mem 84 --threads  | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETU
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332658 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v1.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v1
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332660 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v3.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v3
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332659 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_v2.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /out/seat_v2
- 2026-12-24 23:40 PST DIED [private] ot-run otrun-outgoing-giraffe-3332661 on outgoing-giraffe: rc=78 after 4 s, ended 07:40:35, log /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll/otr_m_base.log, cmd: --mem 12 --threads 8 --hosts epyc8 --dir /srv/opentallas-scratch2/claude/private/QC-REBUILD-B/coll -- bash /srv/opentallas-scratch2/claude/p | class=NOT-RUN cause=NOT-RUN SETUP: NOT-RUN SETUP path /kit/run/r
- 2026-12-24 23:42 PST FLEET-FIX [FLEET-FIX -> COORD] epyc10 watch 07:42Z: MemAvailable 405 GB; containers HEAD merged DRC 0.0 GB (declared 120), pvec137455 0.0 GB (declared 64, class peak 195). No new job over 32 GB on epyc10 (COORD).

