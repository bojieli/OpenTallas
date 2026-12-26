#!/usr/bin/env python3
"""Host scripts for tb_head_exit (head control block and four stage receivers).  gen_exit.py <folder> <gen_vectors.py>"""
import os,sys
from pathlib import Path
A=sys.argv[1:]
sys.argv=[sys.argv[0],A[0]+'/chain',A[1],'hop'];sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../host_receiver_id'))
from gen_chain import rec,job
S=[x for d in range(4) for x in rec(d)];Q=[x for d in range(4) for x in rec(d,past=True)]
# a stage whose host receiver is in fault sends no RETURN: its record is missing, that is what the host sees
C={ # frames, gap between them, expected
 'load':(S,12,'+GOT=4'),'load_close':(S,8,'+GOT=4'),'load_past_dates':(Q,12,''),
 'jobs':(S+job(0,0)+job(3,0)+job(3,1),12,'+GOT=4'),
 'job_unknown_stage':(S+job(7,0),12,'+GOT=4 +STRAY=1'),'job_distance_small':(S+job(3,0,hop=2),12,'+GOT=3 +SF=0010'),
 'job_unknown_body_like_return':(S+job(7,0)[:1]+[0x31454248|2<<32|3<<36|7<<40|131<<66],12,'+GOT=4 +STRAY=1'),
 'job_distance_large':(S+job(3,0,hop=9),12,'+GOT=3 +SF=1000'),
 'train2':(Q,12,'+TRAIN=2 +GOT=2'),'train5':(Q,12,'+TRAIN=5 +GOT=4 +LOST=1'),
 # one every two clocks is more than the host lane takes: the head has to drop records and say so, the lane must not lose a frame unseen
 'train8_every_2':(Q,12,'+TRAIN=8 +TG=2 +GOT=7 +LOST=1'),
}
# token results every 3 (all the lane can take) to 7 clocks, every phase against two RETURN frames: no STATUS frame may be written over
for g in range(3,8):
    for p in range(g):C[f'results_every_{g}_phase_{p}']=(Q,12,f'+TRAIN=2 +GOT=2 +RG={g} +RP={p}')
out=Path(A[0])
for n,(f,g,a) in C.items():
    (out/f'{n}.memh').write_text('\n'.join(f'{g:04x}{x:0128x}' for x in f)+'\n'+'f'*132+'\n');(out/f'{n}.arg').write_text(a)
