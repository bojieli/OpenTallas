# parse the as-built region bound netlist (one instance per statement, plus assigns) into bit-level connectivity
import re,sys,json,collections
D=sys.argv[1] if len(sys.argv)>1 else '.'
src=open(D+'/kitrtl/col_h9_r2__t1__clce45cab5__pvfd79e8b6_bound.sv').read()
src_nc=re.sub(r'//[^\n]*','',src)
mod_start=src_nc.index('module ')
body=src_nc[src_nc.index(');',mod_start)+2:src_nc.rindex('endmodule')]
header=src_nc[mod_start:src_nc.index(');',mod_start)]
wires={}
def decl(kind,rng,name):
    wires[name]=(int(rng.split(':')[0])+1) if rng else 1
for m in re.finditer(r'(input|output)\s+wire\s*(?:\[([\d:]+)\])?\s*(\w+)',header): decl(m[1],m[2],m[3])
stmts=[]
cur='';depth=0
for ch in body:
    cur+=ch
    if ch=='(':depth+=1
    elif ch==')':depth-=1
    elif ch==';' and depth==0: stmts.append(cur[:-1].strip());cur=''
def split_top(s):
    parts=[];d=0;c=''
    for ch in s:
        if ch in '{([':d+=1
        if ch in '})]':d-=1
        if ch==',' and d==0: parts.append(c);c=''
        else:c+=ch
    parts.append(c);return parts
def split_op(e,op):
    parts=[];d=0;c=''
    for ch in e:
        if ch in '{([':d+=1
        if ch in '})]':d-=1
        if ch==op and d==0: parts.append(c);c=''
        else:c+=ch
    parts.append(c);return parts
def expand(e):
    e=e.strip()
    if e=='': return []
    for op in '|&^':
        pp=split_op(e,op)
        if len(pp)>1:
            ex=[expand(p) for p in pp]
            return [(op,)+t for t in zip(*ex)]
    if e[0]=='(' and e[-1]==')': return expand(e[1:-1])
    if e[0]=='~': return [('~',b) for b in expand(e[1:])]
    if e.startswith('{'):
        inner=e[1:-1].strip()
        m=re.match(r"^(\d+)\s*\{(.*)\}$",inner,re.S)
        if m: return expand('{'+m[2]+'}')*int(m[1])
        out=[]
        for p in split_top(inner): out+=expand(p)
        return out
    m=re.match(r"^(\d+)'([bhd])([0-9a-fA-F_xz]+)$",e)
    if m: return ["CONST"]*int(m[1])
    m=re.match(r'^(\w+)\s*\[\s*(\d+)\s*:\s*(\d+)\s*\]$',e)
    if m: return [f"{m[1]}[{i}]" for i in range(int(m[2]),int(m[3])-1,-1)]
    m=re.match(r'^(\w+)\s*\[\s*(\d+)\s*\]$',e)
    if m: return [f"{m[1]}[{m[2]}]"]
    m=re.match(r'^(\w+)$',e)
    if m:
        w=wires[e]
        return [f"{e}[{i}]" for i in range(w-1,-1,-1)]
    raise Exception('expr '+e[:80])
insts={};assigns=[]
for s in stmts:
    if not s: continue
    m=re.match(r'^wire\s*(\[([\d:]+)\])?\s*(\w+)(\s*=\s*(.*))?$',s,re.S)
    if m:
        decl('w',m[2],m[3])
        if m[5]: assigns.append((m[3],m[5]))
        continue
    m=re.match(r'^assign\s+(.+?)\s*=\s*(.+)$',s,re.S)
    if m: assigns.append((m[1],m[2]));continue
    m=re.match(r'^(?:\(\*.*?\*\)\s*)?(\w+)\s*(#\s*\(.*?\))?\s*(\w+)\s*\((.*)\)$',s,re.S)
    if not m: raise Exception('stmt '+s[:200])
    mod,par,name,pl=m[1],m[2] or '',m[3],m[4]
    ports={}
    for p in split_top(pl):
        p=p.strip()
        if not p: continue
        mm=re.match(r'^\.(\w+)\s*\((.*)\)$',p,re.S)
        ports[mm[1]]=mm[2].strip()
    insts[name]=dict(mod=mod,par=par,ports=ports,text=s)
bits={n:{p:expand(v) for p,v in i['ports'].items()} for n,i in insts.items()}
# alias (assign) : lhs bit -> rhs bit
alias={}
for l,r in assigns:
    lb=expand(l);rb=expand(r)
    if len(lb)!=len(rb): raise Exception('width %s %d %d'%(l,len(lb),len(rb)))
    for a,b in zip(lb,rb): alias[a]=b
def root(b):
    while not isinstance(b,tuple) and b in alias: b=alias[b]
    return b
def outports(n):
    i=insts[n];m=i['mod']
    if m.startswith('dsfd_rly_'):return ['o']
    if m in('ot_dp_dly','ot_dp_rrelay','ot_dp_lk'):return ['q']
    if m=='ot_dp_st':return ['q','eq']
    if m.startswith('ot_pl_seam'):return None
    return {'dsfd_bf_front_roots':['c0','c1','st'],'dsfd_bf_col':['qy','r'],'ot_s81_cfg7_seq_bfp':['a','ce0','ce1','ce2','ce3','ce4','ce5','ce6','cfg','go_e','st','f_prog'],
     'ot_rom_4096x72_m8':['rd_out'],'ot_s81_sstn_base566':['so','xa','xb'],'ot_s81_sstn_payload536':['o']}.get(m)
