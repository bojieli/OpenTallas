# COUNT-AUDIT credit_repair plan: first real run on the four credited repaired databases (12-18 ~17:0x, read-only, rt main with #329; coord = live hub tree)

credit_repair plan: 4 unit(s): 4 current, 0 stop, 0 to sweep, 0 to enqueue, 0 swap row(s) ready, 0 row(s) exist
(read-only; each write is its own guarded step on COORD's 'write now': enqueue by the lane, swap_allowed.py add --write per row)
QC sle_cland_w457_e_s9  db dbc8f86a87b7 record c2ee9e194962
  CURRENT: already the counted database; nothing to do
QC sle_cland_w517_n_s10_2  db fc082a9674e9 record 0bd2451dac44
  CURRENT: already the counted database; nothing to do
QC sle_cland_w2104_s_s34  db 346edbc718db record b9d114112a5d
  CURRENT: already the counted database; nothing to do
QC qfd_dv_s5_ctl_repair4_leaf  db 4a7cfd4f3e83 record 9fe3e4f8eb20
  CURRENT: already the counted database; nothing to do

Reading: all four are already the counted databases (CURRENT), so the plan has nothing to enqueue, sweep or write: this run is the end-state check of the credit path. The sweep rows behind them (results.tsv 13:21-13:26, real 0 on each) are the evidence the plan would have cited. A CURRENT unit does not print its sweep row today; a later PR can add it.

CORRECTION to COUNT-AUDIT-K3-RECEIPT-CONFLICT-1218 (SIGN-QC-HEAD-R2 c079ab8fe7e9): I wrote that drc_truth sets the clock-net markers aside as class A/B. EXTRACTED by SIGN-QC-HEAD-R2: 0 of the 50 route_bind check-only markers (w457 13, w517 12, ctl_repair4_leaf 25, w2104 0; all M1/M2 Metal Spacing clock net vs VDD/VSS or clock buffer) match any marker in drc_truth keep-all dump of the same databases (no M1 marker at all on w457 / w517): drc_truth never SEES them, it did not classify and set them aside. The classes A-E are geometric judgements of standalone check_drc markers; the router check-only run is a different measurement. So the two tools do not contradict: they measure different things; the count rule (drc_truth.py:293-307) needs router DRC 0 bound by sha AND 0 real candidates, and the router half comes from a hand receipt with an empty report.
