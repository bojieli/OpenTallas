"""Recover the four exact flattened high-t1 Q.K cones for independent comparison."""
from pathlib import Path
import hashlib,re,sys
s=Path(sys.argv[1]).read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='8d90d46f7a525823df6a62f31439d1b270ad01f4cbdf57422ef8a7e05cf6a65d'
wire=re.compile(r'\bw_u_\w+')
assign=dict(re.findall(r'^    assign (\w+) = ([^;]+);',s,re.M))
decl=dict((n,size or '') for size,n in re.findall(r'^    wire (\[[0-9:]+\] )?(\w+);',s,re.M))
port=re.compile(r'u_u_rsv_u_att_u_a_u_eng_g_tr_(\d)_g_x_u_tr \(.*?\.qk_ib\(([^()]+)\)',re.S)
roots=[f'w_u_rsv_u_att_u_a_u_eng_driver_g_srx_g_st_7_g_n_0_g_r_{k}_Q' for k in 'dv']
seen=set()
def emit(n):
    if n in roots or n in seen: return
    seen.add(n)
    for inp in wire.findall(assign[n]): emit(inp)
    lines.append(f'wire {decl[n]}{n} = {assign[n]};')
lines=['module baseline(input wire [2147:0] stage7, output wire [2303:0] q);',
       f'wire [2145:0] {roots[0]} = stage7[2147:2];',f'wire [1:0] {roots[1]} = stage7[1:0];']
hits=port.findall(s)
assert [int(i) for i,_ in hits]==list(range(4))
for i,rhs in hits:
    for n in wire.findall(rhs):emit(n)
    lines.append(f'assign q[{int(i)*576} +: 576] = {rhs};')
Path(sys.argv[2]).write_text('\n'.join(lines+['endmodule','']))
print('recovered',len(seen),'intermediate combinational nets from four original transposers')
