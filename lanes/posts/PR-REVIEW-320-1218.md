# PR-REVIEW-320-1218: route_bind probe follow-ups (bojieli/OpenTallas PR #320, follow-up to #315)

Head reviewed: e8c872dcbd3a11864e8179ff318f9fd2359ad8d7 (verified with gh; base main at afb6d3d8 = #315 merge). Path-limited extraction, synthetic fixtures, no OpenROAD, no hub.

VERDICT: APPROVE. All five items are correct at the call sites. One non-blocking test gap (the hold_eco re-probe branch is not exercised by any test).

Run: 182 passed, 3 failed (the same 3 extraction-only failures as in the #315 review: hook-wrap and sealed-job digest tests need repo files my path-limited extraction omits). My 4 extra fixtures on the printed line: pass.

Item by item
1. eco2 / eco_loop docker: eco_loop passes docker=docker() (the module's own docker() = plain docker else sudo docker). eco2 passes EL.docker() through refresh_route_record(d, eimg, EL.docker()); the only caller is iterate() (no other caller of refresh_route_record in eco2/). OK.
2. eco2 image: refresh_route_record(d, eimg, ...) where eimg = EL.kit_image(kit, image) set at the top of iterate() (line 243); the probe uses `image or OT_ORFS_IMAGE or stock`. Same image as the rest of eco2. OK. Probed file is still b/"5_2_route.odb", the file receipted. eco_loop still probes `odb` with kit_image(pd, IMAGE): unchanged and right.
3. Printed line: print(..., flush=True) to STDOUT (not stderr), so it lands in the tool log: "ROUTE_BIND obstruction probe of <odb> gave no count (<why>, image <image>): the receipt is written but NOT believed". Content: database path, rc / "no OT_OBSTRUCTIONS line" / "probe did not finish" or exception type plus text cut at 200 chars, image tag. No environment, token or command line is included. My tests: printed on rc!=0, on a missing file, on a runner exception (a 5000-char message is cut, tail absent); nothing printed on success. The scratch dir is removed in finally (before the print), also on exceptions.
4. hold_eco re-probe: placed after the filler-refill block (so after a refill refusal `finish(4)` has already returned) and runs only when n_removed (the same condition that triggers the refill). It calls obstructions(out/ins/route, "hei_routed.odb"): that is the file the refill rewrote in place and that copy_writable(routed2 ...) copies to b2/6_final.odb (routed2 = ins/route/hei_routed.odb), and the later write_verilog step reads but does not rewrite the database. So the count is of exactly the receipted bytes. Refill failing midway: the refill container only prints FILL_DONE after write_db, and a missing FILL_DONE makes fv non-empty -> finish(4) before the re-probe, so a stale count is never carried; a failed re-probe (None) or a count different from obs_in (the input count) is refused through the same limits path (finish(4, "REFUSED by limits")). obs_out is overwritten in res["limits"] so the result file reflects the post-refill value. One side effect to know: a probe failure now REFUSES the ECO (a hard stop), not only an unbelieved receipt, consistent with the pre-existing obs_out None rule.
5. Tests pin the probed file (eco2: 5_2_route.odb; eco_loop: odb) and scratch dir removal: the mutants t5/t6 and p7 that survived in #315 are now killed.

Mutants: 47 run (my 36 of #315 re-run on the new head plus 11 new on docker/image/print/re-probe): 43 killed, 4 survived:
- p3 probe takes the first count line (near-equivalent: the probe prints one line).
- r1b the exception text is not put in the printed line (no test asserts the reason text).
- r6 / r6b hold re-probe: comparison dropped, and None tolerated. The re-probe code in hold_eco_internal_run.main() is only checked statically; no test drives main() through the refill path. The dropped re-probe itself (r5), the wrong file (r7) and the unconditional re-probe (r8) ARE killed (static checks), so only the refuse-on-mismatch logic is unpinned. Suggest a small test with a fake obstructions() or by factoring the check into a function.

Everything else (docker, image, file, call-site count, >= 0 rule) is killed.
