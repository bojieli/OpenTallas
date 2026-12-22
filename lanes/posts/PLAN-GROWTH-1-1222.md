# PLAN-GROWTH-1 state 2026-12-22 (lane PLAN-GROWTH-1, units c1x t4, c1x t10, iq_C t1)
- 07:55 PST STATE (MEASURED): rt 395038ab57c8 for every gate; real gate --types all; no plan is READY and nothing has been handed to S81-C1X-DEAD.
- t10 (+725.76 x-only, edge cut, die 33756.48 x 25980.48): respace 0 lanes over. First gate (epyc9, t10gn, --types auto) NOT-READY: "normalize could not legalise landremap slice_station__t45" + "repriced lane transport requires explicit --types all". Re-gate with --types all running on epyc13 (gate_t10gn, plan sha d841d8948dd2f8f8 = seal_rows + seal_phy v2 + ft_nudge).
- t3 interior cut +302.4 (t3i): 0 lanes over; seal_phy v2 + nudge + gate --types all running on epyc10. t3 edge cut +302.4 (t3b): 14 lanes over (10 needs_add): dropped.
- t4 interior cut +751.68 (t4i, die 33782.4 x 25980.48): 0 lanes over; pipeline + gate running on epyc14. t4 edge cut (t4g): 20 needs_add: dropped.
- iq_t1 interior +725.76 (iq1i): first apply died (rt 774870d96e69 gone from epyc9); re-applying under 395038ab57c8 on epyc9.
- t5/t8/t9 edge cuts +86.4: 3 exact_bank_blocked each (t5, t9); interior cuts not priced (s_4 / s_6 columns excluded by S81-SVC-PLAN).
- Known gaps: seal_phy v2 review pending (PR #633); gate READY is evidence only until COORD accepts v2.
- Next post in ~40 min. Files: <host>:/srv/opentallas-scratch2/claude/PLAN-GROWTH/ (gate_<tag>/, pipe_<tag>.done, final_<tag>.sha).
