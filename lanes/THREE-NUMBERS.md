# Three numbers per die (COUNT, 2026-12-27 18:33:16 PST; tools/autopilot/three_numbers.py, PR #1900)

0
- routed, router clean: 759 (S81 414, HEAD 29, QC 191, KV 125) of 824; errors 54; unknown 11
- timing pass: 389 (S81 115, HEAD 28, QC 164, KV 82)
- DRC clean: 9 (S81 4, HEAD 0, QC 0, KV 5); errors 342 (HEAD 8); not checked 473

Timing pass = 250 signed + 132 restored (signature removed for M1/V1 DRC only) + 7 verified unsigned (lanes/TIMING-PASS.tsv; one is the rebuilt qfd_qc_su_lane_w_l4 e16861e91f62, not yet booked as the counted database, DRC not checked). DRC covers own wiring; a parent with a hard core is clean only if the core is. V1.M1.EN.1 is not counted.

Timing passes, held for another defect: 12 (not in the 388; COORD decision 27 Dec).
- supply voltage drop (7): HEAD hd_host_e, hd_lep0N_w; QC cbf_q01, cbf_q11, cbf_q00__cl1b5a6458, cbn_q00__cld7bf7197, cbx_q10__cl89936551_h
- die plan or pin fit (5): KV kv3_io_cor_v1; QC slw_stm_v1__cle34a73c3; S81 slice_station__t27, t36, t43
