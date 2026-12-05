# ECO2 frozen-clock shorts

QC record `c72dabec9742` reported TT setup +14.57 ps, FF hold +8.01 ps and router DRC 0. Its signed final database has SHA-256 `f67fb64f45a9ae24dc221743dad98079ec77c1b79e04a6208149c61b4bfdfb74`. A fresh OpenROAD check found 1,696 markers including six M2 shorts between different nets. The six contacts are also present before fill and extraction in `5_2_route.odb`. The six data nets all appear in the ECO dirty-net journal. The production ECO inserted 4,772 buffers and rerouted 15,430 nets. Both clock-restore hooks reported zero wires restored.

All 14 iteration fields in the recorded `5_2_route.json` match the seed JSON. Its seven violation counts were 99,285, 11,623, 6,847, 262, 3, 3 and 0. The ECO run itself logged 19 iterations with a measured count, starting at 9,009 and reaching zero at iteration 23. Correcting the seed provenance alone would still have reported zero for this ECO.

## Reproduction

The production route and the reduced reproduction first reported zero in iteration 23. At OpenROAD revision `6cb3f2b704`, that iteration enters the `NEARDRC` strategy. In `FlexDRWorker::initRipUpNetsFromMarkers` the worker clears routes on nets near a marker, including fixed nets. Its repair queue can then move the clocks inside the router. The ODB writer preserves the original fixed wires. As a result, the router can assess a different layout from the one it writes. [Routing strategy](https://github.com/The-OpenROAD-Project/OpenROAD/blob/6cb3f2b704/src/drt/src/dr/FlexDR.cpp#L1770) · [Worker rip-up](https://github.com/The-OpenROAD-Project/OpenROAD/blob/6cb3f2b704/src/drt/src/dr/FlexDR_init.cpp#L1564) · [ODB writer](https://github.com/The-OpenROAD-Project/OpenROAD/blob/6cb3f2b704/src/drt/src/io/io.cpp#L3799)

| Experiment on the 11-net, 182-cell reduction | Router markers | Fresh markers on serialized geometry |
| --- | ---: | ---: |
| As-built subset from the signed DEF | — | 6 shorts |
| Remove and reroute six data wires, stop after iteration 22 | 1 short | 1 short |
| Same inputs through iteration 23 | 0 | 2 shorts |
| Move and mirror one OA21 down one row in the reduction, then reroute | 0 | 0 |

All three reroutes preserved five complete clock routes and rebuilt all six data routes. The single-cell placement control applies to the reduction. See [measured controls](stock_controls.json), [pre-fill geometry](pre_fill_witness.tsv) and [data-pin geometry](pin-witness.tsv).

From this directory, `python3 reduce_fixture.py 6_final.def regenerated.def` regenerates the canonical router fixture from the full signed DEF. Its SHA-256 is `1c19653198ae3fc3dd546d4982bc4ec68f6df93649c28d4da62826c44c720929`. The original reduction in the control summary retains the DEF writer's trailing spaces. Its geometry is identical.

## Router fix

With the same patched executable and original reduced placement, disabling fixed-wire protection gives router 0 / fresh 2. Enabling it gives router 1 / fresh 1. Both reports then name the same M2 clock/data pair and rectangle and have SHA-256 `5e8bb4380af7596482c1dab4a393627c4904931747abcbeee701ea78d4fe565f`. With the one-cell placement change and protection enabled, the router and fresh checks both give zero. Each arm preserves the five clock wire encodings and routes the six data nets. The tested executable has SHA-256 `2500c312c85fddd8dfba11df9c192158a39fd937cc51ea566c6dfe8cb01c2944`. [Build and replay commands](../../../tools/openroad_patches/regress_drt_fixed_clock.sh)

ECO2 checks the finished database in a fresh OpenROAD process before sign-off. The iteration record stores the total marker count and two-net short count separately from the router count. A broken check or a two-net short stops the iteration. To use the router-side fix in a kit with the ot7 image built, enable `OT_ECO2_PRESERVE_FIXED=1`.
