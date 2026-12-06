# QC cbf_q01_s2 r002t attempt 2 placement

**BAD. Keep the public route held.** I viewed the native 3_place geometry plotted from the exact E8 checkpoint for the current r002t block `14692e9b7be6`, attempt 2. The 310,502,709-byte ODB is the copy of native `3_5_place_dp.odb` with SHA-1 prefix `bb64aefd8b5b2fca7ace`.

The four main macros leave open physical corridors, but register groups pile into the east end of the middle cross corridor and in the central north-south spine. In the east turn at x 1150–1160 µm and y 1232.5 µm, the placed vertical demand estimate is 2.121. The independent lower west pocket has horizontal demand 1.336. These localized demands are more important than the 3.87% standard-cell fill over the available whole outline.

The exact placed scan reports 2,010 legs above 405 µm. Its main groups are the nb_i12 LPAD ranks, the x1_2 station-data egress, the y_o12 rank-to-output pair, and the SerDes transmit landing read into its first forwarded stage. The last of these reaches 562.41 µm. The current nb_i12 plan itself specifies a 418 µm largest hop, so retaining existing seats cannot remove that subgroup's reach violation. Preserve its ages and redistribute the existing stage ranks and the east-facing groups across the available entry and central corridors. Check the four inside-macro clock entries against their actual owner pins independently.

The source is `epyc8:/srv/opentallas-scratch2/claude/kw43-wave-1109n/runs/qwen_compute/kit-wave/qwen_compute/qwen_compute_qc_r002t_1205/items/cbf_q01_s2/attempt_2`, with the viewed `geom/auto_geom.png` and the paired `geom/placed_scan.tsv`. This is a held public placement. The separately owned paid-CTS salvage continues under its original evidence.

The exact BAD review was re-entered at 14:37 with the kit path terminated by whitespace. The earlier review ended its kit path with sentence punctuation, and the route gate associated the automatic 14:19 review with the actual kit path instead. Queue job `6a19428bc957` had already been admitted on E8 as `oth-ubuntu-3051518-1796596473`. Preserve the original checkpoint. Withhold promotion and further submissions of this exact physical form.
