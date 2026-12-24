#!/usr/bin/env python3
"""COUNT-AUDIT pre-write check: every DRC-EDGE-WAIVER row in force must have no 'DRC FAIL:' in the unit's die_obligation
(tally_marks.drc_state fails on that text whatever the sweep says). Also prints each waiver row's drc_state.
usage: python3 -I waiver_obl_check.py [lanes_dir]   exit 1 if any row is in force but still fails."""
import csv, sys
sys.path.insert(0, '/srv/opentallas-scratch2/claude/rt/current/tools/autopilot'); csv.field_size_limit(10**9)
import tally_marks as t
H = (sys.argv[1] if len(sys.argv) > 1 else '/home/ubuntu/coord/lanes').rstrip('/') + '/'
rows = list(csv.DictReader((l for l in open(H + 'STAGE1-TALLY.tsv') if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))
t.set_sweep(H, rows)
obl = {}
for l in open(H + 'DIE-OBLIGATION.tsv'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 3 and not l.startswith('#'): obl[(f[0], f[1])] = f[2]
bad = 0
by = {(r['die'], r['unit']): r for r in rows}
for (sha, n) in sorted(t._EDGE.items()):
    hits = [k for k, r in by.items() if r['odb_sha256'] == sha]
    if not hits: print('NOT-COUNTED-DB', sha[:12], 'edge row in force but the counted db of no unit'); continue
    for k in hits:
        r = by[k]; st = t.drc_state(r); text = r['die_obligation'] or ''
        flag = 'DRC FAIL:' in text
        print(('BAD  ' if (flag or st != 'proven') else 'ok   '), k, 'drc', st, 'obligation-has-DRC-FAIL' if flag else '')
        bad += 1 if (flag or st != 'proven') else 0
print('waiver rows in force:', len(t._EDGE), 'not proven / carrying DRC FAIL text:', bad, 'refused rows:', t._EDGE_BAD)
sys.exit(1 if bad else 0)
