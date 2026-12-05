import re
from pathlib import Path

src, wing, dest = map(Path, Path("paths").read_text().splitlines())
master = wing.name

def rewrite(path, fn):
    (dest/path).write_text(fn((src/path).read_text()))

def config(s):
    for line, view in [('ADDITIONAL_LIBS','_tt.lib'), ('BC_LIB_FILES','_ff.lib'),('TC_LIB_FILES','_tt.lib'), ('ADDITIONAL_LEFS','.lef')]:
        s, n = re.subn(rf'(?m)^(export {line} = .+)$', rf'\1 /work/macros/{master}{view}', s)
        assert n == 1
    return s.replace('/work/rtl/ot_v41_bf_col3_hw.sv',f'/work/rtl/{master}_bb.v')

rewrite('config.mk', config)
wrapper = (wing/'rtl'/f'{master}.sv').read_text().split('    ot_s81_bfwing__t1_bound')[0]
(dest/'rtl'/f'{master}_bb.v').write_text(wrapper.replace('module '+master,'(* blackbox *) module '+master)+'endmodule\n')
rewrite('rtl/dsfd_bf_col3_kit.sv', lambda s:s.replace('ot_v41_bf_col3_hw u_view (', master+' u_view (\n        .clk_t1(w_clk), .clk_c0(w_clk), .clk_c1(w_clk), .clk_c2(w_clk), .arst_n(w_rst_n_pin),'))
def place(s):
    lines=[l for l in s.splitlines() if not re.search(r'e13[we]\.u_view\.u_',l)]
    for side,x,ori in [('w','8.64','R0'),('e','656.64','MY')]:
        lines.insert(1,'place_macro -macro_name {u_bound.u_u_e13'+side+'.u_view} -location {'+x+' 950.4} -orientation '+ori+' -exact')
        lines.append('ot_macro_halo {u_bound.u_u_e13'+side+'.u_view} 2.16')
    return '\n'.join(lines)+'\n'
rewrite('macro_place.tcl',place)
def taps(s):
    for n,p in [('c',2),('ha',0),('hb',1)]:
        s=re.sub(r'(e13[ew]\.u_view)\.u_'+n+r' clk ',rf'\1 clk_c{p} ',s)
    return s
for f in ('core_latency.txt','core_taps.txt'):
    rewrite(f,taps)
def pdn(s):
    s=re.sub(r' \{\^u_bound\\\.u_u_e13[we]\\\.u_view\\\.u_(?:c|ha|hb)\$\}', '',s)
    return s+'define_pdn_grid -macro -name wing_pg -instances {{^u_bound\\.u_u_e13[ew]\\.u_view$}} -voltage_domains {CORE} -halo {0}\nadd_pdn_connect -grid wing_pg -layers {M6 M7}\n'
rewrite('pdn.tcl',pdn)
