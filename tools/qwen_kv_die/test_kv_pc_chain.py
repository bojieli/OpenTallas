"""The embedding return calendar on a bound die: registers per chain station and between the PCs (kvjc3_pc_chain.load_chain).
The calendar itself is played on the RTL by kvcal15_emb_die_gate.sh (c_die, r_die and their wrong versions)."""
import contextlib
import copy
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))
import kv_static_programme as P  # noqa: E402
import kvjc3_pc_chain as C  # noqa: E402
from test_kv_cal15 import DIE, LAYOUT  # noqa: E402

DOC = json.loads((HERE / 'kv_pc_chain_example.json').read_text())
SOURCE = HERE.parents[1] / 'rtl/qwen_sys/static_embedding_20261014/qkd_kv_pc_chain_station_b.sv'


def load(doc, **kw):
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'c.json'
        p.write_text(json.dumps(doc))
        return C.load_chain(p, **kw)


class Station(unittest.TestCase):
    def test_bound_and_source(self):
        self.assertEqual(C.station_hop(C.BOUND_STATION), 2)
        self.assertEqual(C.station_hop(SOURCE), 1)

    def test_other_forms_stop(self):
        t = C.BOUND_STATION.read_text()
        for a, b in (('.d(port_fwd_d[fp]), .q(dout[fp])', '.d(port_fwd_d[fp]), .q(mid[fp])'),
                     ('c[W-1:F_V+2] <= di[W-1:F_V+2];', 'c[W-1:F_V+2] <= di_q[W-1:F_V+2];'),
                     ('port_fwd_d = {bt, c[', 'port_fwd_d = {bt, c_q[')):
            self.assertIn(a, t)
            with tempfile.TemporaryDirectory() as d:
                p = Path(d) / 's.sv'
                p.write_text(t.replace(a, b))
                with self.assertRaises(ValueError):
                    C.station_hop(p)


class Table(unittest.TestCase):
    def test_missing_or_wrong_count_stops(self):
        load(DOC)
        for st in C.STACKS:
            for d, k in (('out', '31>30'), ('back', '0>1')):
                for v in (None, -1, 1.0, True, '1', 64):
                    x = copy.deepcopy(DOC)
                    x['stacks'][st][d][k] = v
                    with self.assertRaises(ValueError):
                        load(x)
                x = copy.deepcopy(DOC)
                del x['stacks'][st][d][k]
                with self.assertRaises(ValueError):
                    load(x)
        x = copy.deepcopy(DOC)
        x['stacks']['WS']['out']['0>31'] = 1
        with self.assertRaises(ValueError):
            load(x)
        x = copy.deepcopy(DOC)
        del x['stacks']['EN']
        with self.assertRaises(ValueError):
            load(x)
        for k in ('schema', 'plan_sha256', 'bus_groups_sha256'):
            with self.assertRaises(ValueError):
                load({**DOC, k: 'x'})

    def test_from_link_table(self):
        head = 'stack\tdirection\tfrom\tto\tcycles\n'
        rows = [f'{s}\tout\tkvs_hroot_{s}.o_pc\tkvpc_{s}_31.i_next\t5' for s in C.STACKS]
        for s in C.STACKS:
            for d, k, a, b in (('out', 'out', 'o_prev', 'i_next'), ('return', 'back', 'o_next', 'i_prev')):
                for link, n in DOC['stacks'][s][k].items():
                    x, y = link.split('>')
                    rows.append(f'{s}\t{d}\tkvpc_{s}_{x}.{a}\tkvpc_{s}_{y}.{b}\t{n}')
        got = C.chain_from_tsv('# plan\n' + head + '\n'.join(rows), DOC['plan_sha256'], DOC['bus_groups_sha256'])
        self.assertEqual(got['stacks'], DOC['stacks'])
        with self.assertRaises(ValueError):
            C.chain_from_tsv(head + '\n'.join(rows + rows[-1:]), DOC['plan_sha256'], DOC['bus_groups_sha256'])
        with self.assertRaises(ValueError):
            load(C.chain_from_tsv(head + '\n'.join(rows[:-1]), DOC['plan_sha256'], DOC['bus_groups_sha256']))
        with self.assertRaises(ValueError):
            C.chain_from_tsv(head + rows[5].rsplit('\t', 1)[0] + '\tMISSING', DOC['plan_sha256'], DOC['bus_groups_sha256'])

    def test_direction(self):
        x = copy.deepcopy(DOC)
        for s in x['stacks'].values():
            for t in s.values():
                t.update(dict.fromkeys(t, 0))
        x['stacks']['WN']['out']['17>16'], x['stacks']['ES']['back']['8>9'] = 3, 5
        c, r = load(x), [0] * 4
        z = dict(c, out=[[0] * 31] * 4, back=[[0] * 31] * 4)
        self.assertEqual([p for p in range(32) if C.chain_in(1, p, r, c) - C.chain_in(1, p, r, z) == 3], list(range(17)))
        self.assertEqual([p for p in range(32) if C.chain_back(2, p, c) == 5], list(range(9)))
        self.assertEqual([p for p in range(32) if C.chain_in(2, p, r, c) != C.chain_in(2, p, r, z) or C.chain_back(1, p, c)], [])


class Endpoint(unittest.TestCase):
    ONE = C.BOUND_STATION.parents[4] / 'rtl/qwen_sys/static_embedding_20261014/qkd_static_kv_pc_es_merge.sv'
    TWO = """module qkd_embedding_static_pc_strap (input clk);
    reg [1:0] np, nh; reg [41:0] tag [0:1]; reg [259:1] h_d [0:1];
    wire sw = !scale && near; map u_map (.scale(m_scale));
    always @(posedge clk) if (issue_v && (!boot_ready || np == 2'd2)) fault <= 1;
endmodule
"""

    def test_reads_out(self):
        self.assertEqual(C.open_reads(C.emb_calendar(92, [0] * 4)), 1)
        self.assertEqual(C.open_reads(C.emb_calendar(535, [0] * 4, scale_gap=8, chain=load(DOC))), 2)

    def test_core_with_one_read_stops(self):
        one, two = C.emb_calendar(92, [0] * 4), C.emb_calendar(535, [0] * 4, scale_gap=8)
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / 'two.sv'
            p.write_text(self.TWO)
            self.assertEqual((C.endpoint_reads(self.ONE), C.endpoint_reads(p)), (1, 2))
            C.require_endpoints(one, [self.ONE, self.ONE])
            C.require_endpoints(two, [p, p])
            for cores in ([self.ONE, p], [p, self.ONE]):
                with self.assertRaisesRegex(ValueError, 'holds one'):
                    C.require_endpoints(two, cores)
            for a, b in (("np == 2'd2", "np == 2'd3"), ('tag [0:1]', 'tag [0:2]'), ('h_d [0:1]', 'h_d'), ('!scale && near', "1'b0"), ('.scale(m_scale)', '.scale(scale)'), ('reg [1:0] np', 'reg pending; reg [1:0] np')):
                p.write_text(self.TWO.replace(a, b))
                with self.assertRaises(ValueError):
                    C.endpoint_reads(p)

    def test_two_read_core_needs_the_two_read_calendar(self):
        for lat, gap, ok in ((92, None, False), (535, 8, True), (436, 8, True), (435, 8, False), (492, 64, True), (491, 64, False)):
            cal = C.emb_calendar(lat, [0] * 4, scale_gap=gap)
            if ok:
                C.require_endpoints(cal)
            else:
                with self.assertRaisesRegex(ValueError, 'OT_KV_PCC_RF4'):
                    C.require_endpoints(cal)

    def test_image_of_a_bound_die_stops(self):
        c, z = load(DOC), dict(relay=[0] * 4, return_relay=[0] * 4)
        with mock.patch.object(P, 'ES_SCALE_GAP', 8), mock.patch.object(C, 'endpoint_reads', return_value=1):
            with contextlib.redirect_stderr(io.StringIO()) as said:
                P.es_cfg_words(535, **z)
            self.assertIn('endpoint form not checked', said.getvalue())
            with self.assertRaisesRegex(ValueError, 'holds one'):
                P.es_cfg_words(535, chain=c, **z)
        with mock.patch.object(P, 'ES_SCALE_GAP', 8), mock.patch.object(C, 'endpoint_reads', return_value=2):
            with contextlib.redirect_stderr(io.StringIO()) as said:
                P.es_cfg_words(535, chain=c, **z)
            self.assertEqual(said.getvalue(), '')


class Calendar(unittest.TestCase):
    def test_words_reach_the_root_in_order(self):
        c = load(DOC)
        for lat, gap in ((92, None), (535, 8)):
            down, ret = [83, 25, 72, 16], [68, 22, 78, 33]
            cal = C.emb_calendar(lat, down, return_relay=ret, scale_gap=gap, chain=c)
            for name, pc in cal['pcs'].items():
                s, p = pc['stack'], pc['pc']
                age = C.ROOT + down[s] + 2 * (31 - p) + sum(c['out'][s][p:])
                at = age + C.PLAYER + pc['offsets']['TRN'] + C.TRAIN_HOP * (32 - p) + sum(c['back'][s][p:]) + ret[s]
                self.assertEqual(at, cal['first_root_beat'] + 32 * s + p, name)

    def test_unbound_model_unchanged(self):
        self.assertEqual(C.emb_calendar(92, [0] * 4)['last_word'], 327)
        self.assertEqual(C.chain_in(0, 0, [0] * 4), 2 + 31)


class Programme(unittest.TestCase):
    def test_die_without_a_table_stops(self):
        with mock.patch.dict(os.environ):
            os.environ.pop('OT_KV_PC_CHAIN', None)
            with self.assertRaisesRegex(ValueError, 'OT_KV_PC_CHAIN'):
                P.die_pc_chain()

    def test_table_of_another_plan_stops(self):
        sha = lambda b: hashlib.sha256(b).hexdigest()
        with tempfile.TemporaryDirectory() as t, mock.patch.dict(os.environ):
            t = Path(t)
            for n in ('bg', 'plan', 'other'):
                (t / n).write_text(n)
            (t / 'c.json').write_text(json.dumps({**DOC, 'plan_sha256': sha(b'plan'), 'bus_groups_sha256': sha(b'bg')}))
            os.environ['OT_KV_PC_CHAIN'] = str(t / 'c.json')
            for bg, plan, ok in (('bg', None, 1), ('bg', 'plan', 1), (None, 'plan', 0), ('other', 'plan', 0), ('bg', 'other', 0)):
                for k, v in (('OT_KV_BUS_GROUPS', bg), ('OT_KV_PLAN_JSON', plan)):
                    os.environ.pop(k, None)
                    if v:
                        os.environ[k] = str(t / v)
                if ok:
                    self.assertEqual(P.die_pc_chain()['hop'], 2)
                else:
                    with self.assertRaises(ValueError):
                        P.die_pc_chain()

    def test_all_users_take_the_table(self):
        src = (HERE / 'kv_static_programme.py').read_text()
        body = src[src.index('def compile_all('):]
        for call in ('emb_fill(', 'es_cfg_words(', 'writer_die('):
            at = [i for i in range(len(body)) if body.startswith(call, i) and body[i - 1] in ' =']
            self.assertTrue(at, call)
            for i in at:
                self.assertIn('_chain', body[i:body.index('\n', i)], body[i:i + 90])

    def test_writer_ages_take_the_table(self):
        c, down = load(DOC), [35, 38, 41, 39]
        k = next(iter(P.WRITER_KVN_BUSES))
        doc = dict(buses=[dict(src=dict(inst=k[0], port=k[1]), dst=dict(inst=k[2], port=k[3]), stages=106)])
        with mock.patch.object(P, 'die_emb_relays', return_value=dict(down=down)):
            old, new = (P.writer_die(doc, P.CAL_DELTAS_ZERO, x) for x in (None, c))
        for s, st in enumerate(C.STACKS):
            self.assertEqual(new['per_stack'][st]['pc0_ctrl_es'] - old['per_stack'][st]['pc0_ctrl_es'], 31 + sum(c['out'][s]))
        self.assertGreater(new['worst_ctrl_es_age'], old['worst_ctrl_es_age'])

    @mock.patch.object(P, 'ES_SCALE_GAP', 8)
    def test_fill_and_image_agree(self):
        c = load(DOC)
        f = P.emb_fill(LAYOUT, P.CAL_DELTAS_ZERO, DIE, ctrl_lat=535, chain=c)
        self.assertGreater(f['last_word_rel'], P.emb_fill(LAYOUT, P.CAL_DELTAS_ZERO, DIE, ctrl_lat=535)['last_word_rel'])
        cal = C.emb_calendar(535, f['down'], return_relay=f['ret'], scale_gap=P.ES_SCALE_GAP, chain=c)
        self.assertEqual(f['last_word_rel'], cal['last_word'])
        pc, _ = P.es_cfg_words(535, relay=f['down'], return_relay=f['ret'], chain=c)
        for name, x in cal['pcs'].items():
            for r, k in enumerate(C.REGS):
                self.assertEqual(pc[x['stack'] << 8 | x['pc'] << 3 | r] & 0xffff, x['offsets'][k], name)


if __name__ == '__main__':
    unittest.main(verbosity=2)
