"""Install the measured eight-instance clock guard in this private generated kit."""
import hashlib,json,shutil,re,sys
from pathlib import Path
kit=Path(sys.argv[1]); src=Path(__file__).resolve().with_name('guarded_vias.tcl'); hook=kit/'grt_pre.tcl'
original=hook.read_bytes()
assert re.search(r'^export OT_GRT_CLOCK_FIRST\s*[:?]?=\s*1\s*$',(kit/'config.mk').read_text(),re.M)
assert json.loads((kit/'sdc_lint.json').read_bytes())['period_ps']==833
marker=b'  source /work/ndr_column_spread.tcl\n'
line=b'  source /work/guarded_vias.tcl\n'
assert original.count(marker)==1 and original.count(line)<=1
expected=original if line in original else original.replace(marker,line+marker)
assert expected.count(line+marker)==1
shutil.copyfile(src,kit/'guarded_vias.tcl')
if original!=expected:
    tmp=hook.with_suffix('.codex-tmp');tmp.write_bytes(expected);tmp.replace(hook)
sha=lambda data:hashlib.sha256(data).hexdigest()
rec=kit/'pv_v5_guard_install.json'
if not rec.exists():
    rec.write_text(json.dumps(dict(before_sha256=sha(original),after_sha256=sha(expected),guard_sha256=sha(src.read_bytes()),period_ps=833,expected_instances=8,expected_shapes=48),indent=2)+'\n')
assert json.loads(rec.read_bytes())['after_sha256']==sha(hook.read_bytes())
