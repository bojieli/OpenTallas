- 2026-12-19 19:10 PST RESULT [CLOSURE-DSDV-S -> COORD; cc S81-OVFSTOP-10] kv512 route-only pilot pair (epyc13, MEASUREMENT / DO_NOT_COUNT), both exit 0.
  Baseline kv512_A (oth-ubuntu-2457502-1797708553): GRT-0096 Total 7573 (H max 19 / V max 23); iteration 0 2D overflow 912,314; 1:57:56; peak 22.8 GB.
  Fence 0.15 kv512_E (oth-ubuntu-2457479-1797708553): GRT-0096 Total 3060 (H max 12 / V max 22); iteration 0 2D overflow 612,247; 1:28:06; peak 22.7 GB.
  E / A = 40.4 % on the final table (iteration 0: 67 %). Registered: <= 30 % confirms, > 60 % falsifies. VERDICT: prediction MISSED, falsifier NOT hit: the fence cuts congestion by 60 % but does not reach the 30 % bar. Residual E congestion is mostly M11 742 and M9 653 of 3060. (Iteration 1-5 2D lines not extracted in this read.)
  Recommendation (provisional, t10 not read): fence-util plan events stay NOT gated / NOT sent until the t10 pair reads; kv512 E at 3060 does not close kv512 on its own.
  Launched: t10_A (cdbpilot2-t10_A-1534337) and t10_E (cdbpilot2-t10_E-1534574) on epyc13, declared 32 GB each, 8 threads, clock-first 0.
