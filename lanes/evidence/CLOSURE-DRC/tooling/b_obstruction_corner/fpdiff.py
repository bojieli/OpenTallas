import sys,os
d=sys.argv[1]
def load(p):
    r={}
    for l in open(p):
        a=l.rstrip('\n').split('\t'); r[a[0].replace('\\','')]=tuple(a[1:])
    return r
try:
    b=load(d+'/wh/base.tsv'); a=load(d+'/wh/after.tsv')
except Exception as e:
    print('FP-DIFF unavailable',e); sys.exit(0)
rip=set()
for s in ('s1','s2'):
    p=f'{d}/{s}/nets.txt'
    if os.path.exists(p): rip|={l.strip().replace('\\','') for l in open(p) if l.strip()}
ch={n for n in set(a)|set(b) if a.get(n)!=b.get(n)}
out=ch-rip
print('FP-DIFF nets',len(b),'changed',len(ch),'ripped-listed',len(rip),'changed-outside-ripped',len(out),sorted(out)[:5])
