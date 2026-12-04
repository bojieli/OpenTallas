"""Exact ORFS corner library selection, including ambiguous-install controls."""
from pathlib import Path
import json
import sys
import pytest
import subprocess
import tempfile
import unittest

HERE = Path(__file__).parent


class ExactTimingLibraries(unittest.TestCase):
    def probe(self, change='', output=None, load=False, selector=None):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            files=[]
            for group, version in [('AO','211120'),('INVBUF','220122'),('OA','211120'),('SEQ','220123'),('SIMPLE','211120')]:
                p=root/f'asap7sc7p5t_{group}_RVT_TT_nldm_{version}.lib'
                p.write_text('fixture')
                files.append(str(p))
            newer=root/'asap7sc7p5t_SIMPLE_RVT_TT_nldm_250407.lib';newer.touch()
            wrong=root/'child_ff.lib';wrong.touch()
            config=root/'config.mk';config.write_text('export PLATFORM = asap7\n')
            words=' '.join(files)
            output=output if output is not None else f'TC_LIB_FILES: {words}'
            script=('source {'+str(HERE/'timing_libs.tcl')+'}\n') if selector is None else selector+'\n'
            script+='set files {'+words+'}\nset newer {'+str(newer)+'}\nset wrong {'+str(wrong)+'}\n'
            script+=change+'\n'
            if load:
                script+='set make_output {'+output+'}\nrename exec native_exec\nproc exec {args} {if {[lindex $args 0] eq "bash"} {return $::make_output};return [native_exec {*}$args]}\n'
                script+='set loaded {}\nproc read_liberty {f} {lappend ::loaded $f}\n'
                script+='ot_lib_load TT {'+str(root/'receipt.json')+'} {'+str(config)+'}\nputs "LOADED_COUNT [llength $loaded]"\n'
            else: script+='ot_lib_validate TT $files\nputs VALIDATED\n'
            # tclsh stdin reports errors without nonzero exit; script-file execution does not.
            p=root/'test.tcl';p.write_text(script)
            result=subprocess.run(['tclsh',str(p)],text=True,capture_output=True)
            receipt=json.loads((root/'receipt.json').read_text()) if (root/'receipt.json').exists() else None
            return result,receipt

    def test_exact_selected_versions_ignore_installed_newer(self):
        r,d=self.probe(load=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(len(d['libraries']),5)
        self.assertEqual(d['status'],'LOADED')
        self.assertTrue(all('250407' not in x['path'] for x in d['libraries']))
        self.assertTrue(all(len(x['sha256'])==64 for x in d['libraries']))

    def test_standalone_tools_embed_identical_selector_without_sibling(self):
        import ast
        canonical=(HERE/'timing_libs.tcl').read_text()
        tree=ast.parse((HERE/'signoff.py').read_text())
        values=[ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='EXACT_TIMING_LIBRARIES_TCL' for t in n.targets)]
        self.assertEqual(values,[canonical])
        post=(HERE/'postcts_gate.tcl').read_text()
        self.assertEqual(post.split('# BEGIN embedded exact library selector\n',1)[1].split('# END embedded exact library selector',1)[0],canonical)
        self.assertNotIn('source [file join [file dirname [info script]] timing_libs.tcl]',post)

    def test_postgate_selector_does_not_need_sibling_file(self):
        prefix=(HERE/'postcts_gate.tcl').read_text().split('# BEGIN embedded exact library selector\n',1)[1].split('# END embedded exact library selector',1)[0]
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'postcts_gate.tcl'
            p.write_text('set ::env(OT_CORNER) TT\n'+prefix+'\nputs "SELECTOR [llength [info commands ot_lib_load]]"\n')
            result=subprocess.run(['tclsh',str(p)],text=True,capture_output=True)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertIn('SELECTOR 1',result.stdout)
            self.assertFalse((Path(td)/'timing_libs.tcl').exists())

    def test_generated_s81_etm_selects_exact_versions(self):
        import importlib.util
        generator=HERE.parents[1]/'physical/die_plan/s81/cores/legacy/gen_core_kit_legacy.py'
        spec=importlib.util.spec_from_file_location('s81_exact_etm_test',generator)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        selector=module.CORNERS_TCL.split('set C $::env(OT_CORNER)',1)[0]
        result,receipt=self.probe(load=True,selector=selector)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(len(receipt['libraries']),5)
        self.assertTrue(all('250407' not in row['path'] for row in receipt['libraries']))
        result,_=self.probe('lappend files $newer',selector=selector)
        self.assertIn('ambiguous installed versions',result.stderr)

    def test_explicit_corner_macro_is_kept(self):
        result,_=self.probe('set tt [file join [file dirname $wrong] child_tt.lib];file rename $wrong $tt;lappend files $tt')
        self.assertEqual(result.returncode,0,result.stderr)

    def test_empty_list_rejected(self):
        r,_=self.probe('set files {}');self.assertNotEqual(r.returncode,0)
    def test_ambiguous_versions_rejected(self):
        r,_=self.probe('lappend files $newer');self.assertIn('ambiguous installed versions',r.stderr)
    def test_duplicate_path_rejected(self):
        r,_=self.probe('lappend files [lindex $files 0]');self.assertIn('duplicate library',r.stderr)
    def test_wrong_macro_corner_rejected(self):
        r,_=self.probe('lappend files $wrong');self.assertIn('wrong macro corner',r.stderr)
    def test_missing_file_rejected(self):
        r,_=self.probe('file delete [lindex $files 0]');self.assertIn('missing or unresolved',r.stderr)
    def test_missing_group_rejected(self):
        r,_=self.probe('set files [lrange $files 1 end]');self.assertIn('missing standard-cell group AO',r.stderr)
    def test_missing_make_record_rejected(self):
        r,d=self.probe(output='unrelated output',load=True);self.assertNotEqual(r.returncode,0);self.assertIsNone(d)
    def test_ambiguous_make_record_rejected(self):
        r,d=self.probe(output='TC_LIB_FILES: a\nTC_LIB_FILES: b',load=True);self.assertIn('ambiguous make',r.stderr);self.assertIsNone(d)


class ForwardedClockExport(unittest.TestCase):
    """TOOL-CLANDLIB: every real clock is propagated before write_timing_model.  The generated corner scripts run in tclsh
    against stub STA commands; the old text (clk only) leaves fclk / fclk_in_s ideal at write time and fails."""
    ROOT = HERE.parents[1]
    STUB = r"""
set ::prop {}; set ::at_write NONE; set ::json ""
array set ::src {}
proc all_clocks {} { return $::clocks }
proc get_clocks {n args} { return $n }
proc get_property {o p} {
  switch $p { name {return $o} sources {return $::src($o)} period {return 833.0}
    arrival_max_rise { return [expr {[string match f* $o] ? ([lsearch $::prop fclk] >= 0 ? 100.0 : 0.0) : 150.0}] } }
}
proc set_propagated_clock {l} { foreach c $l { lappend ::prop $c } }
proc all_registers {args} { set i [lsearch $args -clock]; if {$i < 0} {return {r0 r1}}; return [list f[lindex $args $i+1]] }
proc write_timing_model {args} { set ::at_write [lsort -unique $::prop]; puts "AT_WRITE $::at_write" }
foreach n {read_db read_liberty read_lef read_sdc read_spef estimate_parasitics report_checks set_clock_latency ot_lib_load exit_} { proc $n {args} {} }
proc worst_slack {args} {return 1.0}
proc total_negative_slack {args} {return 0.0}
proc find_timing_paths {args} {return {}}
namespace eval sta { proc worst_slack_cmd {a} {return 0.0}; proc total_negative_slack_cmd {a} {return 0.0}; proc endpoint_violation_count {a} {return 0} }
proc exit {args} {}
rename open native_open
proc open {f args} { return [native_open $::tmp/[file tail $f] {*}$args] }
rename file native_file
proc file {sub args} { if {$sub eq "mkdir"} return; if {$sub eq "exists"} {return 1}; return [native_file $sub {*}$args] }
"""

    def run_script(self, body, clocks):
        with tempfile.TemporaryDirectory() as td:
            script = 'set ::tmp {%s}\nset ::clocks {%s}\n' % (td, ' '.join(clocks)) + self.STUB
            script += ''.join('set ::src(%s) {%s}\n' % (c, '' if c.startswith('vclk') else c) for c in clocks)
            script += ''.join('set ::env(%s) %s\n' % kv for kv in [('OT_CORNER', 'TT' if 'GENERATED by gen_core' in body else 'tt'),
                              ('ODB', 'x.odb'), ('SPEF', 'x.spef'), ('DESIGN_NAME', 'm'), ('OT_LEFS', '{}'), ('OT_LIBS', '{}'),
                              ('RES', td), ('OT_MOD', 'm'), ('OT_OUT', td)])
            script += 'set L /none\n' + body.replace('foreach f [lsort [glob', 'if 0 {foreach f [lsort [glob').replace(
                'read_liberty $f }\nforeach f [glob', 'read_liberty $f }}\nforeach f [glob')
            p = Path(td) / 'run.tcl'; p.write_text(script)
            r = subprocess.run(['tclsh', str(p)], text=True, capture_output=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            at = [l for l in r.stdout.splitlines() if l.startswith('AT_WRITE')]
            self.assertEqual(len(at), 1, r.stdout)
            js = next(Path(td).glob('sta_*.json')).read_text()
            return at[0].split()[1:], json.loads(js)

    def scripts(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location('qc_clandlib', self.ROOT / 'physical/die_plan/qwen_compute/cores/legacy/gen_core_kit_qc.py')
        sys.path.insert(0, str(self.ROOT / 'physical/die_plan/qwen_compute/cores/legacy'))
        qc = importlib.util.module_from_spec(spec); spec.loader.exec_module(qc)
        return {'qc': qc.CORNERS_TCL, 'kv': (self.ROOT / 'physical/die_plan/qwen_kvsys/cores/harden/corners.tcl').read_text()}

    def test_forwarded_clocks_propagated_before_model(self):
        for name, body in self.scripts().items():
            with self.subTest(name):
                at, js = self.run_script(body, ['clk', 'fclk', 'fclk_in_s', 'vclk'])
                self.assertEqual(at, ['clk', 'fclk', 'fclk_in_s'])
                self.assertEqual(sorted(js['fwd_clocks']), ['fclk', 'fclk_in_s'])
                self.assertEqual(js['fwd_clocks']['fclk']['ck_max_ps'], 100.0)

    def test_clk_only_block_unchanged(self):
        for name, body in self.scripts().items():
            with self.subTest(name):
                at, js = self.run_script(body, ['clk', 'vclk'])
                self.assertEqual(at, ['clk'])
                self.assertNotIn('fwd_clocks', js)

    def test_hold_eco_sdc_propagates_real_clocks_only(self):
        sh = (self.ROOT / 'physical/die_plan/qwen_compute/cores/legacy/mk_hold_qc.sh').read_text()
        line = next(l for l in sh.splitlines() if l.startswith('{ cat $O/constraint.sdc'))
        cmd = line.split("echo '", 1)[1].split("'; }", 1)[0]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 't.tcl'
            p.write_text('set ::prop {}\nproc all_clocks {} {return {clk fclk vclk}}\nproc get_property {o p} {if {$o eq "vclk"} {return {}}; return $o}\n'
                         'proc get_clocks {n} {return $n}\nproc set_propagated_clock {l} {lappend ::prop {*}$l}\n' + cmd + '\nputs $::prop\n')
            r = subprocess.run(['tclsh', str(p)], text=True, capture_output=True)
            self.assertEqual(r.stdout.split(), ['clk', 'fclk'], r.stderr)

if __name__=='__main__':unittest.main()
