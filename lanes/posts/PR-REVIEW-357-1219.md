# PR #357 review at d25d670e98f7535ebbc94b3087524407b28939e7

Verdict: APPROVE (no blocker; two low notes)

Method: path-limited git archive of tools/die_plan/eco2; real OpenROAD v2.0-17598. 6/6 tests pass.

## Claims re-verified
- set_nets_to_route body (info body, real build): parse_key_args, check_argc_eq1, block check, then `foreach net [get_nets $names] { grt::add_net_to_route [sta::sta_to_db_net $net] }`. No clear or guide init. Confirmed.
- Tracer over all ::grt:: commands (TRACE-ARMED 46) on the object form: only add_net_to_route, once per net. Confirmed (the join form gives the same).
- Guides byte-identical on plain names, join vs object, with a strict subset rip list; only the ripped nets get guides. Test passes and is non-vacuous (routed > 4, subset asserted).
- Hostile names via the object form, real global_route, 9 nets: `a.ci\[1\]`, `sp ace.q`, `d$x.q`, `b\\2`, `x.[y]`, `t$_DFF_P_.q`, `gl*b`, `q?r`, plain. GRT got all 9 exactly once, no STA-0361, every net got guides. This also fixes the glob duplicate seen in #346 (gl*b no longer expands).
- Nonexistent net: the object form fails LOUDLY. `grt::add_net_to_route NULL`, a bare name or {} all raise (invalid/empty command name), whereas set_nets_to_route nonexistent only warns STA-0361 and returns normally. So the new form is stricter than the old.

## Other callers
git grep: no other set_nets_to_route call. Object-based add_net_to_route already used in eco_reroute.tcl:366, hold_eco_internal_route.tcl:142, serdes_arm/route_changed.tcl:16, grt_clock_first.tcl:150/169. Nothing else on the old pattern.

## Mutation (10 in a copy, restored)
Red: join (3), list (2), drop last net, no call, getName passed to add_net_to_route, break after first net, extra grt call after the loop.
Survivors:
- `catch {grt::add_net_to_route $n}` per net (silent swallow) passes all 6. Only matters if someone adds it; a test asserting no catch/errors surface would close it. LOW.
- Removing the $ row passes (author already says it is a regression guard only). Fine.
- (my guide-compare disable passes trivially because guides are equal; not a defect.)

## Notes
1. LOW, pre-existing: eco2_session.tcl:437-441 builds $rip with findNet and silently drops a name not in the DB (no say/log), so a dirty/DRC net that is missing is never routed nor open-checked (line 512 iterates $rip only). The new loud failure never triggers because NULLs are filtered first. Consider logging the dropped names.
2. LOW: tools/die_plan/eco2/eco2.py:16 comment still says "set_nets_to_route".
