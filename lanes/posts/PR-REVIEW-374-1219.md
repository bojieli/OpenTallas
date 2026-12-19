# PR #374 review, head e32f8f5555a502ab72316f9fb2ae1d05e6e31b75 -- APPROVE for the svc unblock; ONE FOLLOW-UP REQUIRED (kit_plan.json can now override the netlist)

Files: pin_track.py (+5), test_pin_track.py. 70 tests pass (path-limited archive).

1. Explicit --plan / --plan-dir wins: yes (`not (plan or plan_dir)` guard; test asserts plan_from absent and the kit copy ignored). 
2. A kit_plan.json lacking the type: still "master not found" (tested; 'planonly'/'alwayskit' mutants RED). No kit_plan.json: unchanged (tested, no plan_from).
3. Judged macros judged as before: a mis-tracked placement with the kit plan still FAILS ("off the M6 track grid"); mutating judge() out turns 11 tests red.
4. Mutants run by me (8): block removed RED(5), always-use-kit-plan RED, plan-only guard RED, is_file removed RED(5), plan_from info dropped RED, unresolved-master fail-open RED(2), no-master fail-open RED(3), judge disabled RED(11). No survivor.
5. SAME-UID RESIDUAL, and it is new: BEFORE this PR kit_plan.json was never read by this check; now, when it is present, the plan entry takes precedence over the synthesized netlist / RTL (the `master in masters` plan branch runs first). I built it: kit with ot_xr placed off-track (6.4, 6.432), netlist naming ot_xr, plus a second LEF `ot_nopin` (no M6/M7 pins) and a hand-written kit_plan.json mapping u_c.u_xr -> ot_nopin: kit_errors(kit) returns [] (masters_from plan:1), whereas with no kit_plan.json the netlist resolves ot_xr and it FAILS (1 error), and an honest explicit plan FAILS. So a lane that can write kit_plan.json (and a LEF) can make a bad macro read as judged-OK. Needs a second LEF in the kit, so it is the same class as other same-uid edits, but this PR adds a new unauthenticated input to a fail-closed gate.
   Detectability: kit_wave copies the generation plan into the kit (kit_plan_copy, `cp ... kit_plan.json`), and the wave provenance carries plan_sha256; this PR checks no sha of kit_plan.json against it, so a hand edit is not detected here.
   Cheap hardening (suggest, do not block svc): use the kit plan only as a FALLBACK for insts the netlist/RTL cannot resolve (consult netlist first), or FAIL when the plan master and the netlist master of an inst disagree; optionally compare sha256(kit_plan.json) with provenance plan_sha256 when present and report plan_from with the sha.
Scratch deleted; no hub writes.
