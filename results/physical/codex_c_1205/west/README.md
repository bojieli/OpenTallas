# West ft6 strip pilots

These measurements concern one western landing strip of `kv3_hgi`. The D1 interface has 1,057 incoming ft6 signals, including epoch. The opposite column interface has 1,057 outputs. Reopening the pin-placed D1b database recovered all 2,114 sites and the hard landing at (12.960, 108.012) µm, R0. Its upper-right corner is (56.592, 325.740) µm. The original macro y was 1166.412 µm. See [placed_d1b.json](placed_d1b.json).

| Physical checkpoint | Clock period (ps) | TT setup (ps) | FF hold (ps) |
|---|---:|---:|---:|
| D1b global placement | 833 | −1103.30 | −123.918 |
| D1b detailed placement | 833 | −176.52 | −118.378 |
| D1b CTS | 833 | −661.134 | +5.438 |
| D1b global route, ORFS metrics | 833 | −517.559 | −30.030 |
| D1b global route reopened with sign-off library receipts | 833 | −465.827 | −31.919 |
| Same GRT database, scaled max I/O budget | 1666 | +200.573 | −31.919 |
| Three-pad ECO, legal placement and incremental GRT, then independent reopen | 1666 | +200.573 | +17.801 |

The timing above uses placement or global-route parasitic estimates. `west_slow` keeps the D1b data path and adds three physical hold pads ahead of the reader-start register. The input/output max delay scales from 166.6 to 333.2 ps. Setup/hold uncertainty is 0/25 ps, with 0/12.5 ps on each virtual seam. The standalone profile in these kits still gates periods above 833 ps. Report its verdict alongside measured routed timing.

`west_fourc` uses four 1,057-bit register stations at 833 ps. It adds three cycles to the original strip and uses a more conservative 60 ps setup uncertainty, shared equally across seam endpoints. The D1 data and column data sites remain fixed. Experimental western control ports move to the east edge of this strip to shorten the links to the D1 controls. The parent must bind these sites and align the payload/epoch delay before using the strip. The four-rank RTL-to-synthesis check proved 6,525 equivalence points. A 1,500-cycle data and epoch test matched the original delayed by three cycles, including a second reset. The deliberate two-cycle alignment failed on every one of its 1,400 ready cycles. The original itself emits one differing payload with invalid epoch after reset reassertion, which the four-rank version reproduces three cycles later.

The fourc seed database had 4,228 FIRM register sites and no rank-to-rank overlaps. All 5,285 bit-to-bit Manhattan distances were under 405 µm. [placed_fourc_hops.json](placed_fourc_hops.json) records each leg. A separate physical intersection check measured 70 conflicts between seeded registers and fixed tapcells. The private fourd continuation releases just the 4,228 registers to PLACED for standard detailed placement. The post-placement hop audit remeasures each leg from the actual legalized database.

The fleet work root is `epyc7:/dev/shm/CODEX-C`. The durable lane root is `epyc7:/srv/opentallas-scratch3/claude/CODEX-C`. `west_d1b`, `west_slow`, `west_fourc` and the conditional `west_fourd` each own their run. Final route DRC comes from `5_2_route.json`. The separate [final checker](final_checks.sh) reads the same final ODB for a fresh `drt::check_drc` and runs merged DRC on the final DEF with the signed hard landing.
