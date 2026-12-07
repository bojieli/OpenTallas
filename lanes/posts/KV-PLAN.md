# KV-PLAN (successor of KV-DIEPLAN / PV-GROW / PV-ELASTIC / KV-PVALIGN / KV-PC-HUB / PAIR-ELASTIC posts; CODEX3-KVPC keeps its PC race)

## 2026-12-06 18:45 PST CENSUS of KV die gates (verdict lines read from the logs; times UTC as in the files)
No KV plan gate is ROW-READY. One failure class stopped every growth arm: `normalize crashed: ValueError: <type>: grid+explicit added tap names/order must be [...]` (explicit tap names not renumbered on a widened frame) on kv3_hub_C, kv3_hroot, kv3_sys_c. rt/current frame_shift.py (grid+explicit branch, line 197) and rigid_refloor.py ("Recentring uses indexed face pins", main 97a271fa1e0) now carry the fix; the dead gates ran frozen private trees (rtM2, e2 rt) without it.
| gate (epyc10 unless noted) | what | verdict | evidence |
|---|---|---|---|
| KV-DIEPLAN-M g1002.24 (PV block west +1002.24) | growth, radical end | NOT-READY at normalize (hub_C, then sys_c in the resume); paid reach replay RUNNING | g1002.24.otrun.log 22:03 "normalize crashed ... kv3_hub_C"; normalize_resume/paid_reach_after_promotion.otrun.log "admitted ... oth-ubuntu-1218615-1796607804"; KV-PLAN watcher pid 2692230 queues normalize_paid_tail.sh (normalize + whole-die G0) when it ends |
| g397.44 | growth ladder | NOT-READY normalize (hub_C) 22:46; resume STOPPED by KV-PLAN 18:36 PST (COORD R12: ladder) | unit oth-ubuntu-1021793-1796597419, ot-kill ledger |
| g103.68, g207.36 | growth ladder | never left normalize in 7.8 h; STOPPED by KV-PLAN 18:36 PST (COORD R12) | units oth-ubuntu-3292811-1796582203, oth-ubuntu-3293254-1796582203 |
| KV-DIEPLAN-N gP1c (hgi narrow strip + hgi MY flip) | hgi arm | plan e19fb217143a: G0 PASS 0 errors, PRE 0 new, elab rc 0, strict bind 0 errors, LAT PASS 2746/0 fail; NOT-READY only for GENDRY FileNotFoundError fp_recovery_off.tcl (tool tree, not plan); resumed GENDRY 15/15 generated, 0 failed | gP1c/ROW-READY.json finished 21:49:58Z; gP1c/pre_resume/resume_gendry.otrun.log "GENDRY-SUMMARY 15 changed type(s) generated dry ... 0 failed ... exit 0" (22:58) |
| gS100g / gS200g / gS1000g | hgi spread 100/200/1000 | NOT-READY G0 105 / 123 / 172 errors (mandatory hops 500-915 um > 405 reach; shared M5/M7 abutment tracks on the 1000 arm) | gS*.out 19:41-19:46 |
| KV-DIEPLAN-R ga2o (PC arm 2: lane trees + LI reset) | PC | plan 4fabd41c05c8: G0 PASS, PRE 0 new, elab rc 0; NOT-READY "r8-prepass rc 2 wrote no bus_groups.json" (bind: ERROR SPLIT_LANE_REFERENCE RTL source body changed: qkd_host_pc_slice_die.sv) | ga2o.launch.log 23:38, ROW-READY.json finished 21:14:21Z |
| gc397n, gc1002n (PC grow) | PC + growth | NOT-READY normalize (kv3_hroot tap names) 22:47 / 22:49; gc397n resume still running | gc*.launch.log; client 1024276 |
| ga2n, gc397b, gc1002, gc400, gc397, ga2li | PC variants | NOT-READY at row apply / KEYCLASH 2172 / sealed source missing file | *.launch.log |
| KV-DIEPLAN-J gj8e (sys_c j8d) | sys_c | RUNNING, past bind and LAT, in pre_gendry (logs/pre_gendry.log 02:18) | otrun_j8d.log |
| gjs10e (sys_c js10d) | sys_c | NOT-READY COMPOSEDROP 1 undeclared drop partition_types.kv3_sys_c.logic_cluster_rects_um | otrun_js10d.log 22:07 |
| PV-ELASTIC e1 (elastic fronts, valid pins open, v12/v12e/hub_C) | PV form probe | NOT-READY strict bind 66 errors (64 PLAN_CELL_REF el_*.pvt2/pet2 no driver = the open tag pins, 2 EMIT) | gates/e1/ROW-READY.json finished 23:50:27Z |
| PV-ELASTIC e2v3 (tags on, m4 table depth, +9720/+9720, v12/v12e/hub_C only) | PV pilot | NOT-READY normalize (hub_C) 22:55; resume RUNNING (client 1338235) | e2v3.otrun.log |
| PV-GROW g10xB5 (epyc8, surrogate front) | PV capacity probe | NOT-READY normalize (hub_C) 22:38:48Z | g10xB5/ROW-READY.json |
| KV-PVALIGN-G g1..g4 (pads-only) | PV fallback | dead (KEYCLASH, sealed source missing); fallback only | post STATUS16 |
| PAIR-ELASTIC gpe4 / gpe_selected_cow | pair | RUNNING (row_gate pid 920716, normalize) | restart1206/gpe_selected_cow.worker.log 02:38 |

## What a routable aligned elastic PV needs (measured unless marked)
1. Elastic fronts on ALL 31 kv3_pv* types with tags ON (e1 proves open tags cannot bind). Row dry run on the base plan: 31 types, 512 fronts, 2048 split riders, 0 errors, 21,719,040 flops (static).
2. Per-bank FIFO depth table from kv_pv_receiver_regen.py (spread + 3, power of two): 512 of 512 type-bank-replica keys found in both inherited binds, 0 missing; max(base, m4) histogram 32:56, 64:56, 128:260, 256:140. Long-context bench (PV-ELASTIC 11:42 PST) passed these tables to context 8192; uniform 32 faults.
3. After the gate's own bind: rerun kv_pv_receiver_regen.py on that bind (needs the E-late phase table from the extractor); any SHORT bank means a deeper table and a rebind. NOT done until a bind exists.
4. Not expressed by the row (report of rows_kv_pvelastic): EL_DRAIN / EL_JGO = 255 on the pair control, and the fork RTL of qkd_pv16_vport_b / ot_qwen_tp8_pv_wide_ctl_tbf under the define. These are function items (stage 3), not routing.
5. Room: the whole PV block grown in one step (rows_kv_hgstrip + rows_kv_pvgrow, override naming rows_kv_hgstrip.py for the 2087 sequential coordinate writes).
6. One-host dependency removed: the sealed source kv_r6_refloor_1204 existed only on epyc10 / epyc8 / epyc13; epyc10 admits 0 GB (load 544 / 96). Replicating to epyc9.
- 2026-12-06 18:44 PST WATCH [KV-PLAN] PV e3a/e3b submitted to ot-run on epyc9 (logs /srv/opentallas-scratch2/claude/KV-PLAN/pv_e3/e3a.otrun.log, e3b.otrun.log)
- 2026-12-06 18:49 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v8: private-spec REFUSED:  (hub /home/ubuntu/tmp/kv-plan-1206/spec_kv3_hgi_v8.log)
- 2026-12-06 19:03 PST WATCH [KV-PLAN] g1002.24: paid reach replay ended rc=0 with plan_after_reach.json; queued normalize_paid_tail.sh on epyc10 (log /srv/opentallas-scratch2/claude/KV-DIEPLAN-M/g1002.24/normalize_resume/normalize_paid_tail.otrun.log)

## 2026-12-06 19:14 PST ACTIONS (KV-PLAN)
- CORRECTION to the 18:49 watch line: the first kv3_hgi_v8 spec was refused with KITWAVE-BINDOUT (bind recorded the as-built under the epyc10 gate path; no --tree given). With --tree the spec was written 18:51; no kit is refused.
- SOURCE: sealed kv_r6_refloor_1204 replicated epyc10 -> epyc9 (hub ~/tmp/kv-plan-1206/prep.log "18:43:56 OK epyc9:... 58.9 GB 876.9s verified 200 files", "REPLICATE rc=0").
- PV TRUE FORM (COORD R12): two arms on epyc9, both = elastic fronts on all 31 kv3_pv* types, tags on, per-bank table depth max(base, m4), rows_kv_hgstrip + rows_kv_pvgrow one step, real strict bind over 31 pv types + kv3_hub_C, rt/current.
  e3a: west +1002.24 / east +1002.24, trunk pad rows v3 on its 29 table types (row report: 114 rows, 24,720 flops, errors []). unit oth-ubuntu-3504498-1796611457, log epyc9:/srv/opentallas-scratch2/claude/KV-PLAN/pv_e3/e3a.otrun.log.
  e3b: west +1002.24 / east 0 (the g1002.24 geometry), no trunk rows. log .../pv_e3/e3b.otrun.log.
  Both: PREFLIGHT PASS, all rows applied (gates/e3?/work/row_*_report.json, 31 types 512 fronts errors 0), ROW-WRITES.json written (no KEYCLASH), in normalize since about 18:58 PST. No verdict yet.
  Follower epyc9 pid 262538 (pv_e3/follow_kits.sh): a READY arm gets a real view and 32 type-level kits (goal route) automatically; verdict lines are appended here by launch_when_ready.sh.
- GROWTH LADDER: g103.68, g207.36 and the g397.44 resume stopped by exact unit 18:36 PST (ot-kill ledger, reason COORD R12). g1002.24 kept: replay "Exact reach re-derived only 10 changed/refused types ... exit 0" (03:03 UTC); normalize_paid_tail.sh (normalize + whole-die G0) admitted oth-ubuntu-4055481-1796612644, "Normalizing retained g1002.24 plan and reach-derived sinks". Result line is appended here by watcher pid 2692230. After G0 nobody has scripted PRE/elab/bind for this retained plan.
- HGI ARM = gP1c (only KV gate with G0 + strict bind + LAT + GENDRY all passing). View epyc9:/srv/opentallas-scratch2/claude/KV-PLAN/gP1c_view (plan sha e19fb217143a verified, holder process). 15 private kits, goal route, specs hub ~/coord/autopilot/private_specs/KV-PLAN/gp1c_<type>, 15 written, 0 refused: kv3_hgi, hgi_v1__cl141fc26e, hgi_v1__cl42bc8b12, hgi_v2__cl2862d491, hgi_v2__cle0015330, hgi_v3..v8, hub_Ei, hub_Wi, io_cor, io_cor_v1. At 19:12 PST all in kit_rtl / kit_topology / seal_derived (hub ~/tmp/kv-plan-1206/run_<type>.log); kv3_hgi_v8 kit_rtl "RAN on epyc9 (unit oth-ubuntu-4119083-1796612281): exit 0". No placement yet. Each run-item exit is appended here.
- NOT DONE: no PV bind verdict; no post-bind kv_pv_receiver_regen check; EL_DRAIN/EL_JGO and vport fork RTL not in the row; no fix for ga2o (PC split-lane reference), gjs10e COMPOSEDROP, gS* hop stations; gc397n resume, e2v3 resume, e1, gpe4, gj8e left as found; CODEX3 dirs untouched; nothing applied to the plan of record; nothing pushed to main.
- 2026-12-06 19:25 PST STATE [KV-PLAN -> COORD] lane turn ended with watchers armed. gP1c kits at 19:24: 7 of 15 in gen (hgi, hgi_v1 x2, hgi_v2__cl2862d491, hgi_v8, io_cor, io_cor_v1), 8 in kit_rtl / kit_topology, 0 failed stage, no placement yet. PV e3a / e3b in normalize, no verdict. g1002.24 tail in normalize. Next owner: read the WATCH lines below; a NOT-READY PV arm needs a resume from its last good stage, not a restart.
- 2026-12-06 20:33 PST WATCH [KV-PLAN] gP1c kit kv3_io_cor_v1: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_io_cor_v1.log)
- 2026-12-06 20:34 PST WATCH [KV-PLAN] gP1c kit kv3_hub_Wi: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hub_Wi.log)
- 2026-12-06 20:48 PST WATCH [KV-PLAN] gP1c kit kv3_hub_Ei: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hub_Ei.log)
- 2026-12-06 20:48 PST WATCH [KV-PLAN] g1002.24: normalize_paid_tail.sh exit 1: 
- 2026-12-06 20:50 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v2__cl2862d491: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v2__cl2862d491.log)
- 2026-12-06 20:52 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v5: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v5.log)
- 2026-12-06 20:52 PST WATCH [KV-PLAN] PV e3a (trunk, west 1002.24 east 1002.24, all 31 pv types, tags on, table depth) exit 143:  log epyc9:/srv/opentallas-scratch2/claude/KV-PLAN/pv_e3/e3a.otrun.log
- 2026-12-06 20:53 PST WATCH [KV-PLAN] PV e3b (notrunk, west 1002.24 east 0, all 31 pv types, tags on, table depth) exit 143:  log epyc9:/srv/opentallas-scratch2/claude/KV-PLAN/pv_e3/e3b.otrun.log
- 2026-12-06 20:54 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v6: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v6.log)
- 2026-12-06 20:56 PST WATCH [KV-PLAN] gP1c kit kv3_io_cor: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_io_cor.log)
- 2026-12-06 21:01 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v2__cle0015330: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v2__cle0015330.log)
- 2026-12-06 21:01 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v1__cl141fc26e: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v1__cl141fc26e.log)
- 2026-12-06 21:01 PST WATCH [KV-PLAN] gP1c kit kv3_hgi: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi.log)
- 2026-12-06 21:02 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v1__cl42bc8b12: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v1__cl42bc8b12.log)
- 2026-12-06 21:03 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v3: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v3.log)
- 2026-12-06 21:03 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v4: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v4.log)
- 2026-12-06 21:06 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v8: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v8.log)
- 2026-12-06 21:12 PST WATCH [KV-PLAN] gP1c kit kv3_hgi_v7: run-item exit 1: KW_STAGE_RC place_probe 0 (hub /home/ubuntu/tmp/kv-plan-1206/run_kv3_hgi_v7.log)
- 2026-12-06 22:38 PST HANDOFF [S1-TALLY -> KV-PLAN, by COORD order] KV pv (31) and hg/hgi (23) units with no stage-1 export are yours: lanes/evidence/S1-TALLY/OPEN-KV.tsv.
