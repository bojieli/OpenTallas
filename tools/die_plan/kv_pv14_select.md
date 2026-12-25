# PV14 selection experiment

The v4ne timing report for bit 205 shows the t40 select driving east to an AND at x 1,361 µm and then west to an AO21 at x 585 µm. The capture register sits at x 466 µm. Its TT setup budget is 434 ps, and data takes 1,231 ps. At FF the budget is 505 ps and data takes 1,059 ps. Measured setup slacks are −796 ps and −554 ps. The registered input on the other leg starts at x 1,675 µm. Moving only the AND west would leave that input a long path.

Tracing the 256 payload bits of u_pv_u_T1Q0_24_r0 in the 9f3704d6f0c6 routed DEF found 207 captures on t36. Their median Manhattan distance from the common select is 489 µm. Their median select path through gate and buffer origins is 1,423 µm. Their median registered input to capture distance is 1,308 µm. The remaining 49 captures use t37, t42 and t44. The TT endpoint report subsequently confirmed setup failures on all 256 payload bits. The median setup slack on t36 was −596.66 ps.

Bit 256 is the valid bit. Its t24 endpoint has −301.94 ps TT setup slack. Neither this endpoint nor the 256 payload endpoints appeared in the emitted FF hold violation list. The select comes from t40 and reaches the NAND and OA21 pair at x 545 µm before the result travels to x 260 µm. The other input register at x 1,378 µm puts the same pressure on this single bit as on the payload. The candidate therefore carries both valid alternatives through the same retiming as the data.

## Candidate and cost

The original registered landing selects a 258-bit word and then sends it through two alternating-polarity delay stages. At edge n the D2 payload equals the choice of y or a from edge n−2 under the select sampled at n−3. The candidate sends both payload and valid alternatives through D2 before selection. The select also traverses D2, then each of eight 32-bit groups and the single valid lane samples its own copy. Each payload or valid bit retains exactly the same equation at edge n.

Bit 257 follows the existing landing and D2. The original landing still drives all independent branches, including the D21 and D22 paths to both downstream selectors. The shared macro, other half of its output, surrounding station and external ports are unchanged. This is a fully pipelined transport with one word per clock, no added cycles, no additional boundary bits, and no changes to arithmetic, memory or the token schedule. The first four rising edges fill the unreset pipeline, including the early select.

For the isolated live cone with D2 and the original bit 257 exposed, Yosys synthesis with flattening and no ABC reported 775 to 1,299 positive-edge flip-flops and 257 mux bits in both variants. The extra 524 registers (three above the payload-only experiment) pay for carrying both operands and distributing the select. The two stages before selection provide three physical hops on the long input, roughly 436 µm per hop at the measured median if evenly placed. This target needs a placement test. Synthesizing with different retention rules may change the counts.

## Reproduce

Use a generated v4ne bound file after the alternating-polarity pass with its companion qkd_pv_rtrunk.sv. Keep the checkout's RTL source available. Use the ordinary non-mutant build.

```sh
python3 tools/die_plan/kv_pv14_select.py "$kit/rtl/kv3_pv_v4ne_part_bound.sv" "$scratch/candidate.sv"
python3 -m pytest -q tools/die_plan/test_kv_pv14_select.py tools/die_plan/test_kit_dly_ap.py
```

The experiment creates a new file and prints source and candidate digests. It does not register a plan variant or modify any kit. The first measured bound input had SHA256 95a96f7975a745c37f5818ce146878e78b74c9e5a0e222bc9e26fb2b4f9f0d0b.

The SAT check compares every bit of both the original landing and D2 after four arbitrary input samples. Every storage element in the two feed-forward cones has been overwritten by then. Since the starting state and input window are unconstrained, the same argument applies to every later edge. A streaming simulation additionally checks 1,025 consecutive outputs and rejects four deliberate errors in the select phase, bit 257, validity and payload polarity. The companion test checks all 258 bits through the original D21 and D22 branches using 7+7+7 and 8+7+7 stages with the two transparent-low latches per branch. It compares 1,005 consecutive filled outputs against the original landing history.

Physical use still needs seat regeneration for the new groups, clock assignment, full integration equivalence, mapped area and routing checks, extraction, timing at both corners, and DRC. No closure credit is implied.
