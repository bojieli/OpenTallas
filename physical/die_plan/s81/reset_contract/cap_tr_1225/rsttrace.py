"""rsttrace.py NETLIST.v INSTREGEX PINREGEX [CLKPINREGEX] : from the reset pin(s) of an instance back to the ports. Prints registers (own clock and asynchronous pins), non-buffer gates, and the clock source cells of each register."""
import re,sys
src=open(sys.argv[1]).read(); IR,PR=re.compile(sys.argv[2]),re.compile(sys.argv[3]); CR=re.compile(sys.argv[4]) if len(sys.argv)>4 else None
cl=lambda s:s.strip().lstrip('\\').strip()
ports=set(cl(x) for m in re.finditer(r'^\s*input\s+(?:\[[^\]]*\]\s*)?([^;]+);',src,re.M) for x in m[1].split(','))
asg={cl(a):cl(b) for a,b in re.findall(r'^\s*assign\s+(\S+(?: )?)\s*=\s*([^;]+);',src,re.M)}
inst={}; drv={}
OUT={'Y','Q','QN','H','L','CON','SN_','GCLK'}
for m in re.finditer(r'^ ?\s*(\w+)\s+(\\\S+ |\w+)\s*\((\s*\..*?)\);',src,re.S|re.M):
    if m[1]=='module': continue
    p={a:cl(b) for a,b in re.findall(r'\.(\w+)\s*\(\s*((?:\\\S+ |[^()\\])*?)\s*\)',m[3])}; n=cl(m[2]); inst[n]=(m[1],p)
    if '_ASAP7_' in m[1]:
        for a,b in p.items():
            if a in OUT: drv[b]=(n,a)
isport=lambda n:n in ports or re.sub(r'\[\d+\]$','',n) in ports
def back(net,buf=0):
    """through buffers and inverters to the first other thing"""
    inv=0; c=0
    while True:
        if net in asg and net not in drv: net=asg[net]; continue
        if net not in drv: return ('PORT' if isport(net) else 'UNKNOWN',net,inv,c)
        i,o=drv[net]; t,p=inst[i]
        if re.match(r'(BUF|HB|CKINV|INV|TBUF)',t): inv^=t.startswith(('INV','CKINV')); c+=1; net=p['A']; continue
        return (t,i,inv,c)
def clk(net):
    r=back(net); 
    if '_ASAP7_' in r[0]: return f'NOT BUFFERS ONLY: {r[0]} {r[1]}'
    return f'{r[0]} {r[1]} through {r[3]} buffers'
def trace(net,ind,seen,depth):
    k,n,inv,c=back(net)
    if '_ASAP7_' not in k: print(f'{ind}{k} {n} inverted {inv} buffers {c}  <- registers on the way: {depth}'); return
    t,p=inst[n]
    if 'CLK' in p:
        a={x:back(p[x])[:2] for x in('RESETN','SETN') if x in p}
        print(f'{ind}REG {n} {t} inverted {inv} buffers {c} async {a} clock: {clk(p["CLK"])}')
        if n in seen: print(ind+'  LOOP'); return
        trace(p['D'],ind+'  ',seen|{n},depth+1)
        for x in a:
            if a[x][0]!='UNKNOWN' and 'TIE' not in str(a[x][0]): print(f'{ind}  async {x}:'); trace(p[x],ind+'    ',seen|{n},0)
    elif 'TIE' in t: print(f'{ind}CONSTANT {t}')
    else:
        print(f'{ind}GATE {n} {t} inverted {inv}')
        if len(seen)>12: return
        for x in p:
            if x not in OUT: print(f'{ind} input {x}:'); trace(p[x],ind+'  ',seen,depth)
for n,(t,p) in inst.items():
    if '_ASAP7_' in t or not IR.search(t+' '+n): continue
    print('INSTANCE',t,n)
    for a in p:
        if PR.search(a): print(f' pin {a} net {p[a]}'); trace(p[a],'   ',frozenset(),0)
        if CR and CR.search(a): print(f' clock pin {a}: {clk(p[a])}')
