# KV pair at 0 and 1 package edges: candidate records and bound bench (KV-PAIR, 2026-12-06, COORD decision e)

Candidates only: nothing applied, no physical build. Control-plane bench (tagged payloads; no datapath, no token retirement).

Compiled on the KV gate m5 bind (plan a01117758706, bus_groups sha256 82f7b2e6edb8) by `tools/die_plan/kv_pair_regen.py --no-install`
with the apply-set compiler (dca78fbeb68), link phy 6, epyc10 units oth-ubuntu-1568713-1796552298 (ofs_7),
oth-ubuntu-1568503-1796552297 (ofs_8), oth-ubuntu-1569158-1796552298 (ofs_10). Token gate, static link check and
xdie_period_check PASS on all three. CAL_OFS = EP_SKEW 3 - (KV relay 5 + package P + QC relay 5).

| record | package P | CAL_OFS | T | pad | first token / admission | o_proj margin | targets that differ from ofs_10 |
|---|---|---|---|---|---|---|---|
| ofs_7 | 0 | -7 | 293,439 | 161 | 1361 / 1285 | 39 | 1, 3, 11 |
| ofs_8 | 1 | -8 | 293,439 | 162 | 1362 / 1286 | 40 | 1, 3, 11 |
| ofs_10 | 3 | -10 | 293,439 | 164 | 1364 / 1288 | 42 | (include, 14 targets, events byte identical to results/rtl/kv_pair_apply_m3_1205) |

Linked bench as bound (QC FDI station each way, epoch path 5 + P + 5), 2,941,486 edges, `rtl/test/mu_qwen_pair/run_bound_cand.sh`,
epyc13 units oth-ubuntu-22701-1796552714 (P 0) and oth-ubuntu-22700-1796552714 (P 1); rows in `bench/`:

| record | at its P | P - 1 | P + 1 | station removed |
|---|---|---|---|---|
| ofs_7 (P 0) | PASS 360/360, 13714/13714, 12707/12707, 0 mismatches, K-C start -7 | FAIL abort 4264 | FAIL abort 4265 | FAIL abort 4264 |
| ofs_8 (P 1) | PASS 360/360, 13714/13714, 12707/12707, 0 mismatches, K-C start -8 | FAIL abort 4264 | FAIL abort 4265 | FAIL abort 4264 |

The checker prints INVALID-OVERRIDE beside these PASS lines because the vehicle's default epoch path is still the profile's
3 edges; the bench verdict is the datum. Once `tools/diecomp/pair_profile.json` link.package_epoch_edges is re-pinned (with
the compute include and qc_pair_image_gen.sh, at the co-bind), run_pair.py takes the vehicle's epoch path from it and the
matched case runs without an override.

Choice: P = 0 (CAL_OFS -7). Basis (derived, not measured): both bound netlists carry the strobe on a flop-to-flop path
(KV ot_dp_dly D5 -> qkd_fwdbump, zero-cycle; qfd_sigbump_input, zero-cycle -> QC ot_dp_dly D5); both dies sit on one
interposer of about 3.3 reticles (docs/ARCH_SPEC_QWEN3.md), so pad-to-pad flight is under one 833 ps period. Every image has
zero package tolerance, so P = 0 is a timing REQUIREMENT on the two forwarded bumps (epoch strobe and link reset): launch
flop to capture flop across the package within one clock period, same edge relation on both. No package or IO timing model
exists to check it.

## Re-pin at package 0 (commit edfd04d272)

bench_repin/: the same four cases run from the clean re-pin commit (unit oth-ubuntu-518081-1796554411): the matched case has no control
argument and reads REC VERDICT PASS (360/360, 13714/13714, 12707/12707, K-C start -7); package -1, +1 and station removed abort at 4264, 4265, 4264.
qc_pair_image_gen.sh reproduces the include byte for byte; pair_link_latency.py check on the m5 + QC compose3 binds: LINK_PHY 6 CAL_OFS -7 PASS.
