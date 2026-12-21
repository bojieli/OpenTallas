"""SIGN-QC-HEAD-R2 R92 L05: author table for every row of SIGNED-DRC-SWEEP2 results.tsv + results-s81-other-lane.tsv,
and per-DATABASE reconciliation of the HEAD/QC sweep state against STAGE1-TALLY (signed rows, odb_sha256 column)."""
import csv, glob, json, os, sys
from collections import Counter, defaultdict
W = '/tmp/sqh2/r92a'
H = os.path.expanduser('~/sweep2')
C = os.path.expanduser('~/codex1220')

def rows(p):
    out = []
    for i, r in enumerate(csv.reader(open(p), delimiter='\t'), 1):
        if r and not r[0].startswith('#') and len(r) >= 5:
            out.append((i, r))
    return out

# todo membership: (unit, sha) -> todo file names
todo = defaultdict(set)
for p in glob.glob(H + '/todo*.tsv') + glob.glob(W + '/hub_*todo*.tsv'):
    for r in csv.reader(open(p), delimiter='\t'):
        if len(r) >= 2 and len(r[1]) == 64:
            todo[(r[0], r[1])].add(os.path.basename(p))

# Codex result sources (sha -> path)
codex = {}
pats = [C + '/closure/advisory/frozen/r*/markers/*/*/result.json', C + '/closure/advisory/revised/*/markers/*/*/result.json',
        C + '/closure/kvunknown/*/truth.json', C + '/closure/advisory/rerun/*/drc.json', C + '/closure/advisory/remote/*/drc.json']
for pat in pats:
    for f in glob.glob(pat):
        try:
            s = json.load(open(f)).get('odb_sha256')
        except Exception:
            continue
        if s:
            codex.setdefault(s, f.replace(C, '~/codex1220'))
for p in glob.glob(C + '/*/results.tsv') + glob.glob(C + '/*/*/results.tsv'):
    for r in csv.reader(open(p), delimiter='\t'):
        if len(r) >= 2 and len(r[1]) == 64:
            codex.setdefault(r[1], p.replace(C, '~/codex1220'))
codex.setdefault('ee80414b943db3e6da3bb7b708e1c0ac652515b43e0ae56b52ce1c5b4d6a0970', 'hub lanes/evidence/CODEX-R88-1220/QC517-truth.tgz')

hubm = set(l.strip()[:-len('/result.json')] for l in open(W + '/hub_markers.txt'))
mstat = {}
for r in csv.reader(open(W + '/hub_results_markers.tsv'), delimiter='\t'):
    if len(r) >= 3:
        mstat[(r[0], r[1])] = r[2]
for r in csv.reader(open(H + '/results_markers.tsv'), delimiter='\t'):
    if len(r) >= 3:
        mstat[(r[0], r[1])] = r[2]
blame = {'results.tsv': [l.rstrip('\n').split('\t') for l in open(W + '/blame_results.tsv')],
         'results-s81-other-lane.tsv': [l.rstrip('\n').split('\t') for l in open(W + '/blame_other.tsv')]}

def author(fname, u, s, t):
    if fname == 'results-s81-other-lane.tsv':
        return 'S81-SIGNOFF-OTHER-LANE (own mirror file)', 'its own drc_truth runs'
    tf = todo.get((u, s), set())
    mine = sorted(x for x in tf if 'sqh2' in x)
    if s in codex:
        return 'Codex', codex[s]
    if mine:
        return 'SIGN-QC-HEAD-R2', ','.join(mine)
    if tf:
        return 'pre-12-17 SIGNED-DRC-SWEEP2 drivers (before SIGN-QC-HEAD-R2 took the sweep)', ','.join(sorted(tf))
    return 'UNATTRIBUTED (no todo / Codex source; see commit)', ''

out = [['file', 'line', 'unit', 'sha256', 'status', 'real', 'markers', 'time', 'host', 'author', 'author_evidence',
        'harvest_path', 'judge', 'hub_commit', 'hub_commit_summary']]
allrows = []
for fname in ('results.tsv', 'results-s81-other-lane.tsv'):
    bl = blame[fname]
    for i, r in rows(W + '/hub_' + fname):
        u, s = r[0], r[1]
        st, real, tot, t = r[2], r[3], r[4], r[5] if len(r) > 5 else ''
        host = r[10] if len(r) > 10 else ''
        a, ev = author(fname, u, s, t)
        key = f'{u}/{s[:12]}'
        if key in hubm:
            hp = 'intel2:~/coord/lanes/evidence/SIGNED-DRC-SWEEP2/markers/' + key + '/result.json'
            judge = 'harvest_v2 judged (result.json)'
        else:
            hp = 'NONE (results_markers: ' + mstat.get((u, s), 'no entry') + ')'
            judge = 'UNJUDGED: drc_truth row count only'
        b = bl[i - 1] if i - 1 < len(bl) else ['', '', '']
        out.append([fname, str(i), u, s, st, real, tot, t, host, a, ev, hp, judge, b[0][:12], b[2][:90]])
        allrows.append((fname, i, u, s, st, real, t))
w = csv.writer(open(W + '/AUTHOR-TABLE.tsv', 'w'), delimiter='\t', lineterminator='\n')
w.writerows(out)
c = Counter((o[0], o[9], o[12].split(' ')[0]) for o in out[1:])
for k, v in sorted(c.items()):
    print(v, *k, sep='\t')

# per-database reconciliation
latest = {}
for fname, i, u, s, st, real, t in allrows:
    if st != 'OK':
        continue
    if s not in latest or t >= latest[s][2]:
        latest[s] = (real, u, t, fname)
tal = [r for r in csv.reader(open(W + '/tally.tsv'), delimiter='\t') if len(r) > 8 and r[0] in ('HEAD', 'QC')]
rec = [['die', 'unit', 'signed', 'odb_sha256', 'sweep_state_by_db', 'real', 'row_unit_name', 'row_file', 'judged']]
cnt = Counter()
for r in tal:
    die, u, signed, s = r[0], r[1], r[5], r[8]
    if signed != 'yes':
        continue
    if s in latest:
        real, ru, t, fn = latest[s]
        state = 'proven' if real == '0' else 'fail'
        j = 'yes' if f'{ru}/{s[:12]}' in hubm else 'no'
    else:
        state, real, ru, fn, j = 'unknown', '', '', '', ''
    cnt[(die, state)] += 1
    rec.append([die, u, signed, s, state, real, ru, fn, j])
w = csv.writer(open(W + '/RECONCILE-BY-DB.tsv', 'w'), delimiter='\t', lineterminator='\n')
w.writerows(rec)
for d in ('HEAD', 'QC'):
    print('BYDB', d, 'proven', cnt[(d, 'proven')], 'fail', cnt[(d, 'fail')], 'unknown', cnt[(d, 'unknown')])
