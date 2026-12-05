from pathlib import Path
import re,sys,json,shutil
k=Path(sys.argv[1])
m='ot_sram_1r1w_128x256_m1_r2c2'
src=k/'rtl/qkd_static_kv_landing.sv'
s=src.read_text()
pattern=r'    '+m+r' u_rows\(\s*\.clk\(ck\),\.r_ce_in\(get_q\),\.r_addr_in\(ra\),\.rd_out\(mem_q\),\s*\.w_ce_in\(w_ce\),\.w_addr_in\(w_a\),\.wd_in\(w_d\),\.w_mask_in\(\{256\{1\x27b1\}\}\),\s*\.rr_en\(2\x27b0\),\.rr_addr\(14\x27b0\),\.cr_en\(2\x27b0\),\.cr_sel\(16\x27b0\)\);'
s,n=re.subn(pattern,'''    codex_kv_rows u_rows(
      .clk(ck),.read_en(get_q),.read_addr(ra),.data_out(mem_q),
      .write_en(w_ce),.write_addr(w_a),.data_in(w_d));''',s)
assert n==1
src.write_text(s)
shutil.copyfile(Path(__file__).with_name('kv_rows.sv'),k/'rtl/kv_rows.sv')
p=k/'config.mk'; s=p.read_text()
assert '/work/rtl/'+m+'_bb.v' in s
s=s.replace('/work/rtl/'+m+'_bb.v','/work/rtl/kv_rows.sv')
s,n=re.subn(r' /work/macros/'+m+r'[^\s]*','',s)
assert n>=4
p.write_text(s)
p=k/'macro_place.tcl'; lines=p.read_text().splitlines(True)
kept=[l for l in lines if 'u_pc.u_rows}' not in l]
assert len(lines)-len(kept)==4
p.write_text(''.join(kept))
p=k/'macro_ff_pre_grt.tcl'; lines=p.read_text().splitlines(True)
kept=[l for l in lines if m not in l]
assert len(lines)-len(kept)==2
p.write_text(''.join(kept))
p=k/'kit_plan.json'; plan=json.loads(p.read_text())
row=plan['partition_types']['kv3_pc_v1__cl23f6a148']
part=next(c for c in row['contents'] if c['inst']=='slg')
assert len(part['physical_parts'])==4 and all(a['physical_master']==m for a in part['physical_parts'])
del part['physical_parts']
p.chmod(0o644); p.write_text(json.dumps(plan,separators=(',',':'))+'\n')
