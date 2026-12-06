# kv3_hg_v1p2 clock latency at 833 ps

These are placement estimates with propagated clocks. The four JSON receipts identify each database and the corner libraries. The external output-port minimum is reported separately from the internal hold gate. The source is the epyc9 LEAF-GATE eco4 checkpoint built from r5b-1203 attempt_3. Local results are under /srv/opentallas-scratch2/claude/CODEX2-KVLEAF on epyc9.

| Experiment | TT setup ps | Internal FF hold ps | Output FF hold ps |
|---|---:|---:|---:|
| eco4, before legalization | −73.53 | +5.85 | −29.43 |
| Same database after incremental diamond placement | −122.26 | −13.34 | −29.43 |
| Same legal placement, kit wire calibration | −211.52 | +7.08 | −27.75 |
| Four interior stages removed from the q0 clock | −34.68 | −6.15 | −29.43 |

The matched DPL moved the q0 clock chain about 89–90 µm in Y. TT launch clock arrival at q0/ck[0] rose from 192.431 to 241.690 ps. Capture arrival at so_q[30] rose from 296.758 to 297.080 ps. The q0/so[16] to so_q[30]/D setup slack fell by 48.73 ps. The 31-cell placed ECO had 28 setup paths below −42 ps, all launched by q0. Removing four interior BUFx4 cells changed the worst endpoint to q0/s3[15]. Both edited databases passed OpenROAD check_placement.

The separate hg-sk arm used different groups, cell masters and a fresh clock tree. Its −322.20 ps line is the in-memory TT after repair_design. That job stopped during repair_timing, before it saved a repaired database. Its saved 4_cts.odb and 4_1_cts.odb have the same SHA256 starting 5a9b1fb89474, and its saved database reads −954.21 ps in the LEAF-GATE census. The eco4 seed instead includes the accepted 34,291-cell TT repair. The stock census also omits the kit signal-wire calibration used in repair (placement R ×0.70, C ×1.75). The comparison across arms cannot isolate displacement.

The original 5_1_grt.log recorded signal overflow 392003 and clock overflow 8. No detailed-route result is represented in these receipts.

The quarter macro is 216 × 172.8 µm. Its clock pin rectangle is (108, 86.16)–(108.048, 86.64) µm on M5, at the macro center. Seeding delay cells at that pin places them inside the macro. Its eight buffers therefore had to move outside the footprint.

Adding one BUFx4 to the ft1_o_3 data input cleared the remaining ft1_o_2 → ft1_o_3 internal hold miss. On the resulting legal placement, the direct STA check measured −34.676483 ps TT and +5.849904 ps worst internal FF. The separate FF query from all register clock pins found zero violating internal endpoints. Output-port FF remained −29.43 ps. The calibrated placement estimate on the preceding trim is −139.69 ps TT. These measurements precede routing.

## Calibrated placement candidate

Two legal ECO passes used the kit's calibrated signal wire RC and the same 833 ps constraints. Each inserted BUFx4 delay stages on individual clock pins. Discrete difference constraints used 22.1 ps TT and 16.5 ps FF per stage, based on measured interstage delays at q0. All gates were reread after detailed placement.

| Pass | Added buffers | Targeted pins | Estimated TT worst, ps | Estimated internal FF worst, ps |
|---|---:|---:|---:|---:|
| Trim starting point, calibrated RC | 0 | 0 | −139.69 | +7.08 |
| First discrete plan | 2,626 | 1,207 | −64.16 | −5.57 |
| Correction using the measured first-pass slack | 87 | 86 | −33.84 | +7.96 |

The independent register-start FF query on the final legalized placement found zero internal violators. Output-port FF was −27.75 ps. This candidate precedes global and detailed routing. The two tab-separated plans contain the instance, clock terminal, and number of stages. Each pass used its own plan as /out/plan.tsv and its own Tcl file. The resulting database is durable at epyc9:/srv/opentallas-scratch2/claude/CODEX2-KVLEAF/residual/residual.odb.

The source-matched private GDS pack covers all 17 hard-logic master types (31 parent instances). The landing W1057 uses the source with matching TT and FF Liberty as well as matching LEF. KLayout also found six direct SRAM instances (four 64×128, two 256×128) and twelve nested 128×256 SRAMs in the ECTL quarters. The 18 SRAM interiors remain empty. The inventory describes child streams only and carries no merged-deck verdict or SRAM waiver.

## Global-route measurement

The 27-cell clock ECO was applied to the existing final global-route checkpoint. Its 7 original clock-net guides were replaced and 27 net guides added. The other 482,030 guide sections retained their geometry. All 482,064 net sections have embedded route segments. The full-route reloaded ODB has TT setup −240.72 ps and internal FF hold +2.93 ps; output FF hold is −24.04 ps. This uses the stored routes directly, with no guide-file import. TT setup had 2,842 reported paths below −42 ps at 804 endpoints.

The limiting launch is head1 FTG e_b[8], capturing at hst0_t2_rls_c.q[799]. The data arrival at D is 1,302.83 ps, including 245.14 ps launch-clock arrival. On the data path two successive buffer output increments are 307.77 and 169.02 ps, which include both wire and cell delay. Capture clock arrival is 1,066.00 ps on the next 833 ps edge, and the library setup term is 3.89 ps. The CTS q0 critical pair does not describe this global route.

Matched native router recounts on the control and clock ECO report 3,809,644 and 3,809,726 overflow units at identical resource of 169,858,925. The original signal pass had 392,003 overflow before design repair inserted 87,923 repeaters and feed-through length repair another 3,076. The two final recounts isolate the clock ECO contribution of 82 overflow units. Detailed-routing DRC, extracted timing and a routed export are separate requirements.
