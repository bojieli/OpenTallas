# West-fed column gather

The east-fed column binding used the west landing bus only after it crossed the entire array to D. The alternate binding takes one 1,591-bit capture in the west strip. A consumes the bus directly and retains two local gather ranks. C consumes it after the feed-through ranks in A and B and retains zero local gather ranks. Both heads preserve the three gather cycles of R5f. C is the last functional consumer. For abutted hard macros, C's unused forwarding outputs connect to the matching D pins at their shared face. D's broadcast outputs have no external consumer.

The west register captures `a_bt={tN[1542:0],eN[31:16]}`, `a_be0=eN[15:0]`, and `a_be1=tN[1558:1543]`. B uses a single 32-bit `a_be`, with `a_be0` in bits 15:0. The original R0 and R1 result ranks, eight odd/even lane connections per head, reset relay wiring and other feed-through ranks are retained. See `compose.py` for the four-column RTL and reference bench. The R5f bound source SHA256 is recorded in `geometry.json`.

## Measurements

* The full-width array simulation checked both 34-bit result payloads and four transit buses over 539 samples after reset release. Both heads were active at all 539 samples. There were zero mismatches. Omitting the west register and swapping the two 16-bit fields each caused 539 result mismatches. The reference instantiates the two flat even-column wrappers, their original odd partners, and connects the raw station outputs to the original even K-tree. The head-eighth macro models in this bench are the repository's behavioral test doubles.
* Per-even tests observed 4,312 active front-bus samples, 539 active results, and zero mismatches per tile. A one-rank shift caused 4,312 front and 539 result mismatches at each tile. A bit permutation caused 268 front mismatches per tile. The odd tile passed 1,999 cycles and its bypass mutant mismatched on 1,979 cycles.
* Layout checks compared the actual database pin boxes against the generators for A, B/D, and C at IO placement. All six physical broadcast faces matched (9,546 pins). A full interface comparison found 4,921 coincident pins at A|B, 2,785 at B|C and 4,921 at C|D. Every coincident site pairs opposite directions of the same signal in the same layer. The extra west-face release/strap pins have no opposite pin. See `seams.json`. See `pins_ea.json`, `pins_o.json`, and `pins_ec.json`.

A separate simulation injected three restart pulses of one, ten, and two cycles. Both score payloads and all four feed-through payloads matched across all 539 checked cycles, including restart. The four head clocks were co-timed.

The array-cut score checks cover payload. The full type must generate its original output epochs at the parent from die reset, including across restart. These checks do not establish tile or parent timing, DRC, GDS export, or full-type equivalence.

## Reproduction

From the CODEX-C worktree, `build.py REPO OUT BOUND KIT` regenerates the three column sources/geometry and stages a *fresh* kit with original face assignments. Use the corresponding REP-KV2 p3r odd kit or KV-EVEN prE even kit as input. Run `bash bench.sh WORK` where WORK/gen is OUT. `python3 compose.py WORK` emits the four-tile RTL and integration bench; run `bash test_array.sh WORK` to execute it. Dispatch these tests and P&R via ot-run. The place and route runs use the unchanged 833 ps clock contract and physical macros. P&R uses the semantically checked RTL in OUT, including the latch cells in both evens. The original source kit timing frames and seam input delays still require verification in the assembled parent.

A separate physical A experiment forks from the completed placement DB whose SHA256 is in `slow_input.json`. It changes both root and virtual clock periods from 833 to 2,400 ps, carries the original IO limits and uncertainty forward, rebuilds CTS, and pads measured fast-corner capture inputs before global routing. The 833 ps A job continues independently. The semantically sensitive binding and its physical ports are identical between these two builds.

The slower A CTS had ORFS worst setup +533.867 ps and hold −283.715 ps before padding. The FF placement-RC repair legalized 19,800 new HB4 buffers. Whole-design, single-corner STA on the padded checkpoint measured TT setup +379.774 ps and FF hold −31.737 ps. All 622 failing FF endpoints were output pins. Internal FF hold was +12.192 ps and input FF hold was +17.785 ps. See `sta_ea_2400_placement.txt` and `pad_counts.txt`. These are post-CTS placement-RC values.
