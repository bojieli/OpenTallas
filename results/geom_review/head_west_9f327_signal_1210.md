# HEAD west exact signal geometry, December 10, 2026

I opened the native density and macro-pin/PG overlay at E9 `HEAD-FIX/hd_lep0N_w_r2-s2r1-final-review-1210/native` for exact routed `9f327500ae2c`. The two pair blocks and ten SRAM banks retain their normal channels. The stress bands are west of the two pair blocks and in the exposed center strip around the SRAM array. The native overlay independently measured zero pin/PG intersections on the exact source.

E14 reproduced the inherited native check precisely on the same 6_final.odb. All 588 raw markers and the class histogram agree. Twelve of the fifteen conservative survivors are two-net signal EOL transitions: five on the two west CLAND strips, four around the central bank passages, one north CLAND site, one east data output site, and one M2 data transition at the lower center. The closest M6 transitions are 59 nm east of the rg1 bank 3 outline and 203 nm east of rg2 bank 0. The other three candidates are the M2 reset-input corner and the same-net M2 clock EOLs on t40 and t62.

Pass conditional for one isolated, clock-protected signal-reroute test against exactly the twelve measured signal markers. The original route, the three separate clock and reset candidates, and the corrected current 378-seat bay map remain separately traceable. Read back that bay map after any verified successor.
