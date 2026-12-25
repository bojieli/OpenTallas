import re,sys,collections,json
exec(open('parse.py').read().replace("sys.argv[1] if len(sys.argv)>1 else '.'","'.'"))
CL=['u_u_e13','u_u_e13w','u_u_e13e','u_u_s13']+['u_u_c13_%d'%i for i in range(7)]+['u_u_t8','u_u_t8_payload']
def is_relay(n):
    m=insts[n]['mod']; return m.startswith('dsfd_rly_') or m.startswith('ot_dp_') or m.startswith('ot_pl_seam')
def param(n,k,d):
    mm=re.search(r'\.%s\((\d+)\)'%k,insts[n]['par']); return int(mm[1]) if mm else d
def stage(n):
    m=insts[n]['mod']
    if m.startswith('dsfd_rly_') or m in('ot_dp_rrelay','ot_dp_st'):return 1
    if m=='ot_dp_dly': return param(n,'D',1)
    if m=='ot_dp_lk': return 0.5
    if m=='ot_pl_seam_r_plq': return max(param(n,'K',2),2)-1
    if m=='ot_pl_seam_w_pl': return 0
    if m=='ot_pl_seam_w_plr': return 1
    raise Exception(m)
# relay data in->out port map
def io(n):
    m=insts[n]['mod']
    return {'ot_dp_st':[('d','q'),('ea','eq')],'ot_pl_seam_r_plq':[('d','o')],'ot_pl_seam_w_pl':[('i','q')],'ot_pl_seam_w_plr':[('ir','q')]}.get(m,[('i','o')] if m.startswith('dsfd_rly_') else [('d','q')])
driver={}   # bit -> (inst,port,idx)  idx = lsb index
for n,i in insts.items():
    if is_relay(n): outs=[o for _,o in io(n)]
    else: outs=outports(n) or []
    for p in outs:
        if p not in bits[n]: continue
        L=bits[n][p]
        for k,b in enumerate(L):
            idx=len(L)-1-k
            if isinstance(b,str): driver[root(b)]=(n,p,idx)
for m in re.finditer(r'input\s+wire\s*(?:\[(\d+):0\])?\s*(\w+)',header):
    w=int(m[1])+1 if m[1] else 1
    for k in range(w): driver.setdefault(f"{m[2]}[{k}]",('TOP',m[2],k))
def lsb(n,p,idx):
    L=bits[n][p]; return L[len(L)-1-idx]
def relay_in(n,p,idx):
    for i_,o_ in io(n):
        if o_==p: return lsb(n,i_,idx),i_
def back(b):
    chain=[]
    while True:
        b=root(b)
        if isinstance(b,tuple): return chain,('LOGIC',b[0],0)
        d=driver.get(b)
        if d is None: return chain,('EXT_or_const',b,0)
        n,p,idx=d
        if n!='TOP' and is_relay(n):
            chain.append((n,p,idx)); b,_=relay_in(n,p,idx); continue
        return chain,d
# loads
load=collections.defaultdict(list)
for n,i in insts.items():
    if is_relay(n):
        for ip,op in io(n):
            if ip in bits[n]:
                L=bits[n][ip]
                for k,b in enumerate(L):
                    if isinstance(b,str): load[root(b)].append((n,ip,len(L)-1-k,op))
    else:
        outs=outports(n)
        for p,L in bits[n].items():
            if outs is not None and p in outs: continue
            for k,b in enumerate(L):
                for bb in ([b] if isinstance(b,str) else b[1:]):
                    if isinstance(bb,str): load[root(bb)].append((n,p,len(L)-1-k,None))
# top outputs
for a,v in alias.items():
    if a.startswith(('frame_int_o0','rst_o')): load[root(a)].append(('TOP',a,0,None))
