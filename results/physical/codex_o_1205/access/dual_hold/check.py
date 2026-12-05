import json,re
from pathlib import Path

p=Path(__file__).resolve().parent
for mode in ('SDC','STD'):
 ff=(p/'ff.log').read_text()
 tt=(p/'tt.log').read_text()
 assert f'SO {mode}_WNS_MIN 0.00' in ff and f'SO {mode}_NVIOL_MIN 0' in ff
 assert f'SO {mode}_WNS_MAX 54.03' in tt and f'SO {mode}_NVIOL_MAX 0' in tt
assert 'ends=326 cells=978 ports=326' in (p/'both_frames.log').read_text()
assert 'ends=6 cells=6 ports=0' in (p/'both_trim.log').read_text()
assert json.loads((p/'connectivity.json').read_text())==dict(old_iterms_checked=815062,bterms_checked=1576,added_noninverting_buffers=3776,added_supply_connections=7552,connectivity_mismatches=0)
audit=json.loads((p/'audit.json').read_text())
assert audit['layer']=='M5' and audit['foreign_metal_released_um2']==0 and audit['retained_rectangles']==37887
for file,overflow in [('m5_grt.log',1230),('m7_grt.log',1290)]:
 assert re.search(r'^Total\s+.*?/\s*'+str(overflow)+r'\s*$',(p/file).read_text(),re.M)
pa=(p/'eol_pa.log').read_text()
assert 'CODEX_PIN_ACCESS_COMPLETED' in pa and re.search(r'#macroNoAp\s*= 0\s*$',pa,re.M)
assert re.search(r'#stdCellPinNoAp\s*= 0\s*$',pa,re.M)
for kit,rec in json.loads((p/'merged_inputs.json').read_text()).items():
 assert not rec['no_core_gds'] and rec['core_exact']['ot_s81_bfwing__t1']['exact']=='true'
 assert set(rec['allow_empty'].split('|'))=={'ot_rom_4096x72_m8','ot_rom_4096x274_m8'}
print('833 ps dual-frame pre-route FF/TT, connectivity, GDS-qualified view, final air-gap scope verified.')
