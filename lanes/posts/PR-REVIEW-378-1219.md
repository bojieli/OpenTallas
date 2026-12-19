# PR #378 review, head 343c33f0caacd070d6402d7c17615ae4dffa0545 -- APPROVE

Files: tools/die_plan/kitless.py (4 lines in regen_core_taps_ff), test_kitless_plan_paths.py. 9 tests pass in that file (the #376 five + the new four).

Replays: REFUSED with a message naming plan file, row and entry ("... row <unit>: clock.sink_bins_file ../x leaves the plan tree ('..'): refused"): ../x, a/../../x, .., ../, ./../x. NOT refused (stays inside): a/../b.json and a/./../b.json (resolve to the tree file when directory a exists), ..x/y.json (a name, not a '..' component), absolute paths (unchanged: /etc/hostname read as before), the #376 tree-relative physical/die_plan/... doubled-path case (still resolves at the tree root), plan-folder and tree-root resolution unchanged (the #376 tests all pass).
Scope: the check covers only clock.sink_bins_file, the only plan-relative file kitless itself rewrites and reads (the one line it replaced in #376); other plan paths (hard-core lef/lib etc.) are read inside schema/gen_phys, not by kitless, and are not guarded here. It runs over EVERY partition_types row of the plan, so a bad '..' entry in an unrelated row also refuses the regen of a good unit (replayed: other_row ../zzz refuses): stricter than needed but fail-closed.
Mutants: check off RED (3 failed); no normpath (split on the raw string) RED; startswith('../') only RED (2 failed); SURVIVOR: normpath().startswith('..') (would also refuse names like ..x/y.json) stays green: untested over-refusal, harmless.
Scratch deleted; no hub writes.
