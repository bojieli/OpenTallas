# KV PC clock-period sweep, December 5

The existing KV-STREET r877307f5d PC fails FF hold at every clock period tested. At 2,000 ps, all TT setup endpoints pass the −42 ps gate, while FF hold reaches −48.6166 ps and misses zero on 2,646 endpoints. All three FF violation lists are byte-identical. The shared root cause of the worst FF path is still to be established. It launches at input i_phy_Q__sN_fhN[1] and terminates at the first boundary register.

| Clock period (ps) | TT worst slack (ps) | TT endpoints below −42 ps | FF worst slack (ps) | FF endpoints below 0 |
|---:|---:|---:|---:|---:|
| 833 | −1143.9689 | 7752 | −48.6166 | 2646 |
| 1666 | −310.9688 | 4 | −48.6166 | 2646 |
| 2000 | +23.0311 | 0 | −48.6166 | 2646 |

Each row uses fresh OpenROAD STA on the same November 29 post-CTS physical database, propagated clocks and placement-estimated interconnect. Inputs and the exact TT/FF libraries are hash-pinned. All 32 create_clock periods moved together. The original min/max delay, hold uncertainty, and IO budget constraints stayed in force. TT vclk source latency is 250 ps. FF uses 202.5 ps, the kit FF tap overlay and the sign-off input/output hold overlay. The November database predates the December boot and held-pipe interventions.

At 1666 ps, three of the four failing endpoints are pc__pc[4:2] on u_kvpc3, sourced from the input ID lane pad. The fourth is the slice-2 boot self-test phase feedback. At 2000 ps the next physical experiment is FF data-delay repair beginning with the PHY input-to-boundary flops and including internal hold endpoints, followed by legal placement, TT and FF remeasurement, then routing if both pass. A system running at 500 MHz with the same 293439-cycle token period would have a static ceiling of 1703.93 tokens/s. This sweep changed no cycle counts and validated no system rate or clock implementation. No routed export, router count, final-ODB DRC, merged DRC, equivalence or full-die result was produced.

## Reproduction

The private job directory is /srv/opentallas-scratch3/claude/CODEX-G on epyc7. It contains the timing kit under kit, this branch worktree under wt and the scripts and raw results under assay. The source checkpoint is on intel2 under /srv/opentallas-scratch2/claude/kw43-wave-1109/runs/qwen_kvsys/kit-wave/qwen_kvsys/KV-A5t9-g6v6r3-c2100d-1126/private/KV-STREET/kv3_pc_v1__cl4ea58a5c__r877307f5d_1129051449/gen/kv3_pc_v1__cl4ea58a5c__r877307f5d. The kit contains the files in input.sha256, kit nomcap libraries and TT/FF macro liberties. The image ID used on epyc7 was sha256:16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29. The ot-run receipt is admission.log.

For a fresh experiment use a separate assay directory within a separate copy of that directory layout, with run.sh and sta.tcl in assay. Submit bash run.sh via ot-run on the data host. Run python3 verify.py /path/to/assay to regenerate summary.json from raw reports. Each compressed corner log includes the full worst path per clock group. Each compressed TSV contains one negative-slack witness per endpoint selected by STA.
