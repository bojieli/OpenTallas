import importlib.util,importlib.machinery,json,tempfile,unittest,pathlib,subprocess
from unittest.mock import patch
loader=importlib.machinery.SourceFileLoader('heavy',str(pathlib.Path(__file__).resolve().with_name('ot-heavy-reconcile')));spec=importlib.util.spec_from_loader(loader.name,loader);m=importlib.util.module_from_spec(spec);loader.exec_module(m)
class TerminalThreads(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);m.D=self.tmp.name;self.u='oth-ubuntu-completed';self.p=pathlib.Path(m.D);(self.p/'completions').mkdir();(self.p/('res.'+self.u)).write_text(self.u+' 96\n');(self.p/('cthr.'+self.u)).write_text('24\n');(self.p/'completions'/self.u).write_text(self.u+'\t100\t200\t2\n');self.state='LoadState=not-found\nActiveState=inactive\nControlGroup=\n';self.bus='running';self.inventory=[];self.cmd='python3 /lane/completed.py'
 def sh(self,*args):return self.bus if 'is-system-running' in args else self.state
 def fake_run(self,args,**kw):return subprocess.CompletedProcess(args,0,('cid\n' if self.inventory else '') if args[1]=='ps' else json.dumps(self.inventory),'')
 def reap(self):
  with patch.object(m,'sh',self.sh),patch.object(m,'launches',return_value={self.u:(96,self.cmd)}),patch.object(m.subprocess,'run',self.fake_run):return m._reap_completed_thread_charges_locked()
 def kept(self):self.assertEqual(self.reap(),[]);self.assertTrue((self.p/('cthr.'+self.u)).exists())
 def test_terminal_only_charge_archived(self):
  self.assertEqual(self.reap(),[self.u]);self.assertFalse((self.p/('cthr.'+self.u)).exists());self.assertEqual((self.p/('res.'+self.u)).read_text(),self.u+' 96\n');self.assertTrue((self.p/'completions'/self.u).exists());self.assertEqual(json.loads((self.p/'completed-thread-ledger'/(self.u+'.json')).read_text())['threads'],'24')
 def test_active_scope(self):self.state='LoadState=loaded\nActiveState=active\nControlGroup=/scope\n';self.kept()
 def test_pending_without_completion(self):(self.p/'completions'/self.u).unlink();self.kept()
 # STALE-RECEIPT-1124: no completion record (killed with its scope) + res older than THREAD_RECEIPT_STALE_H + scope gone + no container -> retired
 def _old(self,h):
  import os,time;(self.p/'completions'/self.u).unlink();t=time.time()-h*3600;os.utime(self.p/('res.'+self.u),(t,t))
 def test_stale_without_completion_retired(self):self._old(7);self.assertEqual(self.reap(),[self.u]);self.assertFalse((self.p/('cthr.'+self.u)).exists());self.assertTrue((self.p/('res.'+self.u)).exists())
 def test_young_without_completion_kept(self):self._old(5);self.kept()
 def test_stale_without_completion_live_scope_kept(self):self._old(48);self.state='LoadState=loaded\nActiveState=active\nControlGroup=/scope\n';self.kept()
 def test_stale_without_completion_container_kept(self):self._old(48);self.inventory=[{'Name':self.u}];self.kept()
 def _running(self,h):
  import os,time;(self.p/'completions'/self.u).write_text(self.u+'\t100\t\trunning\n');t=time.time()-h*3600;os.utime(self.p/('res.'+self.u),(t,t))
 # FLEET-R3 12-03: killed with its scope, the start record stays "running"
 def test_stale_running_record_retired(self):self._running(48);self.assertEqual(self.reap(),[self.u]);self.assertFalse((self.p/('cthr.'+self.u)).exists())
 def test_young_running_record_kept(self):self._running(1);self.kept()
 def test_running_record_live_scope_kept(self):self._running(48);self.state='LoadState=loaded\nActiveState=active\nControlGroup=/scope\n';self.kept()
 def test_running_record_container_kept(self):self._running(48);self.inventory=[{'Name':self.u}];self.kept()
 def test_stale_rule_off(self):
  import os;self._old(48);os.environ['THREAD_RECEIPT_STALE_H']='0'
  try:self.kept()
  finally:os.environ.pop('THREAD_RECEIPT_STALE_H',None)
 def test_unknown_completion(self):(self.p/'completions'/self.u).write_text('bad');self.kept()
 def test_bus_failure(self):self.bus='';self.kept()
 def test_scope_lookup_failure(self):self.state='';self.kept()
 def test_detached_unit_container(self):self.inventory=[{'Name':self.u}];self.kept()
 def test_detached_path_container(self):self.cmd='bash /lane/run_kit.sh /lane/actual-kit';self.inventory=[{'HostConfig':{'Binds':['/lane/actual-kit:/work']}}];self.kept()
 def test_docker_failure(self):
  with patch.object(m,'sh',self.sh),patch.object(m.subprocess,'run',side_effect=OSError('daemon unavailable')):self.assertEqual(m._reap_completed_thread_charges_locked(),[])
  self.assertTrue((self.p/('cthr.'+self.u)).exists())
 def test_prior_receipt_preserves_reused_charge(self):self.reap();(self.p/('cthr.'+self.u)).write_text('8\n');self.kept()
class ThreadReapAdmission(unittest.TestCase):
    def test_gate_reaps_only_when_thread_admission_is_enabled(self):
        for factor in (0, 1):
            with self.subTest(factor=factor), \
                 patch.dict(m.os.environ, {"THREAD_CAP_FACTOR": str(factor)}), \
                 patch.object(m, "_reap_completed_thread_charges_locked") as reap, \
                 patch.object(m, "sizes", side_effect=RuntimeError("stop after admission housekeeping")):
                with self.assertRaisesRegex(RuntimeError, "admission housekeeping"):
                    m.gate_locked(8, ["bash", "run.sh"])
                self.assertEqual(reap.call_count, factor)


if __name__=='__main__':unittest.main()
