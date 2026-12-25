DRC-TRUTH evidence (2026-12-08). Control block: ot_s81_bfwing__t1 (WING-NM s1, epyc8; router DRC 0, merged deck PASS, PRL tech LEF).
wing/B_standalone.rpt   read_db 5_2_route.odb + drt::check_drc                      -> 25 markers
wing/A.log, A_insession.rpt   fresh detailed_route from 5_1_grt.odb (router: 0 at iteration 8), then drt::check_drc IN THE SAME SESSION -> the same 25 (byte-identical to B)
wing/C.log, C_after.rpt  read_db 5_2_route.odb + detailed_route -droute_end_iter 1 -> iteration 0 "Number of violations = 0", wire length 56233 um / 18232 vias unchanged; check_drc after -> same 25
wing/W_geo.json          every shape within 120 nm of each marker (geo.py);  wing/classify_wing.txt = classify.py verdict: 25/25 artifact
wing/dec.log             NDR / via definitions of the marker nets
geo.py classify.py       the two tools (geo.py here was re-typed after the work dir was swept: same logic, not re-run in this form)
