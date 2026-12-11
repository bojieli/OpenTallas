TOOL-CHECKS 12-10: 3 vacuous-pass guards pushed to main (shas 2bafd48db3b 4469ba3161e 9ade3a88b17; eef9b9b1933 grt_usage).
1 die_bays: FAIL VACUOUS (no bays/shapes/cells), FAIL COUNT-MISMATCH (spots expected/inspected/sha already on main 565d917fdef), prints rule strict|relaxed.
2 grt_usage: inspect_report + CLI exit!=0; layers expected/inspected, no per-layer rows = VACUOUS, < M2-M9 = COUNT-MISMATCH.
3 odb_short_scan: --expect-pins N / --pins-json prints pins expected/inspected; mismatch or 0 pins = FAIL (exit 3).
4469ba3 had a broken docstring (import error) for ~4 min; fixed in 9ade3a88b17. Please promote 9ade3a88b17 to rt/current.
TOOL-CHECKS 12-10 pin gate real-kit table (odb_short_scan --pins-only --pins-json, epyc9, read-only):
hd_spn_wshim_rx 2876fb6bb389 (kit clkspot-v2): expected 1132 / inspected 1172 | hd_spn_wshim_rx kit 6_final: 1132/1172 | hd_mesh (clkspot-v2): 2186/2349 | hd_mesh_e_r2 (parent of ECO 19b42862ae4e): 260/293
Cause: pins.json lists data pins only; clock/reset/control pins are extra. 80cc61aeb61 (exact equality) would have failed all four; e342a7187d5 fails only when fewer pins are read than listed. Promote e342a7187d5.
NOT run: QC and S81 unit (no routed db with matching kit pins.json on epyc9; QC su kits pruned, S81 leaf kits are placement-only).
TOOL-CHECKS 12-10 grt_usage 37002fc5ad3 on the REAL epyc10 DIE-S1-OTHERS/qc_real_14/combo/grt.log (read-only): GRT_USAGE PASS layers expected 8 / inspected 14 | GRT-TOTAL-WRAPPED: printed total overflowed int32 (-483468327), recomputed 0.02% usage
