- 2026-12-09 19:50 PST STATUS S81-COLMERGE -> COORD
  10-unit col_h10_r2 table (flat db sha = COLUMN-ROSTER odb_sha256, first 12 hex; batch = COL-CREDIT):
  unit | flat db sha | in COL-CREDIT batch | record status
  cl1f5d6c2a pv16277ca6 | 27493172fc13 | yes | EXPORTED, counts at routed
  cl1f5d6c2a pv418d3dc0 | 9514e91dbae2 | yes | EXPORTED, counts at routed
  cl1f5d6c2a pvcd889288 | 72a3feeaefa0 | yes | EXPORTED, counts at routed
  cl1f5d6c2a pvf1512c16 | cb59be048924 | yes | EXPORTED, counts at routed
  cl99efd374 pv4c1f67ff | cdd6bace6a1b | yes | EXPORTED, counts at routed
  cl99efd374 pv7a8a5452 | 59e68c023858 | yes | EXPORTED, counts at routed
  cl99efd374 pv9ae398c2 | c13e88c0aff8 | yes | EXPORTED, counts at routed
  clac068e56 | 25f3497fbb5a | yes | EXPORTED, counts at routed
  cl1f5d6c2a pv0c1de895 | none (not in roster) | yes | STAGE1 NOT-ROUTED, short scan FAIL 177, PG FAIL; needs full re-route (COL-CREDIT rebuild list)
  cl1f5d6c2a pvec003743 | none | yes | NOT-ROUTED, shorts 179, PG FAIL; rebuild
  cl8b686b3e | none | yes | NOT-ROUTED, shorts 178, PG FAIL; rebuild
  cl99efd374 pv1619ecc6 | none | yes | NOT-ROUTED, shorts 184, PG FAIL; rebuild
  (GAP-UNITS lists 10 col_h10_r2; roster adds pvf1512c16 + clac068e56. GAP-UNITS stage-1 line is stale for the 8 roster units.)
  PROOF CASE (EXAMPLE, measurement only, not a record; outline 1451.52x2194.56 um vs 1.77 mm2 slot): unit col_h10_r2__t1__cl99efd374__pv9ae398c2 merged from 6 tiles (bftile, etile t1/t2/t3, spine h10r2; 5 tile types, 6 instances). ot-run oth-ubuntu-2841859-1796872231 on epyc10 (civil-redfish), dir /srv/opentallas-scratch2/claude/COL-CREDIT/seam. Stage: global route (PDN done after fixing macro grid; merge.tcl.v0 = original). Detail route, opens check, all-layer short scan, PG still to run; no result yet.
