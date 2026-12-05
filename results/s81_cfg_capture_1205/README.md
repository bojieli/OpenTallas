# S81 production ROM-half configuration capture, December 5

The active west B5 and east B4 routed macros each implement 30 functional falling-edge configuration captures. Their remaining 18 pins terminate at rising-edge flops with open QN. Both TT/FF abstract edges describe the physical loads correctly. There is no one-cycle skew in the functional configuration word attributable to these 18 pins.

Per half, bits 29 through 41 map in order to ot_fcap_00000_ff through ot_fcap_00012_ff. Bits 43 through 47 map to ot_fcap_00013_ff through ot_fcap_00017_ff. Each is a DFFHQNx1_ASAP7_75t_R. Bits 0 through 28 and bit 42 each reach a loaded DFFLQNx1_ASAP7_75t_R. The TSV for each half lists all 48 data paths, clock buffers back to clk, effective edge and QN loads. Some east paths include hold buffers.

The RTL shadow register is 48 bits wide before optimization. In rtl/v41rom/ot_v41_rom_elem_qx_pq_w10.sv, the 13-bit segment base initializes w_ptr. With PP=1 the ROM address comes from a_ctr, leaving that pointer unused. Bits 47..43 have no decoded field. Bit 42 is the live BF16 flag. This explains why an RTL probe of sh_w can see all 48 bits while the routed design can drop 18 of them. Preserve existing timing checks on all physical capture pins. The separate parent lockup hold problem on functional pins remains under its existing owner.

## Measurement and replay

Use the 6_final.odb under signed-export-1114/DeepSeek_ROM/ot_v41_rom_elem_q_qxpq_w10_gb_{hw,he}. The source records identify s81-romq-b5/hw_x8 and s81-romq-b4/he_tgt. Later IFN0 and nomcap archives are different builds. Inputs and results on epyc9 are in /srv/opentallas-scratch2/claude/CODEX-AD/{hw,he}. SHA-256 hashes:

| Half | Signed ODB | ODB-exported final.v |
| --- | --- | --- |
| hw | 45250970cbb500f0127da86ec8133545988aa7c78fe7da9401cf50c643bfd8cf | f674d106a6ed73dc959218ae22bdaf5e26eb5ebc8006cf77248ede6b95ff4407 |
| he | 8096babd0bb2994f3fb320b62a6c181c08cc048103e9ae0284f0cd4d660f51ce | 804e30831d5b9a09425e2e71aa06068aaace0186b3e0bfb0258e347ec63826e2 |

Use a separate writable job directory per half. Mount it at /w in openroad/orfs:asap7lock-ot6 and run OpenROAD with check.tcl. From that job directory run bash /path/to/sim.sh through ot-run. The simulator uses the actual capture and buffer instances from write_verilog and Yosys-translated TT cell functions. It probes QN hierarchically to observe the open pins without adding consumers to the DUT. The stimulus uses a walking one and walking zero, presenting opposite data at each edge. Each half passed 191/191 settled samples. Substituting falling-edge cells for the 18 rising-edge cells failed 191/191 per half. This tests logical edges at zero delay. It does not measure path slack or replace full-macro equivalence.

Run python3 views.py on the kit macros directory to compare both setup and hold for every traced pin in all four active views. All 192 half/corner/bit checks passed. Canonical view directory is physical/die_plan/s81/cores/views/romq_split_1106. TT / FF SHA-256 prefixes are eb68e90e / e37812e5 west and 3274bc21 / 925bfb49 east. No view or RTL correction is required.

After sim.sh, run controls.py from the same job directory. Single-flop edge substitutions were detected independently for every one of the 18 disputed pins on each half (36/36). Per half each substitution failed 186 of 191 samples except bit 47, which failed 189. Simulations ran on epyc9 in ot-run units 230985 and 230785 (baseline and combined mutant), 297947 and 298153 (individual mutants).

## Physical checks on the archived inputs

| Half | Archived TT setup / FF hold (ps) | Archived router DRC, 5_2_route.json via signoff.json | Fresh drt::check_drc markers on 6_final.odb | Report SHA-256 |
| --- | --- | ---: | ---: | --- |
| hw B5 | +12.00 / +1.00 | 0 | 368 | 45c7b045e0156df9204b4a7eaf4b09329143a55634114909ecd028f4cd39b67a |
| he B4 | +30.13 / +0.02 | 0 | 393 | 78cc1df365080b658684d5c12c80db7b217be5864c5d7776688c36b17818b1ed |

Fresh counts are full-block check-only reports from OpenROAD 26Q3-1510-g6cb3f2b704. See hw/fresh.rpt (unit 403234) and he/fresh.rpt (unit 200916). The largest class was Lef58EolKeepOut with 232 west and 251 east. The first west attempt exited 137 without a report. The admitted rerun completed with a 56 GiB reservation. Timing values come from the signed archive. This investigation ran no new STA, merged-layout DRC, route, or full-macro equivalence.
