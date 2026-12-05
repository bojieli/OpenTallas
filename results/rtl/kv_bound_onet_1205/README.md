# QC compose3 / KV R5f linked calendar repair

The 12-03 onet record scheduled seven data edges between masters. The QC compose3 bind adds one FDI station on outgoing data/valid and one on incoming data/valid. Each frame traverses one of them. The replacement calendar uses eight edges in either direction, from PHY model LAT 5, one QC glue register, and the two master pin registers. KV connects its FDI directly to the PHY. The compute image, target 11 and KV profile ROM are rebuilt together. The 13 other boot targets and the program ROMs come from the original onet record.

The modeled epoch path is 13 edges. The KV bound RTL contains `u_d5_d2d_kv_fwd_epoch` and the compute bound RTL contains `u_d5_bump_fwd_epoch_o`. Each has D=5. The three intervening package edges come from the repository's RTL convention. The bound BC4 tile has EP_SKEW=3, yielding KV master start minus compute master start of 3 − 13 = −10. Package flight time has no extracted measurement in this result. [Package convention](../../../rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_cal_seq_dies.sv) · [BC4 wrapper](../../../physical/die_plan/qwen_kvsys/dcal_rom/bind/position2144b19/qkd_d2d_cal_seq_bc4_rom64.sv) · [Bound source paths and digests](../kv_pair_link_cosim_1205/measurements.json)

## Reproduction

Run from the repository root. Generate into a fresh scratch directory with `bash rtl/test/mu_qwen_pair/build_bound_onet.sh "$SCRATCH/compiler"`. The generator runs the static cross-die dependency checker. Run each of `matched`, `old-kv`, `old-compute` and `wrong-period` through the fleet runner, using a separate output directory per case. For example, on the host holding the checkout:

```sh
mkdir -p "$SCRATCH/matched"
ot-run --hosts epyc7 --mem 8 --threads 4 --dir "$PWD" -- env JOBS=4 \
    bash rtl/test/mu_qwen_pair/run_bound_onet.sh "$SCRATCH/matched" matched
```

The matched case requires the linked bench and the decoded-ROM audit to pass. The three controls require a D2D master fault in RTL. Negative rebinds use the old image, target and profile for the entire selected die. The wrong-period case uses 293376 on compute and 293439 on KV. [Reproduction script](../../../rtl/test/mu_qwen_pair/run_bound_onet.sh)

## Scope

This is a linked control-plane run with the record's compute include, real BC4 KV sequencer, static D2D master RTL, CRC slot links and PHY simulation models. The masters receive tagged producer payloads at their compiled capture depths. The bench constructs the compute face events and drives KV boot records. It qualifies user 0 across two frames. Each of the three fillers served 0/72. Token retirement, arithmetic correctness, package timing extraction, hardened-wrapper equivalence and routed die sign-off are outside this measurement. The m2 plan uses different seams and requires its own image and validation.

The static schedule retains T=293439. Admission length increases from 1281 to 1285 edges, and FIRST_TOKEN moves from 1357 to 1361. The compiler found a minimum o_proj dependency margin of 44 edges on 2304 dependent commands over 288 stage instances. [Static dependency check](link_check.json) · [Cross-die period check](evidence/xdie_period.json)

## Linked RTL measurements

| Compute | KV | First transport observation |
|---|---|---|
| Recompiled | Recompiled | PASS after 2941390 edges, user 0 served 360/360. All 13714 C→K and 12707 K→C launched frames received. Zero tag mismatches, zero master faults, zero audit findings. |
| Recompiled | Old | KV missing frame at 5359, during admission. |
| Old | Recompiled | Compute unexpected frame at 4262, during admission. |
| Recompiled with period 293376 | Recompiled with period 293439 | KV unexpected frame at 298774. The preceding token window completed. |

The first driver incorrectly required 361 MCS trace pairs. The bench logs MCS only when the segment-select bit is asserted. It logged 12 matched admission/token-segment starts, each with KV − compute = −10 edges. The corrected driver and decoded-ROM checker ran on fresh builds from cd1a4a28dc3. All four drivers exited 0 on their expected outcomes. The matched trace was byte-identical across the two builds. [Case results, hashes and ot-run receipts](evidence/cases.json)
