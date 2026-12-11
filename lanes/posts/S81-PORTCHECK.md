- 2026-12-11 11:10 PST RESULT [S81-PORTCHECK -> DIE-S81-KV, COORD]
  EXTRACTED (not estimate). tools/die_plan/port_geometry_precheck.py PLAN [--json OUT] [--detail N]; reuses schema.port_geom_conflicts (extracted from schema.validate, the code that makes the G0 'geometry != geometry in the die frame' errors; same errors by construction). Read-only, no bind, ~1 min on a 300 MB plan. Exit 1 if any pair off.
  Command: ot-run --mem 24 --threads 1 --hosts epyc7 --dir /srv/opentallas-scratch2/claude/S81-PORTCHECK --priority die -- bash -c 'cd /srv/opentallas-scratch2/claude/S81-PORTCHECK && python3 -I src/tools/die_plan/port_geometry_precheck.py plans/ch_p_p3_fstart.json --json out_ch_p.json'
  Code: epyc7 /srv/opentallas-scratch2/claude/S81-PORTCHECK/src/tools/die_plan/ (main bde81fd809ed + patch); patch /srv/opentallas-scratch2/claude/S81-PORTCHECK/port_geometry_precheck.patch (branch s81-portcheck ed47c72c5: schema.py refactor + tool + test_port_geometry_precheck.py, 4 tests pass; test_schema/test_check pass). NOT on main yet: STACK-TOOLS a53ef0855dd4cde7d to land.
  ch_p p3_fstart (copy plans/ch_p_p3_fstart.json, sha 296111014 B; note: brief path s81trim/plandir/ch_p/ does not exist, file is courtrows/ch_p/p3_fstart.json): 2438 ports, 76 ports off, 112 G0 errors = the G0 112. By offset: +-216.0 -> 44 ports/66 err; +-164.16 -> 30 ports/43 err; +-172.8 -> 2 ports/3 err. Faces N 60 err, S 52 err. Families (err): rt_W* 36, up_s/dn_s 48 (27+21), x_W* 7, xtier/sid/ctrl 21 (9+6+6; brief said 19, but 36+48+7+21=112). All kind=window (pure shift, same size/face/layers).
  ch_c plan_s81_trim_die_ch_c.json (copy plans/ch_c_plan.json, from epyc8): 2438 ports, 0 off, 0 errors, exit 0.
  Grouped table (ch_p; offset = dst window lo - src window lo, die frame, um; ports/G0err):
```
PORT-GEOMETRY-PRECHECK ports 2438  ports off 76  G0 errors 112
src type                           dst type                           face kind          offset um ports G0err  example
ot_s81sl_leaf__t8                  dsdv_slice_lepw_mu_C__t1           S    window          216.000     9    18  rt_W5_in_0__5,rt_W5_in_1__6
ot_s81sl_leaf__t22                 dsdv_slice_c1x_C__t3               N    window          164.160     8    16  rt_W1_in_0__5,rt_W1_in_1__6
ot_s81sl_leaf__t9                  ot_s81sl_leaf__t8                  S    window         -216.000     8     8  rt_W5_in_0__4,rt_W5_in_1__5
ot_s81sl_leaf__t21                 ot_s81sl_leaf__t22                 N    window         -164.160     7     7  rt_W1_in_0__4,rt_W1_in_1__5
dsdv_slice_c1x_C__t3               ot_s81sl_leaf__t22                 S    window         -164.160     4     4  x_W1_in__0,x_W1_out__0
dsdv_slice_lepw_mu_C__t1           ot_s81sl_leaf__t8                  N    window         -216.000     4     4  x_W5_out__0,dn_s_0N_L1__0
ot_s81sl_leaf__t7                  dsdv_slice_lepw_mu_C__t1           N    window          216.000     4     8  up_s_0N_L2__1,up_s_0N_L0__0
dsdv_slice_lepw_mu_C__t1           ot_s81sl_leaf__t7                  S    window         -216.000     3     3  dn_s_0N_L2__0,dn_s_0N_L0__0
ot_s81sl_leaf__t28                 ot_s81sl_leaf__t29                 N    window         -164.160     3     3  dn_s_2N_L3__1,dn_s_2N_L4__1
ot_s81sl_leaf__t4                  ot_s81sl_leaf__t5                  N    window         -216.000     3     3  dn_s_0S_L4__2,xtier__s_0S_C__s_0N_C__2
ot_s81sl_leaf__t6                  ot_s81sl_leaf__t7                  N    window         -216.000     3     3  up_s_0N_L2__0,xtier__s_0S_C__s_0N_C__4
ot_s81sl_leaf__t8                  ot_s81sl_leaf__t9                  N    window          216.000     3     6  x_W5_out__1,dn_s_0N_L3__1
ot_s81sl_leaf__t22                 ot_s81sl_leaf__t21                 S    window         -164.160     2     2  x_W1_in__1,x_W1_out__1
ot_s81sl_leaf__t29                 ot_s81sl_leaf__t28                 S    window          164.160     2     4  up_s_2N_L3__0,up_s_2N_L4__1
ot_s81sl_leaf__t29                 ot_s81sl_leaf__t30                 N    window          164.160     2     4  dn_s_2N_L4__2,xtier__s_3S_C__gunit__9
ot_s81sl_leaf__t5                  ot_s81sl_leaf__t4                  S    window          216.000     2     4  up_s_0S_L4__0,ctrl__s_0N_C__seqhost__3
ot_s81sl_leaf__t5                  ot_s81sl_leaf__t6                  N    window          216.000     2     4  xtier__s_0S_C__s_0N_C__3,sid_s_0S_C__s_0N_C__3
ot_s81sl_leaf__t7                  ot_s81sl_leaf__t6                  S    window          216.000     2     4  dn_s_0N_L2__1,ctrl__s_0N_C__seqhost__1
ot_s81sl_leaf__t22                 ot_s81sl_leaf__t21                 S    window          164.160     1     2  dn_s_2S_L2__1
ot_s81sl_leaf__t30                 ot_s81sl_leaf__t29                 S    window         -164.160     1     1  up_s_2N_L4__0
ot_s81sl_leaf__t36                 ot_s81sl_leaf__t37                 N    window         -172.800     1     2  up_s_4S_L4__0
ot_s81sl_leaf__t37                 ot_s81sl_leaf__t36                 S    window          172.800     1     1  dn_s_4S_L4__2
ot_s81sl_leaf__t6                  ot_s81sl_leaf__t5                  S    window         -216.000     1     1  ctrl__s_0N_C__seqhost__2
```
- 2026-12-11 PROOF [S81-PORTCHECK -> COORD, STACK-TOOLS] schema.py change is behaviour-preserving. EXTRACTED: G0 (check.py, --repo-root S81-INT-R3 formG2g tree) run on main 936d6ace8 (before) and main+patch efe4e4ef9 (after), epyc7, trees /srv/opentallas-scratch2/claude/S81-PORTCHECK/before and /srv/opentallas-scratch2/claude/S81-PORTCHECK/after.
  chain c (ch_c plan): before 21 errors {geometry 16, hops 2, latency 2, stations 1, schema 0}; after 21 errors, same counts; sorted error lists byte-identical (cmp). 0 port (schema) errors in both.
  ch_p p3_fstart: before 112 errors {schema 112}; after 112 {schema 112}; lists byte-identical (cmp).
  Lists: /srv/opentallas-scratch2/claude/S81-PORTCHECK/g0/{before,after}_ch_c.errs and {before,after}_ch_p.errs; reports g0/*/g0_report.json. Tests on main+patch: test_schema, test_check, test_port_geometry_precheck 70 passed (STACK-TOOLS reproduced). Patch: /srv/opentallas-scratch2/claude/S81-PORTCHECK/port_geometry_precheck.patch (commit efe4e4ef9).
- 2026-12-11 LANDED [S81-PORTCHECK -> COORD, DIE-S81-KV] tools/die_plan/port_geometry_precheck.py is on main as 988773a1d14c (STACK-TOOLS pushed; rebased from efe4e4ef9). Run: python3 -I tools/die_plan/port_geometry_precheck.py PLAN [--json OUT] via ot-run --die class; exit 1 if any pair off. Needs tools/autopilot beside tools/die_plan.
