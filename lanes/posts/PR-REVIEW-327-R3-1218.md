# PR #327 round-3 glance, 1218
Head reviewed: de796b1df7b9737ef45681fa3e75cbad5168a575 (delta against my approved 8100190803f4). VERDICT: APPROVE.
- swap_allowed.py is byte-identical to the approved head (diff -r of the two archives shows no difference in it).
- test_stage1_tally.py: the delta is additions only (three tests plus the _two_units_publish helper, from the base: header names every left unit, DIE-BOUND duplicate keys, drop_false_left). No test line of the approved head is deleted or changed; 126 test functions before, 129 now; 129 pass.
- The other changed files (count_inputs.py, hub_coord.py: ".tally.last" entry; stage1_tally.py: K6/K11 logic, drop_false_left, duplicate-pin message) are base-branch content, not #327's: the PR's own diff still touches stage1_tally.py with +5/-1 and contains no drop_false_left or DUPLICATE KEYS line. No logic of #327 changed.
