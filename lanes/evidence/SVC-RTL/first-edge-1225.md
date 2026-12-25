# First valid word on lanes kd / lepf after the K / S reset release   (SVC-RTL, 12-25)
SIMULATED with the RTL of main 6108770711ba: u_lpr_root (pad 1), u_lpr_S / u_lpr_K (forest 3), u_sl reset chain (pad 1, forest 5, u_lprc_u_xg pad 7),
router ot_s81sl_rstopt_xo with default options, landing S -> K (first 8-bit chunk, which holds the valid bit). 16 router instances, every input valid on
every cycle, also during reset, data random. Bench first-edge-1225_tb.sv 379f26cf2dbd. T = first edge at which a K / S register sees the release.
  E18 HOLD=7  T=65  first valid seen by a register: router output T+18, after the landing T+21, valid words 1072, unknown 0
  E18 HOLD=7  at LP: s_0N word T+27, reset T+10, distance 17 | s_0S word T+23, reset T+5, distance 18
  E18 HOLD=0  T=65  first valid seen by a register: router output T+11, after the landing T+14, valid words 1184, unknown 0
  E18 HOLD=0  at LP: s_0N word T+20, reset T+10, distance 10 | s_0S word T+16, reset T+5, distance 11

HOLD=0 is the red control (the 7 holding registers u_lprc_u_xg removed): the first word comes 7 edges earlier, so the bench sees an early lane.
NOT simulated, added as plan values (T27): lanes kd / lepf and lpc between C and LP (word T+6 / T+2 later, reset T+10 / T+5).
"distance" = first word at LP minus the lpr_K edge at LP, before the LP slice's own relay in front of u_lep; that relay is counted in k-reset-1225.md.
NOT covered: other options of the router (XMID / XOUT add stages, so later), and the RTL state inside the counted lepw binds.
