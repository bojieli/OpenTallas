# GRT-CENSUS 2026-12-13 (read-only; lane GRT-CENSUS, Sonnet). Source: GAP-UNITS.tsv (22:20 PST) + stage logs on hosts. Labels: EXTRACTED = read from logs/GAP rows; nothing RE-MEASURED (no jobs run). Overflow values from different estimators are not comparable (routecut = cut estimator, GRT = global_route).

Owners seen: S81-SVC-DSDV-LANE a4379739a43c9dda5 (dsdv + svc rows, executor S81-DSDV-EXEC); S81-LANE a092420680d3e203c; KV-LANE a5cd0a13316dc060d. No ListAgents ids are posted beyond these.
Excluded (owned by sibling lanes): LOCAL-DENSITY t72, kv3_pv_v4ne, v2ne, v4n; NOT-CONGESTED c1x t7, svc_hi rs t6, svc_lo rs t7, t4; OVER-MACRO leaf t8, t7, t6 (leaf t6 listed below only as pointer); H-STARVED leaf t29, pvso_entry t1.

## A. GRT overflow stop/death, not in sibling lists
| unit | die | stage | first blocker (EXTRACTED) | overflow | class | owner | next action | take by |
|---|---|---|---|---|---|---|---|---|
| dsdv_slice_iq_C__t1 | S81 | grt (dead) | FAIL_route; routecut FAIL, GRT-0116; 7 cuts, max layer M9 (epyc9 S81-DSDV-EXEC/iq) | H 1488 V 3990, usage 26.7% (iter0 H145802 V100193) | not yet classified (NEXT_ITERATION not read; low overflow, V-heavy) | S81-SVC-DSDV-LANE | floorplan fix: run gap_collect for cong_class, then widen/spread at V hot spot; no resume | GRT-OVERMACRO or GRT-HSTARVED after classing |
| dsdv_slice_lepw_mus_C__t1 | S81 | cts (dead) | OT_GRT_RESID_REFUSE total 17210 > residual rule; GRT-0116 global_route.tcl 198; DO_NOT_COUNT; placed at density 0.2 (epyc13 F2-DSDV-FABLE/mus.nfgg) | routecut H 1861 V 4086 usage 20.9%; GRT total 17210 | unclassified (usage only 21%: looks local hot spot, not capacity) | S81-SVC-DSDV-LANE | gap_collect for class; likely LOCAL-DENSITY style spread-rows; floorplan fix | GRT-LOCALDENSITY |
| svc_hi_dsdv_svc_rs__t3 | S81 | cts (dead; GAP says RUNNING because a job runs on counted sibling rs__t3_rs) | GRT overflow 22553 at iter 10 > 20000 (13:50 UTC 12-13), 5_1_grt.log line 2511, rc 143->21 | H 17391 / V 5162; hot spot (387,1075)-(430,1118) um; die 1157.76x2747.52, density 0.5 | H-heavy hot spot (H-STARVED/OPEN-HOTSPOT type; class not recorded) | S81-SVC-DSDV-LANE (per S81-LEAF-EXEC 03:45 UTC) | floorplan fix: widen at hot spot, never relaunch same inputs; density/outline arm not launched | GRT-HSTARVED |
| svc_hi_dsdv_svc_rs__t5_att | S81 | cts (dead) | OT_GRT_RESID_REFUSE total 40990; GRT-0116; east-channel kit (epyc13 PLACE-S81-SVC/kits/t5att-east-channel-1210) | routecut H 58019 V 49007, usage 26.1%, 29 cuts; GRT 40990 | severe both-direction overflow at low usage: NOT-CONGESTED-like (placement clumping) | S81-SVC-DSDV-LANE | floorplan/placement fix (spread; same family as svc_hi/lo rs t6/t4/t7 NOT-CONGESTED); old 12-10 kit, do not resume | GRT-NOTCONGESTED |
| dsdv_slice_c1x_C__t9 | S81 | grt RUNNING (class RETIRED-REBUILD) | previous t9row_e8 FAILED 01:50 UTC GRT overflow 6410 (>1000); a job now in grt on epyc7 (cpu 4.3h, S81-DSDV-EXEC) | 6410 (old row) | unclassified | S81-DSDV-EXEC | let current grt finish; if it fails, structural fix on t9 only (arm A private row copy) | existing lane |
| kv3_pv_v4e | KV | grt (dead) | route process "Killed" (flow.sh line 18, epyc10 KV-PVPC/sibF8e7d35) = OOM/kill, no overflow number | none | tooling/resource (OOM) | KV-LANE | rebuild/resume with memory admission check; confirm via dmesg not done | KV-LANE (existing) |
| kv3_pv_v5n | KV | grt (dead) | stage_odb_cap: keep 4_1_cts.odb Permission denied (epyc8 KV-PVPC/sibF8e8); no GRT error line | none | tooling bug (file permission on cap watcher) | KV-LANE (HELD) | fix permissions, resume from cts; note also STAGE-CAP watcher "parent gone" pattern on 4 other rows | new tooling lane or KV-LANE |
| ot_s81sl_leaf__t6 | S81 | grt (dead) | GRT stop FINAL_OVERFLOW 7604 OPEN-HOTSPOT fix grt-discriminator; old kit lacks fix, do not resume | 7604 | OPEN-HOTSPOT | S81-LANE (PLACE-S81-LEAF e6-growW arm replaces) | rebuild via e6-growW arm | GRT-OVERMACRO (already in list) |

## B. DEAD with no error line / other deaths (same hidden causes checked)
| unit | die | stage | first blocker (EXTRACTED) | class | owner | next action | take by |
|---|---|---|---|---|---|---|---|
| dsdv_slice_c1x_C__t1, t3, t4, t8, t10 | S81 | none (private S81-SVC-DSDV-LANE rows 12-13 11:28-11:33) | run_place.log ends mid yosys hierarchy pass ("Executing AST frontend ... ot_s81sl_xs4", last write 23:21 12-13); no error, no FAIL file; process vanished (killed/terminated, probably host or job-stop) | unknown kill (not GRT) | S81-SVC-DSDV-LANE | rebuild (same inputs fine, never ran to place); check ot-run/dmesg on epyc8 for why all 5 died together | S81-SVC-DSDV-LANE / new lane |
| dsdv_slice_c1x_C__t6 | S81 | place | attempt_5 run_route.log: got 3 SIGTERM/SIGINTs, forced exit | external stop | S81-SVC-DSDV-LANE | rebuild | existing |
| dsdv_slice_c3x_C__t1 | S81 | cts | cts.tcl 87 OT_FWB error DPL-0033 and rollback failed ODB-0375 (intel2 CODEX-VISUAL-1212/r8/dsrest/c3bound) | tooling bug (legalizer FWB rollback) | S81-SVC-DSDV-LANE | tooling fix in OT_FWB rollback, then rebuild; not a floorplan issue | new tooling lane |
| dsdv_slice_kv512_C__t1 | S81 | floorplan/place_dp | 3_5_place_dp Error 241 after 3:18 h, 11 GB peak, 12-11 16:45; FAIL_route present | placement tool failure | S81-SVC-DSDV-LANE | read place_dp error, rebuild at looser density | existing |
| dsdv_slice_lepe_nh_mus_C__t1 | S81 | cts | last route log 12-08 mid GRT extra iteration 8/10, no stop line (old attempt_5); render blocked: ot-run disk 20 GB / SSH 255 | old death + dispatch block | S81-SVC-DSDV-LANE | rebuild as new row | existing |
| dsdv_slice_lepe_mu_C__t1 | S81 | cts RUNNING | cpu 0.0h on epyc14 dpkit job (S81-DEAD-TRIAGE) | possible stall | S81-DEAD-TRIAGE | check in 1 h whether cpu grows | existing |
| svc_hi_dsdv_svc_rs__t1 | S81 | floorplan/place | run_place.log ends at DPL legalizing (diamond search, util 58.8%) 12-13 17:29, DO_NOT_COUNT | legalizer dead/killed during DPL | S81-SVC-DSDV-LANE | check if util 58.8% legalization timed out; lower density rebuild | existing |
| svc_lo_dsdv_svc_rs__t1 | S81 | floorplan | run_route.log last line global placement table (7400 iter, overflow), attempt 4 | placement killed mid-gpl | S81-SVC-DSDV-LANE | rebuild | existing |
| svc_lo_dsdv_svc_rs__t3, t5 | S81 | floorplan | FAIL_PLACE_HPWL file present (has an error marker, GAP says no error line: GAP classifier gap) | PLACE-HPWL gate | S81-SVC-DSDV-LANE | spread/looser density; fix gap_collect to read FAIL_PLACE_HPWL | existing + OPS-LANE |
| svc_lo_dsdv_svc_rs_w__t1 | S81 | none | FAIL_PREFLOOR present (gap classifier miss) | preflight floorplan reject | S81-SVC-DSDV-LANE | adjust floorplan | existing |
| svc_hi_dsdv_svc_pvso_entry__t1_rs | S81 | cts | flow_resume_launch.log: run_kit.sh missing (CODEX-VISUAL-1212/r8/entry/redirect/gen) | missing input | S81-SVC-DSDV-LANE | rebuild kit; pvso_entry t1 is H-STARVED grow-height | GRT-HSTARVED |
| svc_hi_dsdv_svc_rs__t2_att | S81 | place | S81-DRT-DIVERGING; kit 1512x1857.6 vs plan 1512x1736.64 | outline mismatch | S81-SVC-DSDV-LANE | plan-outline kit | existing |
| kv3_hub_C | KV | cts | cts_make rc=0, kit width 2160 vs plan 4320 (Codex repaired.odb) | bind mismatch | KV-AREA-R59 ac50931791052b0ab | strict bind at 4320 | existing |
| kv3_pv_v3 | KV | floorplan | stage_odb_cap parent gone; no error | unknown/cap watcher | KV-LANE (HELD) | rebuild after cap watcher fix | KV-LANE |
| kv3_pv_v6 | KV | place | cts.tcl 6 OT_TAP_GROUP_FIXED group has no sinks (Makefile do-4_1_cts Error 1) | script/tool error | KV-LANE | fix tap group | KV-LANE |
| ot_s81sl_kv_leaf__t2 | S81 | synth RUNNING | live, cpu 4.7h | - | S81-LANE | none | - |

## Findings
1. 4 non-sibling GRT deaths: iq t1 (low overflow, 5.5k routecut), lepw_mus t1 (17k GRT), rs t3 (22.5k, H hot spot), rs t5_att (41k, spread). c1x t9 has a live retry.
2. Hidden non-GRT deaths: 5 c1x rows died together mid-synth with no error (host kill suspected); 3 rows have FAIL_PLACE_HPWL / FAIL_PREFLOOR that gap_collect shows as "no error line" (classifier gap); STAGE-CAP "parent gone" watcher notes appear on 7 rows and cap-keep Permission denied on kv3_pv_v5n.
3. Tooling bugs (not floorplan): OT_FWB DPL-0033 rollback ODB-0375 (c3x t1), stage_odb_cap permission/parent-gone, tap group no sinks (pv_v6).

## C. LAYER CAP CENSUS (COORD request: MAX_ROUTING_LAYER / OT_CONS_SIGNAL_MAX per kit). Labels: config.mk values EXTRACTED today from the kits listed (18 kits read, not every open unit); grt = 5_1_grt.log GRT-0021 where present.
| unit | die | kit config.mk cap (MAX_ROUTING_LAYER / OT_CONS_SIGNAL_MAX) | source of the cap | GRT overflow (stop) |
|---|---|---|---|---|
| ot_s81sl_leaf__t8 (mergeIK, intel3) | S81 | M8 / M8, GRT-0021 Max routing layer M8 | plan generator default (kit_env_provenance: wave spec event-b6a3..t8, plan plan_s81_formG2g_nonsvc_1203, wave_env OT_CONS_MAX_LAYER=M9 + OT_GEN_M8_GRANT=1 but cap stays M8; no m9apply) | 59127 OVER-MACRO (CAPPED BELOW M9) |
| ot_s81sl_leaf__t7 (cornerFP, intel3) | S81 | M8 / M8, GRT-0021 M8 | same (leaf2 family: bxCW, cornerFP, mergeIK, vniCU kits all M8/M8) | 1522 OPEN-HOTSPOT (CAPPED) |
| ot_s81sl_leaf__t6 (q6c kit_t6a, epyc9) | S81 | M8 / M8 | S81-LANE private-spec kit, wave_env OT_CONS_MAX_LAYER=M9 + OT_GEN_M8_GRANT=1, rt b6293a1cd67e; cap M8 | 7604 OPEN-HOTSPOT (CAPPED) |
| svc_lo_dsdv_svc_rs__t7 (rowt7, epyc8) | S81 | M8 / (no OT_CONS_SIGNAL_MAX line) | private-spec S81-SVC-PLANROWS, plan_t7band.json, only OT_GEN_M8_GRANT=1 in env; no m9apply | 44998 NOT-CONGESTED (CAPPED) |
| ot_s81sl_leaf__t72 (gap72, epyc10) | S81 | M9 / M9 | Codex-visual kit patched to M9 (no provenance file) | 65295 |
| ot_s81sl_leaf__t29 (gap/M, epyc9) | S81 | M9 / M9 | same, patched | 8629 |
| svc_hi_dsdv_svc_rs__t6 (dens_t6) | S81 | M9 / (none), GRT-0021 M9 | wave kit, wave_env OT_GEN_M8_GRANT=1; M9 reached | 48401 |
| svc_hi_dsdv_svc_rs__t5_att, t3 (T3W), iq t1, lepw_mus t1, c1x t7, svc_lo t4, pvso_entry C2 | S81 | M9 (pvso_entry C2 GRT-0021 M8? see note) | config.mk M9 for all except note | per section A |
| kv3_pv_v4ne, v4n, v2ne | KV | M9 | KV config.mk M9 | 50743 / 4642 / 46798 |
Note: pvso_entry C2 config.mk read M9 but its grt log (intel3 .../entry/C2) not separately verified; intel3 cornerFP and mergeIK logs say M8.

## D. Where the cap is set
1. Generator default: tools/die_plan/gen_phys.py line 2747 writes MAX_ROUTING_LAYER = P.type_top_layer(tn) = layer_budget.partition_signal_max (schema.py DEFAULT_LAYER_BUDGET partition_signal_max M7) raised only by face_layers (M8 faces, schema.type_top_layer). So a plain gen kit is M7/M8, never M9.
2. M9 is added AFTER generation by a post-patch: lanes/evidence/S81-DSDV/tools/m9apply.py (OWNER 12-07 signals M2-M9) rewrites config.mk MAX_ROUTING_LAYER and OT_CONS_SIGNAL_MAX to M9 and removes die M8/M9 obstructions (m9stack.tcl). Kits that did not go through it keep M8. OT_CONS_SIGNAL_MAX is not present in the repo main tree (grep over tools/physical found only m9apply/prep/m12b scripts on the hub evidence dir); it is written into config.mk by the kit generator in rt (scratch3, not read).
3. kit_wave: wave_env OT_CONS_MAX_LAYER=M9 is present in the t6/t8 kits but did NOT change the M8 cap: that variable is not honoured for MAX_ROUTING_LAYER (EXTRACTED: kit says M9 in env, M8 in config.mk and GRT-0021). OT_GEN_M8_GRANT=1 only enables the per-type M8 leftover grant (m8_grant.py), not M9.
4. KV: physical/die_plan/qwen_kvsys/cores/harden/gen_core_kit_kv.py:1836 uses recipe sigmax (recipes_kv.json: 1x M5, 4x M7; argparse default M5). The pv kits read were M9, so they were patched too, not generated at M9.
5. S81 leaf/svc/dsdv: NOT all M8: t6/t7/t8 leaf and svc_lo t7 are M8; leaf t72/t29, svc_hi t6/t3/t5_att, dsdv iq/lepw/c1x t7, svc_lo t4 read M9. Other open units not read.
Next actions: add a G0 gate failing any new kit with MAX_ROUTING_LAYER < M9 (read config.mk and GRT-0021); make the generator (not post-patch) emit M9 for S81 and KV; rerun t6/t7/t8/svc_lo t7 with M9 before any floorplan growth (their overflow was measured with M8 only: owner rule M2-M9 not satisfied). Do not count the M8 overflow numbers as M9 evidence.

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
