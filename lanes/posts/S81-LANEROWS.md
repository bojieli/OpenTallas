
## S81-LANEROWS fix 2 (OT_RESITE_CLONEROWS=1), 12-09
Tool: epyc8:/srv/opentallas-scratch2/claude/S81-LANEROWS/tools_ep/die_plan/leaf_resite.py (fix 1 + fix 2; default off; run with OT_RESITE_ENDSTAGE=1 OT_RESITE_CLONEROWS=1). Outputs: epyc8:/srv/opentallas-scratch2/claude/S81-LANEROWS/out/ (run_test.sh, run_test2.sh, hops.py).
Method: lane with no hi / ho row at all gets one row per conn (u_a and u_b x class ports) cloned from staged lanes; vn pin (from_um) = template, lane pin (to_um) = template + lane-origin delta (both classes: from=vn, to=lane); regs = class depth (3), seated by resite_lane_rows; clones count as moved lanes; bare check and apply_open bare set use the cloned rows.
Cycle cost: 0. kit_istations.core_stations: RTL applies CS_HI_D/CS_HO_D to all 16 lanes, unsited lanes' stages are GPL-placed; the clone only describes registers already in the bound RTL (NOT regs=1/+1 cycle as briefed). No RTL restaging needed from the plan; bind not run (read only).
Results (plan_s81_trim.json, add-stage):
- t3 court: moved lanes 3,2,13; 144 rows cloned on 8 lanes; check PASS; max hi/ho hop 356 um (<=405); add_stage 0. --reach check FAIL c5 6->10 (rst_n landing_writer_start ~212 um), caused by the court lane moves: t3 zero-move (clone only) --reach PASS c5 6->6.
- t3 clone-only (move vn_a 0,0): PASS, reach PASS.
- t2 clone-only: 152 rows on 10 lanes, check PASS, reach PASS, max hi/ho hop 402.5 um.
- t2 court REFUSED: no slot for lanes 3,11 (tier 1); with --anywhere: face-bus bus:leafup_o0 stage 0 no legal block within 200 um. These are court-slot / face-bus limits, not station-row.
Left: bus:leafup_o0 row 583-609 um over 405 in base too (not hi/ho). Partial lanes (some conns missing) not filled. Court-moved t3 c5 reset-anchor regression is open.
