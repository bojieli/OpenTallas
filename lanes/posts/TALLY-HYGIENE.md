# TALLY-HYGIENE (lane TALLY-HYGIENE, 2026-12-13 22:15 PST, READ-ONLY)

Source: posts/REVIEW-R64-1213.md items 16, 21, 23, 25, 26 (and section C). Evidence read from the hub files (lanes/STAGE1-TALLY.tsv 21:40, PUBLISHED-COUNT.txt, STAGE1-SUMMARY.txt), the tool tree rt/089f41bea057 (19:43, the newest stage1_tally), and the export records under agidock signed-export-1114 (INDEX.tsv + signoff.json beside each database). Nothing was changed, stopped or deleted; the patches below were built and tested on copies in /tmp/th_work only and are NOT applied.

## Verdicts

| claim | verdict | counted units affected |
|---|---|---|
| (a) pins scan bound to the DB by file name, not sha | TRUE | 735 of 772 counted units rely on a scan found by file name; 710 of them have a result with no inner sha (only 25 carry one that matches) |
| (b) merged-DRC gate passes t74-era records (no corners / macro_libs) | TRUE for the gate; effect on the SIGNED number is small | t74 itself is routed, not signed; blind records: 355 of 772 counted routed units have pg census macros>0 and no usable macro list (upper bound: generated SRAM/ROM macros are included); of the 401 signed: 6 (HEAD hd_ctl, hd_host_w; QC cbx_q10__cl89936551, cbx_q10__cl89936551_h, glue; KV qkd_ectlk_q0) |
| (c) PG gate passed two counted columns with 0/92 M5 power vias | FALSE as written (units cross-wired); the class concern is PARTLY real | 0 of the two named; see below |
| (d) 205 of 415 S81 routed units are columns with no valid merged deck, none signed | TRUE | 205 (S81 only), signed 0, 65 with open pins, headline has no "without columns" line |
| (e) cbf_q00_s2 counted on a private plan fork with 9 real markers | PARTLY | 1 unit (QC) |

## (a) TRUE: pins-scan evidence keyed by file name
- Code: tools/autopilot/routed_tier.py `pin_sweep(lanes)` (line 71): `HEX64.match(p.stem) and "pin_shapes" in j and isinstance(j.get("shorts"), int)` -> `out[p.stem] = j["shorts"]`. The sha is the FILE NAME; the content is never compared. Consumers: routed_tier drop_unswept (line ~691: decides routed), stage1_tally pin_scan_line / evidence_scan_text (lines 140, 486, 494, 607-625), load_sidecars.
- Data: lanes/evidence/LAYERS2/pinsweep/results has 2103 files; 2030 have no `odb_sha256` inside, 73 do (all 73 equal their file name); every file has `db` = "/db/6_final.odb" or "-" (container path, not identity). Tally rows with a scan: 735 of 772 (S81 390, QC 193, KV 120, HEAD 32); 25 of them have a matching inner sha.
- Mismatches found today: 0. So the defect is that nothing would notice one, not that one has been seen.
- Minimal fix (diff below, test included): accept an inner sha only when it equals the name, refuse a mismatch, keep legacy name-only files accepted but listed (`binding`), and a `bound_only=True` switch for a later decision. Default behaviour keeps every count.
- Count effect: default patch 0. With `bound_only=True` the scanned label would drop from 735 to 25 and drop_unswept would then hold up to 710 units back from routed (do not switch without the owner; recommended path: have odb_short_scan.py write odb_sha256/odb_size/tool_sha256, re-scan, then switch).

## (b) TRUE: blind records
- Code: tools/autopilot/merged_drc_gate.py `mgd_hard_macros` (line 19) reads only `record["corners"][*]["macro_libs"]`; `mgd_needed` (line 32) returns `generated >= SINCE and bool(mgd_hard_macros(record))`. The t74 stage-1 records (agidock signed-export-1114/s81/ot_s81sl_leaf__t74__ax_bd961f9574/signoff.json, generated 2026-12-07T12:26:35Z, tier ROUTED) have no `corners`, so the gate returns False. The same record's own `pg_connectivity.macros` is 27, i.e. the record itself knows macros exist (MERGED-DRC-2 post: 27 instances, 11 masters). Used by count_hourly.py line 304 (the signed counter), merged_drc_queue.py line 236, autopilot.py line 5158.
- PUB shows 213 "merged-DRC under re-check" (tally mdrc_recheck non-blank: S81 210, QC 2, HEAD 1): TRUE, this is the visible side of the same problem.
- Important scope limit: the gate decides the SIGNED count (and queue work). Stage-1 routed units are not judged by it, so t74 stays routed whatever the gate says. The 355 routed figure is an upper bound (the pg census counts generated SRAM/ROM macros too, which the owner allows to be empty); the 6 signed units are a candidate list, not a verdict; 3 of them (cbx_q10 x2, hd_ctl) already sit in the 146 DRC-FAIL list.
- Minimal fix (diff below): when a record has no corners at all and its own PG census saw macros, `mgd_needed` is True (clears only with a PASS row in MERGED-DRC.tsv). Stays self-contained (the remote scan execs the source). Test included.
- Count effect: signed 401 could fall by at most 6 until a PASS row exists, and only for records generated on/after 2026-11-30 09:30Z. No effect on routed 772.

## (c) FALSE as written
- The two databases measured 0/92 by S81-COL-LANE (posts lines 338-349) are col_h9_r2__t1__cl774acf45__pve3ab90e7 (db 8c13fac65479) and __pv858fb2ba (db 53a302089486). In STAGE1-TALLY.tsv both are stage1 = no (rows 161-162: WAITS-FAMILY-ROUTE and S81-COL-RECORD-MDRC-FAIL). They are not counted.
- The two counted units R64 names are different units: col_h9_r2__t1__clc9ad8f7e__pv81a5dbf4 (odb e09ed8e08bef) and __clce45cab5__pv9a22736e (odb 769ccd207105). Nobody measured their via coverage. Their records: pg_connectivity verdict PASS, macros 75, macros_without_supply_pin 0, open_macro_supply_iterms 0, unconnected_instances [] (PSM saw no unconnected instance).
- The gate is not blind to the measured defect: pg_connectivity.py runs PSM and the 0/92 DB's own pg_check.log shows `PSM-0039 Unconnected instance u_e13w.u_view.u_c / u_e13e.u_view.u_c` and untouched=2 (S81-COL-LANE line 285, 293). The 0/92 unit was found by the lane with its own script because the gate checks connectivity, not via counts.
- Real, smaller concern (PARTLY): pg_connectivity.py "EVERYTHING ELSE IS REPORT-ONLY" (docstring line 24; check_of line 264): only the "unpowered COL3 / qfd_tile pattern" blocks; and 365 of the counted records (all signed S81 117, QC 139, KV 86, HEAD 23) carry the older `checks.pg` = terminal census (`open_terms` 0, `pg_terms`), no PSM, no macro via check. Whether any counted column shares the pre-fix PDN is UNMEASURED (the class check stopped at 7 of 17 DBs). No patch proposed: the finding as stated does not hold, and a via-count gate needs a decision by S81-COL-LANE first (their script is the candidate).
- Count effect: none proven; 0 units.

## (d) TRUE
- STAGE1-TALLY: S81 stage1 = yes and unit col_*: 205, signed 0; marks: merged deck not run 134, PRL table not loaded 37, clock-repair record controls 31 (also "merged deck not run"), merged deck not run (R30) 3; open_pins on 65. STAGE1-SUMMARY.txt line 11 prints "COLUMNS COUNTED AT ROUTED WITH NO VALID DECK: 205"; PUBLISHED-COUNT.txt (the headline file) has no such line. Code: tally_marks.py line 56 `no_valid_deck_count`, printed only at line 684.
- Arithmetic: routed 772 - 205 = 567; S81 415 - 205 = 210 of 415 routed (R64 wrote "of 474", which is S81's total unit count, not its routed count).
- Allowed by owner 12-09 (Option A, marks stay): this is a labelling gap, not a count error.
- Minimal fix (diff below, test included): add a "ROUTED WITHOUT COLUMNS THAT HAVE NO VALID MERGED DECK" label line to PUBLISHED-COUNT.txt. Headline unchanged.

## (e) PARTLY
- TRUE: tally row QC cbf_q00_s2 (stage1 yes, EVIDENCE, odb 75813ea9564b, record 9fefb82522c0): "DRC FAIL: 9 real markers" (fresh drc_truth, QC-HEAD-LANE 12-13; the mark states odb 75813ea9564b = the counted database, so it is measured on the counted bytes); PD-LINT HIGH LONG-DATA-LEG; outline column empty. DB-OUTLINE.tsv line 1381 takes 1235.52x2531.52 from the record's `short_scan.die_um` (not read from the database); the same unit's other databases are 1952.64x3352.32 (line 190, held C-SLOT-OUTLINE in COUNT-DO-NOT-COUNT line 839). Two exports exist (75813ea956 and 2ef0011cd3), tally counts 75813ea9.
- The "private plan fork" part: the counted kit was built from F6-QC-FABLE/cbf_e_drt on private copies of the QC plan (QC-HEAD-LANE posts: r002t_cbf_s2_widen_ut00_west_tapmove.json etc.). QC-DIE-BIND: nsstride2 strict bind is clean, "E can stay on the QC die at bind level"; the plan the die would use (widen43 + tapfill, sha b20d7d70) is private until the plan row adopts it. So the plan line R63 decision 15 asked for is unanswered, not violated by a different plan of record that exists.
- Under the strict three numbers the unit is counted in routing only; it is not in timing or in DRC (DRC FAIL mark). It is therefore a labelling and decision item (plan line, outline), not a miscount. No tool patch; the decision belongs to COORD.
- Count effect if COORD or the owner decide "no routed credit before the plan line": QC routed 194 -> 193, S81/HEAD/KV and all signed numbers unchanged.

## Which fixes could move a published number
1. (b) gate patch: signed 401 may fall by up to 6 (HEAD 2, QC 3, KV 1) until a merged-DRC PASS row exists; routed unchanged. Owner decision needed.
2. (a) with bound_only=True: scanned label 735 -> 25 and up to 710 routed units held pending a re-scan; the default patch changes nothing. Owner decision needed only for the switch.
3. (d) label line: no number moves.
4. (e) only if the owner withdraws credit: QC routed 194 -> 193.
5. (c): nothing.

## Patches (proposals, NOT applied; apply in tools/autopilot of a fresh branch; tests were run on copies, existing tests in each file still pass except fixtures my ad-hoc runner could not supply (monkeypatch/tmp CLI))

### (a) tools/autopilot/routed_tier.py
```diff
--- a/routed_tier.py	2026-12-13 22:13:18.359475359 -0800
+++ tools/autopilot/routed_tier.py	2026-12-13 22:13:26.741609419 -0800
@@ -68,16 +68,34 @@
 PIN_SWEEP = "evidence/LAYERS2/pinsweep/results"      # <odb sha256>.json of the pin-aware scanner (main d918ab17ac5 or later)
 
 
-def pin_sweep(lanes):
-    """-> {database sha256: shorts} of the databases the pin-aware scanner has read"""
+def pin_sweep(lanes, bound_only=False, binding=None):
+    """-> {database sha256: shorts} of the databases the pin-aware scanner has read.
+    TALLY-HYGIENE 12-13: the key was the FILE NAME only.  A result that names its own database (inner odb_sha256) is now
+    checked against the file name: a different inner sha is never accepted (binding['mismatch']).  A legacy result with no
+    inner sha stays accepted (binding['name_only']: 2030 of 2103 files, 710 of 772 counted units on 12-13) unless
+    bound_only=True, which is the switch for a later decision once the scanner writes odb_sha256 for every run."""
     out = {}
+    binding = binding if binding is not None else {}
+    for key in ("bound", "name_only", "mismatch"):
+        binding.setdefault(key, [])
     for p in (Path(lanes) / PIN_SWEEP).glob("*.json"):
         try:
             j = json.loads(p.read_text())
         except (OSError, ValueError):
             continue
-        if HEX64.match(p.stem) and "pin_shapes" in j and isinstance(j.get("shorts"), int):
-            out[p.stem] = j["shorts"]
+        if not (HEX64.match(p.stem) and "pin_shapes" in j and isinstance(j.get("shorts"), int)):
+            continue
+        inner = j.get("odb_sha256")
+        if inner is None:
+            binding["name_only"].append(p.stem)
+            if bound_only:
+                continue
+        elif inner != p.stem:
+            binding["mismatch"].append(p.stem)
+            continue
+        else:
+            binding["bound"].append(p.stem)
+        out[p.stem] = j["shorts"]
     return out
 
 
```

### (a) test, tools/autopilot/test_routed_tier.py
```diff
--- a/test_routed_tier.py	2026-12-13 22:12:49.268010256 -0800
+++ tools/autopilot/test_routed_tier.py	2026-12-13 22:13:26.741609419 -0800
@@ -264,3 +264,19 @@
     assert other["routed"]
     T.drop_known_short(other, (set(), set()), {H: [H, "3", "x"]})
     assert not other["routed"] and "known short" in other["reason"]
+
+
+def test_pin_sweep_binds_by_inner_sha_when_the_result_carries_one(tmp_path):
+    # TALLY-HYGIENE 12-13: pins-scan evidence was bound to the database by file name only
+    d = tmp_path / T.PIN_SWEEP
+    d.mkdir(parents=True)
+    ok, legacy, wrong = "1" * 64, "2" * 64, "3" * 64
+    body = {"pin_shapes": 10, "shorts": 0}
+    (d / (ok + ".json")).write_text(json.dumps(dict(body, odb_sha256=ok)))
+    (d / (legacy + ".json")).write_text(json.dumps(body))
+    (d / (wrong + ".json")).write_text(json.dumps(dict(body, odb_sha256=ok)))         # content of another database under this name
+    info = {}
+    got = T.pin_sweep(tmp_path, binding=info)
+    assert set(got) == {ok, legacy}                         # a renamed / mismatched file is refused, a legacy file still counts
+    assert info == {"bound": [ok], "name_only": [legacy], "mismatch": [wrong]}
+    assert set(T.pin_sweep(tmp_path, bound_only=True)) == {ok}
```

### (b) tools/autopilot/merged_drc_gate.py
```diff
--- a/merged_drc_gate.py	2026-12-13 22:12:49.268010256 -0800
+++ b/merged_drc_gate.py	2026-12-13 22:13:05.288266348 -0800
@@ -50,7 +50,14 @@
         cutoff = as_utc(since)
     except ValueError:
         return False
-    return generated >= cutoff and bool(mgd_hard_macros(record))
+    # TALLY-HYGIENE 12-13: a stage-1 record of the 12-07 era has no corners / macro_libs, so mgd_hard_macros() cannot name a
+    # master and the record is blind (t74: 27 hard macros in the ODB, gate said not needed).  A record without any corners
+    # whose own PG census saw macros is treated as needing the check (it may only clear with a PASS row); generated-only
+    # macro designs clear it by a PASS row too, which is the conservative side.
+    rec = record if isinstance(record, dict) else {}
+    pg = rec.get("pg_connectivity") or (rec.get("checks") or {}).get("pg_connectivity") or {}
+    blind = not rec.get("corners") and isinstance(pg, dict) and int(pg.get("macros") or 0) > 0
+    return generated >= cutoff and (bool(mgd_hard_macros(record)) or blind)
 
 
 def _rows(path):
```

### (b) test, tools/autopilot/test_merged_drc_gate.py
```diff
--- a/test_merged_drc_gate.py	2026-12-13 22:12:49.268010256 -0800
+++ b/test_merged_drc_gate.py	2026-12-13 22:13:05.294266444 -0800
@@ -114,3 +114,16 @@
     exec(inspect.getsource(G.mgd_hard_macros) + inspect.getsource(G.mgd_needed), ns)
     assert ns["mgd_needed"](open_rec)
 
+
+
+def test_record_without_corners_but_with_pg_macros_is_blind_and_needs_the_check():
+    # TALLY-HYGIENE 12-13: t74 stage-1 record (12-07): no corners / macro_libs, pg_connectivity.macros 27
+    blind = {"generated": "2026-12-07T12:26:35+00:00", "tier": "ROUTED", "checks": {"pg_connectivity": {"verdict": "PASS", "macros": 27}}}
+    assert G.mgd_hard_macros(blind) == []
+    assert G.mgd_needed(blind)
+    assert not G.mgd_needed({"generated": "2026-12-07T12:26:35+00:00", "checks": {"pg_connectivity": {"macros": 0}}})
+    assert not G.mgd_needed(dict(blind, generated="2026-11-29T00:00:00+00:00"))      # before SINCE: unchanged
+    assert not G.mgd_needed(dict(blind, corners={"tt": {"macro_libs": []}}))          # a record with corners is judged by its libs
+    ns = {}
+    exec(inspect.getsource(G.mgd_hard_macros) + inspect.getsource(G.mgd_needed), ns)  # still self-contained
+    assert ns["mgd_needed"](blind)
```

### (d) tools/autopilot/stage1_tally.py
```diff
--- a/stage1_tally.py	2026-12-13 22:13:32.977709171 -0800
+++ tools/autopilot/stage1_tally.py	2026-12-13 22:13:43.758881652 -0800
@@ -631,7 +631,7 @@
 def published_text(rows, stamp, run, hashes, scanned, proven=None, viewable=None, unscanned=None):
     act = [r for r in rows if r["die"] != "HBM"]
     line = lambda f: "%d (%s)" % (sum(map(f, act)), ", ".join("%s %d" % (s, sum(r["die"] == s and f(r) for r in act)) for _, s in DIES[:4]))
-    return ("# THE published count (four dies; HBM parked, not included). One writer: tools/autopilot/stage1_tally.py under a lock.\n"
+    text = ("# THE published count (four dies; HBM parked, not included). One writer: tools/autopilot/stage1_tally.py under a lock.\n"
             "run %s written %s; sign-off counter scan %s\n"
             "HEADLINE (use this one): signed %d / routed %d (%s; clean routed, no mark: %d; block-pin short scan done: %s) across the four dies; of the signed: DRC proven %d / unknown %d / fail %d; routed under the current gate (no die-pad-hit label) %d of %d; signed units with no database %d; HBM parked, separate, not in the headline: signed %d\n"
             "SIGNED OFF (sign-off counter): %s\n"
@@ -653,6 +653,17 @@
                 sum(r["signed"] == "yes" for r in rows if r["die"] == "HBM"), line(lambda r: r["signed"] == "yes"), line(lambda r: r["stage1"] == "yes"),
                 *tally_marks.clean_counts(act), *tally_marks.alt_signed(act), *tally_marks.drc_fail_alt(act), *tally_marks.drc_fail_line(act), tally_marks.strict_drc_text(act).rstrip(chr(10)), tally_marks.no_readback_count(act),
                 " ".join("%s=%s" % kv for kv in hashes.items()))
+    # TALLY-HYGIENE 12-13: the headline had no "without columns" line (R64 item 16); owner 12-09 Option A keeps the columns counted
+    nodeck = {d: sum(1 for r in act if r["die"] == d and r["stage1"] == "yes" and r.get("unit", "").startswith("col_")
+                     and any(k in (r.get("mdrc_recheck") or "") for k in ("merged deck not run", "PRL table not loaded", "withdrawn")))
+              for _, d in DIES[:4]}
+    routed = sum(r["stage1"] == "yes" for r in act)
+    extra = ("ROUTED WITHOUT COLUMNS THAT HAVE NO VALID MERGED DECK (label, headline unchanged): %d of %d routed (%s)\n" % (
+        routed - sum(nodeck.values()), routed, ", ".join("%s %d" % (d, sum(1 for r in act if r["die"] == d and r["stage1"] == "yes") - n)
+                                                      for d, n in nodeck.items()
+                                                      if sum(1 for r in act if r["die"] == d and r["stage1"] == "yes"))))
+    marker = "CLEAN ROUTED, NO MARK:"
+    return text.replace(marker, extra + marker, 1)
 
 
 def held_note(lanes):
```

### (d) test, tools/autopilot/test_stage1_tally.py
```diff
--- a/test_stage1_tally.py	2026-12-13 22:12:49.268010256 -0800
+++ tools/autopilot/test_stage1_tally.py	2026-12-13 22:13:37.498781496 -0800
@@ -381,3 +381,14 @@
     assert rows[1]["signed_record"] == "other" and "different record" in rows[1]["signed_record_note"]
     assert rows[2]["signed_record"] == "same" and rows[2]["signed_record_note"] == ""
     assert rows[3]["signed_record"] == "" and rows[3]["signed_record_note"] == ""
+
+
+def test_published_count_has_a_without_columns_line():
+    # TALLY-HYGIENE 12-13 (R64 item 16): columns counted at routed with no valid merged deck are named in the headline block, count unchanged
+    rows = [dict(die="S81", unit="col_a", stage1="yes", signed="no", mdrc_recheck="merged deck not run"),
+            dict(die="S81", unit="col_b", stage1="yes", signed="no", mdrc_recheck="PRL table not loaded in the route"),
+            dict(die="S81", unit="leaf_t1", stage1="yes", signed="no", mdrc_recheck=""),
+            dict(die="QC", unit="cbf", stage1="yes", signed="no", mdrc_recheck="")]
+    txt = S.published_text(rows, "t", "r", {}, "s")
+    assert "ROUTED WITHOUT COLUMNS THAT HAVE NO VALID MERGED DECK (label, headline unchanged): 2 of 4 routed (S81 1, QC 1)" in txt
+    assert "routed 4" in txt or "/ routed 4" in txt                                 # headline number unchanged
```

### OPS-LANE 23:44 - NOTICE to all lanes and holder owners (COORD 12-14)
ot_input_holder only holds paths matching /srv/opentallas-scratch*/claude/<lane>/<dir>/...; a line that lists a lane dir itself (e.g. .../claude/<lane>) is silently dropped and protects nothing (this cost lepe_nh_mus to ot-sweep). List kit/KV dirs, not lane dirs. Any dir holding a routecut verdict or a result not yet written to a post: set .ot-keep-until in it now. A WARN-on-drop patch is prepared (evidence/OPS-LANE/input-holder-warn-1214.patch), not yet installed.
