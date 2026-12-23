# Kitless sign-off recipe (SIGN-HEAD 12-23): sign-off of a routed database whose original kit is gone

Repo tools: tools/die_plan/kitless.py (kit rebuild), kitless_lint_donor.py (regenerates the plan context and requires the donor SDC to reproduce exactly), signoff.py, sdc_lint.py, route_bind.py, drc_truth.py.
The scratch scripts named below (ctx_from_plan.py, pscan.py, pd.tcl, drv_e6.sh, tA.sh) hardcode scratch paths and stay on the hub (lanes/evidence/SIGN-HEAD/RECIPE-KITLESS/); they are not repository code.
kitless.py insertion bound (12-23): the bound the archived record STATES is used, FF or TT by name: policy.insertion_bound {tt, ff, tol}; or, for a record signed on the FF bound (ff_vclk bound-ff, insertion_bound null), policy.ff_vclk_bound_ps. If only the FF bound is stated, the TT bound is read from the golden SDC's single vclk `set_clock_latency -source`; zero or several values: refused. Only a TT bound stated (no FF): refused. Neither stated: refused.
sdc_lint.json carries `insertion_ps_source` ("record", or "post-route SDC"/"golden SDC" when the TT latency was read from the SDC); signoff.py prints the lint mode as "TT latency check NOT INDEPENDENT" then. The independent proof for such a kit is the CONTROL: the record's TT and FF numbers reproduced on the counted database with the same kit (required, section 4 gate 8).

Honest scope. I never SIGNED he_epc. For he_epc I ran only a CONTROL (post of 12-22 04:19 PST: archived 6_final.sdc sha 7e4e43af68c70dac,
OT_NOMCAP=0, original db 63bb24d399d3: TT sdc max/min 14.59/14.18, FF sdc max 132.09 / min -72.57, 956 FF violating ends, all equal to the record;
FF std_min -14.72 vs record +2.3 unexplained). Verdict was NOT SIGNED (drc not run, sdc_provenance post-route SDC) and sdc_lint was NOT RUN for he_epc.
What follows is the method I used for he_epc/dchn controls and for the signed hd_ctl_n 00c6f465f52b and hd_host_n 9553addef084 packages.

## 0. Inputs you need
- counted odb + FULL sha (tally col 9) from the archive: ssh -i ~/.ssh/agidock_ot -o IdentitiesOnly=yes -o ControlPath=none -o BatchMode=yes ubuntu@155.103.253.53, /archive/opentallas-signed-1114/<die>/<unit>[__ax_<sha10>]/6_final.odb ; verify sha256sum.
- the archived folder: signoff.json (always), 6_final.v, 6_final.spef.zst (often), 6_final.sdc (post-route, often), constraint.sdc (rare), sdc_lint.json / face_guard.json / pins.json (rare). `ls` it first.
- an SDC (section 1), macro libs by name (--macro-root: a donor kit's macros/, the exported dir, DIE-S1-OTHERS/headcnt_kit/rt/physical/asap7_memory_macros_v2).
- the rt: RT=$(readlink -f /srv/opentallas-scratch2/claude/rt/current); tools are $RT/tools/die_plan/{kitless.py,signoff.py,sdc_lint.py,route_bind.py,drc_truth.py}.

## 1. Which constraint file (the deciding question)
A. Golden constraint.sdc whose sha is proven the unit's own (equal to the sha in an archived kit/export dir, or exact regeneration from the plan): COORD accepts it.
   Found for hd_host_e (26cbd572), hd_mesh (bd9b515c), hd_serdes (c94d9028), hd_ctl_n (eec2d140). Donor dirs searched by sha with find -name constraint.sdc|sdc_lint.json -path "*<unit>*" (maxdepth 9) | sha256sum, per host.
B. Fallback (COORD 12-22, owner 12-12 answer 3): the exact-sha archived 6_final.sdc (post-route SDC, also in the hub SDC-BANK, index SDC-BANK-INDEX.tsv). Then:
   kitless.py ... --allow-postroute-sdc  (writes POSTROUTE_SDC.json; the record gets sdc_provenance "post-route SDC, not golden" and is NOT SIGNED by itself)
   + a CONTROL run of the same kit on the ORIGINAL (counted) odb must match the archived record within ~5 ps on every corner number
   + COORD writes the row in SDC-PROVENANCE-WAIVER.tsv. Only then may the repaired db count.
C. Nothing survives (lep_pair: kit dir gone, archive folder has no sdc; only a post-route 6_final.sdc in older sha folders): owner question 4.

## 2. Build the kit (kitless.py)
cd $D; python3 -I $RT/tools/die_plan/kitless.py --unit U --odb $D/base.odb --sha FULLSHA --out $D/kit --export-root $D/exp --donor <donor kit dir> --donor <exported dir> --macro-root <dir> [--macro-root ...] [--allow-postroute-sdc]
 ($D/exp/<die>/<unit>__ax_<sha10> = archive folder copy; an empty --macro-root list gives macros/ empty: fine when the record lists no macro libs.)
- without a donor sdc_lint.json kitless WRITES one from the archived signoff.json (insertion bound, ports). That file is HAND-WRITTEN class = evidence only (COORD).
- no display/plan_pins.json in the archive: kitless then has no pins.json ("short_scan: pins expected: unknown, pin count not gated"). Replace that gate with my own pin scan against the plan pins (section 4); I did not find a file that stands in for plan_pins.json inside the kit.
- base/6_final.spef: use the archived one ONLY for the control on the original db. For a repaired db delete it so signoff extracts (rcx, both corners).

## 3. Sign-off command (control and repaired are the same)
ot-run --hosts HOST --dir $D --mem 48 --threads 8 -- env OT_NOMCAP=0 OT_AUTO_EXPORT=0 OT_EXPORT_DIE=<die> OT_EXPORT_ELEMENT=<unit> OT_EXPORT_KIND=<t|c> python3 -I $RT/tools/die_plan/signoff.py run --kit $D/kit --base $D/kit/base --name <name> --out $D/so
 OT_NOMCAP=0 was needed for he_epc and dchn to reproduce the record (record is pre-r708). Check it per unit on the control, do not assume.
 Report: TT setup, FF INTERNAL hold (internal_hold.wns_ps / violators), FF port-start hold only as "port-start hold N ps, K ends" (never "internal").
 Export only after COORD word: signoff.auto_export_enqueue with OT_EXPORT_DIE/ELEMENT/KIND; the hub drain writes the INDEX row.

## 4. Gates that must pass (a result = sha-bound record + measured numbers)
1 base sha equals the counted full sha (sha256sum both ends).
2 repair only from the COUNTED db + merged plan (all rounds' ripped nets + obstructions); route_bind base = counted db (drv_e6.sh is the template: driver steps A..F).
3 fresh drc_truth on the final restored db, no OT_DRC_TRUTH_LOAD_BOX: real 0 with the accepted tool (61cc00834b7b at 12-23). tA.sh = drc_truth only.
4 short scan (eco_route_gate) shorts 0; netdiff vs counted is a subset of the planned nets (subset.py in HEAD-DRC-FIX work); near_scan.py on changed nets.
5 route_bind check OK, obstructions listed = design count (temporary obstructions removed: 0 left).
6 pin scan: dump PIN lines with pd.tcl, run pscan.py (uses pin_gap_rules.py from PIN-GAP) -> 0 violations (hd_ctl_n: 0 of 2649 pin boxes).
7 sdc_lint with a PLAN-derived context, not the donor's: python3 ctx_from_plan.py (hub evidence/SIGN-HEAD) computes ctx=sdc_lint.kit_context(schema.Plan(raw), unit), errs=sdc_lint.lint(sdc_text, **ctx). Needs sys.path tools/die_plan, tools/autopilot, tools, plus sink_bins_*.json of the plan.
   Plan of record for HEAD = DIE-HEAD plan_vt2_d.json sha a539f305a9bc (intel3 DIE-HEAD/real5/); sink bins tgz hub lanes/work/DIE-HEAD/sink_bins_plan_a539.tgz (sha c945439b3cba). Found by asking DIE-HEAD which plan produced the counted kit generation; other dies need their own plan owner, I do not know it.
   Then compare context fields donor vs plan (ctxdiff.tsv): hd_ctl_n 24/24 equal, hd_host_n 22/22 equal, hd_tile 67 errors (SDC tap windows differ from plan).
   Real sdc_lint.py KITDIR must also print SDC_LINT PASS errors 0.
8 control on the original db within ~5 ps of the record (only differences named), then waiver row by COORD (route B) and owner yes where a question is open.
9 clock-spot check (die_bays.py + die spot list) old vs new when the unit has die spots.

## 5. Scripts (hub evidence/SIGN-HEAD/RECIPE-KITLESS/)
ctx_from_plan.py (also one level up), ctx.py, lint_tile.py (lint with plan context), pscan.py + pd.tcl + pin_gap_rules.py (pin scan), drv_e6.sh (counted-base repair driver A..F), tA.sh (drc_truth only on a counted copy).
Not included: the he_epc kit and control dir (epyc7 SIGN-HEAD/ot_s81hd_he_epc/ctl/so, may be swept).
