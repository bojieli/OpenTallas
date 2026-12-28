import hashlib
import json
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock
from pathlib import Path

try:
    from . import kit_assembly as A
except ImportError:
    import kit_assembly as A


class KitAssembly(unittest.TestCase):
    def fixture(self, root, native=True):
        source = root / 'source.sv'
        source.write_text(('module leaf #(parameter P=0)(input [7:0] a,output [7:0] y); assign y=a+P; endmodule\n' if native else '') +
                          'module top(input [7:0] a,output [7:0] yh,ys);\n'
                          'leaf #(.P(0)) u_hard(a,yh);\n' +
                          ('leaf #(.P(4)) u_soft(a,ys);\n' if native else 'assign ys=a;\n') + 'endmodule\n')
        (root / 'leaf_bb.v').write_text('(* blackbox *) module leaf(input [7:0] a,output [7:0] y); endmodule\n')
        children = [dict(master='leaf', inst='u_hard')]
        contracts = [dict(master='leaf', instance='u_hard', child_params=dict(P=0),
                          binding_sha256=hashlib.sha256(source.read_bytes()).hexdigest())]
        return source, children, contracts

    def test_selected_sealed_call_only_and_real_hierarchy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, children, contracts = self.fixture(root)
            result = A.assemble_fixed_children(root, children, contracts, root/'assembly.json')
            self.assertIn('leaf u_hard', source.read_text())
            self.assertIn('leaf__soft #(.P(4)) u_soft', source.read_text())
            self.assertEqual(result['cycles_changed'], 0)
            if not shutil.which('yosys'):
                self.skipTest('Yosys required for actual hierarchy evidence')
            target = root/'hierarchy.json'
            command = f'read_verilog -sv {source} {root}/leaf_bb.v; hierarchy -check -top top; proc; write_json {target}'
            run = subprocess.run(['yosys', '-Q', '-T', '-p', command], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stdout[-3000:] + run.stderr[-1000:])
            design = json.loads(target.read_text())
            evidence = A.hierarchy_inventory(design, 'top', children)
            self.assertEqual(evidence['problems'], [])
            self.assertEqual(evidence['matched'], 1)
            self.assertEqual(design['modules']['top']['cells']['u_hard']['type'], 'leaf')
            soft = design['modules']['top']['cells']['u_soft']['type']
            self.assertIn('leaf__soft', soft)
            # Mutant: a dropped selected macro cannot pass the inventory.
            del design['modules']['top']['cells']['u_hard']
            self.assertTrue(A.hierarchy_inventory(design, 'top', children)['problems'])

    def test_changed_source_is_rejected_before_any_output_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, children, contracts = self.fixture(root)
            source.write_text(source.read_text().replace('.P(0)', '.P(1)'))
            before = source.read_bytes()
            with self.assertRaisesRegex(ValueError, 'sealed bytes'):
                A.assemble_fixed_children(root, children, contracts)
            self.assertEqual(source.read_bytes(), before)

    def test_wrong_sealed_literal_parameter_cannot_be_stripped(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, children, contracts = self.fixture(root)
            before = source.read_bytes()
            contracts[0]['child_params']['P'] = 1
            with self.assertRaisesRegex(ValueError, 'differs from sealed child'):
                A.assemble_fixed_children(root, children, contracts)
            self.assertEqual(source.read_bytes(), before)

    def test_effective_parent_recipe_override_cannot_select_wrong_child(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, children, contracts = self.fixture(root)
            contracts[0]['parent_params'] = dict(D=8192)
            before = source.read_bytes()
            with self.assertRaisesRegex(ValueError, 'effective parent parameter D'):
                A.assemble_fixed_children(root, children, contracts,
                                         parent_profile=dict(top='top', parameters=dict(D=4096)))
            self.assertEqual(source.read_bytes(), before)

    def test_existing_frontend_emits_flat_kit_inventory_without_second_frontend(self):
        if not shutil.which('yosys'):
            self.skipTest('Yosys required for actual flat-kit frontend')
        try:
            from . import rtl_lint as lint
        except ImportError:
            import rtl_lint as lint
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rtl = root/'rtl'
            rtl.mkdir()
            source, children, contracts = self.fixture(rtl)
            (root/'config.mk').write_text('export DESIGN_NAME = top\nexport VERILOG_FILES = ' +
                                         ' '.join(str(p) for p in sorted(rtl.iterdir())) + '\n')
            self.assertNotIn('kit_assembly_elaborated', lint.script(root, mount=str(root)))
            A.assemble_fixed_children(rtl, children, contracts, root/'kit_assembly.json')
            self.assertTrue((root/'kit_assembly.py').is_file())
            original_script = lint.script
            with mock.patch.object(lint, 'script', lambda kit, flatten=None:
                                   original_script(kit, mount=str(kit), flatten=flatten)):
                self.assertEqual(lint.run(root), 0)
            record = json.loads((root/'rtl_lint.json').read_text())
            self.assertEqual(record['kit_assembly']['matched'], 1)
            self.assertEqual(record['kit_assembly']['problems'], [])
            # The staged helper loads under isolated Python without repository imports.
            bindings = root/'contracts.json'
            bindings.write_text(json.dumps(dict(children=children, parameter_contracts=contracts)))
            run = subprocess.run(['python3', '-I', str(root/'kit_assembly.py'), 'inventory',
                                  '--yosys-json', str(root/'kit_assembly_elaborated.json'), '--top', 'top',
                                  '--contracts', str(bindings), '--receipt', str(root/'isolated.json')],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual(json.loads((root/'isolated.json').read_text())['matched'], 1)

    def test_already_fixed_parent_keeps_physical_blackbox(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, children, contracts = self.fixture(root, native=False)
            before = (root/'leaf_bb.v').read_bytes()
            A.assemble_fixed_children(root, children, contracts)
            self.assertIn('leaf u_hard', source.read_text())
            self.assertEqual((root/'leaf_bb.v').read_bytes(), before)

    def test_unplanned_hard_sibling_is_reported(self):
        design = dict(modules=dict(top=dict(cells=dict(u_hard=dict(type='leaf'), u_soft=dict(type='leaf'))),
                                   leaf=dict(attributes=dict(blackbox='1'))))
        evidence = A.hierarchy_inventory(design, 'top', [dict(master='leaf', inst='u_hard')])
        self.assertEqual(evidence['problems'], ['unplanned hard instance u_soft (leaf)'])

    def test_native_instead_of_fixed_child_is_reported(self):
        design = dict(modules=dict(top=dict(cells=dict(u_hard=dict(type='leaf__soft'))), leaf__soft=dict(cells={})))
        evidence = A.hierarchy_inventory(design, 'top', [dict(master='leaf', inst='u_hard')])
        self.assertIn('expected fixed leaf', evidence['problems'][0])
        wrong = A.hierarchy_inventory(design, 'top', [dict(master='leaf', inst='u_hard')],
                                      parent_profile=dict(top='unrelated_native_parent'))
        self.assertIn('differs from selected profile', wrong['problems'][0])

    def test_disjoint_filename_alias_is_byte_exact(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            a, b = root/'a', root/'b'
            a.mkdir(); b.mkdir()
            (a/'prefix.sv').write_text('module one; endmodule\n')
            (b/'prefix.sv').write_text('module two; endmodule\n')
            files = A.dedupe_sources([a/'prefix.sv', b/'prefix.sv'], root/'aliases')
            self.assertEqual(len(files), 2)
            self.assertEqual(files[1].read_bytes(), (b/'prefix.sv').read_bytes())
            self.assertNotEqual(files[0].name, files[1].name)
            files = A.dedupe_sources([a/'prefix.sv', b/'prefix.sv', b/'prefix.sv'], root/'aliases')
            self.assertEqual(len(files), 2)
            c = root/'c'
            c.mkdir()
            (c/'prefix.sv').write_text('module two; wire different; endmodule\n')
            with self.assertRaisesRegex(ValueError, 'different source files'):
                A.dedupe_sources([a/'prefix.sv', b/'prefix.sv', c/'prefix.sv'], root/'aliases')

    def test_overlapping_module_or_include_collision_stays_error(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            a, b = root/'a', root/'b'
            a.mkdir(); b.mkdir()
            (a/'prefix.sv').write_text('module same; endmodule\n')
            for text in ('module same; wire x; endmodule\n', '`include "relative.svh"\nmodule other; endmodule\n'):
                (b/'prefix.sv').write_text(text)
                with self.assertRaisesRegex(ValueError, 'different source files'):
                    A.dedupe_sources([a/'prefix.sv', b/'prefix.sv'], root/'aliases')


class ConditionalSource(unittest.TestCase):
    """blocks that synthesis never sees are neither searched nor checked; everything undecided stops"""
    HEAD = 'module leaf #(parameter P=0,parameter D=0)(input a,output y); assign y=a; endmodule\n'

    def run_one(self, body, defines=('SYNTHESIS',), extra=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / 'source.sv'
            source.write_text(self.HEAD + 'module top(input a,output y);\n' + body + '\nendmodule\n')
            for name, text in (extra or {}).items():
                (root / name).write_text(text)
            (root / 'leaf_bb.v').write_text('(* blackbox *) module leaf(input a,output y); endmodule\n')
            contract = dict(master='leaf', instance='u_ld3', child_params=dict(P=0),
                            binding_sha256=hashlib.sha256(source.read_bytes()).hexdigest())
            A.assemble_fixed_children(root, [dict(master='leaf', inst='u_ld3')], [contract],
                                      defines=None if defines is None else list(defines))
            return source.read_text()

    def test_simulation_only_parameter(self):
        out = self.run_one('leaf\n`ifndef SYNTHESIS\n  #(.D(24))\n`endif\n  u_ld3(.a(a),.y(y));')
        self.assertIn('leaf u_ld3(.a(a),.y(y));', out)
        self.assertNotIn('`', out)

    def test_a_real_unknown_parameter_still_stops(self):
        for body in ('leaf #(.D(24)) u_ld3(a,y);', 'leaf\n`ifdef SYNTHESIS\n#(.D(24))\n`endif\nu_ld3(a,y);',
                     'leaf\n`ifndef SYNTHESIS\n#(.P(0))\n`else\n#(.D(24))\n`endif\nu_ld3(a,y);'):
            with self.subTest(body=body), self.assertRaisesRegex(ValueError, 'unsealed parameter override D'):
                self.run_one(body)

    def test_a_changed_value_in_the_active_branch_stops(self):
        with self.assertRaisesRegex(ValueError, 'P differs'):
            self.run_one('leaf\n`ifndef SYNTHESIS\n#(.P(0))\n`else\n#(.P(3))\n`endif\nu_ld3(a,y);')

    def test_the_define_list_decides_not_a_fixed_name(self):
        body = 'leaf\n`ifdef WIDE\n#(.D(24))\n`endif\nu_ld3(a,y);'
        self.assertIn('leaf u_ld3', self.run_one(body))
        for name in ('WIDE', 'WIDE=1', '-DWIDE'):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'unsealed'):
                self.run_one(body, ('SYNTHESIS', name))

    def test_active_else_elsif_and_nested_blocks(self):
        body = ('`ifdef SIM\nleaf #(.D(1)) u_ld3(a,y);\n`elsif SYNTHESIS\n`ifdef SIM\nleaf #(.D(2)) u_ld3(a,y);\n`else\n'
                'leaf #(.P(0)) u_ld3(a,y); // `endif in a comment\n`endif\n`elsif SYNTHESIS\nleaf #(.D(3)) u_ld3(a,y);\n`else\nleaf #(.D(4)) u_ld3(a,y);\n`endif')
        out = self.run_one(body)
        self.assertEqual(out.count('leaf u_ld3(a,y);'), 1)
        self.assertEqual(out.count('leaf__soft #'), 5)   # four inactive ones and the definition

    def test_an_instance_only_in_the_inactive_part_is_not_found(self):
        for body in ('`ifndef SYNTHESIS\nleaf u_ld3(a,y);\n`endif', '`ifdef SYNTHESIS\n`else\nleaf u_ld3(a,y);\n`endif',
                     '`ifdef SIM\n`ifdef SYNTHESIS\nleaf u_ld3(a,y);\n`endif\n`endif'):
            with self.subTest(body=body), self.assertRaisesRegex(ValueError, 'expected one source instance, found 0'):
                self.run_one(body)

    def test_defines_of_the_file_itself(self):
        self.assertIn('leaf u_ld3', self.run_one('`define X\n`ifdef X\nleaf u_ld3(a,y);\n`endif'))
        self.assertIn('leaf u_ld3', self.run_one('`define X\n`undef X\n`ifndef X\nleaf u_ld3(a,y);\n`endif'))
        self.assertIn('leaf u_ld3', self.run_one('`ifdef SIM\n`define X\n`endif\n`ifndef X\nleaf u_ld3(a,y);\n`endif'))
        self.assertIn('leaf u_ld3', self.run_one('`define M(q) \\\n`ifdef SIM \\\n q\nleaf u_ld3(a,y);'))

    def test_what_cannot_be_decided_stops(self):
        cases = {'without `endif': ('`ifdef SIM\nleaf u_ld3(a,y);', None), 'without an open': ('leaf u_ld3(a,y);\n`endif', None),
                 'without a name': ('`ifdef\nleaf u_ld3(a,y);\n`endif', None),
                 'another source file': ('`ifndef FAST\nleaf u_ld3(a,y);\n`endif', {'cfg.v': '`define FAST\n'}),
                 'after an `include': ('`include "cfg.svh"\n`ifndef FAST\nleaf u_ld3(a,y);\n`endif', None),
                 'inside the instance head': ('`ifdef SYNTHESIS\nleaf\n`else\nother\n`endif\nu_ld3(a,y);', None)}
        for text, (body, extra) in cases.items():
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, text):
                self.run_one(body, extra=extra)
        with self.assertRaisesRegex(ValueError, 'without an open'):
            self.run_one('`ifdef SIM\n`else\n`else\nleaf u_ld3(a,y);\n`endif')

    def test_positions_stay_those_of_the_source(self):
        text = 'a\n`ifdef SIM\nleaf x(b);\n`else // c\nleaf y(b);\n`endif\n"`ifdef"\nz'
        code = A._active_rtl(text, ['SYNTHESIS'])
        self.assertEqual((len(code), code.count('\n')), (len(text), text.count('\n')))
        self.assertEqual([m for m in range(len(text)) if code[m] == '\n'], [m for m in range(len(text)) if text[m] == '\n'])
        self.assertEqual(code.split(), ['a', 'leaf', 'y(b);', 'z'])
        self.assertEqual(code.index('leaf'), text.index('leaf y'))

    def test_without_a_define_list_nothing_changes(self):
        with self.assertRaisesRegex(ValueError, 'found 0'):
            self.run_one('leaf\n`ifndef SYNTHESIS\n#(.D(24))\n`endif\nu_ld3(a,y);', None)


if __name__ == '__main__':
    unittest.main()
