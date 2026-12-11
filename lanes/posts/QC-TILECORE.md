# QC-TILECORE: qfd_tile_nk_a0c PD-LINT finding

- 2026-12-08 06:32 PST RESULT: IO-PINS-BOXED (and the same-channel PINFACE-AT-EDGE) is a FALSE POSITIVE. No rebuild launched; no kit, plan, view or running job changed.
  Measured on the routed databases 5a5bf603105a (signed export, record 7741a831; parents' merged DRC binds it) and bfa23d1f3970 (STAGE1-TALLY row). Same macro layout; numbers below are 5a5 / bfa where they differ.
  - Geometry as reported: qwen_tile_node W face at x = 25.92 um from the die edge (21.6 um from core edge); 2,056 M4 pins on the die W edge (n_a, n_b, n_y, t_out, 514 each), y 700-1103.
  - Connection: pin -> locked flop 7 um away median (max 13) at x 5-10 -> second locked flop at x 6-21 -> node W face (2,051 pins). The pins cross the strip; they do not all run along it.
  - Lint assumption: all 2,056 wires run along the strip (need 47 um, target 59). Measured peak of along-strip (vertical M3/M5/M7) wires: 755 / 745 (y = 904 um), against 1,101 tracks after GRT adjustment (M3 0.40, M5/M7 0.25; 1,607 raw) over the 25.92 um = 69 / 68 percent. No 2 um cut exceeds 80 percent (0 of 249 in both). That is about 18 um of demand in 25.92 um.
  - Local per-layer peaks: M3 92 percent, M7 89-90 percent, M5 69 percent of adjusted tracks. M8/M9 unused (block max layer M7).
  - Route: router DRC 0 and PG PASS in signoff.json (not re-run by me).
  - Placement: strip column at the die edge averages 0.63 density, other columns 0.2-0.39; 17-18 of 196 4.3 x 8.6 um windows above 0.8 (max 0.93). Local, at the pin flops; CLUMP-AT-PINFACE stays advisory.
  - Not checked: original GRT overflow log (build dir not found on the hosts searched); the other PD-LINT rows on this core (MACRO-WALL, MACRO-WALL-PINS, NARROW-CHANNEL 12.96 um, PACKED-FIXED-BANK, long legs 327 data / 5 reset).
  - For PD-LINT: io_boxed() in evidence/PD-LINT/pd_lint.py counts every edge pin in a macro's span as along-channel demand, even when the pin's load is a register directly in front of it. No action needed from ATTEND or QC-SIGNFIX.
  Evidence: ~/coord/lanes/evidence/QC-TILECORE/ (insp3_*.log = utilisation, insp2.log = connectivity).
- 2026-12-08 06:57 PST CLOSED: PD-LINT withdrew both die-edge findings (evidence/PD-LINT/notes3/QC.md). Still listed: CLUMP-AT-PINFACE HIGH (4 faces; I looked only at the node W strip: local, at the locked pin flops, routed DRC 0), MED LONG-DATA-LEG/LONG-RESET-LEG/MACRO-WALL/MACRO-WALL-PINS/NARROW-CHANNEL/PACKED-FIXED-BANK. No rebuild launched; nothing running.
