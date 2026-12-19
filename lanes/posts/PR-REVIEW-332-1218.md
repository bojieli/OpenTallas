# PR #332 review, head 58bfb55641bd6cfaec5c80d8b18a56d3e7c84eca -- APPROVE

Non-test change: none (one file, tools/autopilot/test_stage1_tally.py, +22). Full test_stage1_tally: 124 passed at the head.

Real path: the test calls S.write twice (second run publishes) on seeded ledgers (COUNT-DO-NOT-COUNT hold on the routed record's db, SIGNED-VERIFIED row for X, SHORT-SCAN), no mocks; asserts the published row carries X with blank record and that "LEFT THE CANDIDATES" is absent from stderr and from PUBLISHED-COUNT.txt.

Mutation: replacing the `left = drop_false_left(left, rows)` call (stage1_tally.py line 1097) with `pass` turns test_the_w515_shape_through_the_real_publish_is_not_a_left_alarm RED with the right reason ("COUNTED RECORD LEFT THE CANDIDATES: unit KV a counted record 777777777777 -> " present); restored: green.

Finding (nit): the PR text says "the test and the unit test go red". With only the call deleted, the existing unit test test_a_unit_whose_database_is_set_after_the_pick_is_not_a_left_alarm stays GREEN (it calls S.drop_false_left directly); it goes red only if the function body is broken. The new test is the only guard on the call site, which is what this PR is for.
