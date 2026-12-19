# PR (a): restore wire types + GATE-5 into rt (tools/die_plan)

Source of truth for behaviour: restore_types.tcl, base_types.tcl, netcount.py (SIGN-QC-HEAD-R2, copied per unit from /tmp/sqh2 today),
chain_c1f.sh steps 0-2 and chain_c1r.sh (CLOSURE-DRC; ran on 8 databases 12-19).

## What to add
One tool, `tools/die_plan/repair_gate.py` (+ the two Tcl files beside it), sub-commands:
- `restore --base BASE.odb --in REPAIRED.odb --out OUT.odb --image IMG`: every net whose wire is typed FIXED (ot_clk_wire_types == 64) in REPAIRED
  and ROUTED (96) in BASE is re-encoded ROUTED with the same opcode stream; nothing else changes. Prints `OT_RESTORE restored N unchanged M failed K`.
  Writes OUT only when K == 0. Exit 1 when K > 0 or no OUT.
- `gate5 --base BASE.odb --db OUT.odb [--nets NETS.txt] [--route-log LOG]` -> JSON + exit code. PASS needs ALL of:
  signal nets (non-special, non-PG, >= 2 connections) equal; wired >= base; open == 0; every net of NETS.txt present and wired;
  0 lines matching `STA-0361|not found|no pins` in LOG (when given).
Receipt: JSON with base sha256, db sha256, image id, counts, verdict.

## Measured reference values (EXTRACTED, epyc8 CLOSURE-DRC/c1/STATUS.tsv 12-19)
- ot_s81hd_he_epc 414277bbb5ae vs base 63bb24d399d3: restored 0, unchanged 67212, GATE-5 67212/67212/0 open.
- ot_s81hd_elemA_cv: FIXED-typed 1498 in repaired AND 1498 in base: restored 0 (a net FIXED in the base must stay FIXED).
- hd_ctl_n 19b6717aa510 vs base 98ab6a16c03c: 1555 FIXED-typed in repaired, 0 in base: restore must change them.
- coll_ftc (epyc14 SIGN-QC-HEAD-R2/rip/coll_ftc/fp): restored 4155 unchanged 271188 failed 0.

## Tests and the mutation each must kill (model test on a small real odb in the image, like test_clk_freeze_native.tcl)
1. A net FIXED in repaired / ROUTED in base becomes ROUTED; wire point count and shapes identical. MUTATION: skip the `lset a $j ROUTED` -> red.
2. A net FIXED in BOTH stays FIXED. MUTATION: drop the `[dict get $want $nm] ne {96}` continue -> red.
3. `failed > 0` writes no OUT and exits non-zero. MUTATION: write_db unconditionally -> red.
4. gate5 FAIL on: one net with its wire destroyed (open 1); one net deleted (signal count); a NETS.txt name absent; a log line with STA-0361.
   One test per condition. MUTATION: remove each term of the `ok =` expression in turn -> exactly that test red.
5. gate5 PASS when wired grows (base had an open net that the repair wired).
The condition must be broken in the SOURCE and the test watched going red (fleet rule 12-16), not only asserted.
