#!/usr/bin/env python3
"""archive_gate: a sign-off counts only when the AGIdock archive holds it (OWNER 2026-11-14: "always refer to the agidock
archive when you count the signed records; the fleet is temporary").  ONE gate for the count (release_tree_plan.py ->
forced count, RELEASE_TREE, SIGN-RATE) and the explorer, which reads the gated count cache.

A type / hard-core design the count credits stays in signed_types / signed_cores / signed_designs only when
  (a) /archive/opentallas-signed-1114/<die or target>/<name>/ on AGIdock holds, non-empty: the database (6_final.odb[.zst])
      and the metadata (signoff.json) (COORD 11-14: a missing view pack is a separate column, never a count drop); or
  (b) an INDEX.tsv row of that archive names it (SIGNED-RECOVER); or
  (c) the signed store holds a record of it whose files (incl. 6_final.odb) are in an AGIdock archive (the earlier archives).
Everything else moves to pending_archive_types / pending_archive_cores / pending_archive_designs (same refs): reported,
never counted.  Input: the archive listing written by tools/explorer/tools/archive_index.py on rtx-pro and pushed to
<state>/agidock_archive_index.json.  No listing, or one older than MAX_AGE_S: the gate does NOT run and says so in errors
(the count then shows credited numbers, flagged), so a broken timer cannot zero the count silently.

    python3 archive_gate.py [--cache FILE]      # print the gate result of a cache file (reads only)
"""
import argparse, gzip, json, os, pathlib, re, sys, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from count_signoff import counts_signed, index_record_counts
from signed_store import revoked_odb_shas, unblob
import archive_pending

STATE = pathlib.Path(os.environ.get('FLEET_VIZ_STATE', os.path.expanduser('~/.local/state/fleet-viz')))
LISTING = pathlib.Path(os.environ.get('AGIDOCK_ARCHIVE_INDEX', STATE / 'agidock_archive_index.json'))
SIGNED_STORE = pathlib.Path(os.environ.get('OT_SIGNED_STORE', os.path.expanduser('~/coord/signed-store')))
MAX_AGE_S = float(os.environ.get('ARCHIVE_GATE_MAX_AGE_S', 6 * 3600))
EXPORT_DIES = dict(s81=('s81', 'DeepSeek_ROM', '_'), s81_head=('s81_head', 'DeepSeek_ROM', '_'), qwen_compute=('qwen_compute', 'Qwen_ROM', '_'),
                   qwen_kvsys=('qwen_kvsys', 'Qwen_ROM', '_'), hbm=('hbm', 'HBM_accelerator', '_'))
VIEW_EXT = ('.v', '.def', '.spef', '.gds', '.lef', '.lib', '.lib.zst', '.v.zst', '.def.zst', '.spef.zst', '.gds.zst')
KEYS = (('signed_types', 'pending_archive_types'), ('signed_cores', 'pending_archive_cores'), ('signed_designs', 'pending_archive_designs'))


def store_archived(root=None, revoked=()):
    """{(die, key)} of signed-store records whose 6_final.odb is in an archive"""
    out = set(); root = pathlib.Path(root or SIGNED_STORE) / 'records'
    if not root.is_dir(): return out
    for dp, _, fns in os.walk(root):
        for fn in fns:
            if not fn.endswith('.json.gz'): continue
            try:
                with gzip.open(os.path.join(dp, fn), 'rt') as fh: e = json.load(fh)
            except Exception: continue
            if not e.get('archive') or not any(f[0].endswith('6_final.odb') and (len(f) < 2 or f[1]) for f in e.get('files') or []): continue
            if e.get('signoff_json'):
                try:
                    record = unblob(e['signoff_json'])
                except (OSError, EOFError, ValueError):
                    continue
                if not isinstance(record, dict) or not counts_signed(record):
                    continue
            if any(len(f) >= 3 and os.path.basename(f[0]) == '6_final.odb' and f[2] in revoked
                   for f in e.get('files') or []):
                continue
            for r in e.get('rows') or []: out.add((r.get('die'), r.get('key')))
    return out


def entry_state(files):
    fs = {f: z for f, z in files.items() if z and z > 0}   # a zero-byte file is not an archived file
    have = dict(db=any(f.endswith(('6_final.odb', '6_final.odb.zst')) for f in fs), view=any(f.endswith(VIEW_EXT) for f in fs), metadata=any(f.endswith('signoff.json') for f in fs))
    return [k for k in ('db', 'metadata') if not have[k]]


COMPLETE_STATUS = ('ARCHIVED-BOTH', 'RTX-FULL-AGI-META')      # ARCHIVED-STREAM is judged on its own fields in row_complete


HEX64 = re.compile(r'[0-9a-f]{64}')


def row_complete(r):
    """an INDEX row whose files are all archived (the status check() accepts).  COUNT-AUDIT p161 12-24: ARCHIVED-STREAM (streamed to AGIdock and read back with an
    equal sha, OWNER 12-23: archives live on AGIdock only) counts like the others only when the row also holds what the gate asks of them: the database and the
    signoff.json path, a 64-hex database sha256 and a 64-hex record id; a row without a record is refused"""
    st = r.get('status') or ''
    if st.startswith('ARCHIVED-STREAM'):
        return 'NO-DB' not in st and bool(r.get('db') and r.get('meta') and HEX64.fullmatch(r.get('record') or '') and HEX64.fullmatch(r.get('sha256') or ''))
    return st.startswith(COMPLETE_STATUS)


def row_control(r):
    """AUTO-EXPORT row of a record that is not a signed-off one (TIER-ROUTED / DRC-NOT-RUN): a control record of the database"""
    src = r.get('src') or ''
    return 'TIER-ROUTED[' in src or 'DRC-NOT-RUN' in src


def keeps_earlier(prev, new):
    """COUNT-LOSS 12-23 (sle_st_a_v1__cl989804f6__cl18eece69 lost at 15:05 to a later INDEX row of the same die + element whose archive folder was
    incomplete): the last row per die + element wins, EXCEPT that a later INCOMPLETE row, or a later control row (TIER-ROUTED / DRC-NOT-RUN),
    never displaces an earlier complete one.  A later complete row replaces it as before."""
    return prev is not None and row_complete(prev) and (not row_complete(new) or (row_control(new) and not row_control(prev)))


VARIANT_TAIL = re.compile(r'[A-Za-z0-9]+__[A-Za-z0-9_]+')


def variant_of(module, element):
    """FLOW-FLEET-R2 X1 11-22: AUTO-EXPORT gives each variant of one module its own element when units collide: ot_hdc_v41x_attn_tr_x_xoff0__h8_1119 for the module
    ot_hdc_v41x_attn_tr_x (4 xoff designs, pending_archive for hours with their DB + metadata exported).  <module>_<tag>__<rest> is a variant of <module>; a longer
    MODULE name (ot_s81_cfg7_seq_bfp for ot_s81_cfg7_seq) has no '__' tail and never matches."""
    return element.startswith(module + '_') and bool(VARIANT_TAIL.fullmatch(element[len(module) + 1:]))


class Gate:
    def __init__(self, listing=None, store=None, now=None, coord=None):
        self.error = None; self.ent = {}; self.rows = set(); self.store = set(); self.index = {}; self.by_die = {}; self.all_rows = {}; self.pending_rows = []; self.now = now or time.time(); self.warns = []
        p = pathlib.Path(listing or LISTING)
        try: A = json.loads(p.read_text())
        except Exception as e: self.error = 'ARCHIVE GATE NOT APPLIED: no archive listing (%s: %s)' % (p, e); return
        if 'agidock' not in A: self.error = 'ARCHIVE GATE NOT APPLIED: listing has no AGIdock part (%s)' % A.get('agidock_error'); return
        self.listed = A.get('agidock_listed') or 0
        if (now or time.time()) - self.listed > MAX_AGE_S: self.error = 'ARCHIVE GATE NOT APPLIED: archive listing is %.1f h old' % (((now or time.time()) - self.listed) / 3600); return
        signoffs = A.get('agidock_signoffs') or {}
        for e in A['agidock']:
            record = signoffs.get(e['path'] + '/signoff.json')
            if record is None or counts_signed(record):
                self.ent[(e['die'], e['name'])] = e
        # INDEX.tsv (SIGNED-RECOVER): die element kind record db rtx_db size sha256 pack meta status src
        lines = [l for l in (A.get('agidock_index_tsv') or '').splitlines() if l.strip() and not l.startswith('#')]
        self.index = {}
        revoked = revoked_odb_shas(coord or pathlib.Path.home() / 'coord')
        blocked_paths = set()
        if lines and lines[0].split('\t')[:2] == ['die', 'element']:
            head = lines[0].split('\t')
            for ln in lines[1:]:
                r = dict(zip(head, ln.split('\t')))
                if r.get('sha256') in revoked:
                    blocked_paths.update(str(pathlib.Path(r[k]).parent) for k in ('db', 'meta') if r.get(k))
                    continue
                if not index_record_counts(A, r, store):
                    continue
                if not keeps_earlier(self.index.get((r.get('die'), r.get('element'))), r):
                    self.index[(r.get('die'), r.get('element'))] = r
                self.by_die.setdefault(r.get('die'), []).append(r)
                self.all_rows.setdefault((r.get('die'), r.get('element')), []).append(r)
        else:
            for ln in lines: self.rows.update(c.strip() for c in ln.split('\t') if c.strip())
        self.ent = {key: value for key, value in self.ent.items() if value.get('path') not in blocked_paths}
        self.store = store_archived(store, revoked)
        self.pending_rows = archive_pending.read_rows(pathlib.Path(coord or pathlib.Path.home() / 'coord') / 'lanes' / 'ARCHIVE-PENDING.tsv')

    def view_pack(self, die, names):
        """is the routed-layout view pack of the design in the archive (_view-packs/<die>.<t|c>.<name>.lvp or <name>/...)"""
        for nm in names:
            for d in EXPORT_DIES.get(die, (die,)):
                r = self.index.get((d, nm))
                if r and r.get('pack') and 'NO-VIEWPACK' not in (r.get('status') or ''): return True
        vp = self.ent.get(('_view-packs', die)) or {}
        fs = [f for f, z in (vp.get('files') or {}).items() if z]
        return any(('.%s.lvp' % nm) in f or f.startswith(nm + '/') or f.split('/')[0] in ('%s.t.%s' % (die, nm), '%s.c.%s' % (die, nm)) for nm in names for f in fs)

    def check(self, die, names, shas=None, pairs=None):
        """-> (archived basis | None, why-not dict).  shas: the database sha256 set of the unit's COUNTED records (apply()); when given, only an INDEX row of the
        element whose sha256 is one of them can archive it: a row of another database (a candidate, a replacement) neither helps nor harms.  COUNT-AUDIT p161
        12-24: the last row per die + element used to win, so a candidate's row unsigned the counted unit (clf110fab2, cl8f84514c, cl8537f156, pv4242de79, nl_a0c)"""
        miss = dict(missing=['db', 'metadata'], path=None)
        for nm in names:   # the archive's own index first: ARCHIVED-BOTH[-NO-VIEWPACK] = DB + metadata in both archives, sha256 equal
            for d in EXPORT_DIES.get(die, (die,)):
                if shas:
                    cand = [r for r in self.all_rows.get((d, nm), ()) if r.get('sha256') in shas]
                    good = [r for r in cand if row_complete(r)]
                    if good: return 'INDEX.tsv ' + good[-1]['status'], None
                    r = cand[-1] if cand else None
                else:
                    r = self.index.get((d, nm))
                if not r: continue
                if row_complete(r): return 'INDEX.tsv ' + r['status'], None   # OWNER split 11-18: full DB on rtx-pro, metadata on AGIdock
                miss = dict(missing=['db'] if 'NO-DB' in (r.get('status') or '') else ['db', 'metadata'], path=r.get('db') or None, index_status=r.get('status'))
        if self.pending_rows and pairs:       # COORD 12-24: the host-held marker (lanes/ARCHIVE-PENDING.tsv); an INDEX row of the same database was tried above
            basis, why, warn = archive_pending.accepted(self.pending_rows, die, list(names), pairs, (), self.now)   # an INDEX row of the same database was returned above: it takes precedence by order
            if basis:
                if warn: self.warns.append('ARCHIVE-PENDING marker of %s/%s %s' % (die, names[0], warn))
                return basis, None
            if why != 'no marker': miss = dict(miss, archive_pending=why)
        for nm in names:
            for d in EXPORT_DIES.get(die, (die,)):
                e = self.ent.get((d, nm))
                if not e: continue
                m = entry_state(e['files'])
                if not m: return 'opentallas-signed-1114 ' + e['path'], None
                miss = dict(missing=m, path=e['path'], zero_byte=sorted(f for f, z in e['files'].items() if not z))
        for nm in names:       # a variant element of the module (variant_of): the same ARCHIVED-BOTH / RTX-FULL-AGI-META rule
            for d in EXPORT_DIES.get(die, (die,)):
                for r in self.by_die.get(d, ()):
                    if variant_of(nm, r.get('element') or '') and row_complete(r) and (not shas or r.get('sha256') in shas):
                        return 'INDEX.tsv variant ' + r['element'], None
        for nm in names:
            if nm in self.rows: return 'INDEX.tsv row', None
            if (die, nm) in self.store: return 'signed-store record in an AGIdock archive', None
        return None, miss


def ungate(cache):
    """the credited sets again (signed + pending), for the carry-over logic of the count"""
    if not cache: return cache
    c = json.loads(json.dumps(cache))
    for ent in (c.get('plans') or {}).values():
        for sk, pk in KEYS:
            if ent.get(pk):
                s = ent.get(sk)
                if s is None: s = ent[sk] = {}
                for k, v in ent[pk].items(): s.setdefault(k, v)
            ent.pop(pk, None)
        ent.pop('archive_gate', None)
    return c


def counted_shas(cache):
    """{'<scan host>:<signoff.json path>': odb sha256} of the cache's signed records (the counted records carry the database they judged)"""
    out = {}
    for r in cache.get('signed_records') or ():
        if isinstance(r, dict) and r.get('odb_sha') and HEX64.fullmatch(str(r['odb_sha'])) and r.get('path'):
            out['%s:%s' % (r.get('scan_host') or '', r['path'])] = r['odb_sha']
    return out


def unit_shas(refs, by_ref):
    """database shas of the records a unit's refs ('<host>:<path> <flags>') name; empty when none carries one (the unit then keeps the sha-less rule)"""
    return {by_ref[x.split()[0]] for x in refs or () if isinstance(x, str) and x.split() and x.split()[0] in by_ref}


def counted_pairs(cache):
    """{'<scan host>:<signoff.json path>': (record id, odb sha256)} of the cache's signed records: the record id is the sha256 of its signoff.json (signed_store)"""
    return {'%s:%s' % (r.get('scan_host') or '', r['path']): (r['store_id'], r['odb_sha']) for r in cache.get('signed_records') or ()
            if isinstance(r, dict) and r.get('path') and HEX64.fullmatch(str(r.get('store_id') or '')) and HEX64.fullmatch(str(r.get('odb_sha') or ''))}


def unit_pairs(refs, by_ref_pairs):
    """{(record id, odb sha)} of the records a unit's refs name"""
    return {by_ref_pairs[x.split()[0]] for x in refs or () if isinstance(x, str) and x.split() and x.split()[0] in by_ref_pairs}


def apply(cache, gate=None):
    """moves what is not archived out of the signed sets, in place; returns the cache"""
    g = gate or Gate()
    if g.error:
        cache.setdefault('errors', []).append(g.error); cache['archive_gate'] = dict(applied=False, error=g.error); return cache
    tot = {}; by_ref = counted_shas(cache); pairs = counted_pairs(cache)
    for ent in (cache.get('plans') or {}).values():
        die = ent.get('die'); D = ent.get('designs') or {}; why = {}; basis = {}
        # FLOW-FLEET-R1 11-22: AUTO-EXPORT names a type's archive unit by its plan key (die hint) OR by its top module (die inferred from a lane / wave
        # path: s81p_slice_station__t36, qfd_qc_slw_sc for slw_sc_v2), so a type is looked up under both; it sat in pending_archive for hours otherwise
        PT = ent.get('plan_types') or {}
        names_of = dict(signed_types=lambda k: [x for x in dict.fromkeys([k, PT.get(k) if isinstance(PT.get(k), str) else None]) if x], signed_cores=lambda k: [k],
                        signed_designs=lambda k: [x for x in [(D.get(k) or {}).get('module'), k] if x])
        cnt = {}; novp = []
        for sk, pk in KEYS:
            s = ent.get(sk)
            if not isinstance(s, dict): continue
            pend = {}
            for k in list(s):
                ok, miss = g.check(die, names_of[sk](k), unit_shas(s[k], by_ref), unit_pairs(s[k], pairs))
                if ok:
                    basis[k] = ok
                    if sk != 'signed_designs' and not g.view_pack(die, names_of[sk](k)): novp.append(k)
                else: pend[k] = s.pop(k); why[k] = miss
            ent[pk] = pend; cnt[sk] = len(s); cnt[pk] = len(pend)
        cnt['no_view_pack'] = len(novp)
        ent['archive_gate'] = dict(counts=cnt, why=why, basis=basis, no_view_pack=sorted(novp))
        tot[die] = cnt
    cache['archive_gate'] = dict(applied=True, listed=g.listed, entries=len(g.ent), index_tsv=bool(g.rows or g.index), index_rows=len(g.index), store_records=len(g.store), dies=tot, archive_pending_warnings=g.warns,
                                 rule='signed = credited AND database + signoff.json non-empty in the AGIdock archive; a missing view pack is listed, not a count drop (or INDEX.tsv row, or signed-store record in an AGIdock archive); else pending archive, not counted')
    return cache


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--cache', default=str(STATE / 'release_tree_plan_cache.json'))
    a = ap.parse_args()
    c = apply(ungate(json.loads(pathlib.Path(a.cache).read_text())))
    print(json.dumps(c['archive_gate'], indent=1))
