#!/usr/bin/env python3
"""mkkind.py KIND KINDS_DIR NAME: spine cut + recompose proof of one column region netlist (S81-COL-ONEBUILD-PREP pipeline; COL-SPINE2 / SPINE-H10).

Input  KINDS_DIR/NAME/<type>_bound.sv  (the as-built region bound netlist of one type name; KIND = the spine kind whose tile clusters apply,
       e.g. ot_s81_spine_h10r2).  Output KINDS_DIR/NAME/work: tile cuts (ecut_*.json), spine_members.json, spine_rtl/ (spine, bound, bus
       wrapper, recomposed region, bus_map.json) and proof/cut-equivalence.json.  The last three stdout lines give RESET ROOT, PROOF rc and
       the instance partition.  Needs yosys ($OT_YOSYS, default ~/.local/opentallas-tools/yosys-0.68/bin/yosys).
The scripts under spinecut/ are the h9r2 originals; this driver rewrites them per kind (text patches, each asserted).
SPINE-H10 12-06 (clock-landing regions, e.g. col_h10_r2 cl1f5d6c2a pvec003743): ot_dp_clk_landing is a core with outputs q/ready/fault, not a
relay; glue terms between two spine members stay inside the spine as assigns; the checker treats glue cells inside the flattened spine as
anonymous glue and maps u_spine.u_bound.w_<net> to <net>."""
import sys,os,re,shutil,subprocess,json,glob
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'spinecut'); R=T
kind=sys.argv[1]; KD=os.path.abspath(sys.argv[2]); dirname=sys.argv[3]
P={ # file stem prefix, name prefix, ETILE indices, BF index, BF station index
 'ot_s81_spine_h9r1':dict(pfx='u_u_',ks=[5,6,7,9],bf=8,st=5),
 'ot_s81_spine_h9r2':dict(pfx='u_u_',ks=[10,11,12,14],bf=13,st=8),
 'ot_s81_spine_h9r2x':dict(pfx='u_u_',ks=[10,11,12,14],bf=13,st=8),
 'ot_s81_spine_h10r1':dict(pfx='u_u_',ks=[6,7,8,9],bf=10,st=6),   # COL-TILES 12-06: ETILE clusters e6..e9, BFTILE-A e10 + station t6 (second BF cluster e5 stays in the spine remainder)
 'ot_s81_spine_h10r2':dict(pfx='u_u_',ks=[11,12,13,14],bf=15,st=9),
 'ot_s81_spine_h9r0c':dict(pfx='u_u_r0_u_',ks=[0,1,2,3],bf=4,st=2),
 'ot_s81_spine_h9r0d':dict(pfx='u_u_',ks=[0,1,2,3],bf=4,st=2),   # TILES2-BFT 12-06: h9_r0_p3 / p6 regions name their clusters u_u_e0.. (no r0_u_ infix)
 'ot_s81_spine_h9r0a':dict(pfx='u_u_r0_u_',ks=[0,1,2,3],bf=4,st=2),
 'ot_s81_spine_h9r0b1':dict(pfx='u_u_r0_u_',ks=[0,1,2,3],bf=4,st=2),
 'ot_s81_spine_h9r0b2':dict(pfx='u_u_r0_u_',ks=[0,1,2,3],bf=4,st=2),
}[kind]
W=KD+'/'+dirname+'/work'; os.makedirs(W,exist_ok=True)
sv=glob.glob(KD+'/'+dirname+'/*_bound.sv')[0]; stem=os.path.basename(sv)[:-3]
os.makedirs(W+'/kitrtl',exist_ok=True)
_txt=open(sv,errors='replace').read()
_pat=re.compile(r"always @\(posedge (\S+?) or negedge (\S+?)\)\s*\n\s*if \(!\2\) (\w+) <= \{(\d+)\{1'b0\}\}; else \3 <= ([^;]+);[^\n]*")
_nflop=len(_pat.findall(_txt))
_txt=_pat.sub(lambda m:"ot_h9r0_aff #(.W(%s)) u_%s (.ck(%s), .rn(%s), .d(%s), .q(%s));"%(m.group(4),m.group(3),m.group(1),m.group(2),m.group(5).strip(),m.group(3)),_txt)
_txt=re.sub(r"^(\s*)reg (\[\d+:0\] )?(g_\w+_src_\w+_q);",lambda m:"%swire %s%s;"%(m.group(1),m.group(2) or '',m.group(3)),_txt,flags=re.M)
EXTRA=''
if _nflop:
    EXTRA=W+'/kitrtl/ot_h9r0_aff.sv'
    open(EXTRA,'w').write("module ot_h9r0_aff #(parameter integer W = 1) (input wire ck, input wire rn, input wire [W-1:0] d, output reg [W-1:0] q);\n    always @(posedge ck or negedge rn) if (!rn) q <= {W{1'b0}}; else q <= d;\nendmodule\n")
open(W+'/kitrtl/'+os.path.basename(sv),'w').write(_txt)
print('behavioural flops replaced by ot_h9r0_aff instances:',_nflop)
for f in ('qs_out.json','lef_outputs.json','check_cut_equivalence.py'): shutil.copy(T+'/'+f if f!='check_cut_equivalence.py' else T+'/proof/'+f,W+'/'+f)
os.chmod(W+'/check_cut_equivalence.py',0o644)   # TILES2-BFT 12-06: the template comes from a read-only rt snapshot; the proof step rewrites its copy
pfx=P['pfx']; OLD='col_h9_r2__t1__clce45cab5__pvfd79e8b6_bound'
def sub(s): return s.replace(OLD,stem)
par=sub(open(T+'/parse.py').read())
_o='    if m: return ["CONST"]*int(m[1])'
_n="""    if m:
        _w=int(m[1]); _b={'b':2,'h':16,'d':10}[m[2]]
        try: _v=int(m[3].replace('_',''),_b)
        except ValueError: _v=0
        return ["1'b%d"%((_v>>_i)&1) for _i in range(_w-1,-1,-1)]"""
assert _o in par; par=par.replace(_o,_n)
_w1="    m=re.match(r'^wire\\s*(\\[([\\d:]+)\\])?\\s*(\\w+)(\\s*=\\s*(.*))?$',s,re.S)\n"
_w2="    mm=re.match(r'^wire\\s*(\\[([\\d:]+)\\])?\\s*(\\w+(?:\\s*,\\s*\\w+)+)$',s,re.S)\n    if mm:\n        for _nm in re.split(r'\\s*,\\s*',mm[3].strip()): decl('w',mm[2],_nm)\n        continue\n"
assert _w1 in par; par=par.replace(_w1,_w2+_w1,1)
open(W+'/parse.py','w').write(par)
bfcl="CL=['%se%d','%se%dw','%se%de','%ss%d']+['%sc%d_%%d'%%i for i in range(7)]+['%st%d','%st%d_payload']"%(pfx,P['bf'],pfx,P['bf'],pfx,P['bf'],pfx,P['bf'],pfx,P['bf'],pfx,P['st'],pfx,P['st'])
tr=open(T+'/trace.py').read(); tr=re.sub(r"^CL=\['u_u_e13'.*$",bfcl,tr,count=1,flags=re.M); open(W+'/trace.py','w').write(tr)

_t=open(W+'/trace.py').read()
_t=_t.replace("return m.startswith('dsfd_rly_') or m.startswith('ot_dp_')","return m.startswith('dsfd_rly_') or m.startswith('ot_s81_rly') or m.startswith('ot_dp_')")
_t=_t.replace("[('i','o')] if m.startswith('dsfd_rly_')","[('i','o')] if (m.startswith('dsfd_rly_') or m.startswith('ot_s81_rly'))")
_t=_t.replace("    if m.startswith('dsfd_rly_') or m in('ot_dp_rrelay','ot_dp_st'):return 1","    if m.startswith('dsfd_rly_') or m.startswith('ot_s81_rly') or m in('ot_dp_rrelay','ot_dp_rrelay_nl','ot_dp_st'):return 1")
_t=_t.replace("return m.startswith('dsfd_rly_') or m.startswith('ot_s81_rly') or m.startswith('ot_dp_')","return (m.startswith('dsfd_rly_') or m.startswith('ot_s81_rly') or m.startswith('ot_dp_')) and not m.startswith(('ot_dp_landing_collect','ot_dp_clk_landing','ot_dp_landing_origin','ot_dp_landing_root','ot_dp_landing_relay_rep','ot_dp_origin_export_ff'))")
_t=_t.replace("m in('ot_dp_rrelay','ot_dp_rrelay_nl','ot_dp_st'):return 1","m in('ot_dp_rrelay','ot_dp_rrelay_nl','ot_dp_st','ot_dp_landing_relay','ot_dp_landing_face'):return 1")
open(W+'/trace.py','w').write(_t)
_p=open(W+'/parse.py').read()
_lg='''def split2(e,op2):
    parts=[];d=0;c='';i=0
    while i<len(e):
        ch=e[i]
        if ch in '{([': d+=1
        if ch in '})]': d-=1
        if d==0 and e.startswith(op2,i): parts.append(c);c='';i+=len(op2);continue
        c+=ch;i+=1
    parts.append(c);return parts
def expand(e):
    e=e.strip()
    if e!='' and '&&' in e or '||' in e:
        for _op in ('||','&&'):
            _pp=split2(e,_op)
            if len(_pp)>1:
                _ex=[expand(x) for x in _pp]
                return [(_op,)+t for t in zip(*_ex)]
    if e.startswith('!') and not e.startswith('!='):
        return [('!',b) for b in expand(e[1:])]
    return expand0(e)
def expand0(e):'''
_p=_p.replace("def expand(e):",_lg,1)
_p=_p.replace("    if e[0]=='~': return","    if e[0]=='~': return",1)
_p=_p.replace("if m.startswith('dsfd_rly_'):return ['o']","if m.startswith('dsfd_rly_') or m.startswith('ot_s81_rly'):return ['o']")
_p=_p.replace("'ot_s81_sstn_payload536':['o']}.get(m)","'ot_s81_sstn_payload536':['o'],'ot_reset_sync':['sync_rst_n'],'ot_h9r0_aff':['q'],'ot_dp_landing_collect':['ready_o','fault_o'],'ot_dp_clk_landing':['q','ready','fault'],'ot_dp_clk_landing_ca':['q','ready','fault'],'ot_dp_clk_landing_cas':['q','ready','fault'],'ot_dp_landing_origin_s':['start','start_d'],'ot_dp_landing_origin':['start'],'ot_dp_landing_root':['start','start_d'],'ot_dp_landing_relay_rep':['q','qx'],'ot_dp_landing_relay':['q'],'ot_dp_origin_export_ff':['q'],'dsfd_cfifo_crs4':['cc','rd','rs','xa','xb','x2']}.get(m)")
_q="for s in stmts:\n    if not s: continue\n"
assert _q in _p
_p=_p.replace(_q,_q+"    if re.match(r'^(always|else)\\b',s): continue\n    _mr=re.match(r'^reg\\s*(\\[([\\d:]+)\\])?\\s*(\\w+)$',s)\n    if _mr:\n        decl('w',_mr[2],_mr[3]); continue\n",1)
open(W+'/parse.py','w').write(_p)
ec=open(T+'/ecut.py').read()
ec=ec.replace("""exec(open('trace.py').read().replace("CL=['u_u_e13'","CL0=['u_u_e13'",1))""","""exec(open('trace.py').read().replace("CL=['","CL0=['",1))""")
ec=ec.replace("CL=['u_u_bn%s'%K,'u_u_bs%s'%K,'u_u_e%s_u_w'%K,'u_u_e%s_u_e'%K,'u_u_s%s'%K]+['u_u_c%s_%d'%(K,i) for i in range(7)]","CL=['%sbn%%s'%%K,'%sbs%%s'%%K,'%se%%s_u_w'%%K,'%se%%s_u_e'%%K,'%ss%%s'%%K]+['%sc%%s_%%d'%%(K,i) for i in range(7)]"%((pfx,)*6))
assert pfx+'bn%s' in ec
open(W+'/ecut.py','w').write(ec)
ecbf=ec.replace(ec[ec.index("CL=['%sbn"%pfx):ec.index("\n",ec.index("CL=['%sbn"%pfx))],bfcl).replace("ecut_%s.json","ecut_bf%s.json")
open(W+'/ecut_bf.py','w').write(ecbf)
def run(cmd,out=None):
    r=subprocess.run(cmd,cwd=W,capture_output=True,text=True,timeout=1500)
    if out: open(W+'/'+out,'w').write(r.stdout+r.stderr)
    if r.returncode: print('FAIL',cmd,r.stderr[-600:]); sys.exit(1)
    return r.stdout
res={}
for k in P['ks']:
    o=run(['python3','-I','ecut.py',str(k)],'ecut_%d.out'%k); res[k]=o.splitlines()[0]
os.environ['OT_DEPTH1']='1'
o=run(['python3','-I','ecut_bf.py',str(P['bf'])],'ecut_bf.out')
os.environ['OT_DEPTH1']='0'; res['bf']=o.splitlines()[0]
print(kind,res)
# ---- part 2: spine membership, reset split, ports, wrapper, recompose proof
OLDTOP='ot_s81_spine_h9r2'
kind_mod=kind
import collections as _c
_cnt=_c.Counter(re.findall(r'u_(d\d+_\d+_Y)_r\d+\b',open(sv,errors='replace').read()))
ROOT=_cnt.most_common(1)[0][0] if _cnt else 'd7_6_Y'
def tsub(s): return sub(s).replace(OLDTOP,kind).replace('d7_6_Y',ROOT)
tiles=[('BFTILE','ecut_bf%d.json'%P['bf'])]+[('ETILE%d'%k,'ecut_%d.json'%k) for k in P['ks']]

spine_py=open(R+'/tpl_spine.py').read()
spine_py=re.sub(r"for t,f in \(.*?\):",'for t,f in %r:'%(tiles,),spine_py,count=1,flags=re.S)
spine_py=spine_py.replace("('BFTILE','ETILE10','ETILE11','ETILE12','ETILE14')",repr(tuple(t for t,_ in tiles)))
open(W+'/spine.py','w').write(spine_py)
for f in ('rs2.py','stagetab.py','gs.py','gw.py'): open(W+'/'+f,'w').write(tsub(open(T+'/'+f).read()))
open(W+'/rs3.py','w').write(open(R+'/tpl_rs3.py').read().replace('d7_6_Y',ROOT))

# SPINE-H10 12-06: glue expressions on a member pin whose leaves are ALL driven by spine members (clock-landing monitor -> landing_collect
# ready/fault terms) stay INSIDE the spine as an assign; before, they became spine inputs computed in the parent from spine-internal nets.
_g=open(W+'/gs.py').read()
_a1="for base in list(IN):\n    IN[base]-=INT.get(base,set())"
assert _g.count(_a1)==1
_g=_g.replace(_a1,"""XINT={}
def _leaves(r):
    if isinstance(r,tuple):
        for x in r[1:]:
            yield from _leaves(root(x) if isinstance(x,str) else x)
    else: yield r
for _nm,_r in list(XP.values()):
    _L=list(_leaves(_r))
    if _L and all(re.match(r"^\\d+'[bh]",l) or (split(l)[1] in INT.get(split(l)[0],())) for l in _L):
        XINT[_nm]=_r; IN.pop(_nm,None); INT[_nm].add(None)
def exs_int(r):
    if isinstance(r,tuple):
        op=r[0]; a=[exs_int(root(x) if isinstance(x,str) else x) for x in r[1:]]
        return ('(%s%s)'%(op,a[0])) if op in ('~','!') else '(%s)'%(' %s '%op).join(a)
    return ref(r)
"""+_a1)
_a2="tail=[]\n"
assert _g.count(_a2)==1
_g=_g.replace(_a2,"tail=['    assign w_%s = %s;'%(k,exs_int(v)) for k,v in sorted(XINT.items())]\n")
open(W+'/gs.py','w').write(_g)
run(['python3','-I','spine.py'],'spine.out')
shutil.copy(W+'/spine_members.json',W+'/spine_members_v1.json')
run(['python3','-I','rs2.py'],'rs2.out')
run(['python3','-I','rs3.py'],'rs3.out')
run(['python3','-I','gs.py'],'gs.out'); run(['python3','-I','gw.py'],'gw.out')
PR=W+'/proof'; os.makedirs(PR,exist_ok=True)
for f in glob.glob(W+'/spine_rtl/*.sv'): shutil.copy(f,PR)
shutil.copy(W+'/check_cut_equivalence.py',PR);
# SPINE-H10 12-06: glue cells that the cut keeps inside the spine are anonymous glue like the parent-level ones, and a spine-internal net
# u_spine.u_bound.w_<name> carries the original net name <name>; the comparison itself (cell map + connected terminal classes) is unchanged.
_c=open(PR+'/check_cut_equivalence.py').read()
_c1="        canonical = cell_name(name, cell)\n        pins = cell[\"connections\"]\n        signature"
assert _c.count(_c1)==1
_c=_c.replace(_c1,"        canonical = cell_name(name, cell)\n        if canonical.startswith(\"$\"):\n            anon.append((name, cell)); continue\n        pins = cell[\"connections\"]\n        signature")
_c2="    anon = []\n"
assert _c.count(_c2)==1
_c=_c.replace(_c2,"""    import re as _re
    for _n, _o in module.get("netnames", {}).items():
        _m = _n.replace(chr(92), "")
        if _m.startswith(TILE_PREFIX + "w_") and "." not in _m[len(TILE_PREFIX):] and not _re.match(r"^xp\\d+$", _m[len(TILE_PREFIX) + 2:]):
            for _b in _o["bits"]:
                if isinstance(_b, int): plainname.setdefault(_b, _m[len(TILE_PREFIX) + 2:])
    anon = []
""")
open(PR+'/check_cut_equivalence.py','w').write(_c)
open(PR+'/dup.json','w').write('{"duplicated": []}')
asb=W+'/kitrtl/'+stem+'.sv'
Y=os.environ.get('OT_YOSYS') or os.path.expanduser('~/.local/opentallas-tools/yosys-0.68/bin/yosys')
open(PR+'/original.ys','w').write('read_verilog -sv %s %s\nhierarchy -top %s\nproc\nflatten\nwrite_json original.json\n'%(asb,EXTRA,stem))
rec=stem+'_recomposed'
open(PR+'/recomposed.ys','w').write('read_verilog -sv %s_buses.sv %s_bound.sv %s_recomposed_buses.sv %s\nhierarchy -top %s\nproc\nflatten\nwrite_json recomposed.json\n'%(kind,kind,stem,EXTRA,rec))
for ys in ('original','recomposed'):
    r=subprocess.run([Y,'-q','-s',ys+'.ys'],cwd=PR,capture_output=True,text=True,timeout=1500)
    if r.returncode: print('YOSYS FAIL',ys,r.stderr[-500:]); sys.exit(1)
r=subprocess.run(['python3','-I','check_cut_equivalence.py'],cwd=PR,capture_output=True,text=True)
print(kind,'RESET ROOT',ROOT); print(kind,'PROOF rc',r.returncode,r.stdout[-300:].replace('\n',' '),r.stderr[-300:])
sm=json.load(open(W+'/spine_members.json')); tot=int(re.search(r'instances (\d+)',open(W+'/spine.out').read()).group(1)); part=sum(len(v) for v in sm['tiles'].values())+len(sm['spine'])
print('INSTANCES netlist',tot,'partition (tiles+moved ranks+spine)',part,'tile members',{t:len(v) for t,v in sm['tiles'].items()},'spine',len(sm['spine']),'MATCH' if tot==part else 'MISMATCH')
