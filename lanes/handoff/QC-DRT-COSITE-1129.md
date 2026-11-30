## 4. QC: station hot spot at x_fe_stm_p1 (C-FT-STATION-COSITE and the slw_sc_v2 "street" holds)

**Census.**
- sle_sc_v1 cl7479a5ec (epyc2, live, r002g): 241760 -> 9874 (iter 5) -> 3343 (iter 14), still falling about 13% per
  iteration, not a plateau yet. 6744 markers at iter 10: all net-net, M2 2066 / M4 1959 / M3 1357; 6.1k of them in
  x 290-315, y 1506-1521.
- slw_sc_v2 (epyc7, R6V4, 11-25): 62636 at iter 10, flat. 32k of 35k markers in x 275-375, y 1500-1525, instances
  `u_ft_x_fe_stm_p1_o_1`. **Same place, same station.** It was booked under C-STREET ("hard-core top edge channel").
- slw_sc_v1 cl4590432d (epyc2): converges to 2 M2 shorts at (280,1521-1530).
- sle_fw_v2 cl6740750e: the "23.7k" hold is stale. On R6V2 its ECO route reached 0 (835 -> 7 -> 0, 11-25).
- sle_fe_v2 (epyc9, R6V4): 30892, hot spot x 300-325, y 600-800, istation spine flops (u_ist_rd_wo, u_ist_x_fw_o,
  u_pd10 pads). A different class (problem 8).
- TYPE-STATUS has no row at all for sle_sc_v1, slw_sc_v1/v2/v3, sle_fe_v2: tracker gap.

**Check of the lane diagnosis.** FABLE-RC-QC / QC-INT-R3b say the cause is two station bit-site groups with
intersecting bounding boxes (x_ctl_su_c_p1 st1 over x_fe_stm_p1 st3) and ask for a static bbox "cosite" check. I ran
that check on the kits' `ft_bit_sites.tcl`:

| kit | pair | overlap | flop fill in overlap | DRT there |
|---|---|---|---|---|
| sle_sc_v1 | x_fe_stm_p1 st2 x x_stm_fe st3 | 533 um2 | 0.60 | no markers |
| sle_sc_v1 | x_ctl_su_c st5 x x_fw_ctl_p2 st1 | 239 um2 | 0.68 | no markers |
| sle_sc_v1 | x_ctl_su_c_p1 st1 x x_fe_stm_p1 st3 | 87 um2 | 0.29 | the hot spot |
| slw_sc_v1 | x_ctl_su_c_p1 st1 x x_fe_stm_p1 st2 | 598 um2 | 0.57 | 2 markers |

The smallest overlap is the one that fails and three bigger ones route. The markers sit in the body of
x_fe_stm_p1 st3 (287-317 x 1507-1526), mostly outside the 10-um overlap strip. So bbox overlap is not the cause and
the check as specified would give 3 false alarms for 1 hit. What separates the failing bank: st3 packs 545 flops at
0.38 fill in an 18.6-um-tall bank (about 8 flops per row, 16 horizontal pin wires per row against about 15 usable
M2+M4+M6 tracks), and the 553-bit x_ctl_su_c_p1 bus turns south-west from its st1 (272-297, 1517-1541) toward
(250,1253) across that bank's west exit. In slw_sc_v1 the bank at the same spot has 0.18 fill and routes.
GRT overflow is 0, so GRT does not see it: it is pin-access and track demand inside one bank.

**Fix.** Floorplan re-seat, one row for the sc family: either move x_fe_stm_p1's last station 30-40 um east
(clear of the su_c_p1 column at x 250-297), or halve its fill (bank 29.5 -> 59 um wide, <= 0.20 fill, the value that
routes in slw_sc_v1). Static check worth having instead of bbox overlap: per bank, (2 x bits / rows) against usable
horizontal tracks per row, plus foreign-bus crossings within one bank width; warn above about 0.25 fill with a crossing.
**Verify cheaply:** private kit to goal route with `detailed_route -droute_end_iter 5`; the hot bin holds about 10k
markers at iteration 5 today, so a pass/fail reads in about 1 h. Also let the live sle_sc_v1 run finish: at the current
slope it may reach a few hundred; if it ends below ~20 the ECO loop can take it.
Types: sle_sc_v1, slw_sc_v1, slw_sc_v2 x3, slw_sc_v3 (6). Effort: half a day for the row and replay. Risk: medium
(latency unchanged if the station count is kept; hop length grows 30-40 um).

## 8. QC sle_fe_v2 spine and slw_su_l1, coll_ucie (notes)

- sle_fe_v2: 30892 at iteration 11 (old R6V4 form), all in x 300-325, y 600-800: the u_ist station spine at x 300.
  QC-R3-STREET measured that the ft re-site does not relieve it (bin 9.58 -> 9.35) and the spine de-stack generator
  output was rejected. No fix exists. Needs its own row: split the spine into two columns 40-50 um apart.
- slw_su_l1 clcc9d0155: 15215, old form (11-25), 8.0k of 8.7k markers in x 475-525, y 225-250 at the lpad_x_su_c /
  lane5 flop bank. QC-R3-SUL1ST's colcheck/colfix covers su_l1; re-measure on r002g before judging.
- coll_ucie: 3 net-net M2 shorts at (722.2-722.6, 1263.7-1268.1), flat for the last 20 iterations. ECO candidate.
  The type is blocked anyway by the absent licensed Gen5 PHY view.

## 9. HBM (parked, brief)
