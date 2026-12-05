from pathlib import Path
import os,json,hashlib,re,shutil
e=Path('access_eol')
k,=Path('physical_access').glob('col*')
db,=k.glob('run/results/asap7/*/base/4_cts.odb')
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def replace(src,dst):
 new=dst.with_name(dst.name+'.from_eol')
 shutil.copy2(src,new)
 os.replace(new,dst)
audit=json.loads((e/'independent_audit.json').read_text())
assert len(audit)==6 and all(v['foreign_metal_um2']==v['new_pin_overlap_um2']==0 for v in audit.values())
assert 'WROTE_CORRIDOR_ODB' in (e/'rebind.job').read_text()
rec=json.loads((k/'resume.json').read_text())
assert sha(db)==rec['start_odb_sha256']
view=k/'macros/ot_s81_bfwing__t1.lef'
assert sha(view)==rec['view_sha256']
rec.update(previous_view_sha256=sha(view),start_odb_sha256=sha(e/'parent_corrected.odb'),view_sha256=sha(e/'auto.lef'),view_audit=audit,eol_correction='5 M6 OBS additions, 0 removals, 3 failing pins cleared')
fflog=Path('cts_tradeoff/read/ff/sta.log').read_text()
mean,n=re.search(r'SO FF_VCLK applied mode pin_flop_mean clock vclk latency_ps ([\d.]+) samples (\d+) missing 0',fflog).groups()
assert int(n)==1495
h=k/'pregrt_ff_hold.tcl'
s=h.read_text()
needle='if {[llength $vclks] != 1} { error "hold gate: expected one IO virtual clock" }'
assert s.count(needle)==1
extra='''
# Size physical hold repair for both measured and specified launch/capture frames.
set codex_sampled @MEAN@
set codex_ref $::env(OT_VCLK_FF)
set_clock_latency -source -early [expr {min($codex_sampled,$codex_ref)}] [lindex $vclks 0]
set_clock_latency -source -late [expr {max($codex_sampled,$codex_ref)}] [lindex $vclks 0]
puts "CODEX_REPAIR_FRAME measured $codex_sampled on @N@ pins; bound $codex_ref"
'''.replace('@MEAN@',mean).replace('@N@',n)
(e/'repair_frame.tcl').write_text(extra)
rec['physical_repair_virtual_clock']={'enabled_in':'pregrt FF repair only','pin_samples':int(n),'measured_ps':float(mean),'bound_ps':364.5}
replace(e/'auto.lef',view)
replace(e/'parent_corrected.odb',db)
h.write_text(s.replace(needle,needle+extra))
for f in ('resume.json','codex_posthold_reuse.json'):(k/f).write_text(json.dumps(rec,indent=2)+'\n')
(k/'FAIL_PREFLOOR').rename(e/'first_preflight_failure')
