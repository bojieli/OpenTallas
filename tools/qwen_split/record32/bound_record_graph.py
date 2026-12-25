#!/usr/bin/env python3
"""Emit fixed-shape structural math with recursively bounded data fanout.

Input is a Yosys synth -noabc -nofsm -noshare flattened JSON. Each retained
cell has its own parameterized hierarchy identity; overloaded FFs capture the
same D at the same edge. Added copies' input loads participate in subsequent
passes. This is source construction, never mapped timing qualification.
"""
import argparse,copy,hashlib,json
from collections import defaultdict,Counter
from pathlib import Path

GATES={'$_AND_':'A & B','$_OR_':'A | B','$_XOR_':'A ^ B','$_XNOR_':'~(A ^ B)',
       '$_NOT_':'~A','$_MUX_':'S ? B : A','$_NAND_':'~(A & B)','$_NOR_':'~(A | B)',
       '$_ANDNOT_':'A & ~B','$_ORNOT_':'A | ~B',
       '$_AO21_':'(A & B) | X','$_OA21_':'(A | B) & X'}
FFS={'$_DFF_P_','$_DFF_PN0_','$_DFF_PP0_','$_DFF_PN1_','$_DFF_PP1_',
     '$_SDFF_PN0_','$_SDFF_PP0_','$_SDFF_PN1_','$_SDFF_PP1_'}

def balance_chains(cells,ports,nextbit,types=('$_OR_','$_AND_','$_XOR_')):
 """Re-associate single-consumer chains of one associative gate (OR/AND/XOR) into a balanced tree: same function, same
 cycles, depth ceil(log2 leaves) instead of leaves-1 (glue u_record: 8 serial OR2 behind an XOR layer, -130 ps TT).
 Only an interior node with exactly one user and no port use is absorbed.  -> (nextbit, trees rebuilt, gates re-wired)"""
 users=Counter();producer={}
 for n,c in cells.items():
  for q,bs in c['connections'].items():
   for b in bs:
    if c['port_directions'][q]=='output':producer[b]=n
    else:users[b]+=1
 for q in ports.values():
  if q['direction']=='output':users.update(q['bits'])
 def interior(b,typ):
  n=producer.get(b)
  return n if n is not None and users[b]==1 and cells[n]['type']==typ else None
 trees=0;rewired=0;done=set()
 for n,c in list(cells.items()):
  typ=c['type']
  if typ not in types or n in done or n not in cells:continue
  yb=c['connections']['Y'][0]
  # a root = a gate that is not itself the single-user interior input of a same-type gate
  if any(cells[u]['type']==typ and yb in cells[u]['connections']['A']+cells[u]['connections']['B'] for u in cells if u!=n) and users[yb]==1:continue
  leaves=[];absorbed=[];stack=[n]
  while stack:
   g=stack.pop();absorbed.append(g)
   for pin in ('B','A'):
    b=cells[g]['connections'][pin][0];sub=interior(b,typ)
    if sub is not None and sub not in absorbed:stack.append(sub)
    else:leaves.append(b)
  if len(leaves)<4:continue
  depth_old=0
  # chain depth of the old tree
  def dep(g):
   return 1+max([dep(interior(cells[g]['connections'][pin][0],typ)) if interior(cells[g]['connections'][pin][0],typ) is not None else 0 for pin in ('A','B')])
  depth_old=dep(n)
  import math
  if depth_old<=math.ceil(math.log2(len(leaves))):continue
  for g in absorbed:
   done.add(g)
   if g!=n:del cells[g]
  level=list(leaves);k=0
  while len(level)>2:
   nxt=[]
   for i in range(0,len(level)-1,2):
    nb=nextbit;nextbit+=1;k+=1
    cells[f'{n}__bal{k}']={'type':typ,'connections':{'A':[level[i]],'B':[level[i+1]],'Y':[nb]},'port_directions':{'A':'input','B':'input','Y':'output'}}
    nxt.append(nb)
   if len(level)%2:nxt.append(level[-1])
   level=nxt
  c['connections']['A']=[level[0]];c['connections']['B']=[level[1]]
  trees+=1;rewired+=len(absorbed)
 return nextbit,trees,rewired

def fit_shape(cells,ports,input_copies,reset_leaves,shape,top_ports,nextbit,input_cap=32,leaf_cap=24):
 """--port-shape (FABLE-FIX-S81-GLUE 11-19): keep the port shape a parent already binds.  shape = the committed interfaces.json
 of the netlist being replaced: input_copies [{index, source [port, i]}], reset_leaves [{index, source_group [port, i]}].
 The regenerated graph may need fewer copies of an input or fewer leaves of a reset group than the parent provides (never
 more: that is an error, the parent would have to change).  Every provided copy and leaf is used: direct sinks of the most
 loaded net of an input move to a still-unloaded copy, and the flops of a reset group are spread evenly over all of its
 leaves.  Copies of one input are the same value at the same edge and leaves of one group are the same reset, so the function
 is unchanged (prove_rewrite.py checks the emitted graph with these bindings).  -> (input_copies, reset_leaves, nextbit)"""
 def obit(src):
  port,i=src;return top_ports[port]['bits'][i]
 want=defaultdict(list)
 for c in sorted(shape['input_copies'],key=lambda c:c['index']):want[obit(c['source'])].append(c['index'])
 have=defaultdict(list);parent={c['copy_bit']:c['original_bit'] for c in input_copies}
 def root(b):                                        # a copy of a copy is a copy of the original input
  while b in parent:b=parent[b]
  return b
 for c in input_copies:have[root(c['original_bit'])].append(c['copy_bit'])
 for ob,bits in have.items():
  if len(bits)>len(want.get(ob,())):raise ValueError(f'input bit {ob} needs {len(bits)} copies, the parent provides {len(want.get(ob,()))}')
 def direct(bit):
  return [(n,p,i) for n,c in cells.items() for p,bs in c['connections'].items() if c['port_directions'][p]=='input' and p!='C' for i,b in enumerate(bs) if b==bit]
 newcopies=[None]*len(shape['input_copies'])
 for ob,idxs in want.items():
  nets=[ob]+have.get(ob,[])
  while len(nets)<1+len(idxs):nets.append(nextbit);nextbit+=1
  sinks={b:direct(b) for b in nets}
  while True:
   empty=[b for b in nets if not sinks[b]];big=max(nets,key=lambda b:len(sinks[b]))
   if not empty or len(sinks[big])<2:break
   moved=sinks[big][len(sinks[big])//2:];sinks[big]=sinks[big][:len(sinks[big])//2];sinks[empty[0]]=moved
   for n,p,i in moved:cells[n]['connections'][p][i]=empty[0]
  for idx,b in zip(idxs,nets[1:]):newcopies[idx]={'copy_bit':b,'original_bit':ob,'index':idx,'direct_sinks':len(sinks[b])}
 assert all(c is not None for c in newcopies)
 # terminal loads (through inverters) of every input net stay within the input cap
 users=defaultdict(list)
 for n,c in cells.items():
  for p,bs in c['connections'].items():
   if c['port_directions'][p]=='input' and p not in ('C','R'):
    for b in bs:users[b].append(n)
 def term(b,seen=()):
  return sum(term(cells[n]['connections']['Y'][0]) if cells[n]['type']=='$_NOT_' else 1 for n in users.get(b,()))
 for b in [c['copy_bit'] for c in newcopies]+[x for v in top_ports.values() if v['direction']=='input' for x in v['bits'] if isinstance(x,int)]:
  if term(b)>input_cap:raise ValueError(f'input net {b} has {term(b)} loads > {input_cap} after the shape fit')
 groups=defaultdict(list)
 for r in sorted(shape['reset_leaves'],key=lambda r:r['index']):groups[obit(r['source_group'])].append(r['index'])
 flops=defaultdict(list)
 for r in reset_leaves:flops[r['original_reset_bit']].extend(r['cells'])
 newleaves=[None]*len(shape['reset_leaves'])
 for rb,names in flops.items():
  idxs=groups.get(rb,[])
  if not idxs or -(-len(names)//len(idxs))>leaf_cap:raise ValueError(f'reset bit {rb}: {len(names)} flops do not fit {len(idxs)} leaves of {leaf_cap}')
  base,extra=divmod(len(names),len(idxs));at=0
  for k,idx in enumerate(idxs):
   size=base+(1 if k<extra else 0);chunk=names[at:at+size];at+=size
   nb=nextbit;nextbit+=1
   for n in chunk:cells[n]['connections']['R']=[nb]
   newleaves[idx]={'bit':nb,'index':idx,'original_reset_bit':rb,'cells':chunk}
 assert all(r is not None and r['cells'] for r in newleaves),'a provided reset leaf has no flop'
 return newcopies,newleaves,nextbit

def build(raw,top,new,drop=(),collapse=False,load_cap=32,transparent_inverters=False,retain_mux=False,shared_helpers=False,retain_bits=(),retain_all_comb=False,fuse_ao=False,retain_keep=False,balance=False,port_shape=None):
 if not 1 <= load_cap <= 32:raise ValueError("load_cap must be1..32")
 design=json.loads(raw);m=copy.deepcopy(design['modules'][top]);cells=m['cells'];ports=m['ports']
 # --retain-keep (QW-SLICE7 10-20): every (* keep *) net of the flattened source (e.g. the Kogge-Stone prefix levels of
 # ot_hdc_ksadd_k) stays a retained operator boundary, so ABC cannot re-ripple prefix carries (bounded red2 LA7: a
 # 9-deep AND chain in the round increment without it).
 if retain_keep:
  retain_bits=set(retain_bits)|{b for v in m['netnames'].values() if 'keep' in v.get('attributes',{}) for b in v['bits'] if isinstance(b,int)}
 nextbit=max(b for c in cells.values() for bs in c['connections'].values() for b in bs if isinstance(b,int))+1
 # Retained output-copy boundaries are real logic, not black-box stand-ins.
 # Expand every such source module into its actual generic FF cells.
 while True:
  nested=[(n,c) for n,c in cells.items() if c['type'] in design['modules']]
  if not nested:break
  for n,c in nested:
   sub=design['modules'][c['type']];mapping={}
   assert not int(sub.get('attributes',{}).get('blackbox','0'),2),c['type']
   for p,v in sub['ports'].items():
    assert len(v['bits'])==len(c['connections'][p])
    for b,d in zip(v['bits'],c['connections'][p]):mapping[b]=d
   for sc in sub['cells'].values():
    for bs in sc['connections'].values():
     for b in bs:
      if isinstance(b,int) and b not in mapping:mapping[b]=nextbit;nextbit+=1
   del cells[n]
   for sn,sc in sub['cells'].items():
    cc=copy.deepcopy(sc);cc['connections']={p:[mapping[b] if isinstance(b,int) else b for b in bs] for p,bs in sc['connections'].items()};cells[n+'/'+sn]=cc
 cells={n:c for n,c in cells.items() if c['type']!='$scopeinfo'}
 # Record-private enabled FF normalization preserves reset priority and enable polarity.
 for n,c in list(cells.items()):
  typ=c['type']
  if typ.startswith('$_DFFE_'):
   import re
   mt=re.fullmatch(r'\$_DFFE_(P[N|P][01])([PN])_',typ);assert mt,typ
   q=list(c['connections']['Q']);d=list(c['connections']['D']);e=list(c['connections']['E']);nb=nextbit;nextbit+=1
   cells[n+'__enable_mux']={'type':'$_MUX_','connections':{'A':q if mt[2]=='P' else d,'B':d if mt[2]=='P' else q,'S':e,'Y':[nb]},'port_directions':{'A':'input','B':'input','S':'input','Y':'output'}}
   c['type']='$_DFF_'+mt[1]+'_';c['connections']['D']=[nb];del c['connections']['E'];del c['port_directions']['E']
 reset_original={}
 resetbits=set(ports['rst_rn']['bits'])
 for n,c in cells.items():
  if c['type'] in FFS and 'R' in c['connections']:
   rb=c['connections']['R'][0];assert rb in resetbits,(n,rb);reset_original[n]=rb
 origins={n:n for n in cells};input_copies=[]

 assert all(c['type'] in GATES or c['type'] in FFS for c in cells.values()),sorted({c['type'] for c in cells.values() if c['type'] not in GATES and c['type'] not in FFS})
 for name in drop:
  assert name in ports and ports[name]['direction']=='output',name
  del ports[name]
 # Specialize actual output consumers before retaining any state. In data-only
 # lanes this removes the entire otherwise-unobserved valid pipeline.
 bybit={b:n for n,c in cells.items() for p,bs in c['connections'].items() if c['port_directions'][p]=='output' for b in bs if isinstance(b,int)}
 todo=[b for p in ports.values() if p['direction']=='output' for b in p['bits']];live=set();seen=set()
 while todo:
  b=todo.pop()
  if b in seen:continue
  seen.add(b)
  if b not in bybit:continue
  n=bybit[b]
  if n in live:continue
  live.add(n);todo.extend(b for p,bs in cells[n]['connections'].items() if cells[n]['port_directions'][p]=='input' for b in bs)
 removed=len(cells)-len(live);cells={n:c for n,c in cells.items() if n in live}
 unused_inputs=[n for n,p in ports.items() if p['direction']=='input' and not any(b in seen for b in p['bits'])]
 for n in unused_inputs:del ports[n]
 balanced=(0,0)
 if balance:
  nextbit,t_,r_=balance_chains(cells,ports,nextbit);balanced=(t_,r_)
 pre_fusion_cells=len(cells);ao_fusions=0
 if fuse_ao:
  # One-consumer boolean pairs become one retained complex operator. This
  # permits native AO21/OA21 mapping without exposing a wide shared cone.
  while True:
   producer={};users=Counter()
   for n,c in cells.items():
    for p,bs in c['connections'].items():
     for b in bs:
      if c['port_directions'][p]=='output':producer[b]=n
      else:users[b]+=1
   for p in ports.values():
    if p['direction']=='output':users.update(p['bits'])
   fused=False
   for n,c in list(cells.items()):
    if n not in cells:continue
    c=cells[n]
    if c['type'] not in ('$_OR_','$_AND_'):continue
    inner_type='$_AND_' if c['type']=='$_OR_' else '$_OR_'
    for pin,other in (('A','B'),('B','A')):
     bit=c['connections'][pin][0];sn=producer.get(bit)
     if users[bit]!=1 or sn is None or sn not in cells or cells[sn]['type']!=inner_type:continue
     sub=cells[sn]
     cells[n]={'type':'$_AO21_' if c['type']=='$_OR_' else '$_OA21_',
      'connections':{'A':sub['connections']['A'],'B':sub['connections']['B'],'X':c['connections'][other],'Y':c['connections']['Y']},
      'port_directions':{'A':'input','B':'input','X':'input','Y':'output'}}
     del cells[sn];ao_fusions+=1;fused=True;break
   if not fused:break
 delay_chains=[];ring_groups=[]
 if collapse:
  users=defaultdict(list)
  for n,c in cells.items():
   for p,bs in c['connections'].items():
    if c['port_directions'][p]=='input':
     for i,b in enumerate(bs):users[b].append((n,p,i))
  for n,p in ports.items():
   if p['direction']=='output':
    for b in p['bits']:users[b].append((None,'output',0))
  plain={n:c for n,c in cells.items() if c['type']=='$_DFF_P_'};following={};pred={}
  for n,c in plain.items():
   q=c['connections']['Q'][0];u=users[q]
   if len(u)==1 and u[0][1]=='D' and u[0][0] in plain:
    dst=u[0][0]
    if c['connections']['C']==plain[dst]['connections']['C']:following[n]=dst;pred[dst]=n
  groups=defaultdict(list)
  for n in plain:
   if n in pred:continue
   chain=[n]
   while chain[-1] in following:
    nxt=following[chain[-1]]
    if nxt in chain:raise ValueError('holding-delay feedback cycle')
    chain.append(nxt)
   if len(chain)<3:continue
   if len(chain)>12:raise ValueError('holding chain exceeds finite ring shape')
   first,last=plain[chain[0]],plain[chain[-1]]
   row=dict(cells=chain,d=first['connections']['D'][0],q=last['connections']['Q'][0],clock=first['connections']['C'][0],depth=len(chain))
   delay_chains.append(row);groups[(row['depth'],row['clock'],len(users[row['q']])>load_cap)].append(row)
  if delay_chains:
   if 'rst_n' not in ports:ports['rst_n']={'direction':'input','bits':[nextbit]};nextbit+=1
   rst=ports['rst_n']['bits'][0]
   for (depth,clock,high),rows in groups.items():
    size=1 if high else load_cap
    for start in range(0,len(rows),size):
     part=rows[start:start+size];name=f'$holding_ring_{len(ring_groups)}'
     for row in part:
      for n in row['cells']:del cells[n]
     cells[name]={'type':'$_QFD_RING_','width':len(part),'depth':depth,'connections':{'C':[clock],'R':[rst],'D':[r['d'] for r in part],'Q':[r['q'] for r in part]},'port_directions':{'C':'input','R':'input','D':'input','Q':'output'}}
     ring_groups.append({'W':len(part),'D':depth,'removed_flops':sum(len(r['cells']) for r in part)})
 original=len(cells);original_types=dict(Counter(c['type'] for c in cells.values()));added=defaultdict(int)
 for iteration in range(100):
  sinks=defaultdict(list);drivers={}
  for n,c in cells.items():
   for p,bs in c['connections'].items():
    for i,b in enumerate(bs):
     if not isinstance(b,int):continue
     if c['port_directions'][p]=='output':
      assert b not in drivers,(b,n,drivers.get(b));drivers[b]=(n,p,i)
     elif p!='C' and not (p=='R' and n in reset_original):sinks[b].append((4 if c['type']=='$_QFD_RING_' and p=='D' and c['depth']%3==0 else 1,'cell',n,p,i))
  for n,p in ports.items():
   if p['direction']=='output':
    for i,b in enumerate(p['bits']):
     if isinstance(b,int):sinks[b].append((16 if n=='valid_rep' else 5 if n=='valid_out' else 1,'port',n,None,i))
  if transparent_inverters:
   # Native census collapses INV trees.  Match that topology before making
   # copies, rather than hiding a many-load cone behind one generic NOT pin.
   terminal_sinks={}
   for b in sinks:
    if b in drivers and cells[drivers[b][0]]['type']=='$_NOT_':continue
    work=[(b,0)];seen=set();ends=[]
    while work:
     bit,inv=work.pop()
     if (bit,inv) in seen:continue
     seen.add((bit,inv))
     for sink in sinks.get(bit,()):
      _,kind,sn,sp,si=sink
      if kind=='cell' and cells[sn]['type']=='$_NOT_' and sp=='A':
       work.append((cells[sn]['connections']['Y'][0],inv^1))
      else:ends.append((*sink,inv))
    terminal_sinks[b]=ends
  else:terminal_sinks={b:[(*sink,0) for sink in x] for b,x in sinks.items()}
  overloaded=[(b,x) for b,x in terminal_sinks.items() if sum(v[0] for v in x)>load_cap]
  if not overloaded:break
  # Reverse cell order helps process a downstream copy before its parents.
  for b,x in reversed(overloaded):
   isinput=b not in drivers
   if isinput:
    n='input_'+str(b);p='Y';i=0;c=None
   else:
    n,p,i=drivers[b];c=cells[n]
   assert isinput or c['type']=='$_QFD_RING_' or sum(len(bs) for pn,bs in c['connections'].items() if c['port_directions'][pn]=='output')==1
   chunks=[];part=[];cost=0
   for sink in x:
    if part and cost+sink[0]>load_cap:chunks.append(part);part=[];cost=0
    part.append(sink);cost+=sink[0]
   chunks.append(part)
   for j,chunk in enumerate(chunks[1:],1):
    cn=f'{n}__bounded_{iteration}_{j}';assert cn not in cells
    if isinput:
     ports.setdefault('source_copies',{'direction':'input','bits':[]})['bits'].append(nextbit)
     input_copies.append({'copy_bit':nextbit,'original_bit':b,'index':len(input_copies)})
    else:
     cc=copy.deepcopy(c)
     if c['type']=='$_QFD_RING_':cc['width']=1;cc['connections']['D']=[c['connections']['D'][i]];cc['connections']['Q']=[nextbit]
     else:cc['connections'][p][i]=nextbit
     cells[cn]=cc;added[c['type']]+=1;origins[cn]=origins[n]
     if n in reset_original:reset_original[cn]=reset_original[n]
    positive=nextbit;nextbit+=1;negative=None
    for _,kind,sn,sp,si,inv in chunk:
     if inv and negative is None:
      negative=nextbit;nextbit+=1
      ni=cn+'__polarity'
      cells[ni]={'type':'$_NOT_','connections':{'A':[positive],'Y':[negative]},'port_directions':{'A':'input','Y':'output'}}
      added['$_NOT_']+=1;origins[ni]=None
     bit=negative if inv else positive
     if kind=='cell':cells[sn]['connections'][sp][si]=bit
     else:ports[sn]['bits'][si]=bit
 else:raise ValueError('fanout replication did not converge')

 # External reset leaves own at most24 functional FF reset terminals. No local release edge added.
 reset_leaves=[];group={}
 for n,rb in reset_original.items():
  if n in cells:group.setdefault(rb,[]).append(n)
 for rb,names in group.items():
  for start in range(0,len(names),24):
   nb=nextbit;nextbit+=1;chunk=names[start:start+24]
   for n in chunk:cells[n]['connections']['R']=[nb]
   reset_leaves.append({'bit':nb,'index':len(reset_leaves),'original_reset_bit':rb,'cells':chunk})
 assert len(reset_leaves)<=128,len(reset_leaves)
 if port_shape is not None:
  input_copies,reset_leaves,nextbit=fit_shape(cells,ports,input_copies,reset_leaves,port_shape,design['modules'][top]['ports'],nextbit)
  ports['source_copies']={'direction':'input','bits':[c['copy_bit'] for c in input_copies]}
 del ports['rst_rn'];ports['rst_leaf']={'direction':'input','bits':[r['bit'] for r in reset_leaves]}
 extras={'origins':origins,'input_copies':input_copies,'reset_leaves':reset_leaves,'graph':{'ports':ports,'cells':cells},'original_ports':design['modules'][top]['ports']}
 def bit(b):
  if isinstance(b,int):return f'n_{b}'
  assert b in ('0','1','x','z');return "1'b"+b
 def bus(bs):return bit(bs[0]) if len(bs)==1 else '{'+','.join(bit(b) for b in reversed(bs))+'}'
 lines=['// Generated fixed production-shape math. No extra arithmetic edges.',f'module {new}('+','.join(ports)+');']
 for n,p in ports.items():lines.append(f"{p['direction']} wire [{len(p['bits'])-1}:0] {n};")
 lines.extend('wire '+', '.join(f'n_{i}' for i in range(k,min(k+64,nextbit)))+';' for k in range(0,nextbit,64))
 for n,p in ports.items():lines.append(f'assign '+(bus(p['bits'])+' = '+n if p['direction']=='input' else n+' = '+bus(p['bits']))+';')
 used=set()
 for idx,(n,c) in enumerate(cells.items()):
  typ=c['type']
  if typ=='$_QFD_RING_':
   x=c['connections'];lines.append(f"qfd_dv_ring_delay #(.W({c['width']}),.D({c['depth']})) u_{idx}(.clk({bus(x['C'])}),.rst_n({bus(x['R'])}),.d({bus(x['D'])}),.q({bus(x['Q'])}));");continue
  retain_driver=any(b in retain_bits for p,bs in c['connections'].items() if c['port_directions'][p]=='output' for b in bs)
  if typ in GATES and '__bounded_' not in n and not (retain_mux and typ=='$_MUX_') and not retain_driver and not retain_all_comb:
   expr=GATES[typ]
   for p in ('A','B','S','X'):
    if p in c['connections']:expr=expr.replace(p,'('+bus(c['connections'][p])+')')
   lines.append('assign '+bus(c['connections']['Y'])+' = '+expr+';');continue
  used.add(typ);mod='qfd_record32_'+typ.strip('$_').lower()
  con=','.join('.'+p+'('+bus(bs)+')' for p,bs in c['connections'].items())
  attr='keep=1, keep_hierarchy="yes"' if shared_helpers else 'keep_hierarchy="yes"'
  lines.append(f'(* {attr} *) {mod} #(.ID({0 if shared_helpers else idx})) u_{idx}({con});')
 lines.append('endmodule')
 helpers=[]
 for typ in sorted(used):
  con=next(c for c in cells.values() if c['type']==typ)
  mod='qfd_record32_'+typ.strip('$_').lower()
  h=[f'(* keep_hierarchy="yes" *) module {mod} #(parameter integer ID=0)('+','.join(con['connections'])+');']
  for p in con['connections']:h.append(('output reg' if typ in FFS and p=='Q' else 'output wire' if con['port_directions'][p]=='output' else 'input wire')+' '+p+';')
  if typ in GATES:h.append('assign Y='+GATES[typ]+';')
  elif typ=='$_DFF_P_':h.append('always @(posedge C) Q<=D;')
  else:
   polarity,val=typ[-3:-1];edge='negedge' if polarity=='N' else 'posedge';test='!R' if polarity=='N' else 'R'
   event='posedge C' if typ.startswith('$_SDFF') else f'posedge C or {edge} R'
   h.append(f"always @({event}) if({test}) Q<=1'b{val};else Q<=D;")
  h.append('endmodule');helpers.append('\n'.join(h))
 return '\n'.join(lines)+'\n',helpers,dict(**extras,source_synth_cells_before_fusion=pre_fusion_cells,fused_ao_pairs=ao_fusions,balanced_trees=balanced[0],balanced_gates=balanced[1],original_cells=original,original_by_type=original_types,final_by_type=dict(Counter(c['type'] for c in cells.values())),unconsumed_cells_removed=removed,dropped_outputs=list(drop),unused_inputs_removed=unused_inputs,holding_chain_count=len(delay_chains),holding_ring_groups=ring_groups,actual_final_rings=[{'W':c['width'],'D':c['depth']} for c in cells.values() if c['type']=='$_QFD_RING_'],ring_input_load_contract='D%3==0 writer4slots=>4loads/bit; otherwise one prefix D; R drives one local reset branch',retention='FF cells and added combinational cone copies retain hierarchy; ordinary logic stays available for native technology mapping',transparent_inverters=transparent_inverters,retain_mux=retain_mux,shared_helpers=shared_helpers,final_cells=len(cells),added_by_type=dict(added),passes=iteration,input_sha256=hashlib.sha256(raw).hexdigest(),max_data_reset_loads=32,internal_load_cap=load_cap,input_load_cap=32,clock_only_excluded=True,output_boundary_assumptions={'valid_rep_each':16,'valid_out':5,'data_error_each':1},qualification='STRUCTURAL_CONSTRUCTION_ONLY; exact equivalence and mapped clocks/timing/area required')

def main():
 p=argparse.ArgumentParser();p.add_argument('json');p.add_argument('--top',required=True);p.add_argument('--name',required=True);p.add_argument('--out',required=True);p.add_argument('--helpers',required=True);p.add_argument('--record',required=True);p.add_argument('--drop-output',action='append',default=[]);p.add_argument('--collapse-delays',action='store_true');p.add_argument('--load-cap',type=int,default=32);p.add_argument('--transparent-inverters',action='store_true');p.add_argument('--retain-mux',action='store_true');p.add_argument('--shared-helpers',action='store_true');p.add_argument('--retain-bit',type=int,action='append',default=[]);p.add_argument('--retain-all-comb',action='store_true');p.add_argument('--fuse-ao',action='store_true');p.add_argument('--balance-chains',action='store_true');p.add_argument('--retain-keep',action='store_true');p.add_argument('--port-shape',help='interfaces.json of the netlist being replaced: keep its source_copies / rst_leaf port shape');a=p.parse_args()
 s,h,r=build(Path(a.json).read_bytes(),a.top,a.name,a.drop_output,a.collapse_delays,a.load_cap,a.transparent_inverters,a.retain_mux,a.shared_helpers,a.retain_bit,a.retain_all_comb,a.fuse_ao,a.retain_keep,a.balance_chains,json.loads(Path(a.port_shape).read_text()) if a.port_shape else None);r['retained_driver_bits']=a.retain_bit;r['retained_all_combinational_operators']=a.retain_all_comb;r['retained_keep_nets']=a.retain_keep;Path(a.out).write_text(s);Path(a.helpers).write_text('\n'.join(h)+'\n');Path(a.record).write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
if __name__=='__main__':main()
