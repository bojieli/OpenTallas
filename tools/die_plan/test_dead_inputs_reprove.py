import json, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import dead_inputs_reprove as R
from dead_inputs import module_hash

SV = """module leaf (input a, input b, output y);
 assign y = a & b;
endmodule
module top #(parameter SEL=0) (input [3:0] d, input [3:0] sel, output y);
 leaf u (.a(d[0]), .b(d[1]), .y(y));
endmodule
"""


def fake_run(live_sel):
    """fake yosys: writes opt.json of module top; sel bits live iff in live_sel"""
    def run(cmd, shell, stdout, stderr, check):
        d = Path(cmd.split('-v ')[1].split(':/w')[0])
        sel_bits = [10 + i for i in range(4)]
        loads = [sel_bits[i] for i in live_sel]
        mod = {'ports': {'d': {'direction': 'input', 'bits': [2, 3, 4, 5]}, 'sel': {'direction': 'input', 'bits': sel_bits},
                         'y': {'direction': 'output', 'bits': [6]}},
               'cells': {'u': {'connections': {'a': [2], 'b': [3], 'y': [6], 'z': loads}, 'port_directions': {'a': 'input', 'b': 'input', 'y': 'output', 'z': 'input'}}}}
        (d / 'opt.json').write_text(json.dumps({'modules': {'top': mod}}))
    return run


class T(unittest.TestCase):
    def mk(self, text):
        t = Path(tempfile.mkdtemp())
        (t / 'rtl').mkdir()
        (t / 'rtl/a.sv').write_text(text)
        proof = {'schema': 'opentallas.dead_inputs.v1', 'verdict': 'PASS', 'defines': [], 'dependency_modules': [
            {'module': 'leaf', 'source': 'rtl/a.sv', 'module_sha256': 'x', 'assumption': 'opaque'}],
            'declarations': [{'partition_type': 'ty', 'module': 'top', 'parameters': {'SEL': '0'}, 'source': 'rtl/a.sv',
                              'module_sha256': 'old', 'method': 'yosys.proc.opt.no_fanout', 'remaining_loads': 0, 'ports': {'sel': [[0, 3]]}}]}
        return t, proof

    def test_children_and_stub(self):
        body = R.extract_module(SV, 'top')
        self.assertEqual(R.children(body, {'leaf', 'top'}), ['leaf'])
        self.assertTrue(R.header_stub(R.extract_module(SV, 'leaf')).rstrip().endswith('endmodule'))
        self.assertNotIn('assign', R.header_stub(R.extract_module(SV, 'leaf')))

    def test_rehash_pass(self):
        t, proof = self.mk(SV)
        rec, problems = R.reprove(t, proof, {'defines': ['D1'], 'prefer': ['rtl/a.sv']}, t / 'w', run=fake_run([]), log=lambda *a: None)
        self.assertEqual(problems, [])
        self.assertEqual(rec['verdict'], 'PASS')
        self.assertEqual(rec['declarations'][0]['module_sha256'], module_hash(t / 'rtl/a.sv', 'top'))
        self.assertEqual(rec['dependency_modules'][0]['module_sha256'], module_hash(t / 'rtl/a.sv', 'leaf'))
        self.assertEqual(rec['declarations'][0]['ports'], {'sel': [[0, 3]]})

    def test_the_new_proof_names_the_defines_it_was_made_with(self):
        """old proof with [A], manifest with [A, B], no --define: yosys gets both, the new proof names both, and the bind's reader accepts it as the re-proof"""
        from dead_inputs import _reproof_matches
        t, proof = self.mk(SV)
        proof['defines'] = ['A']
        for d in proof['dependency_modules']:
            d['module_sha256'] = module_hash(t / 'rtl/a.sv', d['module'])
        proof['declarations'][0]['module_sha256'] = module_hash(t / 'rtl/a.sv', 'top')
        man = {'defines': ['A', 'B'], 'prefer': ['rtl/a.sv']}
        rec, _ = R.reprove(t, proof, man, t / 'w', run=fake_run([]), log=lambda *a: None)
        self.assertIn('-D A -D B', (t / 'w/p0/run.ys').read_text())
        self.assertEqual(rec['defines'], ['A', 'B'])
        (t / 'new.json').write_text(json.dumps(rec))
        self.assertTrue(_reproof_matches(proof, t.resolve(), 'new.json', man))
        rec, _ = R.reprove(t, proof, man, t / 'w', defines=['C'], run=fake_run([]), log=lambda *a: None)
        self.assertEqual(rec['defines'], ['A', 'B', 'C'])                     # an extra --define is not hidden: the bind refuses this one

    def test_declared_bit_now_live_fails(self):
        t, proof = self.mk(SV)
        rec, problems = R.reprove(t, proof, {'prefer': ['rtl/a.sv']}, t / 'w', run=fake_run([2]), log=lambda *a: None)
        self.assertEqual(rec['verdict'], 'FAIL')
        self.assertTrue(any('now live' in p for p in problems))

    def test_attribute_prefixed_instance(self):
        body = 'module m (input a);\n  (* keep_hierarchy = "yes" *) kid #(.N(1)) u(.a(a));\nendmodule'
        self.assertEqual(R.children(body, {'kid'}), ['kid'])

    def test_plan_ops_only_for_changed_pinned_entries(self):
        t, proof = self.mk(SV)
        rec, _ = R.reprove(t, proof, {'prefer': ['rtl/a.sv']}, t / 'w', run=fake_run([]), log=lambda *a: None)
        old = {'proof': 'P.json', 'module': 'top', 'parameters': {'SEL': '0'}, 'ports': {'sel': [[0, 3]]}, 'source': 'rtl/a.sv', 'module_sha256': 'old'}
        plan = {'partition_types': {'ty': {'dead_inputs': [dict(old, proof='other.json'), old]}}}
        ops = R.plan_ops(plan, rec, 'P.json')
        self.assertEqual([o['path'] for o in ops], ['/partition_types/ty/dead_inputs/1'])
        self.assertEqual(ops[0]['value']['module_sha256'], module_hash(t / 'rtl/a.sv', 'top'))
        plan['partition_types']['ty']['dead_inputs'][1] = ops[0]['value']
        self.assertEqual(R.plan_ops(plan, rec, 'P.json'), [])

    def test_ranges(self):
        self.assertEqual(R.ranges({1, 2, 3, 7}), [[1, 3], [7, 7]])


if __name__ == '__main__':
    unittest.main()
