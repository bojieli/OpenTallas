# H8 compiler control through native service entry roles

The compiler emits private CFG, PARAM and LAUNCH words on the existing entry q port. The FormG2g native decoder, four-window P.V join, H8 SRAM transpose and service job gate consumed those words on both east and west. The compiler used the retained bound inter-entry ages of 20 and 21 edges. The harness supplied local records directly and exercised all 16 heads with synthetic P.V values.

Both halves emitted all 534 expected SOP words, including all 8,192 FP32 operand values. Dropping the first pass-1 record raised a join fault and blocked SOP output on each half. Epyc8 unit `oth-ubuntu-3393567-1796605159` exited zero. The queued redundant Verilator run was cancelled after the event-simulator results arrived. It had not started compilation.

External q LAUNCH at edge 1404 produced the first SOP word at 1407 and the last at 2490. The compiler helper predicted 1406 and 2489 because it omitted the registered private decoder. The patch in the archive updates both generated dates by one edge and preserves all input bookings. Epyc8 unit `oth-ubuntu-3489584-1796605323` replayed the same native binary and passed both corrected dates.

The result covers compiler control decoding, the four-window join, and SOP words through the native service job gate. The complete SOT retirement and the production P.V and Q sources require a composed replay.
