# HEAD W14a truthful-abstract native parent route

Candidate plan `24ed59fea755d023de44bec76a3a61a2af34f73bb058298da4c9d63d9ffe5a56` is the adopted W14a. The truthful r21 inherited kit has verified block-metal coverage for the 24 mapped types, three unmapped types, and 1,484 provisional START terminals. This candidate exercises the physically truthful clock bay and partition clock input composition. The r22/r22b advisory kits use a private fix for their conflicting START drivers. The r20b routed parent checkpoint is absent.

| Exact candidate input or output | SHA-256 |
| --- | --- |
| Truthful r21 clock tree | `1c81f79812277e48ef1f45ed4a3f7d20dd7aab334cd2affecd40de92a677f5ca` |
| Truthful r21 stand-in GRT checkpoint | `d841928952d803de72ea4a086c962aed5006100823e06638662cf22d3651e28b` |
| Native routed-candidate checkpoint | `8b92df9882112828b3db12113fd12e4d2e3d6d27abd0417da5032fef5cc2c111` |
| Native binding ledger | `354d9c3f282e6d343ee60ca71c44c374f0340fa3f7ef63881a137a57b7e04c61` |

The r21 prep completed 14,176 native input bindings on epyc9. The source checkpoint and tree came from `epyc2:/srv/opentallas-scratch2/claude/DIE-INTEG-1201/CLKBAY/headbay/r21`. The admitted working directory is `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/head_r21_native`. It contains the code, pinned inputs, exact outputs, fleet logs and independent tile queue. The open T3 diagnostic uses a separate source checkpoint. The r21 default 5.4 µm grid offset crossed one clock cell and was stopped before any tile cut. The stock legalizer found no clock-cell intersections at the selected 2.7 µm offset. The full native candidate planner running on epyc9 confirmed zero intersections in X and Y.

The guarded canary continuation is `academic-head-r21-native-canary-1201.service`. It routes t29_24 once in the exact candidate queue and uses the same native checkpoint for the incremental stock merge. Its files also serve the whole-candidate route. Full tile route, merged signoff and die-root arrivals remain pending. The planned arrival reader requires the exact merged ODB, SPEF, chosen endpoint Liberty load models, stock root SDC, and the physical terminal map.

## Measured arrivals from the earlier physical pilot

The routed turnE0a clock pads in the T2 diagnostic r21-independent pilot were measured with the exact extracted native tile SPEF and the stock 3 fF receiver load. Both transitions were observed with TT and FF standard-cell Liberty. This is a tile-entry-to-pad interval, with the relevant tile entries independently driven at zero under the stock BUFx24 input-drive convention. The table reports the minimum and maximum over both measured transitions and modeled early/late conditions. Die-root latency, cross-seam setup and hold, and exact receiver Liberty loading are separate acceptance gates.

| Native M7 pin | TT interval, ps | FF interval, ps |
| --- | ---: | ---: |
| `clk` | 30.59–38.98 | 27.90–36.65 |
| `clk_t4` | 161.65–306.48 | 143.06–267.30 |
| `clk_t5` | 160.93–305.55 | 142.32–266.39 |
| `clk_t6` | 170.55–316.67 | 153.09–278.95 |

The direct native arrival tool was exercised on a routed ITerm and reported both early and late edges plus slew. The raw proofs are `pilot_native_arrivals_TT.log` (`1407098550391b3c2e43251747ad2952e8541cae576bbecff7a4e168d18281d2`), `pilot_native_arrivals_FF.log` (`18919614f8713865b9146801f663133eba972de57ff4c6158de20978819ba6b6`), and `native_sta_smoke_out.tsv` (`56bd427b6feb13775bc18bd971f779651805565e61d4da911ce10e61b1d3cf67`) under `epyc9:/srv/opentallas-scratch2/claude/academic-wide-1201/native_tile`.

The native binding, arrival reader, and targeted tests are on the project review branch `codex/die-integ-native-clock-drop-1201`. The targeted bind, region, and tile tests passed 32 of 32.
