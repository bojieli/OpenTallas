"""Per-type blocker table for the Explorer 'Blockers' view (lane TABLE-AUTO writes the files hourly, read-only here).

Files (directory $EXPLORER_BLOCKERS_DIR, default <state>/blockers):
  CLASS-OWNERS.tsv  one row per unsigned type (header row = column names; first line may be a '# ...' comment)
  SUMMARY.txt       the 'PROBLEMS FIRST' text: refresh time, counts per die and blocker class with the delta, changed-since list
The API answer always has a `state`: ok | empty | missing | unreadable, with a `message` the view shows verbatim."""
import csv, datetime, io, os, pathlib, re

TSV, SUM, LIVE, MAP = 'CLASS-OWNERS.tsv', 'SUMMARY.txt', 'LIVE-LANES.tsv', 'live_map.tsv'
QUIET_H = 12   # a live lane with no post for this long is shown as quiet (still a live lane)
# columns the table shows; the others ride along for the detail panel
COLS = ('die', 'type', 'class', 'owner_lane', 'owner_state', 'changed_since_last_refresh', 'last_change')


def blockers_dir(state):
    return pathlib.Path(os.environ.get('EXPLORER_BLOCKERS_DIR') or (pathlib.Path(state) / 'blockers'))


def parse_tsv(text):
    lines = [x for x in text.splitlines() if x.strip() and not x.startswith('#')]
    if not lines: return [], None
    rd = csv.reader(io.StringIO('\n'.join(lines)), delimiter='\t', quoting=csv.QUOTE_NONE)
    head = next(rd); rows = []
    for r in rd:
        r = r + [''] * (len(head) - len(r))
        rows.append({k: v for k, v in zip(head, r)})
    comment = next((x[1:].strip() for x in text.splitlines() if x.startswith('#')), None)
    return rows, comment


def parse_summary(text):
    """tolerant: whatever of the known lines is found is returned; the raw text is always kept by the caller"""
    o = dict(refresh=None, previous=None, type_status=None, unsigned=None, unsigned_prev=None, dies=[], changed=None, changed_kinds={}, notes=[])
    m = re.search(r'refresh (\S+ \S+(?: \w+)?); previous (\S+ \S+(?: \w+)?)(?:; TYPE-STATUS (\S+ \S+(?: \w+)?))?\)', text)
    if m: o['refresh'], o['previous'], o['type_status'] = m.group(1), m.group(2), m.group(3)
    m = re.search(r'Unsigned rows (\d+) now vs (\d+) previous', text)
    if m: o['unsigned'], o['unsigned_prev'] = int(m.group(1)), int(m.group(2))
    cur = None
    for ln in text.splitlines():
        m = re.match(r'^  (\w+): (\d+) unsigned(?: \((.*)\))?\s*$', ln)
        if m: cur = dict(die=m.group(1), unsigned=int(m.group(2)), note=m.group(3), classes=[]); o['dies'].append(cur); continue
        m = re.match(r'^    (\S.*?)\s+(\d+)\s+\(([+-]?\d+)\)\s*$', ln)
        if m and cur is not None: cur['classes'].append(dict(cls=m.group(1), count=int(m.group(2)), delta=int(m.group(3)))); continue
        if not ln.startswith(' '): cur = None
        m = re.match(r'^Changed since last refresh: (\d+) rows?;?\s*(.*)$', ln)
        if m:
            o['changed'] = int(m.group(1))
            for k, v in re.findall(r"'([^']+)': (\d+)", m.group(2)): o['changed_kinds'][k] = int(v)
        elif ln.startswith(('Ownerless', 'Measured vs', 'Rows that left')): o['notes'].append(ln)
    return o


def _tsv_rows(path):
    """-> list of dicts of a '#'-commented TSV with a header row; None when the file is not there"""
    try: text = pathlib.Path(path).read_text(encoding='utf-8', errors='replace')
    except OSError: return None
    return parse_tsv(text)[0]


def _post_age_h(s, now):
    try:
        from zoneinfo import ZoneInfo
        t = datetime.datetime.strptime(str(s).strip()[:16], '%Y-%m-%d %H:%M').replace(tzinfo=ZoneInfo('America/Los_Angeles'))
        return max(0.0, (now - t.timestamp()) / 3600.0)
    except Exception: return None


def live_join(rows, live, rules, now=None):
    """Live lane of each row: the lanes named by the COORD map (live_map.tsv: field, regex, lanes) plus the row's own table owner when
    LIVE-LANES.tsv lists it as live.  Integrator lanes (their `integrator` column equals their name) are not a cover: they cover 'all classes'.
    Sets row['live_lanes'] = [{lane, last_post, age_h, listed, via}], row['live_lane'] = text; returns the counts for the header."""
    now = now or __import__('time').time()
    L = {x.get('lane', ''): x for x in live if x.get('lane')}
    comp = []
    for r in rules:
        try: comp.append((r.get('field', 'any').strip() or 'any', re.compile(r.get('regex', ''), re.I), [x.strip() for x in r.get('lanes', '').split(',') if x.strip()], r.get('note', '')))
        except re.error: continue
    cnt = dict(rows=0, covered=0, ownerless=0, by_die={}, table_owner_ownerless=0, quiet=0)
    for r in rows:
        got = {}
        for fld, rx, lanes, note in comp:
            v = ' '.join(str(x) for x in r.values()) if fld == 'any' else str(r.get(fld, ''))
            if rx.search(v):
                for ln in lanes: got.setdefault(ln, 'map ' + fld + ' ' + rx.pattern)
        own = r.get('owner_lane', '')
        if own and own in L and L[own].get('status', 'live') == 'live' and L[own].get('integrator', '') != own: got.setdefault(own, 'LIVE-LANES')
        out = []
        for ln, via in got.items():
            lp = (L.get(ln) or {}).get('last_post', ''); out.append(dict(lane=ln, last_post=lp or None, age_h=_post_age_h(lp, now) if lp else None, listed=ln in L, via=via))
        out.sort(key=lambda x: (x['age_h'] is None, x['age_h'] or 0, x['lane']))
        r['live_lanes'] = out; r['live_lane'] = ', '.join(x['lane'] for x in out) if out else 'no live lane'
        if r.get('die') == 'HBM': continue   # parked by the owner: not counted, like the table's own header
        cnt['rows'] += 1
        if out:
            cnt['covered'] += 1; cnt['quiet'] += all(x['age_h'] is not None and x['age_h'] > QUIET_H for x in out)
        else: cnt['ownerless'] += 1; cnt['by_die'][r.get('die', '?')] = cnt['by_die'].get(r.get('die', '?'), 0) + 1
        cnt['table_owner_ownerless'] += 'OWNERLESS' in str(r.get('owner_state', ''))
    return cnt


def load(state):
    d = blockers_dir(state); f, s = d / TSV, d / SUM
    out = dict(schema='opentallas.explorer.blockers.v1', state='ok', message=None, source=str(d), generated=None, summary=None, summary_text=None, comment=None, columns=list(COLS), rows=[])
    if not f.is_file():
        out.update(state='missing', message='The blocker table has not been delivered yet: %s is not on the explorer host. The hourly table-auto timer on the hub writes it; this view fills in by itself after its next run.' % f)
        return out
    try:
        st = f.stat(); out['generated'] = st.st_mtime
        rows, out['comment'] = parse_tsv(f.read_text(encoding='utf-8', errors='replace'))
    except (OSError, csv.Error) as e:
        out.update(state='unreadable', message='The blocker table could not be read: %s: %s' % (type(e).__name__, e)); return out
    if s.is_file():
        try: t = s.read_text(encoding='utf-8', errors='replace'); out['summary_text'] = t; out['summary'] = parse_summary(t)
        except OSError: pass
    if not rows:
        out.update(state='empty', message='The blocker table file is there but lists no unsigned type (%s). Either every type is signed off or the hourly run wrote a blank file; check the table-auto log on the hub.' % f.name)
    out['rows'] = rows
    lv, mp = _tsv_rows(d / LIVE), _tsv_rows(d / MAP)
    if lv is None or mp is None:
        out['live'] = dict(state='missing', message='No live-lane join: %s is not delivered (needs %s and %s next to the table); the Live lane column is empty.' % (', '.join(n for n, v in ((LIVE, lv), (MAP, mp)) if v is None), LIVE, MAP))
    else:
        c = live_join(rows, lv, mp); out['live'] = dict(state='ok', message=None, map_rules=len(mp), live_lanes=len(lv), **c)
    return out
