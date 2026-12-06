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
