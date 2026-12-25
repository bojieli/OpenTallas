# eval_kv_window.py RESULT [0|N|all] : expected number of bad runs.  A bank may go at most twice its average refresh interval (32 slots of 144 edges).
GAP_MAX=2*32*144
import re,sys,collections
R=[]
for l in open(sys.argv[1]):
    d=dict(re.findall(r'(\w+)=(-?\w+)',l[l.find('REFRESH'):])) if 'RES ' in l else None; R.append((l.split()[:6],d,l))
bad=[]; el=[]; ln=[]; wr=0; fast=0
for a,d,l in R:
    if not d: bad.append((a,'no result')); continue
    n=int(d['launches'])*512; e=[]
    if 'FIRST' in l: e.append('FAULT '+l[l.find('FIRST'):][:170])
    if int(d['kv_reads'])!=n or int(d['returned'])!=n or d['wrong_data']!='0': e.append(f"reads {d['kv_reads']}/{d['returned']} of {n} wrong {d['wrong_data']}")
    if d['wrong_or_missing']!='0' or d['writes']!=d['offered']: e.append(f"writes {d['writes']} of {d['offered']} wrong {d['wrong_or_missing']}")
    if d['emb_reads']!=d['emb_returns']: e.append(f"emb {d['emb_reads']}/{d['emb_returns']}")
    if d['refreshes']!=d['due'] and abs(int(d['refreshes'])-int(d['due']))>1 or d['overdue_fault_edge']!='-1': e.append(f"refresh {d['refreshes']}/{d['due']}")
    if int(d['longest_gap'])>GAP_MAX: e.append(f"refresh gap {d['longest_gap']} above {GAP_MAX}")
    # bank timing by hbm_cmd_chk.sv.  Reads on consecutive 833 ps edges (COL-COL_any) need 9.6 Gb/s per pin: open condition, counted apart
    h=re.search(r'HBMSUM.*?bad by rule:((?:\s+[\w-]+=\d+)*)',l)
    if not h: e.append('no HBM command check')
    else:
        rules=dict(re.findall(r'([\w-]+)=(\d+)',h[1])); fast+=int(rules.pop('COL-COL_any',0))
        if rules: e.append(f"HBM command rules broken {rules}")
    wr+=int(d['writes'])
    if int(d['emb_returns']): el.append((int(d['emb_lat']),a)); ln.append(int(d['emb_lat_min']))
    if e: bad.append((a,'; '.join(e)))
g=[int(d['longest_gap']) for _,d,_ in R if d]
print('runs',len(R),'bad',len(bad),'| writes',wr,'| embedding latency',min(ln,default=None),'..',max(el,default=None),'| longest gap',max(g,default=None))
for b in bad[:8]: print('  ',b)
print('   reads closer than 1,024 ps (need 9.6 Gb/s per pin):',fast)
print('   bad by core/arrival',dict(collections.Counter((b[0][0],b[0][3]) for b in bad).most_common(12)))
want = sys.argv[2] if len(sys.argv) > 2 else "0"
ok = len(R) > 0 and (len(bad) == len(R) if want == "all" else len(bad) == int(want))
print("PASS" if ok else "FAIL", sys.argv[1]); sys.exit(0 if ok else 1)
