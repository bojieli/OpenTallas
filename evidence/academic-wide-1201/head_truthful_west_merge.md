# HEAD truthful west clock obstruction cut and partial merge

The exact adopted-W14a truthful r21 native checkpoint `8b92df9882112828b3db12113fd12e4d2e3d6d27abd0417da5032fef5cc2c111` drove the stock 51 × 38 µm diagnostic window at `4197,7738–4248,7776 µm`. The visual was generated from the checkpoint before detailed route. In the M4/M5 neighborhood of the original T2 markers, the corrected obstructions cover the old marker boxes. Current low-layer guides for `ck_n14250` and `ck_n14252` moved at least 27.04 µm away and span 145 M4 and 23 M5 obstruction rectangles around a current clock cell.

![Real pre-route geometry and truthful obstructions near the old spacing markers](truthful_window_preroute.png)

| Exact same window | Original cut | Unused masters pruned |
| --- | ---: | ---: |
| Retained instances | 1 | 1 |
| Local obstruction rectangles | 1,930 | 1,930 |
| Routed ODB bytes | 712,051,692 | 23,323,876 |
| DRT wall time | 54.3 s | 8.7 s |
| Maximum RSS | 4,988,728 kB | 837,692 kB |
| Router DRC markers | 0 | 0 |

Stock pruning from the existing S81 clip removed 238 library masters unused by the local cut. Decoded routed shape and endpoint component reports for both selected clock nets match exactly between the two cases. The pruned window alone is about 30.5 times smaller. Whole-die storage admission must use the actual worst and sum across all new cropped tiles.

The stock partial merge read the same native parent checkpoint and the pruned window's route. It wrote two nets and recorded zero seam spacing findings and zero opens on its one fully in-window net. Both selected nets retain the routed geometry and have zero intersections with truthful obstructions. `ck_n14252` has one component for its two physical parent terminals. `ck_n14250` extends outside the window and has three components across its three global terminals in this partial parent. The 50,507 other nets skipped for the out-of-window scope are excluded from this result. The East-turn canary, full-die merge, and die-root arrival readout remain separate.

The full truthful planner keeps the exact native input and 2.7 µm tile offset. The phase switch waits for durable seam allocation, retains the original exact terminal positions, and applies the verified cropped-library pruning when it resumes tile cuts. Source `8d692716cac` adds the exact checkpoint digest check and seam replay. All 4,925 rows in the retained T3 plan reconstruct to their 9,850 exact paired terminals without running another T3 job. The targeted suite passes 33 of 33.

| Raw proof | Location or SHA-256 |
| --- | --- |
| Pruned/unpruned and merge directories | `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/head_r21_native/{hd_tile_m45_window,hd_tile_m45_pruned,hd_tile_m45_merge}` |
| Pre-route image | `06d81f02d166f36580552e349339592ce4a481f49698745f5c9108215a75d107` |
| Merged ODB | `700105d41ba4b537fbad9c036fa8ad5bb50c39afe3a4a71e9af55b8482ba2a2e` |
| Merged connectivity | `2088bebb51cddff7c53b7e3b1e987fd6dcc5d7f477b3b76bda7c174e8309aa63` |
| Scope and tile report | `0596923122e9ef8fc78a7ff996bb277d94259544f565f4be43fd9ac92c6d0d0b` |
