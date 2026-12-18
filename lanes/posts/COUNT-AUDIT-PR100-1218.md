# COUNT-AUDIT on PR #100 (odb_short_scan macro-pin contact), 12-18, read-only

Author: PR #100 is by the shared GitHub identity bojieli (commits "Bojie Li"); branch claude/macro-pin-contact-1216; the body says it closes the verification gap of issue #96 (CFG7-CLOCK-OPEN), so the lane is probably STACK-TOOLS (NOT VERIFIED: nothing in the PR names the lane). I am not the author.

## What I could measure (live evidence, tally 12-18 07:xx; script exposure100.py)
- Counted units (stage 1, four dies): 713 have a pin-sweep result, 113 have none (S81 45, QC 29, KV 39). ALL 713 results carry scanner_version = None (scanned before #132); with SCANNER_VERSION 2 every one of them is a re-scan candidate.
- Exposure to the new check (stats.macros > 0, i.e. macro pins on routed nets): 231 of 713 (S81 204, QC 13, KV 10, HEAD 4); 482 have no macro instances and cannot be affected. Of the 231, 15 are signed (QC 10, HEAD 3, S81 1, KV 1). 213 of them already carry a macro_pin_landing record.
- HOW MANY WOULD FLIP: NOT MEASURABLE read-only. The new verdict is computed from the routed database (wire touching the macro pin's own metal); no stored result holds it. Only a scan run of the new scanner on the 231 exposed databases answers it (the 713 stored results cannot).

## How a flip reaches the count (read from main, routed_tier/stage1_tally)
1. Pin-sweep results (evidence/LAYERS2/pinsweep/results): routed_tier.pin_sweep reads only `pin_shapes` and `shorts`. open_no_contact is a new stats key and does not change `shorts`, so a re-scan through the sweep channel moves NO tally number and writes no COUNT-CHANGES row; it only exits non-zero under --fail-exit.
2. Sign-off records: signoff.short_scan_result turns the record's short_scan verdict to FAIL on open_no_contact. Stored record bodies are not rewritten; only a NEW record (re-sign, re-export) is affected. In the tally, drop_unswept accepts a record only with short_scan verdict PASS: a new FAIL record is dropped with the reason text "no pin-pair scan of this database" (misleading for an open-pin FAIL), and the unit keeps its count only if another undropped record exists. Any such loss would appear as a COUNT-CHANGES row with that misleading reason.
3. So: counted numbers cannot move at merge time; they can move later, unit by unit, when an exposed unit gets a new record. Re-scanning all 713 does not itself flip anything in the tally.

## Requests for the PR (I did not edit it)
- Body: add the KNOWN LIMIT sentence COORD asked for: a macro pin abutted to a block pin, cell pin, BTerm or PG metal is not recognised and can still read open (already in CONTACT_LIMIT; state it in the PR text). Add the measured exposure above (231 of 713; 15 signed) and "flips unmeasured; the scan run on the 231 is the measurement".
- Suggest: run the new scanner once, report-only, on the 231 exposed counted databases (the AGIdock/fleet copies in the disk lane's census) BEFORE merge; the count of open_no_contact > 0 is the flip number, and abutted_unjudged is the false-open suspect class.
- Suggest (tally side, mine, small PR on request): when a record's short_scan FAIL reason is macro_pin_contact, carry a distinct reason text instead of "no pin-pair scan of this database", so a COUNT-CHANGES row names the cause.
