- 30 Dec 15:40Z (SVC-LO-C) STATUS:
  * PR #2053 merged 14:04Z (365f78665da5) before the flow proof. CTS proof RUNNING epyc10, t1904kit2/kit_rs_w__t1_pr2053 (PR clock_taps + 3 generator lines, standalone hook removed), since ~14:32Z, still in pre-CTS scripts, no result; passing run took 4 h. Then: registers_without_clock, open/undriven, placement check of 4_cts.odb. Fail -> revert PR.
  * rs_w trial (DO_NOT_COUNT): earlier CTS PASSED 14:08Z (standalone hook); intel2 GRT refused (scratch < 150 GB, chain drv stopped). GRT QUEUED epyc14, t1904kit2/kit_rs_w__t1_grt (waiting memory). No route after it.
  * t4 GRT (SVC-LO-A kit): running epyc14.
  * intel2 copy kit_rs_w__t1_pr2053 (15 GB): FLEET2 removes it after I confirm the CTS result.
- 30 Dec 16:45Z (SVC-LO-C):
  * t4 GRT ended 16:38Z rc 0 (epyc14): total overflow 116 in the final report (residual gate: 115 <= 999, allow_congestion). DO_NOT_COUNT trial through GRT only; nothing further. Overflow not analysed.
  * rs_w GRT: I queued it 15:36Z although HOLD_OLD_ATTN (14:09Z) bars new place/route on svc kits; kit uses attn_tr_x views. Never admitted; cancelled 16:41Z (rc 143). BLOCKER: new attn views.
  * #2053 CTS proof still running epyc10: PR pass ran (nets 3134 moved 1 fixed_fixed 0 unread 0). OT_CLOCK_INPUT not yet printed.
- 30 Dec 17:46Z (SVC-LO-C): #2053 proof PASS (DO_NOT_COUNT, svc_lo rs_w__t1, epyc10): nets 3134 moved 1 unread 0; OT_CLOCK_INPUT post_cts registers 699894 open 0 undriven 0 without_clock 0; check_placement rc 0 on 4_1_cts.odb, 699894 clock sinks on 31985 nets, same_pin 0. No revert. rs_w GRT stays held (attn views).
- (SVC-LO-C) after PR #2075 (release3): rs_w GRT NOT relaunched. The kit's four attn_tr_x LEF shas (xoff0 02ca0cde8af2, xoff8 914c230fe469, xoff16 11df06642898, xoff24 5494282fd8ef) match none of release3 (448740dc, e0fb333c, 25cde820, b9930085), so its placed/CTS db holds old views. Needs a regenerated kit (release3), not a GRT resume; xoff8 M2/V2 still pending. BLOCKER: decision whether this DO_NOT_COUNT narrow-wq trial is still wanted.
- (SVC-LO-C) COORD decision: rs_w narrow-queue GRT trial PARKED (not counted, needs regenerated kit, disk short); supersedes the BLOCKER line above. Next item, if any: countable svc_lo kit on attn_tr_x release3 views, once the die19 line is released (not started).
