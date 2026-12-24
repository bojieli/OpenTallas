# die_fit_row: DIE-FIT row for a QC unit (COUNT-AUDIT, 1224)
Tool: tools/die_plan/die_fit_row.py (rt/current/tools, run with python3 -I). Dry run by default; --write appends to --file.

1. Pin dump: PIN-GAP BTERM dump of the db (new format, BTERM name in col 2) in lanes/evidence/PIN-GAP/dumps/<unit>-<sha12>.tsv with .DB_SHA256.txt; its sha must equal the db sha.
2. Convert to pin json: python3 /tmp/ca_cl3.py <dump.tsv> <pins.json> <dbsha64> <outline_w> <outline_h>   (outline from the plan ports entry: P[unit]["outline"]); copy ca_cl3.py from COUNT-AUDIT/ if /tmp lacks it.
3. Ports file: ports json.gz made from the PLAN to compare against (not an older plan: the clkref file in /dev/shm/ca_clk is from generator 8d92873b, NOT 62730cdf). Entry per unit with "outline" and the port positions.
4. Run (QC units always die QC):
   python3 -I $T/die_plan/die_fit_row.py QC <unit> <dbsha64> --ports <ports.json.gz> --pins <pins.json> \
     --tally lanes/STAGE1-TALLY.tsv --candidates lanes/CANDIDATES-WAITING.tsv \
     --index ~/.local/state/fleet-viz/agidock_archive_index.json --slot-outlines lanes/SLOT-OUTLINES.tsv \
     --file lanes/DIE-FIT.tsv [--write]
   The sha must be a counted db in the tally or a candidate in CANDIDATES-WAITING / the archive index. FITS/no-fit comes from the tool; no hand-written rows, no position fallback.
5. Dry run on a scratch copy of DIE-FIT.tsv first (--file /dev/shm/...), then live with backup. A changed verdict on an existing row is a row replacement, only from a full dump with matching sha.
Batch wrapper: /tmp/ca_b1.py [sha12...] (reads PIN-GAP dumps/TABLE-1224.tsv).
- DEFAULT (COORD 12-24): QC rows use plan 62730cdf ports, sha d4fc07738b49 (copy: lanes/evidence/RECIPES/ports_QC_62730cdf.json.gz); not ports_QC_clkref (8d92873b). Rerun die_fit_row.py stale for all rows when DIE-QC2 delivers the corrected plan.
