# COUNT-AUDIT P0 - the 19:05 unlogged drop (signed 412->407, routed 816->812), 2026-12-16 19:40 PST

Read-only. No ledger written. EXTRACTED unless marked.

## The four units
All S81, owner S81-SVC, hard cores of module ot_hdc_v41x_attn_tr_x (outline 60.48x259.2), now "stage 1 no / signed no / stage unknown" in STAGE1-TALLY.tsv (S81 remaining 48 -> 52, owner S81-SVC 19 -> 23, "unknown 4" in "S81 remaining by furthest stage"):

| old unit key (counted, signed) | db | new unit key (not counted) | pins file (inputs/core_pins/) |
|---|---|---|---|
| ot_hdc_v41x_attn_tr_x#60.48x259.2/68272e2badc5bb26 | 4889224bfc96 | .../file-f26bdfaf7e18 | prov1119_ot_hdc_v41x_attn_tr_x_xoff16.json |
| .../8ef509b60c09476d | 363b6f50f8e3 | .../file-e50be749f750 | ..._xoff0.json |
| .../b90986717a7052f0 | 95a37e0cd906 | .../file-e63b55546e4b | ..._xoff24.json |
| .../d823c1b1a6d103cd | 535da5d19c53 | .../file-9533b764b5f1 | ..._xoff8.json |

Pairing: old key -> db -> archive path in SIGNED-VERIFIED.tsv (..._xoff16__h8_1119__ax_4889224bfc...); new key -> pins file in the plan cache. The 5th signed loss is dsdv_bksel_q (19:10 COUNT-CHANGES row, "no hold row on the earlier database ac34039bf1b1: reason not recorded"): signed -5 = 4 + bksel_q; routed -4 = the 4.

## Cause: a unit-key rename in the plan cache, not a hold, exclusion or lost record
- The 4 units had signed, verified records (SIGNED-VERIFIED.tsv PASS rows; SHORT-SCAN.tsv short scans 0 on the db shas) under ids keyed by a 16-hex pins hash.
- tools/fleet/release_tree_plan.py:1471: `cache[pf] = (pins_sha(r), r) if r else ('file:%s' % pf, None)`, and line 1506 `tag = ps if not ps.startswith('file:') else 'file-' + ...`. When a hard core's pins file cannot be read, its design id becomes `file-<12 hex of the file name>` instead of the pins hash. The same cores get a NEW id, nothing matches their old records, and they fall out of routed and signed.
- Live cache ~/.local/state/fleet-viz/release_tree_plan_cache.json (19:16): plan s81/plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json has 72 designs, exactly 4 with `file-` keys (all other plans: 0), carrying pins_sha "file:inputs/core_pins/prov1119_..._xoff{0,8,16,24}.json". The 12-12 backup of the cache (.pre_s81_3sign_fix_1212) has the same 4 designs under the hex keys above.
- Why the files are unreadable: the cache materializes the plan from plan_src = physical/die_plan/s81/plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json.gz and reads inputs/core_pins/<file> beside it (release_tree_plan._read, line 1445). That .gz is the artefact PR #88 committed (merged 02:37Z = 18:37 PST). The four prov1119_* files are NOT in git: origin/main physical/die_plan/s81/inputs/core_pins/ has 116 entries, none prov1119, and no commit touched them. On the hub they exist only at /srv/opentallas-scratch2/claude/S81-INT-R3/formG/source_s81_formG2g_nonsvc_1203/physical/die_plan/s81/inputs/core_pins/ (183 KB each, mtime 11-20 01:30). Before #88 the plan was resolved from a host copy that had them.
- Timeline: #88 merged 18:37; the 18:41 tally ran under rt 8f0bce7f9a01 with the earlier plan cache; rt/current moved 8f0bce7f9a01 -> a315866a827d at 18:51:30 (rt/history.log); the 19:05 run is the first on the new tree, and STAGE1-SERIES shows the step there (S81 426->422, signed 118->113).
- Rules unchanged: release_tree_plan.py and stage1_tally.py are byte-identical between rt 8f0bce7f9a01 and a315866a827d. #85, #89, #93 (abstract_exact, frame_shift, plan_prov) touch none of this. 
- NOT VERIFIED: I did not re-run the plan build (it writes the cache). The link "the cache now resolves the committed #88 .gz and cannot find the four pins files" rests on plan_src in the live cache plus their absence from git.
- Why COUNT-CHANGES is silent: the ledger compares units by id; the old ids left the plan and the new ids never had a row, so no unit "changed state". Any plan-key rename on any die has this blind spot.

## Proposed change (COORD to rule; nothing written by me)
1. Fix the input, not the count: commit prov1119_ot_hdc_v41x_attn_tr_x_xoff{0,8,16,24}.json to physical/die_plan/s81/inputs/core_pins/ (copy from the hub path above after checking sha256), so the committed plan reads them and the old 16-hex ids return with their existing signed records. Owner: S81 plan owner / COORD. I can prepare the PR in an isolated worktree on request.
2. Guard: the tally refuses to publish (or writes a "unit left the plan" row to COUNT-CHANGES) when a unit id counted in the previous run vanishes from the plan without a mapping row.
3. Until fixed: footnote 407 / 812 as "four S81 SVC cores missing through a plan-key rename; true 412 / 816".
