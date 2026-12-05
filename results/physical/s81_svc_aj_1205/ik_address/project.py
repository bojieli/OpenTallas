"""Move IK_ROW header/payload address arithmetic across the existing header edge."""
from pathlib import Path
import re,hashlib,sys
p=Path(sys.argv[1]);repo=Path(__file__).resolve().parents[4]
s=p.read_text(); assert hashlib.sha256(s.encode()).hexdigest() in {
 '9d4d29769b7d5bf1e6aa4d161878e21d7c6a4183839aafea3eeaefa20c157808',
 '4c2b30ce803dcb4046aef946f2c23c6a213fe779f9dd324f0a33b30b7e6e4a95'}
src='w_u_rsv_u_att_src_a522b67e2f8d4c0856fd_Q'
hdr='w_u_rsv_u_att_u_a_117_Y[0]'
sigs=['5de492270c5a0b9a2b66','88a5b6edaddbdce60742','85fb9bfed46770a46a1c']
for i,name in enumerate(sigs):
    lhs='    assign w_u_rsv_u_att_u_a_src_'+name+'_Y = '
    s,n=re.subn(re.escape(lhs)+r'[^;]+;',lhs+f'aj_ik_addresses[{30*i} +: 30];',s)
    assert n==1
start=s.index('    assign w_u_rsv_u_att_u_a_src_'+sigs[0]+'_Y =')
s=s[:start]+f'''    wire [89:0] aj_ik_addresses;
    dsdv_svc_ik_addrs u_aj_ik_addrs(.clk(clk), .header({hdr}), .base({src}[29:0]),
        .page({src}[479:468]), .column({src}[466:463]), .addresses(aj_ik_addresses));
'''+s[start:]
source=(repo/'rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_att.sv').read_text()
a=source.index('module dsdv_svc_ik_addrs (');b=source.index('endmodule',a)+len('endmodule')
s+='\n'+source[a:b]+'\n'
new=p.with_name(p.name+'.aj_new');new.write_text(s);new.replace(p)
print(hashlib.sha256(s.encode()).hexdigest(),p)
