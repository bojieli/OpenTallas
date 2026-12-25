"""Actual source selection must match the binder when physical copies supersede RTL."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from layer_prog.slice_source import resolve


class SelectedAsbuiltTest(unittest.TestCase):
    def fixture(self, root):
        paths = {}
        definitions = {
            'rtl/base.sv': 'module ot_s81sl_slice;\n ot_xg u_xg();\n ot_cap u_cap();\n ot_s81sl_xrt1 u_xr();\nendmodule\n',
            'physical/preferred.sv': 'module ot_s81sl_slice;\n ot_xg u_xg();\n ot_cap u_cap();\n ot_s81sl_xrt3 u_xr();\nendmodule\n',
            'rtl/children.sv': 'module ot_xg;\n ot_s81sl_xs u_s();\n ot_ring u_r();\nendmodule\n'
                'module ot_cap; endmodule\nmodule ot_s81sl_xs; endmodule\nmodule ot_ring; endmodule\n'
                'module ot_s81sl_xrt1; endmodule\nmodule ot_s81sl_xrt3; endmodule\n',
        }
        for name, text in definitions.items():
            p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)
        spec=dict(base='.',files=list(definitions),prefer=['physical/preferred.sv'],defines=['ACTUAL'])
        p=root/'asbuilt.json';p.write_text(json.dumps(spec))
        return p,spec

    def test_preferred_source_used_and_manifest_recorded(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);path,_=self.fixture(root)
            with patch.dict(os.environ,{'OT_S81_SELECTED_ASBUILT_MANIFEST':str(path),'OT_S81_SELECTED_DEFINES':'ACTUAL'}):
                r=resolve(SimpleNamespace(inst={'s':dict(master='ot_s81sl_slice',params='')}),'s',root)
            self.assertEqual(r['xr'],'ot_s81sl_xrt3')
            self.assertEqual(r['resolved_module_sources']['ot_s81sl_slice'],'physical/preferred.sv')
            self.assertIn('asbuilt.json',r['source_sha256'])
            self.assertNotIn('rtl/base.sv',r['source_sha256'])

    def test_unresolved_duplicate_and_wrong_defines_fail(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);path,spec=self.fixture(root)
            env={'OT_S81_SELECTED_ASBUILT_MANIFEST':str(path),'OT_S81_SELECTED_DEFINES':'WRONG'}
            die=SimpleNamespace(inst={'s':dict(master='ot_s81sl_slice',params='')})
            with patch.dict(os.environ,env):
                with self.assertRaisesRegex(ValueError,'defines differ'):resolve(die,'s',root)
            spec['prefer']=[];path.write_text(json.dumps(spec));env['OT_S81_SELECTED_DEFINES']='ACTUAL'
            with patch.dict(os.environ,env):
                with self.assertRaisesRegex(ValueError,'missing/ambiguous'):resolve(die,'s',root)

    def bound_env(self, root, drop=(), retired='ot_s81sl_slice_old'):
        path, spec = self.fixture(root)
        kids = root / 'rtl/children.sv'
        text = kids.read_text()
        for m in drop:
            text = text.replace('module %s; endmodule\n' % m, '')
        kids.write_text(text)
        (root / 'bound').mkdir()
        (root / 'bound/asbuilt_sources.json').write_text(json.dumps(dict(selected_parameter_overrides=[dict(
            master=retired, instance='s', selected_source='/x/structural_full/0123456789ab_ot_s81sl_slice.sv')])))
        return {'OT_S81_SELECTED_ASBUILT_MANIFEST': str(path), 'OT_S81_SELECTED_DEFINES': 'ACTUAL',
                'OT_BOUND_DATA': str(root / 'bound')}

    def test_slice_master_comes_from_the_bind_not_the_die_name(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            with patch.dict(os.environ, self.bound_env(root)):
                r = resolve(SimpleNamespace(inst={'s': dict(master='ot_s81sl_slice_old', params='')}), 's', root)
            self.assertEqual(r['wrapper_chain'], ['ot_s81sl_slice'])

    def test_unelaborated_xg_children_recorded_cap_gap_is_loud(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            with patch.dict(os.environ, self.bound_env(root, drop=('ot_s81sl_xs', 'ot_ring'))):
                r = resolve(SimpleNamespace(inst={'s': dict(master='ot_s81sl_slice_old', params='')}), 's', root)
            self.assertEqual(sorted(r['unelaborated_children']), ['ot_ring', 'ot_s81sl_xs'])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            with patch.dict(os.environ, self.bound_env(root, drop=('ot_cap',))):
                with self.assertRaisesRegex(ValueError, r'slice s .*real gap.*ot_cap'):
                    resolve(SimpleNamespace(inst={'s': dict(master='ot_s81sl_slice_old', params='')}), 's', root)

    def test_explicit_children_cannot_replace_manifest_module(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);path,_=self.fixture(root)
            (root/'extra.sv').write_text('module ot_cap; endmodule\n')
            with patch.dict(os.environ,{'OT_S81_SELECTED_ASBUILT_MANIFEST':str(path),
                    'OT_S81_SELECTED_DEFINES':'ACTUAL','OT_S81_SELECTED_CHILD_FILES':'extra.sv'}):
                with self.assertRaisesRegex(ValueError,'override manifest modules'):
                    resolve(SimpleNamespace(inst={}), 's', root)

    def test_absent_current_source_cannot_fall_back(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);path,spec=self.fixture(root);(root/'physical/preferred.sv').unlink()
            with patch.dict(os.environ,{'OT_S81_SELECTED_ASBUILT_MANIFEST':str(path),'OT_S81_SELECTED_DEFINES':'ACTUAL'}):
                with self.assertRaisesRegex(ValueError,'input absent'):resolve(SimpleNamespace(inst={}), 's',root)

    def test_current_xs4_image_prefix_preserves_capture_contract_and_guard(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);path,spec=self.fixture(root)
            children=root/'rtl/children.sv'
            children.write_text(children.read_text().replace('ot_s81sl_xs u_s()', 'ot_s81sl_xs4 u_s()'))
            actual=Path(__file__).resolve().parents[2]/'rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs4.sv'
            selected=root/'rtl/xs4.sv';selected.write_bytes(actual.read_bytes())
            spec['files'].append('rtl/xs4.sv');path.write_text(json.dumps(spec))
            die=SimpleNamespace(inst={'s':dict(master='ot_s81sl_slice',params='')})
            env={'OT_S81_SELECTED_ASBUILT_MANIFEST':str(path),'OT_S81_SELECTED_DEFINES':'ACTUAL'}
            with patch.dict(os.environ,env):
                result=resolve(die,'s',root)
                self.assertEqual(result['streamer'],'ot_s81sl_xs4')
                self.assertEqual(result['streamer_added_capture_edges'],1)
                self.assertEqual(result['source_sha256']['rtl/xs4.sv'],
                                 'e4abe48244d7f68f239766212f6c4e98fd255eab30350be3dbb11db890295ccf')
                self.assertEqual(result['streamer_added_output_edges'],0)
                for flag in ('OT_S81SL_XS4_NARROW', '+define+OT_S81SL_XS4_NARROW'):
                    with self.subTest(narrow=flag):
                        spec['defines'] = ['ACTUAL', flag]
                        path.write_text(json.dumps(spec))
                        with patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                            priced = resolve(die, 's', root)
                        self.assertEqual(priced['streamer_added_capture_edges'], 1)
                        self.assertEqual(priced['streamer_added_output_edges'], 10)
                for ds, edges in ((['OT_S81SL_XS4_NARROW', 'OT_S81SL_XS4_RHOP=2', 'OT_S81SL_XS4_PHOP=2'], 14),
                                  (['+define+OT_S81SL_XS4_NARROW', '+define+OT_S81SL_XS4_RHOP=1', '+define+OT_S81SL_XS4_PHOP=3'], 14),
                                  (['OT_S81SL_XS4_NARROW', '-DOT_S81SL_XS4_PHOP=3'], 13)):
                    with self.subTest(hops=ds):
                        spec['defines'] = ['ACTUAL'] + ds
                        path.write_text(json.dumps(spec))
                        with patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                            self.assertEqual(resolve(die, 's', root)['streamer_added_output_edges'], edges)
                spec['defines'] = ['ACTUAL', 'OT_S81SL_XS4_RDQ', 'OT_S81SL_XS4_RHOP=2', 'OT_S81SL_XS4_PHOP=2']
                path.write_text(json.dumps(spec))
                with patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                    self.assertEqual(resolve(die, 's', root)['streamer_added_output_edges'], 6)
                spec['defines'] = ['ACTUAL', 'OT_S81SL_XS4_NARROW', 'OT_S81SL_XS4_RDQ']
                path.write_text(json.dumps(spec))
                with patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                    with self.assertRaisesRegex(ValueError, 'NARROW excludes'):
                        resolve(die, 's', root)
                for ds, edges in ((['OT_S81SL_XS4_XOUT1'], 1), (['+define+OT_S81SL_XS4_XOUT4'], 4),
                                  (['OT_S81SL_XS4_XOUT2'], None), (['OT_S81SL_XS4_XOUT=4'], None),
                                  (['OT_S81SL_XS4_XOUT1', 'OT_S81SL_XS4_XOUT4'], None),
                                  (['OT_S81SL_XS4_NARROW', 'OT_S81SL_XS4_XOUT4'], None),
                                  (['OT_S81SL_XS4_RDQ', '-DOT_S81SL_XS4_XOUT1'], None)):
                    with self.subTest(xout=ds):
                        spec['defines'] = ['ACTUAL'] + ds
                        path.write_text(json.dumps(spec))
                        with patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                            if edges is None:
                                with self.assertRaisesRegex(ValueError, 'no bench receipt for this XS4 output relay'):
                                    resolve(die, 's', root)
                            else:
                                self.assertEqual(resolve(die, 's', root)['streamer_added_output_edges'], edges)
                for flag in ('OT_S81SL_XS4_RDQ', '+define+OT_S81SL_XS4_RDQ', '-DOT_S81SL_XS4_RDQ=1'):
                    with self.subTest(rdq=flag):
                        spec['defines'] = ['ACTUAL', flag]
                        path.write_text(json.dumps(spec))
                        with patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                            priced = resolve(die, 's', root)
                        self.assertEqual(priced['streamer_added_capture_edges'], 1)
                        self.assertEqual(priced['streamer_added_output_edges'], 2)
                for flag in ('OT_S81SL_XS4_MUT_RDQ', 'OT_S81SL_XS4_WREG', 'OT_S81SL_XS4_WREG=1', 'OT_S81SL_XS4_WREG=0',
                             'OT_S81SL_XS4_WREG=invalid', '-DOT_S81SL_XS4_WREG=1',
                             '+define+OT_S81SL_XS4_WREG', 'OT_S81SL_XS4_MUT_WCOPY'):
                    with self.subTest(flag=flag):
                        spec['defines'] = ['ACTUAL', flag]
                        path.write_text(json.dumps(spec))
                        with patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                            with self.assertRaisesRegex(ValueError, 'default-only XS4 capture-stage receipt excludes'):
                                resolve(die, 's', root)
                spec['defines'] = ['ACTUAL']
                path.write_text(json.dumps(spec))
                selected.write_text(selected.read_text()+'\n// unqualified source mutation\n')
                with self.assertRaisesRegex(ValueError,'no matching capture-stage receipt'):
                    resolve(die,'s',root)

    def test_xs_xbpipe_output_edges_are_priced_or_refused(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d); path, spec = self.fixture(root)
            kids = root / 'rtl/children.sv'
            kids.write_text(kids.read_text().replace('module ot_s81sl_xs; endmodule\n', ''))
            actual = Path(__file__).resolve().parents[2] / 'rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xs.sv'
            selected = root / 'rtl/xs.sv'; selected.write_bytes(actual.read_bytes())
            spec['files'].append('rtl/xs.sv')
            die = SimpleNamespace(inst={'s': dict(master='ot_s81sl_slice', params='')})

            def run(*flags):
                spec['defines'] = ['ACTUAL', *flags]; path.write_text(json.dumps(spec))
                with patch.dict(os.environ, {'OT_S81_SELECTED_ASBUILT_MANIFEST': str(path),
                                             'OT_S81_SELECTED_DEFINES': ','.join(spec['defines'])}):
                    return resolve(die, 's', root)
            for flags, edges in (((), 0), (('OT_S81SL_XS_GFLOCAL',), 0), (('OT_S81SL_XS_XBPIPE1',), 3),
                                 (('OT_S81SL_XS_GFLOCAL', 'OT_S81SL_XS_XBPIPE2'), 4), (('+define+OT_S81SL_XS_XBPIPE2',), 4)):
                with self.subTest(flags=flags):
                    r = run(*flags)
                    self.assertEqual((r['streamer'], r['streamer_added_capture_edges'], r['streamer_added_output_edges']),
                                     ('ot_s81sl_xs', 0, edges))
            for flags in (('OT_S81SL_XS_XBPIPE',), ('OT_S81SL_XS_XBPIPE=2',), ('OT_S81SL_XS_XBPIPE1', 'OT_S81SL_XS_XBPIPE2'),
                          ('OT_S81SL_XS_XBPIPE3',)):
                with self.subTest(refused=flags), self.assertRaisesRegex(ValueError, 'need exactly one of'):
                    run(*flags)
            with self.assertRaisesRegex(ValueError, 'test-only'):
                run('OT_S81SL_XS_XBPIPE2', 'OT_S81SL_XS_MUT_XBWD')
            selected.write_text('module ot_s81sl_xs; endmodule\n')
            with self.assertRaisesRegex(ValueError, 'has no XBPIPE form'):
                run('OT_S81SL_XS_XBPIPE2')

if __name__=='__main__':unittest.main()
