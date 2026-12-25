# Lane landings u_lnl0..3 (K region <-> lane regions N0..N3): unequal reset releases   (SVC-RTL, 12-25)
SIMULATED: module ot_s81_mu72_land (W 34 instead of 556 / 558; every 8-bit chunk is the same logic), one common clock, EPOCH_BIAS 0,
one numbered word per cycle, start 30 cycles after the earlier release. Bench kn-distance-1225_tb.sv sha256 f95dab5b11a0, Verilator 5.050.
READ: in the bound LP slice (epyc8 CODEX-1220/t5r/gate/bind/rtl/s81p_dsdv_slice_lepw_mu_LP__t2.sv, bind of 12-21) ck_k = ck_n = clk, rs_k = lpc_i0_q[0]
(= lpr_K over lane lpc), rs_n = the slice's rst_n, KN_EPOCH_BIAS = NK_EPOCH_BIAS = 0. The bind does not correct the distance.

D = release edge of rs_k minus release edge of rs_n. errors = lost, doubled, wrong or reordered words.
  KN D=0  K->N latency 3 words 137 errors 0 | N->K latency 3 words 137 errors 0 | sum 6
  KN D=1  K->N latency 2 words 138 errors 0 | N->K latency 4 words 136 errors 0 | sum 6
  KN D=2  K->N latency 5 words 135 errors 0 | N->K latency 5 words 135 errors 0 | sum 10
  KN D=3  K->N latency 4 words 136 errors 0 | N->K latency 2 words 138 errors 0 | sum 6
  KN D=4  K->N latency 3 words 137 errors 0 | N->K latency 3 words 137 errors 0 | sum 6
  KN D=5  K->N latency 2 words 138 errors 0 | N->K latency 4 words 136 errors 0 | sum 6
  KN D=6  K->N latency 5 words 135 errors 0 | N->K latency 5 words 135 errors 0 | sum 10
  KN D=7  K->N latency 4 words 136 errors 0 | N->K latency 2 words 138 errors 0 | sum 6
  KN D=-1  K->N latency 4 words 136 errors 0 | N->K latency 2 words 138 errors 0 | sum 6
  KN D=-2  K->N latency 5 words 135 errors 0 | N->K latency 5 words 135 errors 0 | sum 10
  KN D=-3  K->N latency 2 words 138 errors 0 | N->K latency 4 words 136 errors 0 | sum 6
  KN D=-4  K->N latency 3 words 137 errors 0 | N->K latency 3 words 137 errors 0 | sum 6
  KN D=-5  K->N latency 4 words 136 errors 0 | N->K latency 2 words 138 errors 0 | sum 6
  KN D=-6  K->N latency 5 words 135 errors 0 | N->K latency 5 words 135 errors 0 | sum 10
  KN D=-7  K->N latency 2 words 138 errors 0 | N->K latency 4 words 136 errors 0 | sum 6

Result: no word is lost, doubled or changed at any distance; only the latency changes. Design value 3 + 3 = 6 edges for the round trip.
D mod 4 = 0, 1, 3: round trip stays 6.  D mod 4 = 2: round trip 10, that is 4 edges more.
Then the credit loop (12 credits, round trip about 14 by the comment in ot_s81_mu72_lnland.sv) has about 18 edges: 12 / 18 = 0.67 beats per
cycle, below the lane cap of 0.764 named there. A rate loss, no functional fault. The simulation assertion LAND_FAULT fires at D mod 8 != 0.

D from the plan T27R. rs_k edge = release of the C slice + 1 (u_lpr_root) + 3 (u_lpr_K) + lane lpc; rs_n edge = release of the LP slice.
Release cycles: epyc8 DIE-S81/hb/wf_t27r.json (made by a44e4f577107b8435); lane lpc: T27 latency table. The 4 and 2 relays named by DIE-S81 are at
u_land.rst_n; u_land is dsdv_mu_land (the ML landing), a different block, so they do not count here. CALCULATED from plan values, not simulated on the die.
  s_0N: 236 + 4 + 10 = 250 against 251: D = -1  round trip unchanged
  s_0S: 173 + 4 +  5 = 182 against 182: D =  0  design value
  s_7S: 164 + 4 +  5 = 173 against 173: D =  0  design value
  s_7N: 173 + 4 +  5 = 182 against 188: D = -6  D mod 4 = 2: round trip 4 edges longer, rate loss on its lanes
Repair without touching a block: one reset relay more or less in front of the LP slice, or lane lpc one cycle longer or shorter.
The values change with every plan: rule for the die check: (rs_k edge - rs_n edge) mod 4 must not be 2.
