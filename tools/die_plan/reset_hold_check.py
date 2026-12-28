"""RESET-HOLD (QC-RSTCNT 11-24, COORD): needed reset hold of a bound die vs the hold it gets, per wavefront core reset pin.

A reset-less line (stations, delay lines, landings, plain 1-flop d/q modules) carries garbage from a core output until that
core has been held in reset long enough; a consumer core released before the garbage has flushed latches it.  For every
wavefront-reset core input pin: arrival = longest reset-less transport (cycles) from any core output (released at its
partition's published release R[src]) to the pin; needed hold = arrival - R[cons] (the ported RESET-HOLD-SWEEP flush4
--gen measurement, epyc11 RESET-HOLD-SWEEP/flush4.py 11-24 01:51: hard cores black-boxed, 1-flop ck/d/q modules and
native muxes counted, rs reset pins resetting).

A bus on a pin named rs_n / rs_s is data, not a reset, and a module without a reset pin passes old data on (12-26: QC result
lanes were left out, need 78 instead of 139).

The hold a die GETS = reset.source root counter (reset_tree.lock_stages: PLL lock or the tied reset.source.hold counter,
host-independent) + the host boot contract (rst_n low with clocks running, --host-contract).  Release offsets shift by
the counter uniformly, so the NEED does not change with the counter; it is compared with the provided hold.

  reset_hold_check.py BINDDIR --top TOP.sv [--plan PLAN] [--host-contract N] [--gap-lanes GAPS.json] [--pass-clocks MODULE=N ..] [--enforce] [--json OUT]
BINDDIR holds rtl/ and bind_reset.json (a bind --out dir).  Verdict PASS / SHORT / NOT CHECKED (a clocked module without a
reset pin was not declared, or a gap lane was not placed); exit 1 on anything but PASS only with --enforce
(report-only by default; COORD: failing from S81 c9)."""
import argparse
import collections
import json
import os
import re
import sys
from pathlib import Path



def measure(RTL, TOPF, RESET, H=0, GEN=True, RING=4, A_SPINE=25, SPINE_RE="", START_RE="", log=print, pass_clocks=None, unknown=None, gaps=None, gap_info=None):
    """-> rows [{arr, inst, type, pin, cls, rel, need_hold, why}] (flush4 --gen semantics; need_hold at hold H)."""

    CTRL = ('ot_dp_rrelay','ot_dp_rgate','ot_dp_rsync','ot_dp_rtail','ot_dp_landing_','ot_dp_lockq','ot_dp_reset','ot_dp_rst')
    INST = re.compile(r"(?m)^[ \t]*(?:\(\*.*?\*\)\s*)?([A-Za-z_]\w*)\s+(#\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\)\s*)?([A-Za-z_][\w$]*)\s*\(\s*\.")
    pass_clocks={} if pass_clocks is None else pass_clocks; unknown={} if unknown is None else unknown; gap_info={} if gap_info is None else gap_info
    WIDE = {}   # module -> names declared wider than one bit
    KW = {'module','input','output','inout','wire','reg','assign','always','if','else','begin','end','case','for','generate','genvar','initial','function','task','localparam','parameter','return'}
    IDB = re.compile(r"\b([A-Za-z_][\w$]*)\b(?:\s*\[\s*(\d+)\s*\])?")
    # delay lines whose depth is a strap: cell -> (cycles at strap 0, largest strap value).  Depth = the constant on the pin, or the
    # largest value the die top ties to that partition input over the instances of the type; a value that cannot be read counts as the largest.
    STRAP_LINES={'ot_dp_dly_ram_cnt':(4,126),'ot_dp_dly_cnt':(0,15)}; TIES={}
    def const(x):
        m=re.fullmatch(r"\s*(?:\d+)?'([bdh])([0-9a-fA-F_]+)\s*",x)
        return int(m.group(2).replace('_',''),{'b':2,'d':10,'h':16}[m.group(1)]) if m else None
    def strapped(mod,mt,x,top):
        v=const(x)
        if v is None:
            m=re.fullmatch(r"\s*(\w+)\s*(?:\[[^\]]*\])?\s*",x); t=TIES.get((mod,m.group(1))) if m else None
            v=max(t) if t and None not in t else top
        return STRAP_LINES[mt][0]+v
    def strip(t):
        t = re.sub(r"/\*.*?\*/", " ", t, flags=re.S)
        return re.sub(r"//[^\n]*", "", t)
    def close(t,i):
        d=0
        while True:
            c=t[i]
            if c=='(':d+=1
            elif c==')':
                d-=1
                if d==0:return i
            i+=1
    def conns(s):
        out={};i=0
        for m in re.finditer(r"\.([A-Za-z_]\w*)\s*\(", s):
            if m.start()<i: continue
            e=close(s,m.end()-1); out[m.group(1)]=s[m.end():e]; i=e
        return out
    def ids(e):
        e=re.sub(r"\d+'[bhd][0-9a-fA-FxzXZ_]+","",e)
        return {(m.group(1), m.group(2) if m.group(2) is not None else None) for m in IDB.finditer(e)}
    def parse(f):
        t=strip(open(f).read())
        m=re.search(r"\bmodule\s+(\w+)",t); mod=m.group(1)
        hend=t.index(');',m.end()); hdr=t[m.end():hend]
        inp=re.findall(r"\binput\s+wire\s*(?:\[[^\]]*\]\s*)?(\w+)",hdr); outp=re.findall(r"\boutput\s+(?:wire|reg)?\s*(?:\[[^\]]*\]\s*)?(\w+)",hdr)
        body=t[hend:]
        WIDE[mod]={n for d,a,b,ns in re.findall(r"\b(input|output|inout|wire|reg|logic)\b(?:\s+(?:wire|reg|logic))?\s*\[\s*(\w+)\s*:\s*(\w+)\s*\]\s*(\w+(?:\s*,\s*\w+(?=\s*[,;)]))*)",t)
                   if a!=b for n in re.findall(r"\w+",ns)}
        E=[]; cores=[]; kinds=collections.Counter()
        pos=0
        for m in INST.finditer(body):
            mt,par,nm=m.group(1),m.group(2) or '',m.group(3)
            if mt in KW or m.start()<pos: continue
            lp=body.index('(',m.end(3)-0 if body[m.end(3):].lstrip().startswith('(') else m.end(3))
            e=close(body,lp); pos=e; cs=conns(body[lp+1:e]); kinds[mt]+=1
            if mt.startswith(CTRL): continue
            def P(k,d=1):
                x=re.search(r"\.%s\(\s*(\d+)"%k,par); return int(x.group(1)) if x else d
            if mt in STRAP_LINES: w=strapped(mod,mt,cs.get('strap_cnt',''),P('DMAX',STRAP_LINES[mt][1]))
            elif mt.startswith('ot_dp_dly'): w=P('D')
            elif mt=='ot_dp_st': w=1
            elif mt.startswith('ot_dp_clk_landing') or mt.startswith('ot_dp_landing'): w=RING
            elif mt.startswith('ot_dp_lk'): w=0
            elif mt.startswith('ot_dp_'): w=1
            elif GEN and mt.startswith('ot_bind_native_'): w=0
            elif GEN and set(k.lower() for k in cs) <= {'ck','clk','d','q'} and {'d','q'} <= set(k.lower() for k in cs): w=1
            else: w=None
            if w is None: cores.append((mt,nm,cs)); continue
            dst=set();src=set()
            for k,x in cs.items():
                k=k.lower() if GEN else k
                if k in('q','eq','y','qx','o'): dst|=ids(x)
                elif k in('clk','rst_n','fclk','t_rst_n','a_clk','strap_k','rst_xn','en') or 'rst' in k or 'start' in k or 'strap' in k: pass
                elif k in('d','ea','a','b','i') or (GEN and k=='s'): src|=ids(x)
            # ot_dp_st: d->q and ea->eq are separate; merged = conservative only by names
            for s in src:
                for d in dst: E.append((s,d,w,nm if mt.startswith('ot_dp_dly_ram') else None))
        for m in re.finditer(r"\bassign\s+([^=;]+)=([^;]+);",body):
            for s in ids(m.group(2)):
                for d in ids(m.group(1)): E.append((s,d,0,None))
        for m in re.finditer(r"\bwire\b[^;=\n]*?(\w+)\s*=\s*([^;]+);",body):
            for s in ids(m.group(2)): E.append((s,(m.group(1),None),0,None))
        return mod,inp,outp,E,cores,kinds
    RSK=('rs','rsi','rse','rs_n','rs_s')
    def isrs(mod,k,x):
        """pin k of a core is a reset by its short name (rs, rs_n ..).  A bus on such a pin is data (QC result lanes rs_n / rs_s,
        1,028 bits: north / south), unless every net on it is itself a reset."""
        if not (GEN and k in RSK): return False
        names={i[0] for i in ids(x)}
        if names and all('rst' in n.lower() or n.startswith('rr_') for n in names): return True
        return not ('{' in x or any(b is None and n in WIDE.get(mod,()) for n,b in ids(x)))
    # A module without any reset pin passes old data on.  Clocks through it: 0 without a clock pin, else as declared (--pass-clocks);
    # not declared = counted as 0, listed in unknown, and the check gives no PASS.
    def through(mt,cs):
        if not any(k.lower().startswith(('clk','ck')) for k in cs): return 0
        if mt in pass_clocks: return pass_clocks[mt]
        return 0
    T={};
    _tt_raw=open(os.path.join(RTL,TOPF)).read(); _tt=strip(_tt_raw)
    _used={m.group(1) for m in INST.finditer(_tt[_tt.index(');'):])}
    _mf={}
    for f in sorted(os.listdir(RTL)):
        if f.endswith('.sv') and f!=TOPF:
            try:
                _m=re.search(r"\bmodule\s+(\w+)",strip(open(os.path.join(RTL,f)).read()))
                if _m: _mf.setdefault(_m.group(1),f)
            except Exception: pass
    _b=_tt[_tt.index(');'):]
    for m in INST.finditer(_b):
        if m.group(1) in _mf:
            lp=_b.index('(',m.end(3))
            for k,x in conns(_b[lp+1:close(_b,lp)]).items():
                if 'strap' in k: TIES.setdefault((m.group(1),k),[]).append(const(x))
    log('PARTITION MODULES in top',len(_used & set(_mf)))
    for f in sorted(set(_mf[m] for m in _used if m in _mf)):
        if True: 
            try: r=parse(os.path.join(RTL,f)); T[r[0]]=r
            except Exception as ex: log('PARSE_FAIL',f,repr(ex))
    # per type: longest from each input bus / from cores to each output bus and each core input
    def rclass(cs,mod):
        nets=[x for k,x in cs.items() if ('rst' in k.lower() or isrs(mod,k,x)) and k not in('t_rst_n','first','first_i','frst')]
        if not nets: return 'noreset'
        n=' '.join(nets)
        if SPINE_RE and re.search(SPINE_RE,n): return 'spine'
        if START_RE and re.search(START_RE,n): return 'start'
        return 'wave'
    def dfs_type(r):
        mod,inp,outp,E,cores,kinds=r
        adj=collections.defaultdict(list); bits=collections.defaultdict(set)
        nodes=set(); E=list(E); fresh={}
        for mt,nm,cs in cores:
            if rclass(cs,mod)=='noreset' and any(k.lower().startswith(('clk','ck')) for k in cs) and mt not in pass_clocks:
                unknown.setdefault(mt,[]).append(f'{mod}.{nm}')
        core_in=[];core_out={};CLS={}
        # declared direction of leaf pins unknown: an ident driven by an E-dst or port input is an input to the core; else output
        driven={d for _,d,_,_ in E}
        drvname={d[0] for d in driven}|set(inp)
        todo=[(mt,nm,cs) for mt,nm,cs in cores if rclass(cs,mod)=='noreset']; more=True
        while more:                                   # until no further module is reached (they may be in series)
            more=False
            for c in list(todo):
                mt,nm,cs=c
                pins=[i for k,x in cs.items() if not k.lower().startswith(('clk','ck')) for i in ids(x)]
                src=[i for i in pins if i[0] in drvname]; dst=[i for i in pins if i[0] not in drvname]
                if not src or not dst: continue
                w=through(mt,cs)
                E+=[(i,o,w,None) for i in src for o in dst]
                driven|=set(dst); drvname|={o[0] for o in dst}; todo.remove(c); more=True
        for s,d,w,_ in E: nodes.add(s);nodes.add(d)
        for mt,nm,cs in cores:
            c=rclass(cs,mod); CLS[nm]=c
            for k,x in cs.items():
                if 'rst' in k.lower() or k.startswith(('clk','ck')) or isrs(mod,k,x): continue
                for i in ids(x):
                    nodes.add(i)
                    if i[0] in drvname: core_in.append((i,mt,nm,k))
                    else:
                        core_out[i]=c if core_out.get(i) in (None,'noreset') else core_out[i]
                        if c=='noreset': fresh[i]=max(fresh.get(i,0),through(mt,cs))   # fed straight by a core: its own clocks still count
        for n in nodes: bits[n[0]].add(n[1])
        for s,d,w,_ in E: adj[s].append((d,w))
        for nm,bs in bits.items():
            if None in bs:
                for b in bs:
                    if b is not None:
                        adj[(nm,None)].append(((nm,b),0)); adj[(nm,b)].append(((nm,None),0))
        # SCC condensation: whole-vector <-> bit zero loops; report positive cycles
        idx={};low={};st=[];on=set();comp={};C=[0];cnt=[0]
        def scc(v0):
            work=[(v0,iter(adj[v0]))]; idx[v0]=low[v0]=cnt[0];cnt[0]+=1;st.append(v0);on.add(v0)
            while work:
                v,it=work[-1]
                for (u,w) in it:
                    if u not in idx:
                        idx[u]=low[u]=cnt[0];cnt[0]+=1;st.append(u);on.add(u);work.append((u,iter(adj[u])));break
                    elif u in on: low[v]=min(low[v],idx[u])
                else:
                    work.pop()
                    if work: low[work[-1][0]]=min(low[work[-1][0]],low[v])
                    if low[v]==idx[v]:
                        while True:
                            u=st.pop();on.discard(u);comp[u]=C[0]
                            if u==v:break
                        C[0]+=1
        allv=set(nodes)
        for nm in inp+outp: allv.add((nm,None)); 
        for nm in inp+outp:
            for b in bits.get(nm,()):
                if b is not None: 
                    adj[(nm,None)].append(((nm,b),0)); adj[(nm,b)].append(((nm,None),0))
        for v in list(allv):
            if v not in idx: scc(v)
        # inside an SCC charge the sum of positive internal edges once, flag
        cad=collections.defaultdict(list); inner=collections.Counter()
        for s in list(adj):
            for d,w in adj[s]:
                if comp[s]==comp[d]:
                    if w>0: inner[comp[s]]+=w
                else: cad[comp[s]].append((comp[d],w))
        order=sorted(set(comp.values()),reverse=True)  # tarjan: comp ids are reverse topological -> high id first
        def longest(srcs):
            if not isinstance(srcs,dict): srcs={x:0 for x in srcs}
            D={}
            for s0,v in srcs.items():
                if s0 in comp and D.get(comp[s0],-10**9)<v: D[comp[s0]]=v
            for c in order:
                if c in D:
                    b=D[c]
                    for d,w in cad[c]:
                        if D.get(d,-1)<b+w: D[d]=b+w
            return D
        res=dict(inner={c:v for c,v in inner.items()},ports={},core={})
        res['cyc_names']=sorted({v[0] for v in comp if comp[v] in inner})[:20]
        def collect(D):
            o={p:D[comp[(p,None)]] for p in outp if (p,None) in comp and comp[(p,None)] in D}
            k={}
            for i,mt,nm,pin in core_in:
                c=comp.get(i)
                if c in D:
                    key=nm+'.'+pin
                    if D[c]>k.get(key,-1): k[key]=D[c]
            return o,k
        res['cls']=CLS
        res['from_wf']=collect(longest({n:fresh.get(n,0)-H for n,c in core_out.items() if c!='spine'}))
        res['from_sp']=collect(longest({n:A_SPINE for n,c in core_out.items() if c=='spine'}))
        for p in inp:
            if (not GEN and not p.startswith(('i_','ft','s_'))) or (GEN and re.match(r'(clk|fclk|arst|rst|strap|cland|start|run)',p)): continue
            o,k=collect(longest([(p,None)]))
            res['ports'][p]=(o,k)
        return res
    R={}
    for mod,r in T.items():
        R[mod]=dfs_type(r)
        if R[mod]['inner']: log('CYC',mod,len(R[mod]['inner']),max(R[mod]['inner'].values()),R[mod]['cyc_names'][:6])
    # top
    t=_tt
    hend=t.index(');'); body=t[hend:]
    drv=collections.defaultdict(list); snk=collections.defaultdict(list); par={}
    pos=0
    for m in INST.finditer(body):
        mt,nm=m.group(1),m.group(3)
        if mt not in T or m.start()<pos: continue
        lp=body.index('(',m.end(3)); e=close(body,lp); pos=e; par[nm]=mt
        _,inp,outp,*_=T[mt]; inp=set(inp);outp=set(outp)
        for k,x in conns(body[lp+1:e]).items():
            for i in ids(x):
                (drv if k in outp else snk)[i[0]].append((nm,k))
    asg=collections.defaultdict(set)
    for m in re.finditer(r"\bassign\s+([^=;]+)=([^;]+);",body):
        for s in ids(m.group(2)):
            for d in ids(m.group(1)): asg[d[0]].add(s[0])
    def drivers(n,seen=()):
        out=list(drv.get(n,()))
        for s in asg.get(n,()):
            if s not in seen: out+=drivers(s,seen+(n,))
        return out
    inst_in=collections.defaultdict(list)
    XD=place_gaps(gaps,_tt_raw,drv,snk,par,body,gap_info) if gaps is not None else {}
    for n,l in snk.items():
        for dp in drivers(n):
            for sp in l: inst_in[sp].append((dp,XD.get(n,0)))
    A={}; state={}; LOOP=[]
    # arrival at an instance output bus
    rev=collections.defaultdict(list)
    for mod in T:
        for p,(o,k) in R[mod]['ports'].items():
            for q,w in o.items(): rev[(mod,q)].append((p,w))
    def out_arr(inst,q):
        key=(inst,q)
        if key in A: return A[key]
        if state.get(key)==1: LOOP.append(key); return (0,('LOOP',))
        state[key]=1; mod=par[inst]
        cands=[]
        if q in R[mod]['from_wf'][0]: cands.append((RP[inst]+R[mod]['from_wf'][0][q],('core_wf',inst,q)))
        if q in R[mod]['from_sp'][0]: cands.append((R[mod]['from_sp'][0][q],('core_sp',inst,q)))
        best=max(cands) if cands else (-10**9,('none',))
        for p,w in rev[(mod,q)]:
            a=in_arr(inst,p)
            if a[0]+w>best[0]: best=(a[0]+w,('via',inst,p,q,w)+(a[1],))
        state[key]=2; A[key]=best; return best
    def in_arr(inst,p):
        best=(-10**9,('src',inst,p))
        for d,more in inst_in.get((inst,p),()):
            a=out_arr(*d); a=(a[0]+more,a[1])
            if a[0]>best[0]: best=a
        return best
    RB=json.load(open(RESET))['parts']
    RP={i:RB[i]["release"] for i in par if i in RB}
    for i in par: RP.setdefault(i,0)
    A.clear(); state.clear()
    rows=[]
    for inst,mod in par.items():
        k={}
        for src in ('from_wf','from_sp'):
            for x,v in R[mod][src][1].items():
                vv=v+(RP[inst] if src=='from_wf' else 0)
                if vv>k.get(x,(-10**9,))[0]: k[x]=(vv,(src,inst))
        for p,(o,kk) in R[mod]['ports'].items():
            if not kk: continue
            a=in_arr(inst,p)
            for x,v in kk.items():
                if a[0]+v>k.get(x,(-10**9,))[0]: k[x]=(a[0]+v,('in',p,v,a[1]))
        for x,(v,why) in k.items():
            c=R[mod]['cls'].get(x.split('.')[0],'?')
            rel=RP[inst]+1 if c=='wave' else None
            rows.append(dict(arr=v,inst=inst,type=mod,pin=x,cls=c,rel=rel,need_hold=(v+H-rel) if rel is not None else None,why=why))
    return rows


def place_gaps(gaps, top_text, drv, snk, par, body, info):
    """Extra clocks per top net from the gap station list [{part: gap__A__B.., lanes: [[NET__HOP, stations], ..]}, ..]: hop = position of the wire
    in the lane, taken from the "// lane NET" comments of the bound top.  A lane without its wire, or whose wire touches neither side of the
    gap part, is named in info['bad'] and not counted as placed."""
    wires = collections.defaultdict(list)
    for m in re.finditer(r"(?m)^\s*wire\s*(?:\[[^\]]*\])?\s*(\w+)\s*;\s*//\s*lane\s+(\S+)", top_text):
        wires[m.group(2)].append(m.group(1))
    xd = collections.Counter()
    info.update(placed=0, stations=0, bad=[], in_netlist=0)
    for g in gaps:
        if re.search(r"\b%s\b" % re.escape(g["part"]), body):       # already an instance of this netlist: do not count twice
            info["in_netlist"] += len(g["lanes"])
            continue
        ends = {i for i in par if "__" + i + "__" in "__" + g["part"].split("gap__", 1)[-1] + "__"}
        for lane, count in g["lanes"]:
            net, _, hop = lane.rpartition("__")
            w = wires.get(net, [])
            n = w[int(hop)] if hop.isdigit() and int(hop) < len(w) else None
            if n is None or not {i for i, _k in list(drv.get(n, ())) + list(snk.get(n, ()))} & ends:
                info["bad"].append(lane)
                continue
            xd[n] += int(count)
            info["placed"] += 1
            info["stations"] += int(count)
    return xd


def summary(rows, top=15):
    wave = [r for r in rows if r["cls"] == "wave"]
    worst = sorted(wave, key=lambda r: -(r["need_hold"] or 0))
    return dict(pins=len(wave), parts=len({r["inst"] for r in wave}), need=max([r["need_hold"] for r in wave] or [0]),
                worst=[dict(inst=r["inst"], type=r["type"], pin=r["pin"], need=r["need_hold"], arr=r["arr"], rel=r["rel"])
                       for r in worst[:top]])


def short_at(rows, hold):
    """wavefront pins / parts / types still short at a provided hold."""
    bad = [r for r in rows if r["cls"] == "wave" and r["need_hold"] is not None and r["need_hold"] > hold]
    return dict(hold=hold, pins=len(bad), parts=len({r["inst"] for r in bad}), types=sorted({r["type"] for r in bad}))


def provided(plan_path=None, host_contract=0):
    """the hold a die gets: root counter stages (reset_tree.lock_stages) + host contract."""
    counter = 0
    if plan_path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import reset_tree as RT
        import schema
        counter = RT.lock_stages(schema.Plan(schema.load(plan_path), plan_path))
    return dict(counter=counter, host_contract=int(host_contract), total=counter + int(host_contract))


def spine_nets(rtl_dir):
    """net names of the bound RTL that look like a reset spine (ri_*, die_rst*); comments do not count"""
    out = set()
    for f in sorted(p for p in Path(rtl_dir).rglob("*") if p.suffix in (".v", ".sv")):
        t = re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", " ", f.read_text(), flags=re.S))
        out |= set(re.findall(r"\b(?:ri_|die_rst)\w*", t))
    return sorted(out)


def parse_pass_clocks(items, error):
    out = {}
    for x in items:
        m = re.fullmatch(r"(\w+)=(\d+)", x)
        if not m:
            error(f"--pass-clocks {x}: MODULE=N expected")
        out[m.group(1)] = int(m.group(2))
    return out


def read_gaps(path):
    return json.loads(Path(path).read_text()) if path else None


def print_coverage(gap_file, unknown, gi):
    """what the count left out: gap lanes (always one line) and clocked modules without a reset pin whose depth nobody declared"""
    if not gap_file:
        print("RESET-HOLD GAP LANES: not included (no --gap-lanes file); stations missing from this netlist are not counted")
    else:
        print(f"RESET-HOLD GAP LANES: {gi['placed']} lane(s) with {gi['stations']} station(s) included from {gap_file}; {gi['in_netlist']} already in the "
              f"netlist; {len(gi['bad'])} not placed{': ' + ', '.join(gi['bad'][:6]) if gi['bad'] else ''}")
    for m, where in sorted(unknown.items()):
        print(f"RESET-HOLD NOT CHECKED: module {m} (x{len(where)}, e.g. {where[0]}) has a clock but no reset pin and its clocks are not known; "
              f"read them from its RTL and give --pass-clocks {m}=N")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bind_dir")
    ap.add_argument("--top", required=True)
    ap.add_argument("--plan")
    ap.add_argument("--host-contract", type=int, default=0)
    ap.add_argument("--counter", type=int, help="override the counter stages (else from --plan)")
    ap.add_argument("--enforce", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--rows")
    ap.add_argument("--spine-re", default="")
    ap.add_argument("--start-re", default="")
    ap.add_argument("--pass-clocks", action="append", default=[], metavar="MODULE=N",
                    help="clocks through a module that has a clock but no reset pin (0 = wiring only); each one not declared blocks a PASS")
    ap.add_argument("--gap-lanes", metavar="JSON", help="gap station list of the plan (gaps.json) for a bound netlist without these stations")
    a = ap.parse_args(argv)
    pc, gaps = parse_pass_clocks(a.pass_clocks, ap.error), read_gaps(a.gap_lanes)
    unknown, gi = {}, {}
    sys.setrecursionlimit(10 ** 7)
    bd = Path(a.bind_dir)
    spines = [] if a.spine_re else spine_nets(bd / "rtl")
    if spines:                                       # a spine counted as a plain wave gives too large a need, and nobody sees why
        print(f"RESET-HOLD WARNING: --spine-re is empty, but {len(spines)} net name(s) look like a reset spine ({', '.join(spines[:4])}); "
              'use --spine-re "ri_|die_rst"')
    rows = measure(str(bd / "rtl"), a.top, str(bd / "bind_reset.json"), H=0, SPINE_RE=a.spine_re, START_RE=a.start_re,
                   pass_clocks=pc, unknown=unknown, gaps=gaps, gap_info=gi)
    s = summary(rows)
    pv = provided(a.plan, a.host_contract)
    if a.counter is not None:
        pv = dict(counter=a.counter, host_contract=a.host_contract, total=a.counter + a.host_contract)
    sh = short_at(rows, pv["total"])
    verdict = "SHORT" if sh["pins"] else "NOT CHECKED" if unknown or gi.get("bad") else "PASS"
    print_coverage(a.gap_lanes, unknown, gi)
    out = dict(verdict=verdict, need=s["need"], provided=pv, short=sh, pins=s["pins"], parts=s["parts"], worst=s["worst"],
               enforce=a.enforce, unknown_modules=unknown, pass_clocks=pc,
               gap_lanes=dict(file=a.gap_lanes, **gi) if a.gap_lanes else None, bind_dir=str(bd), spine_nets_unnamed=len(spines))
    print(f"RESET-HOLD {verdict}: need {s['need']} clk, provided {pv['total']} (counter {pv['counter']} + host "
          f"{pv['host_contract']}); short {sh['pins']} pins / {sh['parts']} parts / {len(sh['types'])} types; "
          f"{s['pins']} wavefront core reset pins in {s['parts']} parts")
    for w in s["worst"][:5]:
        print(f"  need {w['need']} {w['inst']} {w['type']} {w['pin']} (arr {w['arr']}, rel {w['rel']})")
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + "\n")
    if a.rows:
        Path(a.rows).write_text(json.dumps(rows) + "\n")
    return 1 if (a.enforce and verdict != "PASS") else 0


if __name__ == "__main__":
    sys.exit(main())
