# Routed native HEAD clock path

The HEAD W14a R21 benchmark uses native source checkpoint `8b92df9882112828b3db12113fd12e4d2e3d6d27abd0417da5032fef5cc2c111` and adopted plan `24ed59fea755d023de44bec76a3a61a2af34f73bb058298da4c9d63d9ffe5a56`. The exact merged subset is `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/head_r21_native/review/ctl_ancestry_1203/merged.odb` SHA-256 `5c6390b2d836b259e2fad42d2db0dee405f40b2de26cfcd50a5f6b840192a02f`. The subset uses 19 routed tiles and 77 seam wires. Stock merge checked 990 nets and found zero seam spacing violations. Its one open net, ck_n3616, is outside the measured clock ancestry. An independent OpenDB component audit proved all 87 clock nets on the unique root-to-ctl/clk path physically connected, with the real partition clk ITerm bound to ck_n5760 and its synthetic BTerm absent.

The 19 tile reports contain 15 router markers. Four M3 spacing markers name ancestry wires ck_n5669, ck_n5754 and ck_n5758 in t15_25. The benchmark demonstrates routed connectivity and extraction on that path. The four path-associated spacing markers remain as a physical closure condition.

OpenRCX extracted the same merged checkpoint using the stock ASAP7 nominal wire model. TT and FF use their respective ASAP7 standard-cell libraries and the exact signed hd_ctl Liberty export from `hd_ctl__6d2e187f0d__999b5f5f513d`. That export's routed 6_final.odb SHA `aa1b81d40e84d0eb51b1b4d882914c4c894de5e526db0c0fef1e2fa7d749f24a` matches R21's actual block-metal map. The source constraint is the R21 833 ps virtual reference with BUFx24 driving root and zero input delay. The endpoint is an internal clock input, so the benchmark measures insertion and slew and provides no data-path setup/hold slack.

| Corner | Edge | Early (ps) | Late (ps) | Max slew (ps) |
| --- | --- | ---: | ---: | ---: |
| TT | Rise | 2965.962 | 3523.684 | 7.882 |
| TT | Fall | 2960.032 | 3517.449 | 7.059 |
| FF | Rise | 2641.457 | 3142.030 | 6.639 |
| FF | Fall | 2633.544 | 3132.126 | 5.661 |

Use `ctl_{tt,ff}_path_arrivals.tsv` and `clock_native_path_arrivals.tcl` in the subset scope. The earlier pin-wide OpenSTA arrival query returned 0 for the minimum even though a direct path report returned a finite insertion. The corrected automation queries the explicit source-to-ITerm path end in each rise/fall and min/max mode. Direct STA report cross-check gives TT min/max 2960.03/3523.68 ps and FF 2633.54/3142.03 ps. Extracted SPEF SHA-256 `a6b7c3234dac3d4995b90dc935e7169a1f31135f75965c334c2596cabfcad749`.

The newest W14a R23 parent provider uses 26 supported type metal maps and lacks hd_lep0N's map, with 1,484 provisional ports withheld. Its separately measured stock TT GRT reported 49,925 nets and zero aggregate overflow. The R23 GRT checkpoint SHA is `931c9699af7711566c360965080fddec22940535478c49dee84412b928b41736`. Its hd_ctl block source SHA is `f0936b698c2ca3044f9cfd33f46e5f51e0ed48e4931d132aa104cb0775dce198`. The R21 timings apply to the R21 routed subset.

S81 FormG2f `485bc8164…` completed signal abutment with 1,089,482 of 1,089,483 touching pairs joined. The only distinct pair was s_0S_x01.fclk_in_ft2_i against u_cland_rl3_s_0S_x01.fault_o. The current adopted FormG2g `33aebeb7…` targeted stock pin emitter measures 99 nm horizontal separation at that same pair, with a changed relay placement. The current full signal-only abutment check is independent of the former run. See `epyc8:/srv/opentallas-scratch2/claude/DIE-INTEG-1203/S81CLK/33aebe_signal`.
