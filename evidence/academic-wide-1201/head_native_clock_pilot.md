# HEAD native M7 clock input pilot

The HEAD W14a T2 merged checkpoint exposes 14,176 partition clock stand-ins and a separate root. The stock geometry replay found 10,646 missing M7 clock drops, 3,472 physical contacts without logical partition terminal bindings, and 58 provider opens. The five `clk_cN` core-clock taps are among the missing drops, including both at lep0N. The exact W14a tree validates 14,176 of 14,176 M7 partition input mappings against the checkpoint. The raw census is `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/seams/head_clock_drops_including_core.json`, SHA-256 `70afcb27080c0e9b40f7769a673d8b199053648e7bb1a1849fbfbddab80b5a14`.

## Measured structural change

The prep step consumes one stock die clock `tree.json` and its matching GRT checkpoint, resolves each exact partition pin, and binds it to the existing provider leaf net. It removes the synthetic BTerm from the new detailed-route checkpoint and adds a local M7 access guide below the established upper metal guides. The stock router selects access points and vias using the actual tracks and obstructions. The same modified checkpoint needs to feed both tile planning and merge so the final connectivity audit visits real partition ITerms. Existing STA that reads `get_ports t_*` continues to use its original stock shell. Composed STA needs a real partition-pin readout and the native routed parasitics.

In one exact HEAD W14a tile, t29_24, the four selected turnE0a pins went from zero of four connected in T2 to four of four attached to their M7 pads and one connected terminal component per leaf. The stock local router finished with zero DRC in 191 s and about 3.75 GiB peak RSS. The three long pad entries used pairs of `OT_DIECK_NDR_VIA78`. The local `clk` branch reached M7 from lower metal. No constraints, clock cells, upper-layer tree guides or leaf identities changed.

| Native pin | Via78 count | Local RCX capacitance, fF | Sum of local SPEF resistor segments, Ω |
| --- | ---: | ---: | ---: |
| `clk` | 0 | 0.05127 | 14.16209 |
| `clk_t4` | 2 | 0.11825 | 19.19839 |
| `clk_t5` | 2 | 0.12713 | 19.98889 |
| `clk_t6` | 2 | 0.11850 | 20.75689 |

The native trial is one tile of the T2 diagnostic abstract stack on the stock W14a GRT checkpoint, with the matching T3 seam plan. The cut preserves stock intruder clock-pin geometry exactly. It exercises the native access and binding mechanism. Full die reroute with the truthful abstracts, explicit binding, complete combined geometry checks and TT/FF composition remain the acceptance tests. T3 remains independent and its queue was untouched.

## Reproduce the proof

The draft source is commit `ccaa6c91c1a5b2dbc84f92159dd66ed589eda220`, based on DIE-INTEG branch head `b57b99cf56a121ddcc3be16e2346dd4265192b20`. The apply-ready patch is `native-clock-drop.patch`, SHA-256 `640bf88aa524c04c5ff776dcd805f2455c1ae7eb990e8637fde4e4cb881e3383`. Stock tile and region unit tests passed 29 of 29. The draft is available for review and has no deployed runtime effect.

The run at `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/native_tile` contains the scripts, routing log, exact binding map, RCX SPEF and a raw audit. Use OpenROAD image SHA `16470cea1d346bfa245e402108995a4f04a1e54fe7c7bb7441774d7f6a2ece29`. `/stock` held T2 checker sources, `/record` the T3 plan, `/ck` the pinned stock GRT checkpoint and `/study` the private fixture scripts. The native pilot wrote only the private `/out`.

| Object | SHA-256 |
| --- | --- |
| Stock W14a clock tree `epyc2:DRTNDR/v2/grt_record/clk/tree.json` | `72ca4260acfcd209214a1718eea9b84d86eb093f8352b2025e4d86ad0fece1ce` |
| Stock combined GRT checkpoint | `7736aa9ae42f04a8e7f29696dc0eea98f2e82a555c4fc07f18289bf0a1200ea3` |
| `region.odb` | `143e5e7f9583d2329e532683760a1d31f83c1b6bd7639a44cf58cfad8bb4f8c5` |
| `routed.odb` | `3b940245735b440142e1169cdf8d43f4e3204df0b72385cc0ea2fff9282573aa` |
| `native_tile.spef` | `15186f331adb3893921a25f8875e81d09acd693bf8dc0b053692bce27137fb3f` |
