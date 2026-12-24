"""mk_glue_repair.py must default to rtl_counted, refuse a core whose ports differ (width, direction, name each alone), and fail if the counted core is missing."""
import subprocess,sys,tempfile,pathlib,shutil,re
R=pathlib.Path(__file__).resolve().parents[3]
D=R/'physical/die_plan/qwen_compute/plan_of_record/rtl_repair_glue/mk_glue_repair.py'
CC='physical/die_plan/qwen_compute/plan_of_record/rtl_counted/qfd_sys_face_lctx3_core.sv'
MARK='// COUNTED-CORE-READ-MARKER\n'
def mk_tree(marker=False,with_counted=True):
    t=pathlib.Path(tempfile.mkdtemp())
    for rel in (CC,'rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_cal_sysface32.sv','rtl/qwen_sys/d2d_static_20261015/qfd_syscal_lctx3.sv'):
        if rel==CC and not with_counted: continue
        (t/rel).parent.mkdir(parents=True,exist_ok=True); shutil.copy(R/rel,t/rel)
    if marker: (t/CC).write_text(MARK+(t/CC).read_text())
    return t
def run(tree,core_arg=None):
    o=tempfile.mkdtemp(); a=[sys.executable,'-I',str(D),str(tree),o]+([core_arg] if core_arg else [])
    return subprocess.run(a,capture_output=True,text=True),pathlib.Path(o)
def variant(t,fn):
    txt=(t/CC).read_text(); new=fn(txt); assert new!=txt,'mutation not applied'
    (t/'other.sv').write_text(new)
    return run(t,'other.sv')[0]
REFUSED='differ from the counted core'
def test_default_reads_counted_core_rc0():
    t=mk_tree(marker=True); r,o=run(t)
    assert r.returncode==0,r.stderr[-400:]
    assert MARK in (o/'qfd_sys_face_lctx3_core.sv').read_text()
def test_missing_counted_core_is_an_error():
    r,_=run(mk_tree(with_counted=False)); assert r.returncode!=0 and 'counted core missing' in r.stderr+r.stdout
def test_width_only_refused():
    r=variant(mk_tree(),lambda s:s.replace('[82:0]   f16_auth','[81:0]   f16_auth',1)); assert r.returncode!=0 and REFUSED in r.stderr+r.stdout
def test_direction_only_refused():
    r=variant(mk_tree(),lambda s:s.replace('output wire          fault,','input  wire          fault,',1) if 'output wire          fault,' in s else s.replace('output wire [82:0]   f16_auth','input  wire [82:0]   f16_auth',1)); assert r.returncode!=0 and REFUSED in r.stderr+r.stdout
def test_name_only_refused():
    r=variant(mk_tree(),lambda s:re.sub(r'(output wire \[82:0\]\s+)f16_auth',r'\1f16_authX',s,count=1)); assert r.returncode!=0 and REFUSED in r.stderr+r.stdout
def test_low_bound_only_refused():
    r=variant(mk_tree(),lambda s:s.replace('[82:0]   f16_auth','[82:1]   f16_auth',1)); assert r.returncode!=0 and REFUSED in r.stderr+r.stdout
def test_equal_width_written_differently_is_accepted():
    r=variant(mk_tree(),lambda s:s.replace('[82:0]   f16_auth','[83-1:0] f16_auth',1)); assert r.returncode==0,r.stderr[-300:]
