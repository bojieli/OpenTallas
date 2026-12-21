# COUNT-AUDIT: counted HEAD units vs ports_HEAD (12-21, die_fit_row.fit_verdict, no ledger write)
Dumps: SIGN-QC-HEAD-R2/R92-HEAD-pindumps-1221 (SHA256SUMS 8/8 OK; sha field = tally counted db, error None for all); hd_turn_a from R92-hd_turn_a-b3cef4d1c5c0.
| unit | counted db | dump pins | plan pins | verdict | missing | taps | moved | soft | dump pins not in plan |
| hd_ctl | 2504eecda99a | 4533 | 4533 | FITS | 0 | 0 | 0 | 0 | 0 |
| hd_mesh_e | 19b42862ae4e | 291 | 291 | FITS | 0 | 0 | 0 | 0 | 0 |
| hd_spn_eshim_rx | cce5171cc52d | 1158 | 1158 | FITS | 0 | 0 | 0 | 0 | 0 |
| hd_spn_wshim_rx | 2876fb6bb389 | 1170 | 1170 | FITS | 0 | 0 | 0 | 0 | 0 |
| hd_st_m | 3a540500bed0 | 307 | 307 | FITS | 0 | 0 | 0 | 0 | 0 |
| hd_turn_b | 5aa3c8cabf9c | 1158 | 1158 | FITS | 0 | 0 | 0 | 0 | 0 |
| hd_turn_a | 1e604561ba5b | 1162 | 1162 | FITS | 0 | 0 | 0 | 0 | 0 |
| hd_serdes | 7853e16df296 | 2223 | 1132 | FITS | 0 | 0 | 0 | 0 | 1091 (pma_rx 544, pma_tx 544, pma_lock/rck/tck: plan ports list does not cover the SerDes lane pins; those are UNCHECKED) |
| hd_tile (not signed) | a406e9d44d81 | 1266 | 1234 | STRAP-OR-TAP-POSITION | 0 | 0 | 0 | 47 | 32 (clk_t43.. : clock taps in the db not in the plan list) |
ot_s81hd_lep_pair: PIN-MOVED (rst_n, clk ~246 um) already filed (DIE-LEP-PAIR-1221). No unit is PORT-MISSING; no new count-integrity finding. Caveats: hd_serdes FITS is partial (1091 pins unchecked); hd_tile is a tap-position finding on an unsigned unit.
