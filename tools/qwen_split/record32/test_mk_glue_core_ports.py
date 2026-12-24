"""mk_glue_repair.py must default to rtl_counted and refuse a core whose ports differ (QC-PIPE-RTL 12-24)."""
import subprocess,sys,tempfile,pathlib,shutil
R=pathlib.Path(__file__).resolve().parents[3]
D=R/'physical/die_plan/qwen_compute/plan_of_record/rtl_repair_glue/mk_glue_repair.py'
CC='physical/die_plan/qwen_compute/plan_of_record/rtl_counted/qfd_sys_face_lctx3_core.sv'
def run(core_arg,tree):
    o=tempfile.mkdtemp(); a=[sys.executable,'-I',str(D),str(tree),o]+([core_arg] if core_arg else [])
    return subprocess.run(a,capture_output=True,text=True)
def mk_tree(mutate):
    t=pathlib.Path(tempfile.mkdtemp())
    for rel in (CC,'rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_cal_sysface32.sv','rtl/qwen_sys/d2d_static_20261015/qfd_syscal_lctx3.sv'):
        (t/rel).parent.mkdir(parents=True,exist_ok=True); shutil.copy(R/rel,t/rel)
    return t
def test_default_is_counted_core_and_runs():
    r=run(None,mk_tree(False)); assert 'differ from the counted core' not in r.stderr+r.stdout
def test_core_with_dropped_port_is_refused():
    t=mk_tree(True); other=t/'other_core.sv'
    txt=(t/CC).read_text().replace('f16_auth','f16_auth_x',1) if False else (t/CC).read_text()
    lines=[l for l in txt.splitlines(True) if 'output wire [82:0]   f16_auth' not in l]
    other.write_text(''.join(lines).replace('assign f16_auth','wire f16_auth_w; assign f16_auth_w'))
    r=run('other_core.sv',t); assert r.returncode!=0 and 'differ from the counted core' in r.stderr+r.stdout
