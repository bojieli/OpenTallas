# KV PV receiver calendar handoff

The existing software service law diverges from the actual r17 calendar even before the PV receiver change. On both source binds, an r17 control using the old compiler's stated end and F_DLY first produces a calendar fault at context 7,681. The actual bound wrapper uses a hard-coded service end of 1,777, while the preimage boot programmes report 1,817 and 1,823 and model F_DLY as one despite both boot images encoding 55.

The amended path follows the actual r17 field arithmetic and preserves the preimage EXP, Z and owner issue phases. The two repaired END FLOOR controllers publish at one age. The independent E read starts at or after its preimage absolute launch edge. A static FIA bias gives the later V request/response window while retaining the raw eight-bit boot age. The existing CRC, owner validation and clock/reset design are outside this change.

| Bound preimage | Bank take delay | PV_START delay | P0/P1 delay from new start | Raw/realized FIA | Native minimum service end | Pair pad | Compiled T |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base `5974a7f6a577` | 123 | 99 | 123 | 226/250 | 2,148 | 483 | 293,439 |
| m4 `4357ce824925` | 129 | 104 | 124 | 232/257 | 2,160 | 497 | 293,439 |

The worst-context VGO moves +213/+219 cycles relative to the previous compiler because its original PV_START was 90 cycles ahead of the actual r17 law. The candidate service end includes F_DLY 55. The native link/frame compiler prices 4,089.4 tok/s for one user on both candidates and both baselines. The existing 8,012-edge RoPE layer floor absorbs the larger service windows. This is a compiled estimate with a logical retirement contract.

Verilator 5.050 compared all 176 bits of the software and actual r17 calendar at all 8,192 contexts for each bind at 833 ps. A one-cycle PV_START mutant was detected at every context on both. Price receipts are `base-final.json` and `m4-final.json`. Unit `oth-ubuntu-4128561-1796547650` generated both and `oth-ubuntu-4141950-1796547673` exited 0 on the RTL comparison, both on epyc10. The full base native boot compile `oth-ubuntu-4152971-1796547689` passed one-period T=293,439 and wrote all 14 boot targets. Target 10 contains 96 words. Target 11's 66 words and TXDP_K agree with its newly compiled pair calendar. Outputs and input source checksums are under `base-full-final/`.

The controller parameters and attention parameters in the receipt map to `partition_types.kv3_hub_C.leaf_params`. Use `module=qkd_kvs_attn_fl`, `local_re=kvs_attn` for the attention rule, and `module=ot_qwen_tp8_pv_wide_ctl_tbf`, `local_re=pv[NS]__u_ctl` for the controller rule. The controller rule carries FIA_BIAS in addition to the corrected join/flag/trunk settings. The pair build reads `OT_KV_PV_RECEIVER_COMPILE` along with `pair_regen_env` from the receipt. The receipt refuses to price a different bus-group digest. Fresh row application needs the receiver and trunk measurements on its newly emitted RTL and a fresh receipt; the source-bound receipts here identify the unedited live base and m4 preimages.

These are receiver and calendar qualifications. Actual PVFIN arrival, finalizer output, re-bound QC/KV media, linked co-sim, routed RC and full sign-off remain open.
