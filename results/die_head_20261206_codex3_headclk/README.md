# HEAD East split clock trial

The partition period is 833 ps. The East R baseline uses the predecessor's physical hold-repaired ODB and measured split-die source-latency rows. Those rows came from global-route RC. The corresponding partition numbers were also from placement RC. The East H input is the hl10 private kit.

The clock candidate pads early R taps using the existing die clock builder. The pad count is a sizing estimate. The source is the predecessor's split tree and site-checked tap receipt. The route script measures fresh TT and FF tap arrivals from the same detailed-routed die clock geometry. The binding script compares each local BPin center against the measured tree's named die site before writing either corner's SDC. It preserves the original virtual clocks and their IO constraints.

The full evidence, kit inputs, and artifacts live under /srv/opentallas-scratch2/claude/CODEX3-HEADCLK. The R baseline is on epyc8, and the H build and clock candidate are on epyc13. This branch records the trial scripts. The private die plan and routed databases stay on the compute hosts.

The reset ECO moves the R origin-reset D input to the local u_rrl_125 raw relay. In the CTS seed, the old source is 747.630 um away by Manhattan distance. The local relay is 13.932 um away and shares the capture flop's clk_t27 leaf. Both generated RTL cones deliver rst_root_n after six rising-edge stages. The ECO preserves the release cycle and removes the seven private buffers on the old branch. Routed timing and full equivalence remain pending.

The first combo detailed-route attempt stopped at pin access. Its global-route ODB and guides are retained. The access retry loads that ODB, keeps the clock connectivity and macro geometry, and installs the native M1–M3 tracks from the generated clock kit. Its extraction measures the clock fixture with the data nets removed. A separate physical partition route and merged DRC are still required for each block.

The original R global route with clock-first reservations stopped at 130651 overflow. The reset ECO route uses simultaneous clock and data global routing, with M2/M3 adjustment 0.40 and M4–M8 adjustment 0.15. The same timing constraints and real tap sites feed this recovery.

The full clock fixture exited 137 in track assignment under the 64 GB admitted allocation. The regional recovery retains the complete paths from the same original die root to all 311 R/H/West taps and keeps the first side-branch loads. It reads the output driver from each tap's actual ODB net. Some tree records identify the node before the final polarity inverter. The original site receipt is still independently checked when the measured rows are bound. The cutter comes from CODEX2-HEADDIE/access/region_drt.py, copied into the durable regional3 run directory.
