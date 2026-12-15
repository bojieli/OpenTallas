# Sign-off backlog triage, 2026-12-14
Backlog: 74 counted S81/QC units that were routed+DRC-clean but had never had sign-off/STA run (TT None, FF None). Context: COORD-assigned lane, SIGNOFF-BACKLOG-1214. Batch 1 ran real `tools/die_plan/signoff.py run` sign-off on 5 units via `ot-run` (memory-admission launcher); 0 passed, all 5 showed real hold-ff and/or setup failures with DRC staying 0. Rather than burn compute confirming the same pattern 70 more times, the rest of the backlog was triaged cheaply using each unit's existing stage-1 build artifact `run/reports/asap7/dp_<unit>/base/6_finish.rpt` (produced by the normal flow's own QoR report step, no new STA needed): its `worst slack max` (setup WNS) and `clk period_min` (achieved period) were calibrated against the 5 real sign-off results (matched within ~25ps in 4/5 cases; the 5th, serdes__t3, had no finish.rpt on disk so its real batch-1 result was used directly instead of the proxy).
Bucket rule: setup WNS >= -42ps -> (a) hold-only near-miss; setup WNS < -42ps -> (b) severe period/setup blowout; no usable report/no kit on disk -> (c) unknown, needs real work before classification.

## Summary

- Total: 74
- (a) hold-only near-miss, likely small ECO: 3 (S81 1, QC 2)
- (b) severe period/setup blowout, bigger clock-tree repair: 27 (S81 27, QC 0)
- (c) unknown, needs recovery or a real STA run first: 44 (S81 43, QC 1)

Within bucket (c): 3 units have a live kit on disk but this specific report is missing (cheap to resolve - a different report or a quick targeted check could classify them: ot_s81sl_leaf__t12 odb 83da8c7d6e7f and e8f56012eb84 on epyc9, s81p_ot_s81sl_leaf__t59 odb ac960ddeb9c2 on epyc14). The other 41 have no kit directory on disk at all - the normal scratch-retention cleanup removed them (these are Dec 7-9 dated builds); they need a recovery/re-export decision before anything, cheap or full, can classify or re-sign them.

## Bucket (a): hold-only near-miss - 3 units

| die | host | element | odb-prefix | note |
|---|---|---|---|---|
| QC | epyc14 | slw_sc_v1__cl63e5a7a2 | 1696dd57a12b | proxy setup WNS 31.66ps, achieved period 715.49ps (stage-1 QoR report, not a full sign-off run) |
| QC | epyc14 | slw_sc_v3 | b91de604e8f6 | REAL: TT setup +100.71 FF hold -150.68 (FAIL hold) DRC 0 |
| S81 | epyc7 | ot_s81sl_leaf__t50 | 28c0e445c4c3 | REAL: TT setup +10.09 FF hold -122.56 (FAIL hold) DRC 0 |

## Bucket (b): severe period/setup blowout - 27 units

| die | host | element | odb-prefix | note |
|---|---|---|---|---|
| S81 | intel2 | ot_s81sl_leaf__t1 | 3869239eef50 | proxy setup WNS -417.98ps, achieved period 1129.61ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t10 | 21672f3ffc3a | proxy setup WNS -135.35ps, achieved period 968.35ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t10 | da546765c20d | proxy setup WNS -135.35ps, achieved period 968.35ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc13 | ot_s81sl_leaf__t25__cl431c660f | 0771819160b8 | proxy setup WNS -724.73ps, achieved period 1557.73ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc10 | ot_s81sl_leaf__t26 | 4ff96d652a0e | proxy setup WNS -273.42ps, achieved period 924.84ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc10 | ot_s81sl_leaf__t26 | d71b5deb3b96 | proxy setup WNS -273.42ps, achieved period 924.84ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc10 | ot_s81sl_leaf__t26 | ebb81c9c6efc | proxy setup WNS -273.42ps, achieved period 924.84ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc10 | ot_s81sl_leaf__t28 | 101debc7fb67 | REAL: TT setup -4326.28 FF hold -71.18 (FAIL both) period 5159.28ps DRC 0 |
| S81 | epyc9 | ot_s81sl_leaf__t37 | 2181cf1b5bc1 | proxy setup WNS -777.36ps, achieved period 1610.36ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t37 | c7058f4c5179 | proxy setup WNS -815.74ps, achieved period 1648.74ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc13 | ot_s81sl_leaf__t38 | f282857fff44 | proxy setup WNS -299.34ps, achieved period 1118.51ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc8 | ot_s81sl_leaf__t39 | b51e97e8ba44 | proxy setup WNS -977.18ps, achieved period 985.88ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t41 | 61cad74cb0a7 | proxy setup WNS -525.38ps, achieved period 1358.38ps (stage-1 QoR report, not a full sign-off run) |
| S81 | intel2 | ot_s81sl_leaf__t45 | 883264caf1d6 | proxy setup WNS -492.01ps, achieved period 1202.76ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc10 | ot_s81sl_leaf__t53__clb66fa5cb | 7033f322dce6 | proxy setup WNS -597.21ps, achieved period 1430.21ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t56 | 885365c4e10c | proxy setup WNS -333.59ps, achieved period 1130.65ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t56 | a1afab101cd6 | proxy setup WNS -561.32ps, achieved period 1394.32ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t56 | e65093969344 | proxy setup WNS -561.32ps, achieved period 1394.32ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t57 | 41592b94af43 | proxy setup WNS -397.08ps, achieved period 933.36ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t57 | 8ac5a3cc729f | proxy setup WNS -405.85ps, achieved period 1031.03ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc14 | ot_s81sl_leaf__t58 | 4c7eb3da324b | proxy setup WNS -108.82ps, achieved period 941.82ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc14 | ot_s81sl_leaf__t58 | eb62815e6117 | proxy setup WNS -108.82ps, achieved period 941.82ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc13 | ot_s81sl_leaf__t66 | c625ce53c3a8 | proxy setup WNS -1178.09ps, achieved period 2011.09ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc9 | ot_s81sl_leaf__t73 | 5ea954cdeb75 | proxy setup WNS -929.54ps, achieved period 1762.54ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc8 | ot_s81sl_leaf__t9 | acb58a66f706 | proxy setup WNS -487.86ps, achieved period 1320.86ps (stage-1 QoR report, not a full sign-off run) |
| S81 | epyc8 | serdes__t1__clfe1f0815 | 87de3decb61c | REAL: TT setup -311.79 FF hold -153.39 (FAIL both) period 1144.79ps DRC 0 |
| S81 | intel2 | serdes__t3 | 7ee414ca25bc | REAL: TT setup -1263.65 FF hold -177.62 (FAIL both) period 2096.65ps DRC 0, face_guard FAIL |

## Bucket (c): unknown - 44 units

| die | host | element | odb-prefix | note |
|---|---|---|---|---|
| QC | epyc14 | slw_sc_v1__cl64543eaf__cl5e017c6f | d756502a5b4a | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | ot_s81sl_leaf__t10 | ae64fd1f672c | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | ot_s81sl_leaf__t12 | 83da8c7d6e7f | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | ot_s81sl_leaf__t12 | bbc0133724c7 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | ot_s81sl_leaf__t12 | e8f56012eb84 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t13 | 88fece03e6ae | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t17 | 64ca9989eceb | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc10 | ot_s81sl_leaf__t2 | 14ab45cae1e2 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t23 | 54781a9dff48 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc10 | ot_s81sl_leaf__t24__cl2456157b | c15a18a1bc36 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t24__cl81374cd8 | aa38994b87d5 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t25__cl55642d17 | 1ed7b1db553d | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t25__cl55642d17 | 2f11d08928c8 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | ot_s81sl_leaf__t3 | c72fd9380e18 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc14 | ot_s81sl_leaf__t30 | 167d1e998698 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc14 | ot_s81sl_leaf__t30 | 4550973dd2d7 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc14 | ot_s81sl_leaf__t31 | 909ce04e3a0d | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc13 | ot_s81sl_leaf__t34 | 3de436490ecc | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc8 | ot_s81sl_leaf__t35 | db244bd7f5fb | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t4 | 552db020076f | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | ot_s81sl_leaf__t40__cl86ea32b3 | b82fabb6a335 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | ot_s81sl_leaf__t40__cl86ea32b3__sid5S | 01df04bc7dc5 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t40__clf8bbdae1 | e6e483c24663 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc10 | ot_s81sl_leaf__t42 | 8a54ca49a9ce | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc8 | ot_s81sl_leaf__t51 | 8cbe135a0b20 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc8 | ot_s81sl_leaf__t51 | f1deca607355 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t53__cl958451dd | 221d0a444c2b | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t53__cl958451dd | 87f450a0c32f | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc14 | ot_s81sl_leaf__t53__clb66fa5cb | f43af0da1e02 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc10 | ot_s81sl_leaf__t54__cl501e5681 | 00b8204798ee | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc13 | ot_s81sl_leaf__t54__cl501e5681 | f02aa2762044 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t55 | 09b007ba57eb | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t55 | 4d1c9d6fb93f | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | ot_s81sl_leaf__t68 | a203536e1eda | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc14 | ot_s81sl_leaf__t71 | 4fe7675d95f6 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc14 | s81p_ot_s81sl_leaf__t59 | ac960ddeb9c2 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | serdes__t12 | 1bb207089abd | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc8 | serdes__t13 | d043fb8c0095 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc13 | serdes__t14 | ce9a8eaacceb | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc10 | serdes__t15__cla2127225 | b4c927be3323 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc8 | serdes__t15__cla3d02796 | 374ebeb77310 | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc9 | serdes__t16 | 00dbe49ff45e | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | epyc7 | serdes__t2 | baf0542a19ae | no stage-1 finish.rpt found (proxy unavailable) |
| S81 | intel2 | serdes__t3 | b7828cdfd29d | no stage-1 finish.rpt found (proxy unavailable) |
