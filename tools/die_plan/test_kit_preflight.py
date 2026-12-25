"""The generated runner must stop costly downstream stages when an early gate fails."""
import json
import os
from pathlib import Path
import subprocess
import sys
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys
import port_bind_gate as PB


def test_port_bits_missing_extra_and_scalar():
    pins=[dict(bus='clk',bit=None),dict(bus='d',bit=0),dict(bus='d',bit=1),dict(bus='q',bit=0)]
    net='module t(clk,d,q);\n input clk;\n input [1:0] d;\n output q;\nendmodule\n'
    assert PB.check(net,'t',pins)['verdict']=='PASS'
    assert PB.check(net.replace('[1:0]','[0:0]'),'t',pins)['missing']==1
    assert PB.check(net.replace('output q;', 'output q;\n output ghost;'),'t',pins)['extra']==1
    assert PB.check(net,'wrong',pins)['verdict']=='FAIL'


@pytest.mark.parametrize('gate,code', [('kit_preflight',1),('sdc_lint',1),('selrange_gate',1),('selrange_gate',2),
                                      ('port_bind_gate',1),('face_guard',1),('hold_gate',1)])
def test_runner_stops_before_costly_stage(tmp_path,gate,code,low_stack_optin):
    kit=tmp_path/'kit'; kit.mkdir(); fake=tmp_path/'bin'; fake.mkdir()
    (kit/'config.mk').write_text('export OT_FACE_GUARD_GATE = 1\n' if gate=='face_guard' else '')
    out=kit/'run/results/asap7/top/base';out.mkdir(parents=True)
    for f in ['1_2_yosys.v','1_synth.odb','4_cts.odb','4_cts.sdc']:(out/f).write_text('')
    for name in ['kit_preflight','native_bb','rtl_lint','reg_fanout_gate','sdc_lint','selrange_gate','port_bind_gate','face_guard','signoff','pin_audit','env_provenance']:
        (kit/(name+'.py')).write_text('import sys\nraise SystemExit('+str(code if name==gate else 0)+')\n')
    envsh=tmp_path/'env.sh'; envsh.write_text('export PATH='+str(fake)+':$PATH\n')
    (fake/'docker').write_text('#!'+sys.executable+'\nimport os,subprocess,sys\na=sys.argv[1:]\n'
        'if "bash" not in a: raise SystemExit(0)\n'
        'c=a[a.index("-lc")+1].replace("/work",os.environ["TEST_KIT"]).replace("/OpenROAD-flow-scripts/env.sh",os.environ["TEST_ENV"])\n'
        'raise SystemExit(subprocess.run(["bash","-lc",c]).returncode)\n')
    (fake/'make').write_text('#!/bin/bash\necho "$*" >> "$TEST_KIT/make.log"\n'
        'case "$*" in *print-BC_LIB_FILES*) echo "BC_LIB_FILES: fake_ff.lib";; esac\nexit 0\n')
    (fake/'openroad').write_text('#!/bin/bash\ncase "$*" in *hold_gate.tcl*) exit '+str(code if gate=='hold_gate' else 0)+';; esac\nexit 0\n')
    for f in fake.iterdir():f.chmod(0o755)
    run=tmp_path/'run.sh';run.write_text(gen_phys.RUN_KIT)
    env={**os.environ,'PATH':str(fake)+':'+os.environ['PATH'],'TEST_KIT':str(kit),'TEST_ENV':str(envsh)}
    # Fleet Bash startup prepends the live Docker shim over the fixture.
    env.pop('BASH_ENV', None)
    p=subprocess.run(['bash',str(run),str(kit),'route','16','2'],env=env,capture_output=True,text=True)
    assert p.returncode!=0, p.stdout+p.stderr
    calls=(kit/'make.log').read_text() if (kit/'make.log').exists() else ''
    assert not any(line.endswith(' route') or line.endswith(' grt') or line.endswith(' do-finish') for line in calls.splitlines()),calls
    if gate=='hold_gate':
        assert 'cts SKIP_CTS_REPAIR_TIMING=1' in calls, p.stdout+p.stderr
        assert (kit/'FAIL_POSTCTS').exists()
    else:
        assert not any(' cts' in line for line in calls.splitlines()),calls
        assert (kit/'FAIL_PREFLOOR').exists()


@pytest.mark.parametrize('stop', [True, False])
@pytest.mark.parametrize('wns,count,failed', [(-100,2000,False),(-100.01,1,True),(0,2001,True),(-0.1,2000,False),(-150,1,True),(-150.01,1,True)])
def test_ff_only_hold_thresholds(tmp_path,wns,count,failed,stop):
    # KIT-TRIAGE-1/G5 11-01 (OWNER 12.28b): the thresholds stop only with OT_HOLD_PREROUTE_STOP=1; by default they are a
    # pre-repair screen reported as OT_HOLD_GATE INFO and the flow continues to repair + routed sign-off.
    # Exercise the complete Tcl entry point with controlled STA observations.
    # Only the FF-only process entrypoint may use these observations; no MM flags.
    (tmp_path/'setRC.tcl').write_text('')
    p=tmp_path/'gate.tcl'
    p.write_text('''proc read_liberty {args} {}
proc read_db {args} {}
proc read_sdc {args} {}
proc set_propagated_clock {args} {}
proc estimate_parasitics {args} {}
proc all_clocks {} {return {clk vclk}}
proc get_property {c p} {if {$c eq "clk"} {return {clk}};return {}}
proc get_full_name {x} {return $x}
proc all_inputs {} {return {}}
proc all_outputs {} {return {}}
namespace eval sta {}
proc sta::time_sta_ui {x} {return $x}
''' + f'proc sta::worst_slack_cmd {{args}} {{return {wns}}}\n'
        + f'proc sta::endpoint_violation_count {{args}} {{return {count}}}\n'
        + f'set ::env(PLIBS) ff.lib\nset ::env(ODB) cts.odb\nset ::env(SDC) cts.sdc\nset ::env(PLATFORM_DIR) {{{tmp_path}}}\n'
        + f'if {{[catch {{source {{{Path(__file__).with_name("hold_gate.tcl")}}}}} e]}} {{puts $e;exit 1}}\n')
    env=dict(os.environ); env.pop('OT_HOLD_PREROUTE_STOP',None)
    if stop: env['OT_HOLD_PREROUTE_STOP']='1'
    r=subprocess.run(['tclsh',str(p)],capture_output=True,text=True,env=env)
    hard=wns<-200   # COORD 11-05 07:36: OT_HOLD_STOP_PS -200 stays a stop by default (legacy contract, no tap window)
    assert (r.returncode!=0)==(failed and (stop or hard)),r.stdout+r.stderr
    assert ('OT_HOLD_GATE FAIL' if failed and (stop or hard) else 'OT_HOLD_GATE PASS' if (wns>=0 and not failed) else 'OT_HOLD_GATE INFO') in r.stdout     # P-FALSE-GREEN: negative WNS is never PASS


def test_item_env_synth_args_is_opt_in(tmp_path,monkeypatch):
    import schema
    p=schema.Plan(json.loads((Path(__file__).parent/'examples/tiny_plan.json').read_text()))
    monkeypatch.delenv('OT_SYNTH_ARGS',raising=False)
    assert 'SYNTH_ARGS' not in (gen_phys.write_type_kit(p,'src',tmp_path/'off',[])/'config.mk').read_text()
    monkeypatch.setenv('OT_SYNTH_ARGS','-noshare,-nofsm')
    assert 'export SYNTH_ARGS = -noshare -nofsm\n' in (gen_phys.write_type_kit(p,'src',tmp_path/'on',[])/'config.mk').read_text()


def test_stage_only_clock_estimate_keeps_golden_and_core_contract(tmp_path,monkeypatch):
    import schema
    raw=json.loads((Path(__file__).parent/'examples/tiny_plan.json').read_text())
    p=schema.Plan(raw)
    original=gen_phys.sdc(p,'src',gen_phys.type_pins(p,'src'))
    kit=gen_phys.write_type_kit(p,'src',tmp_path,[])
    assert (kit/'constraint.sdc').read_text()==original
    assert 'set_clock_latency -clock clk' not in original
    # d2c9700ca90 (native cell cap) wraps the estimate: config -> pre_floorplan_type.tcl -> prects_estimate.tcl
    assert 'PRE_FLOORPLAN_TCL = /work/pre_floorplan_type.tcl' in (kit/'config.mk').read_text()
    assert 'source /work/prects_estimate.tcl' in (kit/'pre_floorplan_type.tcl').read_text()
    # C-RST-RECOVERY-FP: the floorplan repair_timing hook is staged and sourced
    assert 'source /work/fp_recovery_off.tcl' in (kit/'pre_floorplan_type.tcl').read_text() and (kit/'fp_recovery_off.tcl').is_file()
    assert 'PRE_CTS_TCL = /work/pre_cts.tcl' in (kit/'config.mk').read_text()
    clear=(kit/'pre_cts.tcl').read_text()
    assert clear.index('unset_clock_latency -clock clk')<clear.index('source /work/clock_taps.tcl')
    # Add a dedicated early core tap to the port inventory. Stage-only local
    # estimates must never capture this pin or clear its source -early contract.
    monkeypatch.setattr(gen_phys,'core_tap_pins',lambda p,t:[('clk_c0',1,1)])
    assert 'clk_c0' not in gen_phys.clock_phase_tcl(p,'src')
    assert 'clk_c0' not in gen_phys.clock_phase_tcl(p,'src',before_cts=True)
    assert '-source' not in gen_phys.clock_phase_tcl(p,'src',before_cts=True)


def test_runner_refuses_low_stack_kit_without_optin(tmp_path,monkeypatch):
    """LAYER-DEFAULT 12-17 CEILING-GUARD: the same fake M7 kit, no opt-in: the run script stops with exit 17 before any stage."""
    for k in ('OT_ALLOW_LOW_STACK','OT_ALLOW_LOW_STACK_REASON'): monkeypatch.delenv(k,raising=False)
    kit=tmp_path/'kit'; kit.mkdir(); (kit/'config.mk').write_text('')
    run=tmp_path/'run.sh'; run.write_text(gen_phys.RUN_KIT)
    env={k:v for k,v in os.environ.items() if k!='BASH_ENV'}
    p=subprocess.run(['bash',str(run),str(kit),'route','16','2'],env=env,capture_output=True,text=True)
    assert p.returncode==17, p.stdout+p.stderr
    assert 'CEILING-GUARD refused' in p.stderr
    assert not (kit/'make.log').exists()
