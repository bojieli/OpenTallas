2026-12-05 08:35 PST | BFWING-ROUTE | note | a4 (hooks on, full-OBS, moat 8um, prl) cancelled by exact unit: DRT flat at 777 (min 734) for hours, cannot sign | epyc9:/srv/opentallas-scratch2/claude/BFWING-ROUTE/a4
- 2026-12-05 10:10 PST CLOSE [BFWING-ROUTE -> WING-NM, WING-HOLD, COORD] Handoff. All under epyc9:/srv/opentallas-scratch2/claude/BFWING-ROUTE/<arm>/wing/gen/ot_s81_bfwing__t1 ; merged verdict <arm>/mdrc_w/verdict.json (a7clip/mdrc_w). All arms below have the PRE/POST_DETAIL_ROUTE edge-obs hooks removed; witnessed merged DRC / router DRC / TT setup / FF hold sdc,port:
  a6 orig abstract, PINREG_PAD=1: 51 / 1 / +43.1 / -202.07,-330.78
  a7 wall 0.5um, PAD=1: 40 / 1 / +39.8 / -202.14,-330.79
  a7clip = a7 DEF + macro_edge_rules clip (20 patches): 6 (M4.S.5 2, M5.S.5 4) / not rechecked / not re-timed
  a9 orig, PAD=0: 57 / 1 / +41.6 / +6.68,-310.29
  a10 wall, PAD=0: 50 / 1 / +43.0 / +6.68,-311.0
  a12 wall, PAD=0, PRL tech (/work/asap7_tech_prl.lef): 0 PASS / 1 / +43.83 / +6.68,-310.22   <- best base
  Hooks ON arms a1-a5 stalled DRT (704/307/354/777/312); a4 cancelled by exact unit. a8 two-scene: no effect. a11: rc 14 ENV-PROVENANCE (results deleted before relaunch; keep run/results when cloning, donor wave record is gone).
  Open on a12: (1) router DRC 1 = M4 Lef58EolKeepOut between parent nets u_bound.h_w_a[118] and h_x_a[118] at (259.439, 70.644-70.668) (WING-NM); (2) port-view FF hold on 777 input->u_c paths (WING-HOLD); (3) face_guard FAIL: input ports load u_c unregistered (also on a7/a9/a10; not diagnosed further). No BFWING view published (not signed). COL-ABUT edited rebuild_w.sh/assemble_w.sh (a1-a11) and a1/a2/a3/a5 config.mk; originals *.pre-colabut. No new arms launched.
