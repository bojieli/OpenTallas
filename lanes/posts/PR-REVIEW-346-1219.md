# PR #346 review at 29f76806fdc7c760e02a5cfadf7f5daa8dcea2d7

Verdict: APPROVE (one theoretical regression and two notes, none blocking)

Method: path-limited git archive of tools/die_plan/eco2 only. Real OpenROAD (v2.0-17598) on this host. Both tests pass (2 passed).

## (1) Other places with the same pattern
git grep over *.tcl/*.py/*.sh found no other `set_nets_to_route` call. The only other consumers of a name list are:
- tools/physloop/actions/eco_reroute.tcl:366 and tools/die_plan/post_route_drv/hold_eco_internal_route.tcl:142 pass dbNet OBJECTS to grt::add_net_to_route. No name round trip, so they are safe.
- eco_reroute.tcl:207 `lmap getName` only writes a TSV (a join with commas). Not an STA consumer.
- prd_hook.tcl:239: `get_nets -quiet $name` takes one name string, after `foreach` splits OT_PRD_PROTECT_NETS. It is a plain string (not a list representation) and it demands an exact get_full_name match, so it fails closed.
- get_nets [[...] getName] in the other emitters (start_data_emit.py:286/297, bnd_branch.tcl, electrical_env.tcl) is also a single plain string, so the list re-quoting does not arise.
- tools/qwen_cluster/cb16_km/cb16_ckkm.tcl:275 passes `-clk_nets $names` to CTS. The names are `ot_cbk_ck_*_clk`: no brackets, no backslashes. Not affected today. Unverified: whether CTS resolves through get_nets.
- The other `lmap getName` hits are about instances and bterms, or go to logs.
So the one-line fix covers every instance of the bug I can find.

## (2) Behaviour of join, with real OpenROAD
- Escaped bus bits stay unique. With `a.ci\[1]`, `a.ci[1]`, `a.ci1` and `a.ci\[1\]` in one DB, the fixed form hands GRT exactly those four nets and prints no STA-0361. The pre-fix form lost two of them.
- The same holds for `x.d\[0\]`, `x.d\[1\]`, `x.d\[0\]b` and `x.d0`, and for names holding `/`, `\.`, or doubled backslashes: 0 warnings, each net once.
- Literal glob characters (`*`, `?`) in a net name still expand: `g*a` also pulls in `gxa` (GRT gets gxa twice). This is identical in the old form, so it is pre-existing and not a regression. Such names are not expected in these netlists.
- Net names containing a space: this is a regression against the old form, which braced the name. `sp ace` splits into two tokens under join and GRT never gets it (STA-0361). A net name with an embedded space is not plausible from the synthesised netlists, so LOW. A cheap hardening would escape spaces, or drive GRT from the dbNet objects directly as eco_reroute.tcl does.

## (3) Mutation (10 mutants in a copy; restored after each)
Killed:
- revert to the list form: pre-fix test 1 red
- `lsort -unique` of the list
- `join ","`
- the line extraction made to match nothing
- the GRT hook removed (2 red)
- planted names reduced to plain ones (the test then goes red because the pre-fix test no longer sees a drop)
Survivors (all four are redundant defence in depth, each covered by another check):
- the `missing/len(got)` check removed (the STA-0361 check still catches it)
- the STA-0361 check removed (the missing-net check catches it)
- the plant-landed check removed
- the HARNESS-DONE check removed
Vacuity: the planted names are re-read from the DB (`DB-NET [$n getName]`) and compared with the plan, so a plant that loses its backslashes is detected. `test_pre_fix_list_form_goes_red` asserts the exact set of lost nets (the escaped ones), so the test cannot silently stop exercising the bug.

## Notes
- The test is skipped when no openroad is on PATH. If CI has none, it never runs there. It ran here against a different OpenROAD build than the flow image may use. This is pre-existing practice.
- The test takes seconds (0.1 s here), so there is no cost concern.
