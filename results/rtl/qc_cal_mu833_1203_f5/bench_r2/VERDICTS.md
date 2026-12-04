# F=5 compute-die RTL playback, bench_r2 (KV-COSIM, 2026-12-03 17:2x PST)

Run: epyc9 ot-run unit oth-ubuntu-1290441-1796346850 (--priority die per COORD ruling), source in source_sha.txt,
qfd_tt_ctlm_dv NU 4 OPSEG 1 against the recompiled (leaf-anchored) ROMs in regen/.

| case | expected | result | first line |
|---|---|---|---|
| pass_record (kvf5, 2 full frames) | PASS | PASS rc 0 | MU_OPSEG_PASS |
| pass_candidate (kvf5_cand, 2 full frames) | PASS | PASS rc 0 | MU_OPSEG_PASS |
| mut_leaf24 (leaf entry one edge late) | FAIL | FAIL rc 1 on C3/C4 (starts one edge late) | own fault |
| mut_rom_late | FAIL | FAIL rc 1 on C3/C4 (start 290754 -> 290755) | own fault |
| mut_rom_collide | FAIL | FAIL rc 1 on C1 (op fault at 9113), C3, C4 | own fault |
| mut_rom_anchor | FAIL | FAIL rc 1, but ONLY on C10/C8 (no filler had started in the short run) | NOT a valid witness |

mut_rom_anchor does not show its own fault: it reports no C1/C3/C4 difference, only the short-run artefacts C8/C10
(fillers u1..u3 starts 0). The anchor defect is covered statically (mu_qc_cal anchor check, static mutant) but this RTL
witness is inconclusive and is left open; it is not counted as a passing mutant.

Scope: command-plane playback of the compute die only (op-start leaf + command calendar). It does not show that a filler
token can run: face L/E slots, D2D link slots, embedding fill and token return for fillers are outside this bench
(see results/rtl/kv_cosim_mu_1203 when committed).
