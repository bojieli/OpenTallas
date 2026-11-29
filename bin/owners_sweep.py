#!/usr/bin/env python3
"""OWNERS-SWEEP (OWNER r710): hourly table of unsigned types/cores on S81, HEAD, QC, KV (HBM skipped) with the lane that owns each.
Run on the hub:  python3 -I ~/coord/bin/owners_sweep.py [--agent-ids FILE|-] [--out lanes/OWNERS-SWEEP.tsv] [--hours 6] [--alive-hours 2]
  --agent-ids  lane<TAB>agent-id file from the rtx-pro localhost (pipe it in with '-': ssh intel2 '... --agent-ids -' < agent_ids.tsv)
Rows come from tools/failure_breakdown.py (same label()/signed logic) over autopilot/kit_wave_stages.tsv; owners from lane mentions
in lanes/posts/*.md entries (stamp in the last --hours) and lanes/handoff/*.md (mtime in the last --hours), plus the registry owner in
autopilot/OWNERS.tsv when it names a lane.  Flags: UNOWNED, DEAD-OWNER, FAILED-NO-RELAUNCH (>1 h), STALE (>3 h), UNCLASSIFIED (failure no rule names),
CBC-FALLBACK (COORD r713 fallback, CBC-RULES-1119: on the die's LAST 2 plan events the type's family failed >= 2 fix rounds (event x plan block), incl. the newest event, with a DESIGN failure -- timing,
route, place, CTS, structural stop -- i.e. 2 normal fix rounds; the family's next event takes the close-by-construction form:
tools/die_plan/cbc_pass.py rows).  --cbc-post prints one post line of the CBC-FALLBACK families (hourly cron posts it as CBC-RULES-1119).  stdlib only, read-only
except the output file.  Prints per-die/flag counts.  Stamps are America/Los_Angeles."""
import argparse, collections, csv, glob, json, os, re, sys, time

os.environ['TZ'] = 'America/Los_Angeles'; time.tzset()
COORD = os.path.expanduser('~/coord')
sys.path.insert(0, os.path.join(COORD, 'tools'))
import failure_breakdown as fb

DIES = [d for d in fb.DIES if d[0] != 'hbm']
SUCCESSOR = {"FABLE-FIX-KV-HG": "OPUS-FIX-KV-HG-R8", "FABLE-FIX-HEAD-LEP0N": "OPUS-FIX-HEAD-LEP0N-R9", "FABLE-FIX-QC-V4": "OPUS-FIX-QC-V4-R2",
             "FABLE-FIX-KV-PV-SINKSPREAD": "OPUS-FIX-KV-PV-SINKSPREAD-R2", "FABLE-KV-DIE": "OPUS-KV-DIE-R2",
             "FABLE-FIX-S81-LEAF-TAPHOLD": "OPUS-FIX-S81-LEAF-TAPHOLD-R2", "FABLE-FIX-S81-COL-RANKSEAT": "OPUS-FIX-S81-COL-RANKSEAT-R2"}   # 11-22 22:3x Fable limit
class _Excl(set):
    # COORD 11-23: watcher/precheck/followup/review lanes only mention types, they do not own them
    PFX = ('FLEET-WATCH-', 'PRECHECK-', 'FOLLOWUP-', 'FABLE-', 'HOURLY-')
    def __contains__(self, x):
        return set.__contains__(self, x) or (isinstance(x, str) and x.startswith(self.PFX))
EXCLUDE_LANES = _Excl({"QC-RELAUNCH-R1", 'COORD', 'OWNERS-SWEEP', 'KIT-WAVE-1', 'KIT-WAVE-3', 'KIT-WAVE-5', 'KIT-WAVE-12',
                       'COORD-SNAPSHOT', 'PROGRESS-WATCH', 'NOPROG-WATCHDOG', 'RELEC-1122'})
NOT_FAILED = {'running', 'running (lint advisory)', 'running (>150k advisory)', 'waits on child core', 'signed (count pending)',
              'cancelled (superseded)', 'duplicate (twin running)', 'needs parent receipt (re-sign)', 'withdrawn (lane form)',
              'placed, route held', 'held by die owner (plan event pending)', 'dedup orphan'}
RUNNING = {'running', 'running (lint advisory)', 'running (>150k advisory)', 'waits on child core', 'duplicate (twin running)'}
STAMP = re.compile(r'^- (\d{4}-\d\d-\d\d \d\d:\d\d)')
TOK = re.compile(r'[A-Za-z0-9_]{4,}')


def ts(s):
    try:
        return time.mktime(time.strptime(s[:16], '%Y-%m-%d %H:%M'))
    except ValueError:
        return 0.0


def fmt_t(t):
    return time.strftime('%m-%d %H:%M', time.localtime(t)) if t else ''


def load_lanes(now, win):
    """index token -> {lane: (time, snippet)}; last post per lane"""
    idx = collections.defaultdict(dict)
    last = {}
    def add(lane, t, text):
        snip = re.sub(r'\s+', ' ', text)[:90]
        for tk in set(TOK.findall(text)):
            cur = idx[tk].get(lane)
            if cur is None or t > cur[0]:
                idx[tk][lane] = (t, snip)
    for f in glob.glob(os.path.join(COORD, 'lanes/posts/*.md')):
        lane = os.path.basename(f)[:-3]
        ent = None
        try:
            lines = open(f, errors='replace').read().split('\n')
        except OSError:
            continue
        def flush():
            if ent and ent[0] >= now - win:
                add(lane, ent[0], ent[1])
        for l in lines:
            m = STAMP.match(l)
            if m:
                flush()
                ent = [ts(m.group(1)), l]
                last[lane] = max(last.get(lane, 0), ent[0])
            elif ent is not None:
                ent[1] += '\n' + l
        flush()
    for f in glob.glob(os.path.join(COORD, 'lanes/handoff/*.md')):
        lane = os.path.basename(f)[:-3]
        try:
            mt = os.path.getmtime(f)
        except OSError:
            continue
        last.setdefault(lane + '#handoff', mt)
        if mt >= now - win:
            add(lane, mt, open(f, errors='replace').read(60000))
    for k in [k for k in last if k.endswith('#handoff')]:
        lane = k[:-8]; last[lane] = max(last.get(lane, 0), last.pop(k))
    return idx, last


def keys(item):
    name = item.split('#')[0]
    ks = [(3, name)]
    if name.startswith('ot_'):
        ks.append((3, name[3:]))
    m = re.search(r'__(cl[0-9a-f]{8})', name)
    if m:
        ks.append((2, m.group(1)))
        ks.append((2, re.sub(r'__pv[0-9a-f]+$', '', name)))
    base = re.split(r'__', name)[0]
    base = re.sub(r'^ot_', '', base)
    b2 = re.sub(r'_v\d+\w*$', '', base)
    for b in {base, b2}:
        if len(b) >= 5:
            ks.append((1, b))
    return ks


CBC_FAMILY = re.compile(r'__(?:t\d+|cl[0-9a-f]{6,}|pv[0-9a-f]{6,})')
CBC_DESIGN = re.compile(r'TIMING|ROUTING|ROUTE|PLACE|CTS|GRT|DRC|STRUCT|setup|hold|overflow|wns|tns|-\d+(?:\.\d+)? ?(?:ps|ns)|congest', re.I)
CBC_NOT = re.compile(r'INFRA|FLOW|SOURCE|SRC_MANIFEST|KIT_NOT_SELF|kit-RTL|bind: ERROR|missing|LINT|queue|drained|LEAK-CANCEL|SUPERSEDED by attempt', re.I)
CBC_EVENT = re.compile(r'FAIL on event (\S+)')


def cbc_family(item):
    return CBC_FAMILY.split(item.split('#')[0])[0]


def cbc_last_events(rows, n=2):
    """die -> its last n plan events (kit_wave_stages `event`): events with a current row (plan_current yes) first, then by
    first appearance, newest first.  A superseded row is re-stamped when superseded, so max(updated) does not order events."""
    first, cur = {}, set()
    for r in rows:
        k = (r['die'], r.get('event') or '')
        u = r.get('updated') or ''
        if k not in first or u < first[k]:
            first[k] = u
        if r.get('plan_current') == 'yes':
            cur.add(k)
    out = collections.defaultdict(list)
    for (die, ev), u in sorted(first.items(), key=lambda kv: ((kv[0] in cur), kv[1]), reverse=True):
        if ev and len(out[die]) < n:
            out[die].append(ev)
    return out


def cbc_failed_rounds(rows, since=0.0, n_events=2):
    """(die, family) -> the fix rounds on which the family had a DESIGN failure (current FAIL row, a FAIL row superseded by a
    later block, or a STRUCT-STOP), counted ONLY on the die's last n_events plan events (COORD r713 meaning, 11-19).  A round
    = (event, plan block sha): a type's block changes on each fix, so two failed blocks inside one event are two rounds.
    Flagged when >= 2 rounds failed AND the family failed on the die's newest event.  Infra / flow / source / lint / queue
    failures are not fix rounds."""
    last = cbc_last_events(rows, n_events)
    ev = collections.defaultdict(set)
    for r in rows:
        if since and ts(r.get('updated') or '') < since:
            continue
        why = r.get('reason') or ''
        st, cl = r['status'], r.get('class') or ''
        if st == 'FAIL':
            txt = cl + ' ' + why
        elif cl == 'STRUCT-STOP':
            txt = 'STRUCT ' + why
        elif 'FAIL' in why and ('SUPERSEDED: FAIL' in why or 'was FAIL' in why):
            txt = why.split('was', 1)[-1]
        else:
            continue
        if CBC_NOT.search(txt.split('@')[0][:120]) or not CBC_DESIGN.search(txt):
            continue
        m = CBC_EVENT.search(why)
        e = m.group(1) if m else r.get('event') or '?'
        if e not in last.get(r['die'], ()):
            continue
        ev[(r['die'], cbc_family(r['item']))].add((e, r.get('plan_sha') or ''))
    out = {}
    for (die, fam), v in ev.items():
        if len(v) >= 2 and any(e == last[die][0] for e, _ in v):
            out[(die, fam)] = sorted('%s/%s' % (e, b[:8]) for e, b in v)
    return out


ROUTED = os.path.join(COORD, 'autopilot/COORD-ROUTED-OWNERS.tsv')


def routed_rows(path=ROUTED):
    """COORD-ROUTED-OWNERS.tsv (die, item or prefix*, owner, ruling) -> {die: [(item, owner)]}; same format as tools/stale_list.py routed_rows"""
    out = {}
    try:
        for l in open(path):
            f = l.rstrip('\n').split('\t')
            if len(f) >= 3 and l.strip() and not l.startswith('#') and f[0] != 'die' and f[2].strip():
                out.setdefault(f[0].strip(), []).append((f[1].strip(), f[2].strip()))
    except OSError:
        pass
    return out


def routed_owner(routed, die, names):
    """first matching row wins (exact item, or prefix* row), as stale_list.routed_owner"""
    for n in names:
        for r, o in (routed or {}).get(die, ()):
            if n == r or (r.endswith('*') and n.startswith(r[:-1])):
                return o
    return None


def registry():
    reg = {}
    try:
        for r in csv.DictReader((l for l in open(os.path.join(COORD, 'autopilot/OWNERS.tsv')) if not l.startswith('# ')), delimiter='\t'):
            reg[(r['die'], r['item'])] = r.get('owner', '')
    except (OSError, KeyError):
        pass
    return reg


LAUNCH = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d):\d\d \w+ AUTOPILOT: KIT-WAVE (?:LAUNCH|RELAUNCH-ON-FIX) (\w+)/(\S+?)(?:[:@ ]|$)')


def load_launches(tail=48 << 20):
    """(die, item) -> newest LAUNCH / RELAUNCH-ON-FIX time in autopilot/log.txt (LAUNCH-KEEP is not matched)"""
    out = {}
    try:
        with open(os.path.join(COORD, 'autopilot/log.txt'), 'rb') as f:
            f.seek(0, 2); f.seek(max(0, f.tell() - tail))
            for l in f.read().decode('utf-8', 'replace').split('\n'):
                m = LAUNCH.match(l)
                if m:
                    t = ts(m.group(1)); k = (m.group(2), m.group(3).split('#')[0])
                    if t > out.get(k, 0): out[k] = t
    except OSError:
        pass
    return out


BF = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d):\d\d \w+ AUTOPILOT: KIT-WAVE BOUND-FALLBACK (\w+): \d+ BIND-STALE row\(s\) launch[^:]*: (.*)$')


def load_bound_fallback(since, tail=48 << 20):
    """(die, item) -> time of the newest BOUND-FALLBACK line naming it (S81 BIND-STALE rows launch on the D8f tree), only lines >= since"""
    out = {}
    try:
        with open(os.path.join(COORD, 'autopilot/log.txt'), 'rb') as f:
            f.seek(0, 2); f.seek(max(0, f.tell() - tail))
            for l in f.read().decode('utf-8', 'replace').split('\n'):
                m = BF.match(l)
                if m and ts(m.group(1)) >= since:
                    for tok in m.group(3).split():
                        k = (m.group(2), tok.split('@')[0].split('#')[0]); out[k] = max(out.get(k, 0), ts(m.group(1)))
    except OSError:
        pass
    return out


PRIVATE = os.path.join(COORD, 'autopilot/private_specs')
LIVE_LOG_S = 1800


def active_units():
    """active systemd --user services on this (hub) host: kit_wave place units kwp-* and private run-item units runitem-*"""
    import subprocess
    try:
        r = subprocess.run(['systemctl', '--user', 'list-units', '--type=service', '--state=active', '--no-legend', '--plain',
                            'kwp-*', 'runitem-*'], capture_output=True, text=True, timeout=60)
        return {l.split()[0].rsplit('.service', 1)[0] for l in r.stdout.splitlines() if l.strip()}
    except (OSError, subprocess.SubprocessError):
        return None


RETIRED = set()


def retired_specs():
    """COORD 11-24 (KV-ALLFIX retire 2f951d64): spec dir names listed under every kit_wave.json dies/*/private_retired_specs_* key are
    retired (superseded) private specs: never counted as live, failed or stale."""
    out = set()
    try:
        j = json.load(open(os.path.join(COORD, 'autopilot/kit_wave.json')))
        for dv in (j.get('dies') or {}).values():
            if isinstance(dv, dict):
                for k, v in dv.items():
                    if k.startswith('private_retired_specs') and isinstance(v, list):
                        out.update(str(x) for x in v)
    except (OSError, ValueError, AttributeError):
        pass
    return out


def load_private_live(now, units=None, root=PRIVATE):
    """PRIV-LIVE-1122 (COORD: kv3_hub_Wo flagged FAILED-NO-RELAUNCH while its private sealed kit qwen_kvsys_kv3_hub_Wo_1122025530 was in
    place): (die, item) -> (start time, 'lane/spec', why) of a LIVE private kit (kit_wave private-spec run-item).  Live = result.json verdict
    RUNNING, or its place_service.json unit / a runitem-*<item>* unit is an active systemd --user service on the hub, or (units unreadable)
    a *.live.log written in the last 30 min."""
    out = {}
    RETIRED.update(retired_specs())
    if units is None:
        units = active_units()
    for sj in glob.glob(os.path.join(root, '*', '*', 'spec.json')):
        d = os.path.dirname(sj)
        if os.path.basename(d) in RETIRED:
            continue
        try:
            sp = json.load(open(sj))
            die, item = sp.get('die'), str(sp.get('item') or '').split('#')[0]
        except (OSError, ValueError):
            continue
        if not die or not item:
            continue
        why = ''
        try:
            if (json.load(open(os.path.join(d, 'result.json'))).get('verdict') or '') == 'RUNNING':
                why = 'result.json RUNNING'
        except (OSError, ValueError, AttributeError):
            pass
        if not why and units:
            try:
                u = json.load(open(os.path.join(d, 'place_service.json'))).get('unit')
            except (OSError, ValueError, AttributeError):
                u = None
            if u and u in units:
                why = 'place unit %s active' % u
            elif any(x.startswith('runitem-') and item in x for x in units):
                why = 'run-item unit active'
        if not why and units is None:
            if any(now - os.path.getmtime(f) < LIVE_LOG_S for f in glob.glob(os.path.join(d, '*.live.log'))):
                why = 'live log < 30 min'
        if why:
            t = os.path.getmtime(sj)
            k = (die, item)
            if t > out.get(k, (0,))[0]:
                out[k] = (t, os.path.relpath(d, root), why)
    return out


def order_flags(owner, al):
    return [] if al else ['DEAD-OWNER']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--agent-ids'); ap.add_argument('--out', default=os.path.join(COORD, 'lanes/OWNERS-SWEEP.tsv'))
    ap.add_argument('--hours', type=float, default=6); ap.add_argument('--alive-hours', type=float, default=2)
    ap.add_argument('--cbc-days', type=float, default=0.0, help='count only kit_wave_stages rows updated in the last N days (0 = all; a superseded FAIL row is re-stamped when superseded)')
    ap.add_argument('--cbc-post', action='store_true', help='print the CBC-FALLBACK post line (families, events, unsigned types)')
    a = ap.parse_args()
    now = time.time(); win = a.hours * 3600
    ids = {}
    if a.agent_ids:
        src = sys.stdin if a.agent_ids == '-' else open(a.agent_ids)
        for l in src:
            f = l.rstrip('\n').split('\t')
            if len(f) >= 2: ids[f[0]] = f[1]       # later rows win
    idx, lastpost = load_lanes(now, win)
    for tk, d in idx.items():      # dead Fable lane -> successor (11-22 22:3x)
        for dead, succ in SUCCESSOR.items():
            if dead in d:
                v = d.pop(dead)
                if succ not in d or v[0] > d[succ][0]: d[succ] = v
    for dead in SUCCESSOR: lastpost.pop(dead, None)
    lanes_known = set(lastpost) | set(ids)
    cache = json.load(open(fb.CACHE))
    rows = list(csv.DictReader(open(fb.STAGES), delimiter='\t'))
    last = {}
    for r in sorted(rows, key=lambda r: r['updated']):
        if r.get('plan_current') == 'no':
            continue
        if r['status'] == 'LINT-ADVISORY' and last.get((r['die'], r['item']), r)['status'] != 'LINT-ADVISORY':
            continue
        last[(r['die'], r['item'])] = r
    fb.LAST.clear(); fb.LAST.update(last)
    holds = fb.die_holds(); reg = registry(); routed = routed_rows(); launches = load_launches()
    s81_from = time.mktime(time.strptime(time.strftime('%Y-%m-%d') + ' 06:40', '%Y-%m-%d %H:%M'))
    bfall = load_bound_fallback(s81_from)
    plive = load_private_live(now)
    cbc = cbc_failed_rounds(rows, now - a.cbc_days * 86400 if a.cbc_days else 0.0); cbc_hit = collections.defaultdict(list)
    out = []; notes = []
    for die, tag in DIES:
        plan = next(p for k, p in cache['plans'].items() if fb.PLAN_DIE.get(k.split('/')[0]) == die)
        designs = plan['designs']; signed = set(plan.get('signed_designs') or {})
        ptypes = set(plan.get('plan_types') or ())
        core_mods = set(m.split('#')[0] for m in designs); stset = set(plan.get('signed_types') or {})
        items = []
        for m in designs:
            if m in signed: continue
            r = fb.design_row(last, die, m, designs[m])
            items.append(('core', fb.short(m.split('#')[0]), m.split('#')[0], r, fb.label(r) if r else 'no kit-wave row'))
        for (d, item), r in last.items():
            if d != die or fb.is_core_row(item, r, core_mods) or fb.signed_type(item, stset): continue
            lab = fb.label(r)
            if lab not in ('running', 'signed (count pending)', 'cancelled (superseded)', 'needs parent receipt (re-sign)', 'duplicate (twin running)') \
                    and fb.held(holds, die, item, r):
                lab = 'held by die owner (plan event pending)'
            if lab in ('signed (count pending)', 'needs parent receipt (re-sign)') and (item.split('#')[0] in stset or fb.short(item) in stset):
                continue
            if ptypes and item.split('#')[0] not in ptypes and fb.short(item) not in ptypes:
                lab = 'NOT-IN-PLAN'      # COORD 11-19: a row whose type is not an item of the die's current plan is classed, not flagged
            items.append(('type', fb.short(item), item, r, lab))
        ntypes = plan['types'] if isinstance(plan['types'], int) else len(plan['types'])
        nt = sum(1 for i in items if i[0] == 'type')
        if ntypes - len(stset) != nt:
            notes.append('%s: plan types %d, signed %d, rows %d (%d unsigned types without a kit-wave row)' % (tag, ntypes, len(stset), nt, ntypes - len(stset) - nt))
        for kind, short, item, r, lab in items:
            upd = ts(r['updated']) if r else 0.0
            age = (now - upd) / 3600 if upd else None
            cand = {}
            for lvl, k in keys(item):
                for lane, (t, snip) in idx.get(k, {}).items():
                    if lane in EXCLUDE_LANES: continue
                    c = cand.get(lane)
                    if c is None or (lvl, t) > (c[0], c[1]): cand[lane] = (lvl, t, snip)
            ro = reg.get((die, item.split('#')[0])) or reg.get((die, item)) or ''
            if ro and ro not in EXCLUDE_LANES and ro in lanes_known and ro not in cand:
                cand[ro] = (0, lastpost.get(ro, 0), 'registry owner')
            rt = routed_owner(routed, die, [item, item.split('#')[0], short])
            rt_ok = bool(rt) and rt not in EXCLUDE_LANES and lastpost.get(rt, 0) >= now - win     # COORD-ROUTED row: owned while that lane posted in the last --hours
            if rt_ok: cand[rt] = (4, lastpost.get(rt, 0), 'COORD-ROUTED-OWNERS')
            def alive(l): return lastpost.get(l, 0) >= now - a.alive_hours * 3600 or (rt_ok and l == rt)
            order = sorted(cand.items(), key=lambda kv: (-kv[1][0], not alive(kv[0]), -kv[1][1]))
            flags = []
            running = lab in RUNNING
            if order:
                lane, (lvl, t, snip) = order[0]
                match = {4: 'routed', 3: 'type', 2: 'cluster', 1: 'family', 0: 'registry'}[lvl]
                al = any(alive(l) for l, _ in order[:3])
                extra = [l for l, _ in order[1:3]]
                owner = lane + (' (+%s)' % ','.join(extra) if extra else '')
                if not al and not running: flags.append('DEAD-OWNER')
                lp = lastpost.get(lane, 0)
            else:
                lane = ''; match = ''; al = False; snip = ''; t = 0; lp = 0; owner = ''
                if running:
                    owner = 'KIT-WAVE(auto)'; match = 'autopilot'; al = True
                else:
                    flags.append('UNOWNED')
            notinplan = lab == 'NOT-IN-PLAN'
            failed = lab not in NOT_FAILED and not notinplan
            lt = launches.get((die, item.split('#')[0]), 0)
            lt = max(lt, bfall.get((die, item.split('#')[0]), 0)) if lt >= s81_from or (die, item.split('#')[0]) in bfall else lt
            if failed and lt > upd:
                age = (now - lt) / 3600; failed = False; lab = 'relaunched (LAUNCH %s)' % fmt_t(lt)
            pv = plive.get((die, item.split('#')[0]))
            if failed and pv:                # PRIV-LIVE-1122: a live private sealed kit of the type is its relaunch
                age = (now - pv[0]) / 3600; failed = False; lab = 'relaunched (private kit %s live: %s)' % (pv[1], pv[2])
            if failed and age is not None and age > 1: flags.append('FAILED-NO-RELAUNCH')
            if r and failed and (r.get('class') or '') == 'UNCLASSIFIED': flags.append('UNCLASSIFIED')      # WAVE-PILOT-FIX 11-18 (COORD FLOW-1950 N): no rule names this failure; COORD starts a lane the same hour
            if not running and age is not None and age > 3: flags.append('STALE')
            if notinplan: flags = []
            # HELD-OK note (OWNERS-ROUTE-FIX 11-22): superseded+held rows with an owner (J7/J8, D28, V3/V4) = HELD-OK, see lanes/handoff/OWNERS-SWEEP.md
            # WAIT-BIND (OWNER-SWEEP 11-19): a KV row that is not running and would be UNOWNED / DEAD-OWNER / STALE waits for a bind of record
            if tag.upper() == 'KV' and not running and not notinplan and set(flags) & {'UNOWNED', 'DEAD-OWNER', 'STALE'}:
                flags = [x for x in flags if x not in ('UNOWNED', 'DEAD-OWNER', 'STALE')] + ['WAIT-BIND']
                if not owner or 'DEAD-OWNER' in order_flags(owner, al): owner = owner or 'FABLE-FIX-KV-HG / KV-D23-COMPOSE'
                if not lane: owner = 'FABLE-FIX-KV-HG / KV-D23-COMPOSE'; match = 'wait-bind'
            if (die, cbc_family(item)) in cbc:
                flags.append('CBC-FALLBACK'); cbc_hit[(tag, die, cbc_family(item))].append(short)
            state = lab if not failed else 'FAILED ' + lab
            if age is not None and age > 3 and not running: state += ' (stale %.1fh)' % age
            kit = '%s %s %s' % (r['status'], r['stage'], r.get('class') or '') if r else 'no row'
            out.append([tag, short, kind, state, '%.1f' % age if age is not None else '', owner, match, 'yes' if al else 'no', fmt_t(lastpost.get(lane, 0)) if lane else '',
                        ids.get(lane, ''), kit.strip(), r['updated'] if r else '', fmt_t(t) + ' ' + snip if t else '', ','.join(flags)])
    hdr = ['die', 'type', 'kind', 'state', 'age_h', 'owning_lane', 'match', 'owner_alive', 'lane_last_post', 'agent_id', 'kit_last_action', 'kit_last_time', 'lane_last_mention', 'flags']
    with open(a.out, 'w') as f:
        f.write('# OWNERS-SWEEP %s PST (tools: ~/coord/bin/owners_sweep.py); one row per unsigned type/core on S81, HEAD, QC, KV; HBM skipped\n' % time.strftime('%Y-%m-%d %H:%M'))
        w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(hdr)
        for r in sorted(out, key=lambda r: (r[0], r[13] == '', r[1])): w.writerow([c.replace('\t', ' ').replace('\n', ' ') for c in r])
    cnt = collections.Counter(); ex = collections.defaultdict(list)
    for r in out:
        for fl in r[13].split(','):
            if fl: cnt[(r[0], fl)] += 1; ex[(r[0], fl)].append(r[1])
    print('rows %d' % len(out)); [print(n) for n in notes]
    for (d, fl), n in sorted(cnt.items()): print('%s %s %d e.g. %s' % (d, fl, n, ', '.join(ex[(d, fl)][:3])))
    print('rows with no flag: %d' % sum(1 for r in out if not r[13]))
    if a.cbc_post:
        fams = sorted(cbc_hit.items(), key=lambda kv: (kv[0][0], -len(kv[1])))
        if fams:
            print('CBC-POST CBC-FALLBACK (r713: >= 2 failed design fix rounds -> close-by-construction form; die owner folds '
                  'tools/die_plan/cbc_pass.py rows into the next event): ' + '; '.join(
                      '%s %s: %d unsigned (%s), events %s' % (tag, fam, len(v), ','.join(sorted(v)[:3]), ','.join(cbc[(die, fam)][-4:]))
                      for (tag, die, fam), v in fams[:30]))
        else:
            print('CBC-POST none')


def park_stale_hook():
    """P-PARK-STALE (COORD 11-28): hourly read-only check of parked dies / held items with a dead owner or an ETA > 12 h past
    (tools/fleet/park_stale.py -> lanes/PARK-STALE.tsv + one PARK-STALE post per change of the stale set).  A failure never fails the sweep."""
    try:
        import subprocess
        for f in ('/srv/opentallas-scratch2/claude/rt/current/tools/fleet/park_stale.py', os.path.join(COORD, 'tools/park_stale.py')):
            if os.path.isfile(f):
                subprocess.run([sys.executable, '-I', f], timeout=300, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd='/')
                break
    except Exception:
        pass


if __name__ == '__main__':
    try:
        main()
    finally:
        park_stale_hook()
