# HEAD lag consumer: steps still by hand (compiler work items; not run as a sequence)

Row: consumer_head_lag.row.json. Command: tools/diecomp/head_regen.py. PLAN = the plan of the re-bound die (its
latency.lanes table is the read-back lag), SC = its sidecar, ROOTS = plan / snapshot directories
(W14a: <prep_r18w14a_int_1130>:<s81_head_r18w14a_1130>), OUT = a new directory.

## Order

1. Put the requested stages on the plan: tools/die_plan/rows_autoloop_lane.py --die HEAD (row gate). Re-bind
   (tools/die_plan/bind.py): not run by this lane; the real-plan runs below used the plan row's lane table only.
2. Regenerate:

       python3 tools/diecomp/head_regen.py regen --lag physical/die_plan/s81_head/autoloop_lag.json --plan PLAN \
         --sidecar SC --plan-root ROOTS --repo-root SNAPSHOT --out OUT

   Exit 1 = refused or a check failed (calendar slack exhausted, merge deadline passed, KCRED too small, ...).
   The base is the committed authority: after installing OUT, the same lag is refused as "already consumed".
3. Install: copy OUT/physical/die_plan/s81_head/lat/* and OUT/results/uarch/s81_head_die.json into the tree, commit.
4. Gate: tools/s81_head/head_sched_authority.py check --plan PLAN --sidecar SC (head_bind_latcheck.sh runs it,
   report only there), and head_regen.py check --plan PLAN --sidecar SC (credit loops too).
5. If head_constants.json says RAISE-CONSTANT: apply s81_head_loops.json kcred.plan_edits as a plan row (hub u_core
   and u_rg0..3), re-sign the pair and region types, regenerate again. STATION-BUDGET: remove stations from that loop
   (station_budget_cycles), a larger KCRED does not exist. No plan row writes either today.
6. Count-align re-solve (sidecar count_aligned): no pass re-solves it for a lane change.
7. START numbers (start_provider_plan.py, rows_start_settle.py) and the phys kits (gen.py phys: SDC period,
   core_latency.json): not part of the command.
8. LEP static programme handoff receipt (lep_calendar.require_matching_receipt, check_calendar.py) uses the NATIVE
   stage tuple. lep_calendar.credit_ok() also reads native KRX only: it does not see die lanes inside the cut
   provider (it passes the East split, which needs KCRED 32). The die-lane rule is head_loops.py.
9. Lep bench with the die's delays (only existing bench with lane-delay parameters):

       HEAD_LANE_DEFS="$(python3 tools/diecomp/head_loops.py bench --record OUT/.../s81_head_loops.json)" \
         ONLY=die bash tools/s81_head/head_lepk_stages_bench.sh BENCH_DIR      # via ot-run

   The generated strings for W14a and the East split equal the tuples HEAD-FULL-DIE/EAST-LAT typed by hand and ran
   (base PASS; split with KCRED 32 PASS, A/B release gap 0). This lane ran no bench. Not injected: rs0/rs3 delay,
   coll_*_d / _u changes outside the cut provider, asymmetric forward / return (record die_effective lists them),
   per-lane peer delays (EAST-LAT: coll0 +1 more fails; die coll skew NOT MEASURED, no check here covers it).
10. Die-lane delay in other leaf benches, by generator (committed benches are not edited; no delay = committed bytes):

        python3 tools/diecomp/head_bench_lag.py run --bench mesh|host_ctl --lanes LANE_TABLE --out DIR      # via ot-run

    mesh = m_tx lane, coll down + up lanes, m_rx lane of the authority's worst TP4 path (--path LINK for another);
    host_ctl = host_tx / host_rx between ctl and host (the peer collective lanes of that bench are not delayed).
    NOT INJECTABLE: mu (tb_head_mu_nr) and rx (tb_head_rx_nr) have no die lane at their boundary; the serdes and host
    split benches are locksteps on a shared input, where a delay cannot be observed.
11. Count-align / one-lane changes: --lag takes the die lock (diecomp.lock.v0) or lag scope
    lane:<type>:<bus>:<lane id>. The plan must carry the new lane cycles (re-bound); the lock alone moves nothing.

## Constants that do not follow the lag record

| constant | where | source | input needed to regenerate |
|---|---|---|---|
| calendar window 10357 | die model CAL.head_window; issue_period in head_provider_entry_gate.py, test_head_entry_schedule.py | system token-pass calendar | that calendar re-run; the command only checks window - composed head latency >= 0 (1072 today) and merge_deadline 10000 >= latency |
| SK 11 | 8 copies (head_regen_mutations SK rows) + testbench literals (not checked) | 1 + popcount(CUT) + SPLIT9 | adder pipeline change: edit all copies and re-skew ROM images (hd_reskew_images.py) |
| BQ (RTL 7, live 10) | mesh_ep_core, mesh_split, plan hd_mesh | mesh_bq_bound.py at stall 79 / spacing 7 | a new link replay stall / record spacing |
| HOLD_EDGES 64 | serdes_link_ls, locksafe delta, native release check, plan hd_serdes | owner warm-reset contract | contract change |
| KCRED RTL default 12 | lep cores | legacy default; every live piece overrides | none (live value is a plan parameter) |
| die model xb_ingress, bundle, mtp_seq_token_former, out_hop_issue | tools/s81_head_die_model.py | protocol beats / RTL internal latency literals; the model counts no ctl->hop or stage-in die lane | a measured RTL number, or new lane paths in the model (a lag on those lanes moves nothing: UNOBSERVED) |
| die model tile_merge_pipe, spine_merge_fire | same | plan tile CMP_STAGES x chain; 2 x spine levels | plan / floorplan change (checked) |

x_fill_and_return is now geometry estimate + (authority spine_lane_cycles_worst - 240) and moves with spine lanes.

## 833 ps / 1.2 GHz literals in HEAD tool files (listed, none changed)

tools/s81_head_die_model.py:33; physical/die_plan/s81_head/gen_plan.py:698; and in tools/s81_head/:
ar_result_model.json:5, fallback_land_report.py:144, hd_elemA_rebuild.py:13,215,217,218,246, head_ctl_n_reform.py:79,
head_functional_clocks.py:15, head_host_model.json:60, head_lep_pushdup3.py:4,25, head_mk_proof_lca.py:10,
head_pg_sweep.py:52, head_rf_l48rf2_spec.json:3, head_serdes_l48sd_delta.py:25, head_serdes_sd9a_model.py:13,28,
head_start_edge_sta.py:26, head_strip_combo.py:41,47,48,50, head_transport_depth.py:470,
head_type_synth_probe.py:12,64,158,171, kits/elemB_if2e/ckdump2.tcl:13, landed_phase_ocv.py:196,
landed_topo_model.py:99, mk_hd_tile_kits.py:90, xb_ingest_model.json:3. (grep of 833 / 1.2e9 / 1.2 GHz; some hits are
comments.)
