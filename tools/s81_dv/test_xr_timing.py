import tempfile
import unittest
from pathlib import Path
from xr_timing import QUALIFIED, XR_PATH, XRT_PATH, XRT_MODEL, inject_cycles, check_run_source

class TimingTest(unittest.TestCase):
    def contract(self): return dict(xr_source_sha256=next(iter(QUALIFIED)), v_ctl_inject=7)
    def test_archived_program_retains_six(self): self.assertEqual(inject_cycles({}),6)
    def test_qualified_xr2_has_seven(self): self.assertEqual(inject_cycles({"timing_contract":self.contract()}),7)
    def test_wrong_latency_refused(self):
        c=self.contract();c["v_ctl_inject"]=6
        with self.assertRaises(ValueError): inject_cycles({"timing_contract":c})
    def test_simulator_source_must_match(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sources.sha256";c=self.contract()
            p.write_text(c["xr_source_sha256"]+"  src/"+XR_PATH+"\n");check_run_source(c,d)
            p.write_text("0"*64+"  src/"+XR_PATH+"\n")
            with self.assertRaises(ValueError): check_run_source(c,d)
    def test_matching_source_cannot_admit_wrong_latency_metadata(self):
        with tempfile.TemporaryDirectory() as d:
            c=self.contract();c['v_ctl_inject']=6
            (Path(d)/'sources.sha256').write_text(c['xr_source_sha256']+'  src/'+XR_PATH+'\n')
            with self.assertRaises(ValueError): check_run_source(c,d)
    def test_old_xr_pin_cannot_qualify_xrt_kit(self):
        with tempfile.TemporaryDirectory() as d:
            c=self.contract()
            (Path(d)/'sources.sha256').write_text(c['xr_source_sha256']+'  src/'+XR_PATH+'\n'+
                next(iter(XRT_MODEL))+'  src/'+XRT_PATH+'\n')
            with self.assertRaisesRegex(ValueError, 'selected-wrapper contract required'):
                check_run_source(c,d)
    def test_selected_xrt_requires_its_source_and_actual_runtime_proof(self):
        sha=next(iter(XRT_MODEL))
        c=dict(schema='opentallas.s81.selected_transport_timing.v2',v_ctl_inject=7,
               selected_transports={'u_s_0N':dict(master='ot_s81sl_xrt1',family='XRT',
                   source_path=XRT_PATH,source_sha256=sha)},transport_sources={XRT_PATH:sha})
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'sources.sha256'
            p.write_text(self.contract()['xr_source_sha256']+'  src/'+XR_PATH+'\n')
            with self.assertRaisesRegex(ValueError,'does not match simulator source'):
                check_run_source(c,d)
            p.write_text(sha+'  src/'+XRT_PATH+'\n')
            with self.assertRaisesRegex(ValueError,'runtime proof remains PENDING'):
                check_run_source(c,d)
            # the native entry replay on the HOST/control cut is the proof (its own verdict carries it)
            self.assertEqual(check_run_source(c,d,'self-entry'),'self-entry')
            # a cited proof must be a PASS_CUT_COMPONENT entry replay over the same transport source
            import json
            e=Path(d)/'entry_replay.json'
            e.write_text(json.dumps(dict(schema='opentallas.s81_tokfunc.entry_replay.v1',verdict='FAIL',
                                         xrt_transport_sources={XRT_PATH:sha})))
            with self.assertRaisesRegex(ValueError,'not a PASS_CUT_COMPONENT'):
                check_run_source(c,d,str(e))
            e.write_text(json.dumps(dict(schema='opentallas.s81_tokfunc.entry_replay.v1',verdict='PASS_CUT_COMPONENT',
                                         xrt_transport_sources={XRT_PATH:'0'*64})))
            with self.assertRaisesRegex(ValueError,'covers other transport source'):
                check_run_source(c,d,str(e))
            e.write_text(json.dumps(dict(schema='opentallas.s81_tokfunc.entry_replay.v1',verdict='PASS_CUT_COMPONENT',
                                         xrt_transport_sources={XRT_PATH:sha})))
            self.assertTrue(check_run_source(c,d,str(e)).startswith('ENTRY '))

class MainXrtTest(unittest.TestCase):
    """main's own ot_s81sl_xrt.sv is qualified; a changed file, another landing form or the unmeasured option is not"""
    def contract(self, edit=b'', form=2, die_wide='none', row=()):
        import hashlib, os
        from unittest import mock
        import layer_prog.slice_source as SS
        import xr_timing as X
        text = (Path(__file__).resolve().parents[2] / XRT_PATH).read_bytes() + edit
        got = dict(xr='ot_s81sl_xrt1', xr_source_path=XRT_PATH, xr_ring_land=form, wrapper_chain=['ot_s81sl_slice'],
                   source_sha256={XRT_PATH: hashlib.sha256(text).hexdigest()})
        with tempfile.TemporaryDirectory() as d, mock.patch.object(SS, 'resolve', return_value=got), \
                mock.patch.object(SS, 'bound_type_defines', return_value=tuple(row)), \
                mock.patch.dict(os.environ, {'OT_S81_SELECTED_DEFINES': die_wide}):
            os.environ.pop('OT_S81_SELECTED_ASBUILT_MANIFEST', None)
            return X.source_contract(d, d, {'u_s_0N': dict(master='ot_s81sl_slice')})
    def test_main_file_has_seven(self):
        c = self.contract()
        self.assertEqual(c['v_ctl_inject'], 7)
        self.assertEqual(inject_cycles({'timing_contract': c}), 7)
    def test_changed_file_refused(self):
        with self.assertRaisesRegex(ValueError, 'unqualified selected XRT source'): self.contract(edit=b'// x\n')
    def test_other_landing_form_refused(self):
        for form in (0, 1, None):
            with self.assertRaisesRegex(ValueError, 'landing form'): self.contract(form=form)
    def test_unmeasured_option_refused(self):
        for kw in (dict(die_wide='OT_S81SL_LI_NORM_JOIN'), dict(row=['OT_S81SL_LI_NORM_JOIN=1']), dict(row=['-DOT_S81SL_LI_NORM_JOIN'])):
            with self.assertRaisesRegex(ValueError, 'was not measured with OT_S81SL_LI_NORM_JOIN'): self.contract(**kw)
    def test_rd_slice_refused(self):
        with self.assertRaisesRegex(ValueError, 'was not measured with OT_RD_SLICE'): self.contract(die_wide='OT_RD_SLICE')
    def test_swpace_refused(self):
        with self.assertRaisesRegex(ValueError, 'was not measured with OT_S81SL_SWPACE_DEF'): self.contract(row=['OT_S81SL_SWPACE_DEF=2'])

if __name__ == "__main__": unittest.main()
