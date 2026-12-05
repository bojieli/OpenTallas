# KV replan x QC compose3: the pair record prepared for APPLY (KV-DIEPLAN-E, 2026-12-05)

Candidate only: nothing applied or published, no physical rebuild, not signed off.

Compiled by the row-gate hook (`tools/die_plan/kv_pair_regen.py`, recipe `tools/die_plan/kv_pair_pins/pair_recipe.json`, link phy 6 / CAL_OFS -10)
on the netlist inputs of KV gate m3 (plan 4357ce824925, bus_groups sha256 82f7b2e6edb8...), inside the whole copy-on-write gate namespace.
Token gate, static cross-die link check and `xdie_period_check` pass (`link_check.json`, `check.json`, `pair_regen.json`).
Byte identical to `results/rtl/kv_pair_m2_fdi_1205` in 23 files plus the event list.

| | value |
|---|---|
| token period T / frame H | 293,439 / 1,467,195 |
| single user | 4,089.4 tok/s (compiled) |
| 4 users aggregate | 6,543.1 tok/s (compiled only; fillers not verified) |
| attention service pad | 164 |
| first token / admission length | 1364 / 1288 |
| TXDP K | [176,165,158,3] |

## Package delay

**DECLARED, NOT MEASURED: the 3 package edges of the forwarded epoch path (behind CAL_OFS -10 = EP_SKEW 3 - (KV relay 5 + package 3 + QC relay 5)) are the value the RTL states (ot_qwen_d2d_recovery BUMP 3, qkd_d2d_cal_seq EP_SKEW 3); the repository holds no package timing model, extraction or measurement.**

Linked bench: `rtl/test/mu_qwen_pair/run_bound_m3.sh OUT matched|old-kv|old-compute|wrong-period` (results in `evidence/`).
