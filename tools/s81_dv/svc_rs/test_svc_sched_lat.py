#!/usr/bin/env python3
"""SVC-SCHED: the svc schedule ROM as an output of the bound plan (svc_rs_embed.py / svc_rs_tree.py --lat,
svc_sched_from_bind.py).  The arrival simulator below walks the lane selects of the GENERATED sx_role words (the RTL's
routing) and the GENERATED offsets / gd / drain slots; it shares no recursion with the generators."""
import contextlib, io, json, os, random, re, subprocess, sys, tempfile, unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import svc_rs_embed as E
import svc_rs_tree as T
import svc_sched_from_bind as B

ROOT = HERE.parents[2]
RTL = ROOT / 'rtl/dsrom_sys/s81_dv/svc_rs'
FACES = 'NESW'


def nb(s, f):
    c, r = s // 2, s % 2
    r += {'N': 1, 'S': -1}.get(FACES[f], 0)
    c += {'E': 1, 'W': -1}.get(FACES[f], 0)
    return 2 * c + r if 0 <= r < 2 and 0 <= c < 8 else None


def table(fn=lambda cls, a, b: 0, a_in=lambda s: 0, a_out=lambda s: 0, host=(0, 0)):
    edges = {c: {f'{a}>{nb(a, f)}': {'delta': fn(c, a, nb(a, f))} for a in range(16) for f in range(4)
                 if nb(a, f) is not None} for c in ('dn', 'pr', 'gather', 'scatter', 'up')}
    return dict(schema=E.LAT_SCHEMA, plan_sha256='0' * 64, bus_groups_sha256='1' * 64, hypothetical=False, edges=edges,
                slices={str(s): {'A_in': a_in(s), 'A_out': a_out(s)} for s in range(16)},
                host_entry={'W': {'q': host[0]}, 'E': {'q': host[1]}})


def generate(lat, d):
    p = Path(d) / 'lat.json'
    p.write_text(json.dumps(lat))
    with contextlib.redirect_stdout(io.StringIO()):
        argv = sys.argv
        try:
            sys.argv = ['x', '--lat', str(p), '--out', d]
            E.main()
        finally:
            sys.argv = argv
        T.main(['--lat', str(p), '--out', d])
    sx = (Path(d) / 'dsdv_svc_sx_roles.svh').read_text()
    rs = (Path(d) / 'dsdv_svc_rs_roles.svh').read_text()
    return sx, rs, json.loads((Path(d) / 'tree.json').read_text())


def sx_fields(text):
    out = {}
    for s, h in re.findall(r"4'd(\d+): sx_role = 44'h([0-9a-f]+);", text):
        v = int(h, 16)
        f = lambda lo, w: (v >> lo) & ((1 << w) - 1)
        out[int(s)] = dict(ga=f(0, 3), gb=f(3, 3), go=[f(6 + 3 * i, 3) for i in range(4)], grt=f(18, 1))
    offs = {int(a): int(b) for a, b in re.findall(r'^        (\d+): sx_role_off = (\d+);', text, re.M)}
    return out, offs


def arrive(roles, offs, lat):
    """-> ([(node slice, ta, tb)], root time): a leaf is at its slice centre at off + 1, a link costs 5 + delta,
    the adder 5; go / ga / gb codes: 1 leaf, 6 adder, 2 + f = the lane arriving on face f."""
    nodes = {}

    def at(s, code):
        if code == 1:
            return offs[s] + 1
        if code == 6:
            return node(s)
        f = code - 2
        a = nb(s, f)
        back = (f + 2) % 4
        return at(a, roles[a]['go'][back]) + 5 + lat['edges']['gather'][f'{a}>{s}']['delta']

    def node(s):
        if s not in nodes:
            r = roles[s]
            nodes[s] = (at(s, r['ga']), at(s, r['gb']))
        return max(nodes[s]) + 5
    root = [s for s, r in roles.items() if r['grt']]
    assert len(root) == 1
    t = node(root[0])
    return [(s, a, b) for s, (a, b) in nodes.items()], t


def role_words(rs):
    return {int(s): int(h, 16) for s, h in re.findall(r"4'd(\d+): rs_role = 22'h([0-9a-f]+);", rs)}


class Zero(unittest.TestCase):
    def test_tree_headers_unchanged(self):
        """no table: every mode reproduces the committed headers and records byte for byte"""
        with tempfile.TemporaryDirectory() as d:
            for p in ('tools/s81_dv/svc_rs/svc_rs_embed.py', 'tools/s81_dv/svc_rs/svc_rs_tree.py'):
                q = Path(d) / p
                q.parent.mkdir(parents=True, exist_ok=True)
                q.write_text((ROOT / p).read_text())
            (Path(d) / 'rtl/dsrom_sys/s81_dv/svc_rs').mkdir(parents=True)
            (Path(d) / 'results/arch/s81_dv_1016/svc_rs').mkdir(parents=True)
            env = {k: v for k, v in os.environ.items() if not k.startswith('OT_SVC_')}
            g72 = dict(env, OT_SVC_GROUP_LINK_LAT='3')
            for args, e in ((['embed'], env), (['embed', '--heads', '8'], env), (['embed', '--link-extra', '3'], g72),
                            (['embed', '--link-extra', '3', '--heads', '8'], g72), (['tree'], env),
                            (['tree', '--allq'], env), (['tree'], g72)):
                subprocess.run([sys.executable, '-B', f'{d}/tools/s81_dv/svc_rs/svc_rs_{args[0]}.py', *args[1:]],
                               check=True, env=e, stdout=subprocess.DEVNULL)
            n = 0
            for f in Path(d).glob('rtl/**/*.svh'):
                self.assertEqual(f.read_bytes(), (ROOT / f.relative_to(d)).read_bytes(), f.name)
                n += 1
            self.assertEqual(n, 10)
            for f in ('tree.json', 'tree_group72.json', 'embed_group72.json'):
                p = f'results/arch/s81_dv_1016/svc_rs/{f}'
                self.assertEqual((Path(d) / p).read_bytes(), (ROOT / p).read_bytes(), f)

    def test_zero_table_is_today(self):
        with tempfile.TemporaryDirectory() as d:
            sx, rs, tj = generate(table(), d)
            strip = lambda t: [l for l in t.splitlines() if 'PLAN-SPECIFIC' not in l]
            self.assertEqual(sx, (RTL / 'dsdv_svc_sx_roles.svh').read_text())
            self.assertEqual(strip(rs), strip((RTL / 'dsdv_svc_rs_roles.svh').read_text()))
            self.assertEqual(set(tj['bound']['excess'].values()), {0})
            self.assertEqual(set(tj['compiler']['excess'].values()), {0})
            self.assertEqual(tj['bound']['entry_start_offset']['W_issue_delay'], 0)


class Bound(unittest.TestCase):
    def check(self, lat, d):
        sx, rs, tj = generate(lat, d)
        roles, offs = sx_fields(sx)
        self.assertEqual(E.LAT_SCHEMA, lat['schema'])
        self.assertEqual(E.sx_words(sx), E.sx_words((RTL / 'dsdv_svc_sx_roles.svh').read_text()))
        nodes, _ = arrive(roles, offs, lat)
        self.assertEqual(len(nodes), 15)
        for s, a, b in nodes:
            self.assertEqual(a, b, f'node at slice {s}')
        self.assertEqual(min(offs.values()), 0)
        words = role_words(rs)
        par = {s: (w >> 8) & 7 for s, w in words.items()}
        entry = {s for s in par if par[s] == 0}
        self.assertEqual(entry, {5, 11})

        def path(s, cls, down):
            tot = 0
            while par[s]:
                p = nb(s, par[s] - 1)
                tot += 5 + lat['edges'][cls][f'{p}>{s}' if down else f'{s}>{p}']['delta']
                s = p
            return tot
        a_in = {s: lat['slices'][str(s)]['A_in'] for s in par}
        a_out = {s: lat['slices'][str(s)]['A_out'] for s in par}
        gd = {s: w >> 14 for s, w in words.items()}
        self.assertTrue(all(0 <= v < 256 for v in gd.values()))
        # absolute time of a share's output pins, minus its leaf offset, is one value for all 16 slices
        pins = {s: path(s, 'dn', True) + a_in[s] + gd[s] + a_out[s] for s in par}
        self.assertEqual(len({pins[s] - offs[s] for s in par}), 1)
        self.assertEqual(min(pins[s] - offs[s] for s in par), max(path(s, 'dn', True) + a_in[s] + a_out[s] for s in par) + 1)
        tile = {s: w & 15 for s, w in words.items()}
        back = {s: path(s, 'pr', False) for s in par}
        quarter = [(int(i) // 16, int(i) % 16, int(v)) for i, v in re.findall(r"6'd(\d+): rs_pvslot = 8'd(\d+);", rs)]
        self.assertEqual(len(quarter), 16)
        allq = {}
        for s, v in re.findall(r"4'd(\d+): rs_pvslot_all = 10'd(\d+);(?:   // tile)", rs):
            allq.setdefault(int(s), int(v))
        tail = rs[rs.index('`else'):rs.index('`endif', rs.index('`else'))]
        allq.update({int(s): int(v) for s, v in re.findall(r"4'd(\d+): rs_pvslot_all = 10'd(\d+);", tail)})
        self.assertEqual(len(allq), 16)
        groups = [{s: (v, tile[s] % 4) for st, s, v in quarter if st == q} for q in range(4)]
        groups += [{s: (allq[s], tile[s] % 8) for s in par if (s // 2 < 4) == w} for w in (True, False)]
        for g in groups:
            t = {s: pins[s] + v + back[s] for s, (v, _) in g.items()}
            self.assertEqual(len({t[s] - 40 * g[s][1] for s in g}), 1, 'a word misses its window at the entry')
            spans = sorted((x, x + 40) for x in t.values())
            self.assertTrue(all(a[1] <= b[0] for a, b in zip(spans, spans[1:])))
        return offs, gd, tj, quarter, allq

    def test_one_gather_edge(self):
        base = sx_fields((RTL / 'dsdv_svc_sx_roles.svh').read_text())[1]
        # tile 3's slice -> node (2, 3): the adjacent link; every leaf outside the delayed operand moves one cycle
        (src,), dst = [E.sid(E.LEAF[3])], E.sid(E.NODE[(2, 3)])
        self.assertIn(dst, [nb(src, f) for f in range(4)])
        lat = table(lambda c, a, b: int(c == 'gather' and (a, b) == (src, dst)))
        with tempfile.TemporaryDirectory() as d:
            offs = self.check(lat, d)[0]
        want = {E.sid(E.LEAF[t]): base[E.sid(E.LEAF[t])] + (t != 3) for t in range(16)}
        low = min(want.values())
        self.assertEqual(offs, {s: v - low for s, v in want.items()})
        # the ROM of today does not align this plan (negative control of the simulator)
        r = sx_fields((RTL / 'dsdv_svc_sx_roles.svh').read_text())[0]
        self.assertTrue(any(a != b for _, a, b in arrive(r, base, lat)[0]))

    def test_cut_on_odd_slices_is_absorbed_by_gd(self):
        with tempfile.TemporaryDirectory() as d:
            o0, g0, _, q0, a0 = self.check(table(), d)
        with tempfile.TemporaryDirectory() as d:
            o1, g1, _, q1, a1 = self.check(table(a_in=lambda s: 3 * (s & 1), a_out=lambda s: 3 * (s & 1)), d)
        self.assertEqual((o0, q0, a0), (o1, q1, a1))
        # offsets and drain slots unchanged; the 6 cycles show only in gd: the latest GO path grows from 15 (even,
        # depth 3) to 16 (odd, depth 2 + 6), so every lo share starts 1 later and every hi share 5 earlier
        self.assertEqual({s: g1[s] - g0[s] for s in g0}, {s: 1 - 6 * (s & 1) for s in g0})

    def test_compiler_terms_uniform_cut(self):
        """a uniform cut K on all 16 slices moves PV_LAT and the P frame by 2 K (lower_svc.set_att_k), nothing else"""
        with tempfile.TemporaryDirectory() as d:
            x = self.check(table(a_in=lambda s: 3, a_out=lambda s: 3), d)[2]['compiler']['excess']
        self.assertEqual(x, dict(pv_pin=6, p_frame=6, score_tap=0, status_after_pv=0))

    def test_entry_offset(self):
        with tempfile.TemporaryDirectory() as d:
            b = self.check(table(host=(24, 31)), d)[2]['bound']['entry_start_offset']
        self.assertEqual((b['W_issue_delay'], b['E_issue_delay']), (7, 0))

    def test_random_tables(self):
        for seed in range(40):
            r = random.Random(seed)
            v = {}
            lat = table(lambda c, a, b: v.setdefault((c, a, b), r.randrange(0, 9)),
                        a_in=lambda s: 3 * (s & 1) + r.randrange(0, 2), a_out=lambda s: 3 * (s & 1))
            with self.subTest(seed=seed), tempfile.TemporaryDirectory() as d:
                self.check(lat, d)

    def test_overflow_and_missing_lane_are_errors(self):
        with tempfile.TemporaryDirectory() as d, self.assertRaisesRegex(AssertionError, 'width|fit'):
            generate(table(lambda c, a, b: 60), d)
        lat = table()
        del lat['edges']['dn']['5>3']
        with tempfile.TemporaryDirectory() as d, self.assertRaisesRegex(E.MissingLane, 'dn lane 5>3'):
            generate(lat, d)


class FromBind(unittest.TestCase):
    def fixture(self, second):
        faces = {s: {} for s in range(16)}
        faces[0]['$9'] = {'Y': ['ro_n']}
        m = lambda lo, hi, st: dict(sink_port='A', sink_bits=[[lo, hi]], source='u_rsv_00.$9.Y', asbuilt_stages=3,
                                    landed_stages=st, lane='attn__x')
        h = lambda sid: dict(sink=f'u_rsv_{sid:02d}.u.u_program', sink_part='p', src_part='s', members=[
            dict(sink_port='q', sink_bits=[[0, 0]], source='u_col.o', asbuilt_stages=3, landed_stages=sid, lane='l')])
        bus = dict(landing=[dict(sink='u_rsv_01.$1', sink_part='svc_1', src_part='svc_0',
                                 members=[m(0, 463, 8), m(464, 513, second)]), h(5), h(11)])
        att = {s: ('m', s & 1, s & 1) for s in range(16)}
        return bus, faces, att

    def test_whole_word(self):
        r = B.build(*self.fixture(8))
        self.assertEqual(r['edges']['pr']['0>1']['delta'], 8)       # the whole depth: nothing subtracted
        self.assertEqual((r['slices']['1']['A_in'], r['slices']['0']['A_in']), (1, 0))
        self.assertFalse(r['hypothetical'])

    def test_torn_word(self):
        with self.assertRaisesRegex(B.LatError, 'torn'):
            B.build(*self.fixture(6))
        r = B.build(*self.fixture(6), torn_max=True)
        self.assertTrue(r['hypothetical'])
        self.assertEqual(r['edges']['pr']['0>1']['delta'], 8)
        self.assertEqual([(p['bits'], p['pad']) for p in r['torn'][0]['pads']], [(50, 2)])

    def seam_bus(self, in_sinks, in_depths=(2, 2)):
        bus, faces, att = self.fixture(8)
        mem = lambda src, st: dict(sink_port='i', sink_bits=[[0, 7]], source=src, asbuilt_stages=0, landed_stages=st, lane='seam')
        bus['landing'].append(dict(sink='u_rsv_01.u.$3', sink_part='svc_1_rs', src_part='svc_1',
                                   members=[mem('u_rsv_01.u.u_att.$driver$l_d.Q', 2)]))
        for sink, st in zip(in_sinks, in_depths):
            bus['landing'].append(dict(sink=sink, sink_part='svc_1', src_part='svc_1_rs', members=[mem('u_rsv_01.u.$9.Y', st)]))
        return bus, faces, att

    def test_seam_from_stream_driver_sinks(self):
        r = B.build(*self.seam_bus(['u_rsv_01.u.u_att.$driver$cq_d', 'u_rsv_01.u.u_att.u_a.$402'], (2, 3)))
        s = r['slices']['1']
        self.assertEqual((s['seam_in'], s['seam_out'], s['seam_in_basis']), (2, 2, 'cq/chw driver sinks'))

    def test_seam_without_stream_driver_sinks(self):        # row3 netlist: REVIEW-SVCR change d
        r = B.build(*self.seam_bus(['u_rsv_01.u.u_att.u_a.$402', 'u_rsv_01.u.u_att.u_a.u_rn_a']))
        s = r['slices']['1']
        self.assertEqual((s['seam_in'], s['seam_out'], s['A_in']), (2, 2, 3))
        self.assertIn('all attention-side sinks', s['seam_in_basis'])
        with self.assertRaisesRegex(B.LatError, 'no cq/chw seam sink'):
            B.build(*self.seam_bus(['u_rsv_01.u.u_att.u_a.$402', 'u_rsv_01.u.u_att.u_a.u_rn_a'], (2, 3)))

    def test_knob_bind_needs_the_tree(self):
        import tempfile
        att = {s: ('m', 5, 0) for s in range(16)}
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(B.source_cut(d, None, att)[0], att)                       # no asbuilt.ys: as before
            (Path(d) / 'asbuilt.ys').write_text('read_slang -DOT_SVC_H8 -DOT_SVC_SETAP_D=3 x.sv\n')
            self.assertEqual(B.source_cut(d, None, att)[0], att)
            (Path(d) / 'asbuilt.ys').write_text('read_slang -DOT_SVC_H8 -DOT_SVC_ATT_K=10 x.sv\n')
            with self.assertRaisesRegex(B.LatError, 'pass --tree'):
                B.source_cut(d, None, att)


if __name__ == '__main__':
    unittest.main()
