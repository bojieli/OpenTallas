"""leaf_consumer: reach of a leaf-internal cycle; refused without a reader of record; byte identity without an entry."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'die_plan'))
import leaf_consumer as L  # noqa: E402


class Consumer(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp(prefix='allc_'))
        self.addCleanup(shutil.rmtree, str(self.d), True)
        self.plan = {'partitions': [{'name': 's0', 'type': 'su'}, {'name': 's1', 'type': 'su'}], 'partition_types': {'su': {}}}
        names = {'s0.u_u_red': 'dvs_W0.sub.u_red', 's1.u_u_red': 'dvs_W1.sub.u_red', 's0.u_other': 'dvs_W0.sub.u_x'}
        sinks = {}
        for w in ('W0', 'W1'):
            for b in range(2):
                sinks['dvs_%s.sub.u_ctl.red_data[%d]' % (w, b)] = ['pin', 'dvs_%s.sub.u_red.red_data[%d]' % (w, b), 3, False]
            sinks['dvs_%s.sub.u_su8.busy_i[0]' % w] = ['pin', 'dvs_%s.sub.u_red.busy[0]' % w, 0, False]
        self.bind = self.d / 'bind'
        self.bind.mkdir()
        (self.bind / 'bind_names.json').write_text(json.dumps(names))
        (self.bind / 'bind_sinks.json').write_text(json.dumps(sinks))
        self.contracts([])
        (self.d / 'plan.json').write_text(json.dumps(self.plan, indent=1))
        self.entry = dict(type='su', scope='leafparam:su:u_u_red:IN_STAGES', delta_cycles=1, rate=1, access_cycles=1,
                          request='su/0/r1', generator_args=['--value', '3', '--outputs', 'red_data'])

    def contracts(self, c):
        (self.bind / 'bind_latency_consumers.json').write_text(json.dumps(dict(contracts=c)))

    def run_cli(self, entries, out='o'):
        (self.d / 'lag.json').write_text(json.dumps(dict(entries=entries)))
        rc = L.main(['--bind', str(self.bind), '--plan', str(self.d / 'plan.json'), '--lag', str(self.d / 'lag.json'),
                     '--out', str(self.d / out)])
        return rc, self.d / out

    def test_no_entry_is_byte_identical_and_writes_nothing_else(self):
        for entries in ([], [dict(self.entry, scope='lane:su:b_i')]):
            rc, out = self.run_cli(entries, 'o%d' % len(entries))
            self.assertEqual(rc, 0)
            self.assertEqual(sorted(os.listdir(out)), ['plan.json'])
            self.assertEqual((out / 'plan.json').read_bytes(), (self.d / 'plan.json').read_bytes())

    def test_readers_without_a_latency_contract_are_no_consumer(self):
        rc, out = self.run_cli([self.entry])
        self.assertEqual(rc, 3)
        rec = json.loads((out / 'leaf_consumer.json').read_text())['entries'][0]
        self.assertEqual(rec['verdict'], 'REFUSED')
        self.assertEqual(sorted(rec['readers']), ['dvs.sub.u_ctl.red_data'])
        self.assertTrue(rec['reason'].startswith('NO-CONSUMER'))
        self.assertFalse((out / 'plan.json').exists())

    def test_fed_contract_consumes_and_writes_the_existing_forms(self):
        self.contracts([dict(inst='dvs_W0.sub.u_ctl', param='ML', resp_ports=['red_data'])])
        rc, out = self.run_cli([self.entry])
        self.assertEqual(rc, 0)
        plan = json.loads((out / 'plan.json').read_text())
        self.assertEqual(plan['partition_types']['su']['leaf_params'],
                         [dict(module='u_u_red', params={'IN_STAGES': 3}, note='AUTOLOOP su/0/r1')])
        tsv = (out / 'core_pin_cycles.tsv').read_text().splitlines()[1].split('\t')
        self.assertEqual((tsv[2], tsv[3], tsv[4]), ('red_data', 'out', '1'))
        import core_pin_cycles  # noqa: F401  (the reader of record must exist)

    def test_a_contract_on_another_port_or_a_missing_instance_does_not_consume(self):
        self.contracts([dict(inst='dvs_W0.sub.u_ctl', param='ML', resp_ports=['vm_rr'])])
        self.assertEqual(self.run_cli([self.entry], 'a')[0], 3)
        self.plan['partitions'].append({'name': 's2', 'type': 'su'})
        (self.d / 'plan.json').write_text(json.dumps(self.plan, indent=1))
        self.contracts([dict(inst='dvs_W0.sub.u_ctl', param='ML')])
        self.assertEqual(self.run_cli([self.entry], 'b')[0], 3)

    def test_relay_depth_entry_uses_the_same_reach_and_plan_form(self):
        self.contracts([dict(inst='dvs_W0.sub.u_ctl', param='ML')])
        e = dict(self.entry, scope='relaydepth:su:u_u_red:l_out', generator_args=['--outputs', 'red_data'])
        rc, out = self.run_cli([e])
        self.assertEqual(rc, 0)
        self.assertEqual(json.loads((out / 'plan.json').read_text())['partition_types']['su']['relay_depth'],
                         [dict(inst='u_u_red', port='l_out', side='sink', D=1)])


if __name__ == '__main__':
    unittest.main()
