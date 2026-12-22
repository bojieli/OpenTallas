# PLAN-GROWTH-3 (12-22 ~04:00Z) status

Units: svc_hi_dsdv_svc_rs__t6_rs (svc_15_rs), dsdv_slice_c3x_C__t1 (s_4S_C, MY), dsdv_slice_lepe_mu_C__t1 (s_7N_C), dsdv_slice_kv512_C__t1 (s_3N_C; S81 dsdv slice, NOT KV). Plan of record 33aebeb712b4. Scratch: epyc13 /srv/opentallas-scratch2/claude/PLAN-GROWTH-3/.

## OVFSTOP-10 events (COORD priority, gated first)
- ops: row refused ("op add not supported"; ops: handles replace only). Used script: rows (row_addops.py wrappers, add-only, refuse an existing key). Dry apply OK for both.
- gate2_t6_cp3_halo_keepout and gate2_lepw_mu_gex_keepout running on epyc13 (row_gate, rt dcdb0ae28da3). No verdict yet.

## Growth pricing (rigid_refloor cut-line specs, die-level rect rows, remap_internal unit, ride_internal for move+grow)
| unit | x-only +50% | straddlers x / y / both |
| c3x s_4S_C | +719.04 -> die 33749.76 | 3 / 12 / 15 |
| lepe_mu s_7N_C | +747.36 | 1 / 17 / 18 |
| kv512 s_3N_C | +721.44 | 5 / 21 / 26 |
| t6_rs svc_15_rs | +328.32 | 1 / 12 / 13 |
- c3x +719.04: 18 lane hops over 405 (up to 1,119 um), 15 unresolved by path_respace, 3 exact_bank_blocked, seal ring IN-KEEPOUT on fE*_p6. Does not gate.
- c3x +60.48 (east gap, 4.2% unit area): 6 hops over (rt_E2_out_1/2 ~460, four unit__seqhost lanes 416.5). path_respace --no-add: 2 fixed at 0 cycles, 2 exact_bank_blocked (unit__seqhost__s_7S_LP, s_7N_LP, base 404.4 um, +12 um per +60.48; any cut > ~3 um breaks them), 2 needs_add. With adds, the 2 needs_add become unresolved. All four need ft_add_station (+1 cycle each, accepted by COORD). Seal ring: seal_rows.py (S81-SVC-PLAN, epyc9, sha ade4159b37a53852...).
- t6_rs +328.32: seal ring blocks + 16+ hops over (689-717 um).
- lepe_mu, kv512: specs only, not priced.
