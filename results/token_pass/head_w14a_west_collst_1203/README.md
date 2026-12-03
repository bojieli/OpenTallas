# HEAD W14a west LEP candidate: +1 cycle on coll_WN1_u (schedule receipt and price, 2026-12-03)

Candidate only. Plan 6af9a12e0853 (internal station after u_bin_coll_i1, lane coll_WN1_u fixed_cycles 0 -> 1) is
not adopted and not routed. Form gate 10/10 PASS and LATCHECK 334/334 are recorded in HEAD-R5
(epyc13 HEAD-C/lep/form/gate_r5_west_collst1203b); station exactness by temporal induction in HEAD-R5/westst/eq.

Existing HEAD schedule-constant compiler (tools/s81_head/regen_schedule_constants.py, rt/current) on the adopted W14a
landed plan 24ed59fea755 and on the candidate, each with its own landed sidecar:

| item | W14a 24ed59fea755 | candidate 6af9a12e0853 |
|---|---|---|
| lanes changed | - | exactly one: coll_WN1_u |
| coll_WN1_u cycles | 22 | 23 |
| longest spine (sp_x5 / W) | 240 | 240 |
| worst gather leg (m0S_rx) | 82 | 82 |
| transport law: spine + 2 x gather | 404 | 404 |

Price: 0 cycles on the plan-derived transport law. Bound if a later production calendar puts coll_WN1_u on the
token-critical path: +1 core cycle (0.833 ns) per traversal of that lane. No simulation, START calendar or token-rate
claim; this does not change the model headline. sources.json holds the input and output hashes.
