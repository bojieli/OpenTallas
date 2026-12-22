# PLAN-GROWTH-3 state 12-22 ~07:10Z
- OVFSTOP events: t6 halo/keepout plan 40ed6ac91bbf, lepw_mu keepout plan 063cc411f284: READY under rt dcdb0ae28da3 (G0 PASS 0 err, pre 0 new, bind 0 err); handed to S81-OVFSTOP-10 with prep dirs. Re-runs scoped per unit under rt 395038ab57c8 running on epyc14 (gate4_*), lepw_mu starts +10 min.
- kv512 +60.48: NOT-READY (path_respace adds re-sited exact-bit slots onto macros, G0 26 errors on ot_s81sl_kv_leaf__t2); ft_add_station queued with S81-SVC-PLAN. kv512 +302.4: 3 lanes over (up to 663); +967.68: 10 lanes over (to 1328), not gateable.
- lepe_mu/t6_rs +60.48 edge cut at x=22680: 34 lanes over, 11 exact_bank_blocked, 4 needs_add. Now pricing interior cuts x=22300 and x=23400 (epyc14).
- c3x +60.48: 6 lanes over, 2 exact_bank_blocked, 2 needs_add; not sealed/gated yet.
