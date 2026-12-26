#!/usr/bin/env python3
"""Every value of the composed QC layer programme: written before it is read, and read before it is overwritten.

Walks the commands of dv_layer.compose in the order in which they reach the slices, over two chained layers after the embedding row,
and keeps for every place the last write and whether anybody read it.  Places: slice VM, CROM, BTAB (row scales), PROG, and the ports
between the parts: the x stream to the column tiles, the scalar chain to the root, the all-reduce words out and back, q / k / v to
the KV side, the attention words back.  Checked per command: SU words (all operands in use, results, reductions), STN, PORTS windows,
ROOT, XC.  An address that the writer and the reader of a value do not share gives two errors: a write nobody reads and a read of an
old or missing value.  EXPECTED_UNREAD names the writes that are redundant by design; an entry that no longer occurs is an error.

Not checked: values, and dates (a reader that is chained to its writer is taken as correct when its command comes later; dv_layer
itself checks the windows).  The column tiles and the KV side are only the consumers / producers of their ports.
Exit 0 = no error, 1 = errors."""
import argparse
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dv_layer as L        # noqa: E402
import dv_lower as D        # noqa: E402
import dv_lower_mat as M    # noqa: E402
import dv_lower_vec as V    # noqa: E402

XLEN = dict(qkv=4096, o=V.ATT_BLK * D.BLOCK, gu=4096, down=D.NSLICE * D.BLOCK)      # x elements a matvec takes from the stream
MATVEC = {(1,): 'qkv', (12, 13): 'o', (16,): 'gu', (20, 21): 'down'}                 # stage pcs of the composition
AR_ROWS = 4096
EXPECTED_UNREAD = {
    ('VM RX', 'resid2.res2'): 'r of the last sum; the norm sum of the next layer computes the same value again (DV_OPT_DROP_NORM_SUM removes it)'}

NAME = {i: n for n, i in V.PIDX.items()}
# (reader, place): whose value it must be.  First group: the layer as lowered; second: added by DV_OPT_STREAM_RESIDUAL / DV_OPT_DROP_NORM_SUM
SOURCES = {
    ('SSQ.ssq', 'VM X'): ['embedding', 'resid2.res2'], ('embedding stream', 'VM X'): ['embedding'],
    ('qkv matvec', 'XSTREAM'): ['embedding stream', 'resid2.xs'], ('qkv', 'BTAB'): ['qkv scales'],
    ('qk.qkr', 'VM QKV'): ['qkv'], ('qk.qkr', 'VM RX'): ['SSQ.ssq'], ('qk.rs', 'VM SS'): ['qk.qkr'],
    ('qk.qn', 'VM QKV'): ['qk.qkr'], ('qk.qn', 'VM RS'): ['qk.rs'], ('qk.qn', 'CROM QG'): ['table'], ('qk.qn', 'CROM KG'): ['table'],
    ('qk.rlo', 'VM QN'): ['qk.qn'], ('qk.rhi', 'VM QN'): ['qk.qn'], ('qk.rlo', 'CROM ROPE'): ['table'], ('qk.rhi', 'CROM ROPE'): ['table'],
    ('attn.xa', 'VM ATT'): ['attn'], ('o matvec', 'XSTREAM'): ['attn.xa'], ('o', 'BTAB'): ['o scales'], ('all-reduce o', 'AR'): ['o'],
    ('resid1', 'ARBACK'): ['all-reduce o'], ('resid1.res1', 'VM T'): ['resid1'], ('resid1.res1', 'CROM PS1'): ['table'],
    ('resid1.res1', 'VM X'): ['embedding', 'resid2.res2'], ('resid1.xs', 'VM X'): ['resid1.res1'],
    ('gu matvec', 'XSTREAM'): ['resid1.xs'], ('gu', 'BTAB'): ['gu scales'],
    ('silu.gur', 'VM GU'): ['gu'], ('silu.gur', 'VM RX'): ['resid1.res1'], ('silu.silu', 'VM GU'): ['silu.gur'],
    ('down matvec', 'XSTREAM'): ['silu.silu'], ('down', 'BTAB'): ['down scales'], ('all-reduce down', 'AR'): ['down'],
    ('resid2', 'ARBACK'): ['all-reduce down'], ('resid2.res2', 'VM T'): ['resid2'], ('resid2.res2', 'CROM PS2'): ['table'],
    ('resid2.res2', 'VM X'): ['resid1.res1'], ('resid2.xs', 'VM X'): ['resid2.res2']}
if getattr(V, 'STREAM_RES', False):                        # the residual pass streams, a second pass writes X
    SOURCES.update({
        ('resid1.xs', 'VM X'): ['embedding', 'resid2.xs2'], ('resid1.res1', 'VM X'): ['embedding', 'resid2.xs2'],
        ('resid1.xs', 'VM T'): ['resid1'], ('resid1.xs', 'CROM PS1'): ['table'], ('resid2.xs2', 'VM T'): ['resid2'],
        ('resid2.xs2', 'CROM PS2'): ['table'], ('resid2.res2', 'VM X'): ['resid1.xs'], ('resid2.xs2', 'VM X'): ['resid1.xs'],
        ('SSQ.ssq', 'VM X'): ['embedding', 'resid2.xs2'], ('gu matvec', 'XSTREAM'): ['resid1.res1'],
        ('qkv matvec', 'XSTREAM'): ['embedding stream', 'resid2.res2']})
if getattr(L, 'DROP_NORM_SUM', False):
    SOURCES[('qk.qkr', 'VM RX')] = ['SSQ.ssq', 'resid2.res2']


class Flow:
    def __init__(self, rec):
        self.own = D.ownership()
        self.vm, self.cr = V.vm_map_vec(self.own), V.crom_map(self.own)
        self.blocks = self.own['residual']['blocks_per_slice']
        self.w, self.err, self.unread, self.count = {}, collections.Counter(), collections.Counter(), collections.Counter()
        self.where, self.sc, self.rec = {}, {}, rec
        self.prog, self.pending, self.lay = {}, [], M.btab_layout(self.own)
        self.pairs, self.stn_seen, self.streams = collections.Counter(), collections.Counter(), collections.Counter()
        self.expect_stn, self.xfrom = collections.Counter(), set()
        for m in ('qk', 'resid', 'silu', 'attn'):
            lw = V.lower_vec(m)
            for s, words in lw['prog'].items():
                for i, x in enumerate(words):
                    x = int(x, 16) if isinstance(x, str) else x
                    if x and self.prog.setdefault((int(s), i), x) != x:
                        self.err[f'PROG slice word {i}: families disagree'] += 1
        ssq = D.lower()
        for s, words in ssq['prog'].items():
            self.prog.setdefault((int(s), 0), int(words[0], 16) if isinstance(words[0], str) else words[0])
        for c in ssq['commands']:                          # ROOT configuration at start
            d = D.decode_cmd(int(c['cmd'], 16))
            if d['kind'] == 3:
                self.root(d)
        self.boot()

    def region(self, k):
        kind, s, a = k
        m = self.vm if kind == 'VM' else self.cr if kind == 'CROM' else {}
        n = [n for n, r in m.items() if r['base'] <= a < r['base'] + r['size']]
        return kind + ' ' + (n[0] if n else f'{a // 128 * 128}..') if kind in ('VM', 'CROM') else kind

    def write(self, k, who, table=False, cell=None):
        self.count['writes'] += 1
        o = self.w.get(k)
        if o and not o[1] and not table:
            self.unread[(self.region(k), o[0])] += 1
        self.w[k] = cell or [who, table]

    def read(self, k, who):
        self.count['reads'] += 1
        o = self.w.get(k)
        if not o:
            self.err[f'{who} reads {self.region(k)}: never written'] += 1
            return
        o[1] = True
        self.pairs[(who, self.region(k), o[0])] += 1

    def boot(self):
        for s in range(D.NSLICE):
            for n, r in self.cr.items():
                size = D.BLOCK * len(self.blocks[s]) if n in ('PS1', 'PS2') else r['size']
                for a in range(r['base'], r['base'] + size):
                    self.write(('CROM', s, a), 'table', True)
        for name, per in self.lay.items():
            for s, lst in per.items():
                for e in lst:
                    for j in range(e['words']):
                        self.write(('BTAB', s, e['sbase'] + j), f'{name} scales', True)

    def root(self, d):
        self.rootcfg = dict(getattr(self, 'rootcfg', {}), **{str(d['dst']): d})

    def su(self, s, pidx, who):
        x = self.prog.get((s, pidx))
        if not x:
            self.err[f'{who}: PROG word {pidx} is empty'] += 1
            return
        f = D.su_unpack(x)
        use_b = f['ma'] == V.MA_AB or f['ad'] == V.AD_NEGB or f['md']
        use_c = f['ad'] in (V.AD_Q, V.AD_C) or f['mc']
        out = []
        for o in range(f['nout']):
            for i in range(f['nin']):
                for n, use, rom in (('a', 1, 'WROM'), ('b', use_b, 'CROM'), ('c', use_c, 'CROM')):
                    if use:
                        a = (f[n] + o * f[n + 'so'] + i * f[n + 'si']) & 0xFFFFFF
                        if f[n + 'src']:
                            self.read((rom, s, a) if rom == 'CROM' else ('BTAB', s, a >> 4), who)
                        else:
                            self.read(('VM', s, a), who)
                if f['dst']:
                    out.append((f['dst'], (f['d'] + o * f['dso'] + i * f['dsi']) & 0xFFFFFF))
            if f['red']:
                out.append((1, (f['rb'] + o * f['rso']) & 0xFFFFFF))
        for dst, a in out:                                 # an op reads before it writes in place
            sp, low = a >> 22, a & 0x3FFFFF
            if dst == V.DST_KV:
                self.write(('KV', 0, a), who, True)
            elif sp == 0:
                self.write(('VM', s, a), who)
            elif sp == 1:
                self.write(('XSTREAM', 0, low), who)
                self.xfrom.add(s)
            elif sp == 2:
                self.write(('D2D', 0, low), who, True)
            else:
                self.scalar(low, who)

    def scalar(self, tag, who):
        """the root fires when all partial sums of its configuration are there: r lands in every slice"""
        if tag in self.sc:
            self.err[f'{who}: partial sum {tag} sent twice'] += 1
        self.sc[tag] = who
        nb = next(d['nb'] for d in self.rootcfg.values() if d['root'])
        if len(self.sc) == nb:
            if sorted(self.sc) != list(range(nb)):
                self.err[f'{who}: partial sums {sorted(self.sc)[:4]}.. of {nb}'] += 1
            cell = [who, False]                            # one value for all slices: a reader in any slice is a reader
            for s in range(D.NSLICE):
                self.write(('VM', s, self.rootcfg[str(s)]['rx']), who, cell=cell)
            self.sc = {}

    def stn(self, d, who):
        s = d['dst']
        self.stn_seen[(who, s, bool(d['sdst']))] += 1
        if d['sdst'] == 0:
            return
        k = (d['dbase'] - (self.vm['QKV' if who == 'qkv' else 'GU']['base'] if d['sdst'] == V.DST_VM else 0)) // D.BLOCK
        own = [e['sbase'] for i, e in enumerate(self.lay[who].get(s, [])) if (e['block'] if d['sdst'] != V.DST_VM else i) == k]
        if own != [d['sbase']]:
            self.err[f'{who} STN slice {s}: row scales from {d["sbase"]}, the block at {d["dbase"]} has {own}'] += 1
        for j in range(d['nwords']):
            self.read(('BTAB', s, d['sbase'] + j), who)
            for i in range(16):
                a = d['dbase'] + 16 * j + i
                self.write(('VM', s, a) if d['sdst'] == V.DST_VM else ('AR', 0, a), who)

    def port(self, name, n, d, who, last):
        """a landing window: n words of 16 after the arm command"""
        s = d['dst']
        if name == 'ar':
            for rows, w in self.pending:                   # the first words are back: the operation has taken its input
                self.take('AR', rows, w)
                for i in range(rows):
                    self.write(('ARBACK', 0, i), w)
            self.pending = []
            for i in range(16 * n):
                self.read(('ARBACK', 0, last + i), who)
        base = d[name + '_base'] + (last if name == 'dd' else 0)
        for i in range(16 * n):
            self.write(('VM', s, base + i), who)

    def take(self, kind, n, who):
        """a part outside the slices takes n elements of a port and leaves it empty"""
        for a in range(n):
            self.read((kind, 0, a), who)
        extra = [k for k in self.w if k[0] == kind and k[2] >= n]
        if extra:
            self.err[f'{kind}: {len(extra)} elements beyond the {n} that {who} takes'] += 1
        for k in [k for k in self.w if k[0] == kind]:
            del self.w[k]

    def run(self, items):
        arm, seen = {}, collections.Counter()
        for t1, c, who in items:
            if isinstance(c, str):
                self.take('XSTREAM', XLEN[c], f'{c} matvec')
                if set(self.streams) != self.xfrom:
                    self.err[f'{c} matvec: stream direction set in slices {sorted(self.streams)}, x comes from {sorted(self.xfrom)}'] += 1
                self.streams.clear()
                self.xfrom.clear()
                want = collections.Counter((c, s, role == 'fin') for r in M.rounds_of(self.own, c) for s, _, role in r)
                self.expect_stn.update(want)
                continue
            d = D.decode_cmd(c)
            self.count['commands'] += 1
            k = d['kind']
            if d['dst'] == 14:                             # the die control's own segment base, no slice takes it
                continue
            if k == 1:
                self.su(d['dst'], d['pidx'], f'{who}.{NAME.get(d["pidx"], d["pidx"])}')
            elif k == 2:
                self.stn(d, who)
            elif k == 3:
                self.root(d)
            elif k == 5:
                self.streams[d['dst']] += 1
            elif k == 0 and d['sub'] == 0:
                self.pending.append((16 * d['words'], f'all-reduce {who}'))      # its words come on the compiled dates after the command
            elif k == 4:
                for n in ('ar', 'dd', 'em'):
                    if d[n + '_en']:
                        arm[(n, d['dst'])] = (t1, d)
                    elif (n, d['dst']) in arm:
                        t, a = arm.pop((n, d['dst']))
                        self.port(n, t1 - t, a, who, seen[(n, who)])
                        seen[(n, who)] += 16 * (t1 - t)
        for n, s in arm:
            self.err[f'landing window {n} of slice {s} stays open'] += 1


def order(rec):
    """[(date at the slices' command pin, command or matvec name, family)]"""
    it = []
    for e in rec['events']:
        c = int(e['cmd'], 16)
        fam = re.split(r'[: ]', e['label'])[0]
        it.append((e['edge_w5'] + (D.cmd_edges(c >> 112) if c >> 112 < D.NSLICE and getattr(D, 'BOUND', None) else 0), c, fam))
    for st in rec['composition']['stages']:
        n = MATVEC.get(tuple(st['pcs']))
        if n:
            it.append((st['start'], n, n))
    # commands on one edge: ROOT / PORTS / STN before SU
    return sorted(it, key=lambda x: (x[0], isinstance(x[1], int) and D.decode_cmd(x[1])['kind'] == 1))


def check(rec=None):
    rec = rec or L.compose(1)
    f = Flow(rec)
    ch = M.Chain(D.slice_map())
    M.lower_embed(40, ch)
    f.run(sorted((e, c, 'embedding') for e, (c, _) in ch.used.items()))
    for s in range(D.NSLICE):                              # layer 0: the landed row goes onto the x stream
        f.streams[s] += 1
        f.su(s, V.PIDX.get('xse', V.PIDX['xs']), 'embedding stream')
        if getattr(L, 'DROP_NORM_SUM', False):                                # layer 0 has no residual before it and keeps the norm sum
            f.su(s, V.PIDX['ssq'], 'SSQ.ssq')
    items = order(rec)
    for _ in range(2):
        f.run(items)
    err = [f'{n} x {e}' for e, n in sorted(f.err.items())]
    for k in sorted(set(f.stn_seen) | set(f.expect_stn)):
        if f.stn_seen[k] != f.expect_stn[k]:
            err.append(f'{k[0]} STN slice {k[1]} ({"result" if k[2] else "neighbour half"}): {f.stn_seen[k]} commands, {f.expect_stn[k]} rounds')
    for (who, reg, src), n in sorted(f.pairs.items()):
        if src not in SOURCES.get((who, reg), ()):
            err.append(f'{n} x {who} reads {reg}: holds the value of {src}')
    known = set()
    for (reg, who), n in sorted(f.unread.items()):
        if (reg, who) in EXPECTED_UNREAD:
            known.add((reg, who))
        else:
            err.append(f'{n} x {who} writes {reg}: overwritten before anybody reads it')
    if not getattr(V, 'STREAM_RES', False) and not getattr(L, 'DROP_NORM_SUM', False):
        err += [f'expected redundant write {k} no longer occurs: remove it from EXPECTED_UNREAD' for k in EXPECTED_UNREAD if k not in known]
    return dict(errors=err, redundant=[dict(place=k[0], writer=k[1], why=EXPECTED_UNREAD[k]) for k in sorted(known)], **f.count, pairs=[f'{a} | {b} | {c}' for a, b, c in sorted(f.pairs)])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out')
    a = ap.parse_args()
    r = check()
    if a.out:
        Path(a.out).write_text(json.dumps(r, indent=1) + '\n')
    print(json.dumps({k: v for k, v in r.items() if k not in ('errors', 'pairs')}))
    print('\n'.join(r['errors']) or 'no error')
    return int(bool(r['errors']))


if __name__ == '__main__':
    raise SystemExit(main())
