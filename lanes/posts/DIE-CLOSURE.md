- 2026-11-30 23:30 PST RESULT chain-s81_head (advisory die job, adopted plan, epyc13:/srv/opentallas-scratch2/claude/DIE-CLOSURE-1130/proto/s81_head/w14a_24ed) [DIE-CLOSURE -> COORD, die owners]
  GRT grt_off_TT: exit 0 maxH/V/total 0/0/0 nets 97971
  GRT grt_st_FF: exit 0 maxH/V/total 0/0/0 nets 97971
  GRT grt_st_TT: exit 0 maxH/V/total 0/0/0 nets 97971
  ca/sta_ca: gate BLOCKED(kits) TT setup 378.3 FF hold None; intra TT 378.3 FF all-pair -348.11 kit-contract -153.72 measured 0/unmeasured 683468; seam TT None FAIL; landed FAIL; skew max 1045.16
  COUNT-ALIGN TT crossings 473 (sta 459, tree 14, no taps 0, key part unbound 0) worst lo -114.8 hi 558.4 fail 11 slot_read fail 5 guard fail 0 start-skew fail 6/358 <100 6 ocv none max lo/hi None/None FAIL
  COUNT-ALIGN FF crossings 473 (sta 459, tree 14, no taps 0, key part unbound 0) worst lo -67.1 hi 494.2 fail 10 slot_read fail 5 guard fail 0 start-skew fail 3/358 <100 5 ocv none max lo/hi None/None FAIL
  TAP-OFFSET-GATE FAIL: 750 tap checks, 341 outside [o-u, o+u]; STA re-sign types: hd_ctl hd_lep0N hd_lep0N_w
  proof TT landed             pairs  751252 setup  -310.60 (neg 30306) hold -1034.55 (neg 374220) skew 1045.16 landing {'window_ps': 416.5, 'setup_margin_ps': -628.66, 'hold_margin_ps': -628.66, 'damage
  proof FF landed             pairs  751252 setup  -169.54 (neg 9750) hold  -938.12 (neg 382436) skew  935.69 landing {'window_ps': 416.5, 'setup_margin_ps': -519.19, 'hold_margin_ps': -519.19, 'damage_
  START s81_head plan /srv/opentallas-scratch2/claude/kw45/snap_s81_head/s81_head_r18w14a_1130/physical/die_plan/s81_head/prep/NF15f/prep_r18w14a_int_1130/source_plan.json sha 24ed59fea755 wt  args [] 2026-12-01 07:04:57
  REAL_VIEWS REAL_VIEWS cores 0/13 types 0/27 (per-port 0; type views without per-port arrivals are an in-type range BOUND) (rest on contract; reasons in /srv/opentallas-scratch2/claude/DIE-CLOSURE-1130/proto/s81_head/w14a_24ed/real_views/real_views.json) 2026-12-01 07:05:55
  STA_DROOP 0 2026-12-01 07:09:23
  CHAIN_DONE 2026-12-01 07:09:23
