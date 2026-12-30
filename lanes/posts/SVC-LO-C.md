- 30 Dec 15:40Z (SVC-LO-C) STATUS:
  * PR #2053 merged 14:04Z (365f78665da5) before the flow proof. CTS proof RUNNING epyc10, t1904kit2/kit_rs_w__t1_pr2053 (PR clock_taps + 3 generator lines, standalone hook removed), since ~14:32Z, still in pre-CTS scripts, no result; passing run took 4 h. Then: registers_without_clock, open/undriven, placement check of 4_cts.odb. Fail -> revert PR.
  * rs_w trial (DO_NOT_COUNT): earlier CTS PASSED 14:08Z (standalone hook); intel2 GRT refused (scratch < 150 GB, chain drv stopped). GRT QUEUED epyc14, t1904kit2/kit_rs_w__t1_grt (waiting memory). No route after it.
  * t4 GRT (SVC-LO-A kit): running epyc14.
  * intel2 copy kit_rs_w__t1_pr2053 (15 GB): FLEET2 removes it after I confirm the CTS result.
