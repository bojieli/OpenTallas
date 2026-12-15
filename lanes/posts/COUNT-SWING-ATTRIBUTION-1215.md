# COUNT-SWING-ATTRIBUTION-1215 (2026-12-15, ~01:20 PST)

Posted in response to REVIEW-R65 item #2 / REVIEW-R66 item #3 (OPS-LANE owed a per-unit
COUNT-CHANGES.tsv explanation for the S81/KV swing around PR #6's export_only() fix;
flagged again in R66 as still not posted). This is sourced directly from
`~/coord/lanes/COUNT-CHANGES.tsv` on intel2 (read live, not from any summary), restricted
to the window R65 actually compared: 2026-12-13 21:40 PST (R64's reading) through
2026-12-14 21:40-21:45 PST (R65's reading of 772/878).

**Correction to the framing that circulated tonight: there is no single run where S81
gained units in the same breath KV lost them, and the right net numbers are S81 +6 / KV -5,
not "S81 +5 / KV -19."** Details below.

## 1. The specific run named as "the re-tally after PR #6" is not the source of the swing

`run 1214192915-0ecfca21` (2026-12-14 19:29 PST, ~14 min after PR #6 merged at 19:15 PST)
contains exactly 21 rows in COUNT-CHANGES.tsv, **all losses** (`stage1 yes -> stage1 no`):
2 S81 units + 19 KV units. There is no S81 gain anywhere in this run - the "+5 S81 in the
same run as -19 KV" framing does not match what is actually logged for this run id.

Worse, this specific batch was transient: the **same 21 units flipped back** `no -> yes`
36 minutes later, in `run 1214201150-d2050c5c` (20:05 PST), each with reason "new record."
So run `1214192915-0ecfca21` by itself explains nothing about the day's final net - it was
reversed before the next hour was out.

## 2. The real net swing (R64's 12-13 21:40 reading -> R65's 12-14 21:40 reading)

Computed by taking every COUNT-CHANGES.tsv row in `[2026-12-13 21:40, 2026-12-14 21:45]`,
grouping by (die, unit), and comparing each unit's first `before` in that window to its
last `after`:

| die | gained (no->yes) | lost (yes->no) | net |
|---|---|---|---|
| S81 | 8 | 2 | **+6** |
| KV | 12 | 17 | **-5** |

(R65 read this as "+5 S81 / -5 KV" from the published headline arithmetic; the +6 here vs
R65's +5 is a 1-unit difference, almost certainly `gunit__t1` landing at 21:11 PST, right at
R65's own snapshot boundary - not a disagreement about mechanism.) **KV's real net is -5,
not -19.** The "-19" that circulated is the raw KV row count of the single 19:29 run (step
1 above), which is a different number from the net and which was itself reversed within the
hour - it should not be read as a persisting loss.

## 3. Unit-level attribution

**S81 gained (8), all unrelated to PR #6** - landed before PR #6 even merged (19:15 PST):
- `col_h10_r0_p4__t1__pvd8c0565f` - new record, 21:40 PST 12-13
- `col_h9_r0_p2__t1__cl9f71e63d__pv291547b4` - new record, 22:41 PST 12-13
- `col_h9_r0_p3__t1__cl0cd90c0e__pv4cfde03b` - new record, 22:41 PST 12-13
- `col_h10_r2__t1__cl99efd374__pv1619ecc6` - new record, 03:11 PST 12-14
- `gunit__t1` - new record, 21:11 PST 12-14
- `ot_s81sl_leaf__t3`, `ot_s81sl_leaf__t57`, `svc_hi_dsdv_svc_rs__t2_att` - all "counted at
  stage 1 with the plan row owed" (OWNER 12-13 outline rule, a tool-change recount), 01:16
  PST 12-14

**KV gained (12), also all unrelated to PR #6**:
- `kv3_hg_v1__r8dffc461a`, `kv3_hg_v1__r88f4bfb40`, `kv3_pv_v6n`,
  `kv3_pc__cl5a95b461__r85c02c25c`, `kv3_pv_v2`, `kv3_pv_v7`, `kv3_pv_v2n`, `kv3_pc_v3`,
  `kv3_hg_v1p4` - all "new record" (00:41-17:41 PST 12-14, before the fix)
- `kv3_hg_v1p2`, `kv3_hub_Eo`, `kv3_sys_c` - "counted at stage 1 ... outline rule owed,"
  01:16 PST 12-14 (same recount as the S81 three above)

**S81 lost (2) - directly attributable to PR #6**, finalized by `run 1214211841-3601bdc5`
(21:18 PST, 22 min before R65's snapshot; this run, not the named 19:29 run, is the one
whose losses actually stuck):
- `col_h10_r0_p1__t1__cl574cc59d__pvb095fa2f` - `KNOWN-DEFECT[C-ROUTE-DRC-REAL]`: merged
  deck / landing check fail (real DRC marker)
- `svc_hi_dsdv_svc_rs__t3_rs` - "no pin-pair scan of this database"

**KV lost (17) - directly attributable to PR #6**, same `1214211841-3601bdc5` run, all with
reason "KV PC database without a passing pcc / pcf clock pin check": `kv3_pc__cl254f2e73__
r872e39b5a`, `kv3_pc_v1__cl4ea58a5c__r828e1c2a5`, `r84d0332e1`, `r884969661`, `r8afe1e027`,
`r8c9cba7ae`, `r8ef700d7c`, and `kv3_pc_v1__cl7f648944__r817e6c402`, `r825eb3cd0`,
`r8422a4b86`, `r87bd89c1f`, `r8898d69cf`, `r8b2213035`, `r8c6505067`, `r8d9b5d53e`,
`r8e08b358d`, `r8e7d31598` (17 total).

The loss-side reasons are exactly the two real gates R65 item #1 named as being silently
granted `stage1=yes` by the `export_only()` allowlist bug (the KV PC clock-pin check and
"no pin-pair scan of this database"), plus the real merged-deck DRC check. PR #6 (merged
19:15 PST) is what made these losses stick where they previously leaked through.

## 4. Conclusion: not zero-sum, not one event - two unrelated things that landed the same day

The S81 gain and the KV loss are **not causally linked and do not net to zero**. The gain
side (new routed databases landing on their own schedule, plus the separate 12-13
OWNER outline-rule recount applied at 01:16 PST) would have happened with or without PR #6.
The loss side is PR #6 closing a real count-integrity leak on two named gates. They happened
to land in the same ~24h window and partially offset in the published total (roughly +6 and
-5), which is why the headline (772, now 794 again - see #5) looked stable while hiding a
real discontinuity underneath, exactly as R65 #2 worried. There is no missing "which unit
caused which" story beyond what's listed above - every gained and lost unit in the window is
named above with its real reason.

## 5. New finding surfaced while checking this: the loss-side gate outputs are flapping, live

The same KV-PC-clock-pin-check / S81 route-DRC-and-pin-pair-scan units did not fail once and
stay failed. They flapped: failed at 19:29 PST (step 1), recovered at 20:05 PST, failed again
at 21:18 PST (the run R65's 21:40 snapshot actually reflects), and as of the latest run on
disk right now (`1215011144-224195a0`, 01:05 PST) several of the same units (`col_h9_r0_p2`,
`col_h10_r0_p1`, `kv3_pc__cl5a95b461__r882954158`, `kv3_pc_v1__cl4ea58a5c__r877307f5d`) have
flipped back to "new record" / yes again - current PUBLISHED-COUNT.txt (01:05 PST) now reads
routed 794/878 (S81 423, KV 145), not 772. This looks less like a one-time PR #6 effect and
more like `lanes/PCCLK-CHECK.tsv` and `lanes/COLUMN-DECK.tsv` (the two source files these
gates read) being rewritten/raced by another lane during the tally scan, producing
intermittent false negatives on an otherwise-correct gate. Flagging for **OPS-LANE** /
whoever owns PCCLK-CHECK.tsv and COLUMN-DECK.tsv: the same ~19 units going yes/no/yes/no/yes
within 4 hours on an unchanged physical database is itself worth a stability check, separate
from and in addition to the count-integrity question this post was asked to close out.

---
Sourced entirely from live reads of `~/coord/lanes/COUNT-CHANGES.tsv` (978 lines as of this
post) and `~/coord/lanes/PUBLISHED-COUNT.txt` on intel2. No host state changed to produce
this post; read-only.
