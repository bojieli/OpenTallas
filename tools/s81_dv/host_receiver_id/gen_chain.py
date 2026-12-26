#!/usr/bin/env python3
"""Host scripts for tb_hbc_chain (three stage dies in a row): <gap clocks><512-bit payload> per frame, plus the expected end state."""
import importlib.util,sys
from pathlib import Path
s=importlib.util.spec_from_file_location('v',sys.argv[2]);g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
HOP=sys.argv[3:]==['hop']                       # distance, copy bit and word number in every frame (tb FORM 3)
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
def rec(st,bad=False,d0=20,hop=None,copy=0,past=False):
    h=(st+1 if hop is None else hop)<<290|copy<<298
    g.P['LOCAL_STAGE']=st;b=g.hbc_body(g.CTX)
    if past:b=b&~(((1<<96)-1)<<394)|1<<442        # RETURN dates 0 and 1: over before the record takes effect, no RETURN frame
    c=g.crc(b);pr=g.CTX['programme']
    return [g.hbc_header(0,0,512,c,pr,d0+4)|h,b^(1<<300 if bad else 0),g.hbc_header(1,1,0,c,pr,d0+10)|h]
def tag(st,n,hop,copy):return (st+1 if hop is None else hop)<<405|copy<<413|(n%16)<<414 if HOP else 0
def job(st,n,hop=None,copy=0,rank=0,num=None):
    g.P['LOCAL_STAGE']=st;pay=int.from_bytes(bytes((5+7*i+13*n+st)&255 for i in range(64)),'little')
    return [g.hbe_header(g.CTX,g.FIRST+4+16*n,g.crc(pay))|rank<<48|tag(st,n if num is None else num,hop,copy),pay]
def ks(st,**k):                       # start word (op 1), slot 2
    g.P['LOCAL_STAGE']=st;c=g.CTX;h=g.hbe_header(c,(1<<48)-1,0)&~(1023<<66)|1<<36|53<<66
    return [h|c['position']<<274|c['token']<<295|c['user']<<316|1<<326|2<<327|tag(st,0,k.get('hop'),k.get('copy',0))]
def jobs(k=3,dies=(0,1,2)):return [x for n in range(k) for st in dies for x in job(st,n)]
A=[x for st in range(3) for x in rec(st)]
# name: frames, late reset clock of die 2, expected (identity set per die, host words per die, error flag per die)
ok=([1]*3,[3]*3,[0]*3)
C={
 'normal':(A+['P']+jobs(),0,ok),
 'third_reset_last_resend':(A+['P','R']+rec(2)+['P']+jobs(),3000,ok),
 'third_reset_last_no_resend':(A+['P','R']+jobs(),3000,([1,1,0],[3,3,0],[0,0,1])),
 'load_header_lost_resend':(A[:3]+A[4:6]+['L']+rec(1)+rec(2)+['P']+jobs(),0,ok,2),
 'load_body_lost_resend':(A[:4]+A[5:6]+['L']+rec(1)+rec(2)+['P']+jobs(),0,ok,2),
 'commit_lost_resend':(A[:5]+['L']+rec(1)+rec(2)+['P']+jobs(),0,ok,2),
 'record_lost_no_resend':(A[:3]+['L']+jobs(),0,([1,0,0],[3,0,0],[0,1,0])),
 'record_damaged_resend':(A[:3]+rec(1,True)+['L']+rec(1)+rec(2)+['P']+jobs(),0,ok,2),
 'record_twice':(A[:3]+rec(0)+A[3:6]+rec(1)+A[6:]+rec(2)+['P']+jobs(),0,ok),
 'record_twice_after_jobs':(A+['P']+jobs(2)+['P']+rec(1)+['P']+[x for st in range(3) for x in job(st,2)],0,ok),
 'job_before_identity':(jobs(1,(0,)),0,([0]*3,[0]*3,[1,0,0])),
 'wrong_order':(rec(2)+['P']+rec(1)+['P']+rec(0)+['P']+rec(1)+['P']+rec(2)+['P']+jobs(),0,ok),
 'first_set_lost_no_resend':(A[3:],0,([0]*3,[0]*3,[1,0,0])),
 'first_set_lost_resend':(A[3:]+['P']+A+['P']+jobs(),0,ok),
 'distance_wrong':(rec(0)+rec(1,hop=1)+['P']+rec(1)+rec(2),0,([1]*3,[0]*3,[1,0,0]),2),
 'distance_zero':(rec(0,hop=0)+A[3:],0,([0]*3,[0]*3,[1,0,0])),
 'damaged_no_resend':(A[:3]+rec(1,True),0,([1,0,0],[0]*3,[0,1,0])),
 'header_only_then_full':(A+rec(2)[:1]+['L']+A+['P']+jobs(),0,ok,6),
 'second_copy_same_stage':(A+rec(1,hop=3),0,([1]*3,[0]*3,[0,1,0]),2),
 'gap_min_twice':(A+A+A+['P']+jobs(),0,ok),
 'header_lost_in_job':(A+['P']+jobs(1)+jobs(1,(1,))[1:]+['P'],0,([1]*3,[1]*3,[1,0,0]),2),
}
import random
for k in range(60):
    q=random.Random(k);f=[]
    for _ in range(q.randint(1,5)):
        x=[y for st in q.choice([(0,1,2),(0,),(1,),(2,),(1,2),(2,1),(0,2)]) for y in rec(st,q.random()<.15)]
        for y in x:
            if q.random()<.2:continue
            f+=[y]*(2 if q.random()<.1 else 1)
        if q.random()<.5:f+=[q.choice('PL')]
    C[f'rnd{k:02d}']=(f+['L']+A+['P']+jobs(),q.choice([0,0,900]),ok,9)
if HOP:
    z=lambda die,w=(0,0,0):([1]*3,list(w),[int(d==die) for d in range(3)])
    Q=[x for st in range(3) for x in rec(st,past=True)];B=rec(0,past=True)+rec(1,copy=1,past=True)+rec(2,past=True)
    # name: frames, number of start words expected; the last die feeds the first one (RING)
    N={
     'n_ks':(Q+['P']+ks(1)+ks(2),([1]*3,[0]*3,[0]*3),2),
     'n_ks_distance_large':(Q+['P']+ks(1,hop=3),z(1),0),'n_ks_distance_small':(Q+['P']+ks(1,hop=1),z(0),0),
     'n_ks_copy':(Q+['P']+ks(1,copy=1),z(1),0),
     'n_stage_unknown':(Q+['P']+job(7,0),z(1),0),'n_stage_unknown_240':(Q+['P']+job(240,0,hop=100),z(0),0),
     'n_rank':(Q+['P']+job(1,0,rank=2),z(1),0),
     'n_distance_small':(Q+['P']+job(1,0,hop=1),z(0),0),'n_distance_large':(Q+['P']+job(1,0,hop=3),z(1),0),
     'n_distance_zero':(Q+['P']+job(1,0,hop=0),z(0),0),
     'n_copy_b_word_at_a':(Q+['P']+job(1,0,copy=1),z(1),0),'n_copy_b_record_at_a':(Q+['P']+rec(1,copy=1),z(1),0),
     'n_copy_b_die':(B+['P']+job(1,0,copy=1)+job(2,0),([1]*3,[0,1,1],[0]*3),0),
     'n_copy_a_word_at_b':(B+['P']+job(1,0),z(1),0),'n_copy_a_record_at_b':(B+['P']+rec(1),z(1),0),
     'n_word_twice':(Q+['P']+job(1,0)+job(1,0)+job(1,1)+job(1,1)+job(2,0),([1]*3,[0,2,1],[0]*3),0),
     'n_word_missing':(Q+['P']+job(1,0)+job(1,2),z(1,(0,1,0)),0),'n_first_word_missing':(Q+['P']+job(1,1),z(1),0),
     'n_first_word_15':(Q+['P']+job(1,15),z(1),0),
     'n_twenty_words':(Q+['P']+[x for n in range(20) for x in job(1,n)],([1]*3,[0,20,0],[0]*3),0),
     'n_body_like_header':(Q+['P']+[job(1,0,copy=1)[0],job(2,0)[0]]+job(2,0),z(1,(0,0,1)),0),
     'n_numbers_after_resend':(Q+['P']+job(1,0)+['P']+rec(1,past=True)+['P']+job(1,1),([1]*3,[0,2,0],[0]*3),0),
    }
    for n,(f,exp,k) in N.items():C[n]=(f,0,exp,f'9 +RING=1 +KS={k}')
    # nobody takes the RETURN frames off the ring: each one ends at its own die, with a fault there
    C['n_return_circles']=(A,0,([1]*3,[0]*3,[1]*3),'9 +RING=1')
for n,(f,late,exp,*ret) in C.items():
    L=[];gap=4
    for x in f:
        if isinstance(x,str):gap={'P':600,'R':4000,'L':9000}[x];continue
        L.append(f'{gap:04x}{x:0128x}');gap=4
    L.append('f'*132);(out/f'{n}.memh').write_text('\n'.join(L)+'\n')
    (out/f'{n}.arg').write_text(f"+LATE={late} +ID={''.join(map(str,exp[0][::-1]))} +W0={exp[1][0]} +W1={exp[1][1]} +W2={exp[1][2]} +ERR={''.join(map(str,exp[2][::-1]))} +RET={ret[0] if ret else 3*(sum(exp[0])==3)}")
