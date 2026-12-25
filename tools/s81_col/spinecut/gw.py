# bus-level wrapper for the spine (pure renaming): ports of ot_s81_spine_h9r2_bound grouped into buses; recomposed region uses the wrapper
import re,json,collections
from pathlib import Path
O=Path('spine_rtl'); TOP='ot_s81_spine_h9r2'
b=(O/(TOP+'_bound.sv')).read_text()
hdr_end=b.index(');'); ports=re.findall(r'(input|output) wire (?:\[(\d+):0\] )?(\w+)',b[:hdr_end])
G={r'frame_int_i\d+':'frame_in',r'rst_rl_\d+':'rst_rl_in',r'rst_n_t\d+':'rst_nt_in',r'w_u_lpl_\d+_w_q':'lane_w_in',r'w_u_lpl_\d+_r_o':'lane_r_in',
 r'w_u_y_rt_\d+a_\d+_o':'rt_a_in',r'w_u_y_rt_\d+b_sk_o':'rt_bsk_in',r'w_u_y_rt_\d+b_\d+_o':'rt_b_in',r'd\d+_\d+_Y_r\d+(_s\d)?':'rst_rank',r'w_u_y_es_p\d+_\d+_o':'es_in'}
O_={r'w_u_t\d+_xa':'xa_out',r'w_u_t\d+_xb':'xb_out',r'w_u_t\d+_payload_o':'payload_out',r'frame_int_o\d+':'frame_out',r'w_u_y_cc_\d+_\d+_o':'ccr_out',r'w_u_t\d+_cc':'cc_out',r'rst_o_\d+':'rst_out',r'd\d+_\d+_Y(_r\d+)?':'rst_to_tiles'}
buses=collections.OrderedDict()
SPECIAL={'i_clk':'clk','i_arst_n':'arst_n'}
for d,w,n in ports:
    if n in SPECIAL: continue
    w=int(w)+1 if w else 1; core=re.sub(r'^(i|o)_','',n); core=re.sub(r'_\d+_\d+$','',core) if d=='output' else core
    tab=G if d=='input' else O_
    name=next((v for k,v in tab.items() if re.fullmatch(k,core) or re.fullmatch(k,re.sub(r'_\d+_\d+$','',core))),'misc_in' if d=='input' else 'misc_out')
    buses.setdefault((d,name),[]).append((n,w))
# reset rank root outputs d7_6_Y_r1 / _r10 are PROVISIONAL (replicated in the tiles per BFTILE-X): kept in the proof variant, flagged
lines=['    input wire clk','    input wire arst_n'];assigns=['    wire [0:0] i_clk = clk;','    wire [0:0] i_arst_n = arst_n;'];insts=[];region=[];bmap={}
for (d,name),L in buses.items():
    W=sum(w for _,w in L); pn=('i_' if d=='input' else 'o_')+name
    lines.append('    %s wire [%d:0] %s'%(d,W-1,pn)); lo=0; ent=[]
    for n,w in L:
        if d=='input': assigns.append('    wire %s%s = %s[%d:%d];'%('[%d:0] '%(w-1) if w>1 else '',n,pn,lo+w-1,lo))
        else: assigns.append('    wire %s%s;'%('[%d:0] '%(w-1) if w>1 else '',n)); assigns.append('    assign %s[%d:%d] = %s;'%(pn,lo+w-1,lo,n))
        ent.append((n,lo,w)); lo+=w
    bmap['%s_%s'%(d,name)]=dict(port=pn,width=W,nets=ent)
(O/(TOP+'_buses.sv')).write_text('`timescale 1ns/1ps\n`default_nettype none\nmodule %s (\n%s\n);\n%s\n    %s_bound u_bound (\n%s\n    );\nendmodule\n`default_nettype wire\n'%(TOP,',\n'.join(lines),'\n'.join(assigns),TOP,',\n'.join(['        .%s(%s)'%(n,n) for L in buses.values() for n,_ in L]+['        .i_clk(i_clk)','        .i_arst_n(i_arst_n)'])))
json.dump(bmap,open(O/'bus_map.json','w'),indent=0)
# region: replace the per-net instance connections by bus concatenations
rc=(O/'col_h9_r2__t1__clce45cab5__pvfd79e8b6_bound_recomposed.sv').read_text()
i0=rc.index(TOP+' u_spine ('); inst=rc[i0:]
conn=dict(re.findall(r'\.(\w+)\(([^\n]*?)\),?\n',inst)); conn.update(dict(re.findall(r'\.(\w+)\(([^\n]*)\)\n\);',inst)))
new=[]
for k,e in bmap.items():
    parts=['%s'%conn[n] for n,lo,w in reversed(e['nets'])]
    new.append('        .%s({%s})'%(e['port'],', '.join(parts)))
new+=['        .clk(%s)'%conn['i_clk'],'        .arst_n(%s)'%conn['i_arst_n']]
rc2=rc[:i0]+TOP+' u_spine (\n'+',\n'.join(new)+'\n);\nendmodule\n'
(O/'col_h9_r2__t1__clce45cab5__pvfd79e8b6_bound_recomposed_buses.sv').write_text(rc2)
print({k:(v['width'],len(v['nets'])) for k,v in bmap.items()})
