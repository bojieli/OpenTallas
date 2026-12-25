#!/usr/bin/env python3
"""ectl_ref.py CASE.txt.. : independent check of the scores ectl stored (sc_data at sc_valid).  KV-HG 12-25.
score(row n, head h) = sum over 128 dims of BF16(q[8h + b][w]) x E4M3(row byte 16b + w) / sqrt(128), computed here in double precision
from the dumped rows and q words only (E4M3 NaN byte = 0, as ot_qwen_nearhbm_prod; it raises the fault flag).
Right = within 1e-5 of the sum of absolute terms (the RTL adds in binary32)."""
import sys,struct,numpy as np
f32=lambda h:struct.unpack('>f',struct.pack('>I',h))[0]
def bf(h): u=h>>16; r=h&0xffff; u+= (r>0x8000) or (r==0x8000 and u&1); return f32((u&0xffff)<<16)
def e4m3(k):
    s=-1. if k&128 else 1.; e=(k>>3)&15; m=k&7
    return 0. if k&127==127 else s*(m/8*2.**-6 if e==0 else (1+m/8)*2.**(e-7))
E=np.array([e4m3(k) for k in range(256)])
def load(p):
    Q=np.zeros((32,16)); K=[]; S={'A':[],'B':[]}; end=''
    for l in open(p):
        t=l.split()
        if t[0]=='Q': Q[int(t[1]),int(t[2])]=bf(int(t[3],16))
        elif t[0]=='K': b=int(t[3],16); K.append([(b>>(8*i))&255 for i in range(128)])
        elif t[0] in 'AB': v=int(t[4],16) if not set(t[4])&set('xXzZ') else 0; S[t[0]].append([f32((v>>(32*h))&0xffffffff) for h in range(4)])
        elif t[0]=='END': end=l.strip()
    return Q,np.array(K),S,end
for p in sys.argv[1:]:
    Q,K,S,end=load(p); W=np.stack([Q[8*h:8*h+8].reshape(-1) for h in range(4)],1); c=128**-.5
    R=E[K]@W*c; T=np.abs(E[K])@np.abs(W)*c*1e-5
    for u,name in (('A','HXK 15'),('B','HXK 48')):
        s=np.array(S[u]).reshape(-1,4); n=min(len(s),len(R)); good=[int((np.abs(s[:n,h]-R[:n,h])<=T[:n,h]).sum()) for h in range(4)]
        frm=[]
        for h in range(4):
            c2=max((int((np.abs(s[L:n,h]-R[:n-L,h])<=T[:n-L,h]).sum()),-L) for L in range(0,60)); frm.append('row n' if c2[1]==0 and c2[0] else ('row n-%d (%d)'%(-c2[1],c2[0]) if c2[0]>9 else 'none'))
        e=np.abs(s[:n]-R[:n])/T[:n]*1e-5
        print('%-12s %s  right of %d: %s | head carries %s | worst error of right ones %.1e'%(p.split('/')[-1][:-4],name,n,good,frm,e[e<=1e-5].max() if (e<=1e-5).any() else 0))
    print('            ',end)
