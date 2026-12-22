- 2026-12-22 PLAN-GROWTH-4 STATUS (EXTRACTED from ROW-READY.json files; nothing READY, nothing handed over; no ledger writes).
  GATES with seal_phy_rows v2 (91c746f5, --allow-straddle phy_hbm), row_gate --types all, 13-layer rt:
  | plan | cut x | host / unit | rt in ROW-READY | verdict |
  | rs__t4 probe v2 0754ebda | 16632.0 | epyc9 gatex_t4prv2_x605_all | 3fb41211f8fd (rt/current pinned; --rt 395038ab57c8 passed) | NOT-READY 3253 s: landremap kv_leaf__t2 only (16 relays, 370.7 um > tol 300, tol raises are ignored at the gate); G0 48 errors, 5 blocking = geometry kv_leaf__t2 station cells vs macros (ft2 1105, ft3 598, ft7 71; u_kvq banks). No die_io, pg_domain, clock_landings or landing_band_core blocking. |
  | rs__t4 interior v2 da4bea28 | 17781.12 | epyc7 oth-ubuntu-3753527-1797924741 | 3fb41211f8fd | NOT-READY at normalize, 239 s: ResetError, epyc7 formG source tree incomplete (hard-core pin table unresolved). Invalid result; epyc7 is not a gate host. |
  | rs__t4 interior v2 da4bea28 | 17781.12 | epyc14 oth-ubuntu-2418118-1797928668 | n/a yet | RUNNING (G0) |
  Void (seal_phy_rows v1 without core_band_bumps shift): 4644693474f3, 8293c70b, ae705bed (tol600), and v1 plans ff1ece15/cee61ff5/423d17d0 from S81-SVC-PLAN.
  Die sizes: +604.8 plans 33635.52 x 25980.48; second step (+1209.6) 34240.32 x 25980.48; ARM X x-only 35320.32. Owner allows ~37.9-40.2 mm.
  Open: kv_leaf__t2 reset re-solve + ft_nudge on its ft2/ft3/ft7 (S81-SVC-PLAN), then regate; reset identity and CLOSURE-SVC-LO hand-over only after READY. Other units (rs__t1..t3, t5..t7, rs_w__t1) have interior-cut plans with 0 lanes over (UPDATE 3 of PLAN-GROWTH-4-1221.md) but need seal_phy_rows v2 regeneration and the same kv_leaf__t2/landremap fix before gating.
