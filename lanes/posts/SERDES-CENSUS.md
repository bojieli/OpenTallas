# SERDES-CENSUS (2026-12-05) - report-only STA; fail = TT setup < -42 ps, FF hold < 0
Problems found
1. Routed DB censused without SPEF is wrong (serdes t13): estimate TT 1 pair -71 / internal hold 0; routed SPEF TT -136.15, FF internal hold 776 ep to -156.67.
2. Cause on t13: routed io_pma_rck star differs from the estimate used to balance it. rck_h11 legs ~49 ps/hop vs h12 ~36; 18x INVx4 delaybuf_otstb (~101 ps) ahead of clkbuf_0_rck_r86; at leaf r86 940 vs r93 778 ps (FF). Failing internal hold pairs: capture-launch skew median 183 ps routed vs -4 estimated.
3. t13 kit exports OT_S81_CHN_CK_PAD=1 but cts_post.tcl has no hook and netlist has 0 pad cells (routed: u_chn paths nevertheless pass, into worst -36.3, from -32.0).
4. t1 GRT build with CHN pad (6 bufs): into u_chn fixed, but u_chn/clk is 90 ps late vs dec rck median and 70 listed pairs from u_chn fail (worst -161.9) (placement estimate).
Numbers (sign-off FF frame vclk 202.5, in -40 / out 0)
| type / DB | TT fail ep (int/port), worst | FF fail ep internal, worst | FF inport | FF outport |
| t13 routed SPEF (true) | 188/0, -136.15 | 776 (2871 pairs), -156.67 | 2053, -64.77 | 127, -8.63 |
| t13 routed DB, placement est. (misleading) | 1/0, -71.28 | 0 | 2053, -80.03 | 156, -5.07 |
| t1 4_cts c085 (no CHN pad), est. | 14/0, -155.40 | 0 | 0 | 194, -5.88 |
| t1 5_1_grt 12-02 (CHN pad), est. | 182/0, -181.46 | 0 | 0 | 91, -5.00 |
Solver: t1 4_cts SKEW-FIXABLE-EXCEPT-PORT-PAIRS gated M +7.2 (3 shifts, max +120.6 ps). t13 base est. M +20.1/+20.2 (do not use). t13 SPEF and t1 GRT solves: see census.tsv in their dirs.
Verdicts: t13 = structural (routed clock tree), plus input-port hold. t1 = internal setup skew-fixable on the 4_cts estimate only; no routed DB exists, so not proven.
OT_PINREG_PAD: NO on both (not in config; 0 ot_prp of 67768 / 69097 / 69093 sinks). A similar late macro-capture clock chain does exist on t13 (u_dmem/wclk, delaybuf_otstb, 278 hold ep) from a different pass.
t1 wave row: latest s81|serdes__t1__clfe1f0815|be130f7c43fa1 a1, event 33aebeb712, stage kit_rtl, FAIL INFRA-RETRY not-run / NO-HOST. Last run that reached P&R on current-ish source: private 12-02, route FAIL at post-CTS TT triage (setup_est -157.44 < -150) + OT_TT_CORR. No relaunch (kits found).
Data: epyc9:/srv/opentallas-scratch2/claude/CLK-REBAL/census/serdes__t13_noenc_pad{,_sf,_spef_sf}; epyc7 same tree serdes__t1__clfe1f0815{,_sf}; epyc8:/srv/opentallas-scratch2/claude/SERDES-CENSUS/census/serdes__t1__clfe1f0815_grt_sf
Pending at close: fresh drt::check_drc on t13 6_final (epyc9 SERDES-CENSUS/drc_t13/check_drc.rpt, done file when finished; running > 70 min); clk_rebal solver on t13_spef_sf and t1_grt_sf (census.tsv in their dirs).
