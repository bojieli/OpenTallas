"""Controlled production-shape service inputs, using the actual numerical golden.
Not a released-model fixture or token pass. Used to calibrate real source dates.
With --ids: a layer with selected rows, at these row numbers (a json list); the values of the rows are controlled too.
"""
import argparse,hashlib,json,sys
from pathlib import Path
import numpy as np

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--ids',type=Path,help='json list of selected row ids, ascending');ap.add_argument('--layer',type=int,default=None);a=ap.parse_args()
 repo=Path(__file__).resolve().parents[3];sys.path.insert(0,str(repo/'tools'))
 import rtl_hdc_v41x_attn_campaign as C
 V=C.V;V.set_arith('chunk8');r=np.random.default_rng(53712316);f=a.out;f.mkdir(parents=True,exist_ok=False)
 rows=V.to_bf16(r.normal(0,.125,(128,512)).astype(np.float32));q=V.to_bf16(r.normal(0,.03125,(16,512)).astype(np.float32))
 codes,scales=zip(*[C.fp8_row_codes(x)for x in rows]);codes=np.asarray(codes,dtype=np.uint8);scales=np.asarray(scales,dtype=np.uint8)
 ids=np.asarray(json.loads(a.ids.read_text()) if a.ids else [],np.int64);fmt=np.zeros(128,np.int64);call,sall=codes.astype(np.int64),scales.astype(np.int64)
 if a.ids:
  if not 0<len(ids)<=512 or (np.diff(ids)<=0).any() or ids[0]<0 or ids[-1]>=1<<20:raise ValueError('--ids: 1 .. 512 ascending row ids up to the position')
  fc,fs=zip(*[C.fp4_row_codes(x)for x in V.to_bf16(r.normal(0,.125,(len(ids),512)).astype(np.float32))]);fc,fs=np.asarray(fc,np.int64),np.asarray(fs,np.int64)
  fmt,call,sall=np.concatenate([fmt,np.ones(len(ids),np.int64)]),np.vstack([call,fc]),np.vstack([sall,fs])
 job=C.Job(q,fmt,call,sall,np.zeros((16,len(fmt)),np.float32),'controlled service')
 kvm=job.kvm();scale=np.float32(512**-.5);sc=V.mul(V.dots(q,kvm),scale);m=np.max(sc,axis=1)
 e=V.exp(V.add(sc,V.neg(m)[:,None]));pv=V.dots(V.to_bf16(e),kvm.T)
 sinkw=np.zeros(16,np.float32);sink=V.exp(V.add(sinkw,V.neg(m)));den=V.add(V.reduce_rows(e),sink)
 norm=V.to_bf16(V.div(pv,den[:,None]));cfg=json.loads((repo/'compiler/models/deepseek-v4.1-flash/inference_config.json').read_text())
 pos=(1<<20)-1 if a.ids else 128;layer=a.layer if a.layer is not None else 20 if a.ids else 0
 if (cfg['compress_ratios'][layer]>0)!=bool(a.ids):raise ValueError(f'layer {layer}: selected rows and only selected rows need --ids')
 fr=V.rope_freqs(cfg['rope_head_dim'],cfg['original_seq_len']if a.ids else 0,cfg['compress_rope_theta']if a.ids else cfg['rope_theta'],cfg['rope_factor'],cfg['beta_fast'],cfg['beta_slow']);unrope=V.rope_tail(norm,V.rope_cs(fr,pos),inverse=True)
 files={};ops={}
 def write(name,data,table,key=None):
  data=np.asarray(data);p=f/name;p.parent.mkdir(parents=True,exist_ok=True);data.tofile(p)
  table[key or name]=dict(dtype=str(data.dtype),shape=list(data.shape),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 def rows_at(name,data):
  p=f/name;p.parent.mkdir(parents=True,exist_ok=True);n=int(ids[-1])+1
  with p.open('wb') as h:                                                     # only the selected rows are written, the others read as zero
   for g,x in zip(ids,data):h.seek(int(g)*data.shape[1]);h.write(x.tobytes())
  files[name]=dict(dtype='uint8',shape=[n,data.shape[1]],sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 if a.ids:
  rows_at(f'state/kv.ckv{layer}.codes.bin',(fc[:,::2]|fc[:,1::2]<<4).astype(np.uint8));rows_at(f'state/kv.ckv{layer}.scale.bin',fs.astype(np.uint8))
  write('ops/attn.idx.topk_final.bin',ids,ops,'attn.idx.topk_final');write('ops/attn.gather.bin',kvm[128:],ops,'attn.gather');write('ops/attn.rows_allgather.bin',kvm,ops,'attn.rows_allgather')
 write('state/kv.window.codes.bin',codes[:127],files);write('state/kv.window.scale.bin',scales[:127,::2],files)
 write('weights/attn_sink.bin',sinkw,files);files['weights/attn_sink.bin']['rows']=[0,16]
 for n,v in [('attn.own_row_write',rows[-1]),('attn.q_rope',q),('attn.window_load',kvm[:128]),('attn.scores',sc),('attn.exp',e),('attn.pv',pv),('attn.sink',sink),('attn.normalize',norm),('attn.normalize.unrope',unrope)]:write('ops/'+n+'.bin',v,ops,n)
 meta=dict(kind='indexer (controlled ids)'if a.ids else'sliding',rank=0,tp_split={'heads':[[0,16]]},position=pos,layer=f'L{layer}',layer_index=layer,attn_scale=float(scale),scope=__doc__,sources={n:hashlib.sha256((repo/n).read_bytes()).hexdigest()for n in ['tools/hdc_golden_v41.py','tools/hdc_golden.py','compiler/models/deepseek-v4.1-flash/inference_config.json']})
 for name,data in [('files',files),('ops',ops),('meta',meta)]:(f/(name+'.json')).write_text(json.dumps(data,indent=1)+'\n')
 print(f)
if __name__=='__main__':main()
