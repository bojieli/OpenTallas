"""Advance the four independent Q.K pad/format converters across SRX stages 6/7."""
import hashlib,json,re,sys
from pathlib import Path
root=Path(__file__).resolve().parent
kit=Path(sys.argv[1])
rtl=kit/'rtl/s81p_svc_hi_dsdv_svc_rs__t1_bound.sv'
stations=kit/'istations.tcl'
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
assert not list(kit.glob('run/results/asap7/*/base/1_*.odb'))
assert digest(rtl)=='4c2b30ce803dcb4046aef946f2c23c6a213fe779f9dd324f0a33b30b7e6e4a95'
assert digest(stations)=='8aa93ac4f62dfd41a3aa0bd3a1fce86a2f94c62f32cc3574e6358a69feba777a'
s=rtl.read_text()
sites=json.loads((root/'sites.json').read_text())
stage5='w_u_rsv_u_att_u_a_u_eng_570_Y'
assert s.count('assign '+stage5+' = {w_u_rsv_u_att_u_a_u_eng_driver_g_srx_g_st_5_g_n_0_g_r_d_Q')==1
for t in range(4):
 pat=rf'(    ot_hdc_v41x_attn_tr_x_xoff{8*t} #[^\n]+ u_u_rsv_u_att_u_a_u_eng_g_tr_{t}_g_x_u_tr \(.*?\.qk_ib\()([^()]+)(\))'
 match=re.search(pat,s,re.S)
 assert match and len(re.findall(r'\[17:0\]',match[2]))==32
 name=f'aj_qk_operand{t}'
 new=f'''    wire [575:0] {name};
    dsdv_svc_qk_tail u_aj_qk_tail{t} (
        .clk(clk), .group_word({stage5}[{1088+265*t} +: 265]),
        .pad({stage5}[{24+t}]), .operand({name}));
'''
 s=s[:match.start()]+new+match[1]+name+match[3]+s[match.end():]
engine=root.parents[3]/'rtl/dsrom_sys/s81_svc/ot_s81_svc_attn_s.sv'
source=engine.read_text()
begin=source.index('// High t1 H8 transposer format.')
end=source.index('endmodule',begin)+len('endmodule')
s+='\n'+source[begin:end]+'\n'
hooks=['set aj_qk_sites [dict create]']
for cfg in sites:
 for k,(x,y) in enumerate(cfg['stages2_to7_um'],start=2):
  t=cfg['tile']
  hooks.append(f'dict set aj_qk_sites {t},{k} [list {x} {y}]')
hooks.extend(r'''
set aj_qk_hits [dict create]
foreach e [is_dffs "g_srx_g_st_"] {
    lassign $e inst nm clean
    if {![regexp {g_srx_g_st_([2-5])_g_n_0_g_r_d_q\[([0-9]+)\]} $clean -> k bit]} continue
    if {$bit >= 1086 && $bit < 2146} {
        set t [expr {($bit-1086)/265}]
    } elseif {$bit >= 22 && $bit < 26} {
        set t [expr {$bit-22}]
    } else {continue}
    lassign [dict get $aj_qk_sites $t,$k] x y
    set got [ff_put_near $inst [expr {round($x*$ff_dbu)}] [expr {round($y*$ff_dbu)}]]
    if {$got eq ""} {error "missing site for Q.K transport $nm"}
    puts $is_fh "$nm\tAJ_QK_${t}_${k}\t[expr {[lindex $got 0]/double($ff_dbu)}]\t[expr {[lindex $got 1]/double($ff_dbu)}]\t-"
    dict incr aj_qk_hits $t,$k
    incr is_n
}
foreach e [is_dffs "u_aj_qk_tail"] {
    lassign $e inst nm clean
    if {![regexp {u_aj_qk_tail([0-3])[./](stage6|stage7|operand)\[} $clean -> t bus]} continue
    set k [expr {$bus eq "stage6" ? 6 : 7}]
    lassign [dict get $aj_qk_sites $t,$k] x y
    set got [ff_put_near $inst [expr {round($x*$ff_dbu)}] [expr {round($y*$ff_dbu)}]]
    if {$got eq ""} {error "missing site for Q.K operand $nm"}
    puts $is_fh "$nm\tAJ_QK_${t}_${k}\t[expr {[lindex $got 0]/double($ff_dbu)}]\t[expr {[lindex $got 1]/double($ff_dbu)}]\t-"
    dict incr aj_qk_hits $t,$k
    incr is_n
}
foreach key [dict keys $aj_qk_sites] {
    if {![dict exists $aj_qk_hits $key]} {error "missing mapped Q.K station $key"}
}
puts "AJ_QK_TAIL_STATION_COUNTS $aj_qk_hits"
'''.splitlines())
st=stations.read_text()
assert st.count('close $is_fh')==1
for p,data in ((rtl,s),(stations,st.replace('close $is_fh','\n'.join(hooks)+'\nclose $is_fh'))):
 tmp=p.with_name(p.name+'.aj_tmp');tmp.write_text(data);tmp.replace(p)
 print(digest(p),p)
